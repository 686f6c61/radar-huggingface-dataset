# huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF es una version «abliterada» (sin filtros de rechazo) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario huihui-ai el 24 de diciembre de 2026. El modelo original es una distribucion GGUF mantenida por unsloth a partir de Muse-Glimmer-1.5-30B, un modelo de 27.854.794.240 parametros orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`).

La abliteracion se ha realizado directamente sobre el GGUF con las herramientas de llama.cpp (`cvector-generator`), sin pasar por Transformers, lo que permite aplicar el proceso a variantes ya cuantizadas. El repositorio incluye los pesos en formato GGUF, parches incrementales (`patch-unsloth` y `patch-basalt`) y una nota sobre el modelo base. Acumula 96.891 descargas y 39 likes en el Hub.

Es relevante ahora porque ofrece una alternativa sin censura de un modelo multimodal de ~28B con licencia Apache 2.0, con soporte para cuantizaciones de llama.cpp y para el formato Basalt con cabezal de borrador especulativo, lo que facilita su despliegue en hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el modelo card no detalla la arquitectura) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de llama-cli) |
| Tipos de cuantizacion | GGUF: desde UD-IQ2_M hasta BF16; el repositorio incluye la carpeta `unsloth`, y los parches soportan variantes GSQ-RCO y Basalt (NVFP4, STQ-2.00bpw-Attn2.50 a STQ-3.50bpw-Attn4.00) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien repositorio con parches para Basalt `.basalt`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: la model card solo indica el pipeline `image-text-to-text`, el numero de parametros (~27,9B) y que se trata de un modelo derivado de Muse-Glimmer-1.5-30B. Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

El proceso de abliteracion, segun la model card, se realizo integramente sobre el GGUF con las utilidades de llama.cpp (`cvector-generator`), en lugar de con Transformers. La model card menciona ademas dos caracteristicas del ecosistema Basalt: un cabezal de borrador especulativo `DFlash-2` con `--spec 16` y una torre de vision `ViT-G/14` dinamica. El repositorio proporciona dos modulos de parche:

- `patch-unsloth`: aplica la abliteracion sobre variantes cuantizadas de `unsloth/Muse-Glimmer-1.5-30B-GGUF` (de UD-IQ2_M a BF16), y tambien sobre variantes de `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` y `ggml-org/Muse-Glimmer-1.5-30B-GGUF`.
- `patch-basalt`: parchea paquetes `.basalt` en segundos con Python puro y sin recuantizacion en GPU, preservando el cabezal especulativo y la torre de vision; soporta los paquetes NVFP4 de `jesdga/Muse-Glimmer-1.5-Basalt` y los STQ de `florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt`.

## Capacidades

- Generacion de texto y conversacion multi-turno (`tags: conversational`, `endpoints_compatible`).
- Procesamiento de entrada imagen-texto y generacion de texto (pipeline `image-text-to-text`).
- Razonamiento multimodal a partir de imagenes y texto combinados.
- Compatibilidad con llama.cpp, mediante `llama-cli` y el formato GGUF.
- Compatibilidad con decodificacion especulativa mediante el cabezal `DFlash-2` (`--spec 16`) en el formato Basalt.
- Soporte de cuantizaciones de bajo bit (desde 2 bits), pensado para despliegues con memoria restringida.
- Sin filtros de seguridad de rechazo (modelo abliterado/uncensored).
- Soporte de tool calling, function calling y capacidades de agente: no disponible.

## Casos de uso

- **Investigacion sobre alineacion y censura en modelos**: la variante abliterada permite estudiar como el proceso de abliteracion afecta a las respuestas del modelo base, comparando las distribuciones de salida con la version original de unsloth. Es adecuada porque la diferencia con el modelo base es unicamente el proceso de abliteracion aplicado.
- **Analisis de imagenes en entornos controlados**: el modelo recibe pares imagen-texto y genera texto descriptivo o analitico; el pipeline `image-text-to-text` lo hace apto para prototipos de captions, extraccion de informacion de documentos escaneados o revision de imagenes tecnicas en laboratorio.
- **Despliegue local con llama.cpp en hardware modesto**: con cuantizaciones GGUF de 2 a 4 bits y un contexto de hasta 262.144 tokens, se puede ejecutar en estaciones con GPU consumer o incluso solo CPU; el repositorio incluye cuantizaciones listas para usar.
- **Generacion especulativa de alto rendimiento con Basalt**: mediante el parche `patch-basalt` se preserva el cabezal `DFlash-2` (`--spec 16`), lo que permite acelerar la decodificacion en paquetes NVFP4 y STQ sin recuantizar.
- **Evaluacion de seguridad y red-teaming**: al carecer de filtros de rechazo, el modelo puede emplearse como banco de pruebas para detectar respuestas problematicas en tareas de auditoria, siempre en entornos aislados y con supervision humana.
- **Conversacion larga en aplicaciones internas**: con 262.144 tokens de contexto, es util para resumir documentos extensos o mantener hilos de conversacion muy largos en herramientas internas no expuestas al publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~28B parametros; en GGUF se indica soporte desde cuantizacion UD-IQ2_M (aproximadamente 2-3 bits, en torno a 8-10 GB) hasta BF16 (en torno a 56 GB). Las cuantizaciones intermedias (Q4_K_XL, etc.) se situarian en un rango intermedio, aunque no se han publicado cifras exactas en la model card.
- **GPU recomendadas**: no se indican en la informacion disponible. Por tamano, cabria esperar despliegue en GPU de 24 GB o superiores con cuantizacion de 4 bits o inferior, y en A100/H100 para BF16, pero se trata de una estimacion no confirmada por la documentacion.
- **Cabe en GPU consumer**: si, mediante cuantizaciones bajas (IQ2/IQ3/IQ4); el repositorio incluye variantes `unsloth` cuantizadas.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`), ecosistema Basalt (con parche `patch-basalt`), y el repo base `unsloth/Muse-Glimmer-1.5-30B-GGUF`. Compatible con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no disponible. La model card menciona aceleracion con el cabezal especulativo `DFlash-2` (`--spec 16`) en el formato Basalt, sin cifras.
- **Tamano del repositorio**: 365,2 GB, al incluir multiples cuantizaciones y parches.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF | ~27,9B | 262.144 tokens | apache-2.0 | GGUF | Hugging Face (96.891 descargas) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible (mismo base, ~30B) | no disponible | apache-2.0 (segun repositorio) | GGUF | Hugging Face |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | no disponible | GGUF | Hugging Face |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF | Hugging Face |
| jesdga/Muse-Glimmer-1.5-Basalt | no disponible | no disponible | no disponible | Basalt (NVFP4) | Hugging Face |

Los modelos comparables son variantes del mismo modelo base; no se dispone de datos de rendimiento ni de parametros exactos de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- **Filtrado de seguridad reducido**: la abliteracion elimina el aprendizaje de rechazo, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado sin restricciones.
- **No apto para todos los publicos**: los autores advierten de que los resultados pueden ser inadecuados para entornos publicos, usuarios menores de edad o aplicaciones con altos requisitos de seguridad.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad; el riesgo es similar al de un modelo de ~28B sin cuantificar datos de benchmark.
- **Idiomas**: la informacion sobre idiomas soportados es no disponible; no se garantiza el rendimiento correcto en castellano.
- **Responsabilidad legal**: el usuario asume la responsabilidad del uso y del cumplimiento legal; huihui.ai declara no asumir responsabilidad por consecuencias derivadas del uso.
- **Uso recomendado solo en investigacion**: los propios autores recomiendan no usar el modelo en produccion ni en aplicaciones comerciales publicas, y monitorizar las salidas en tiempo real con revision manual.
- **Errores de cuantizacion**: al partir de pesos GGUF cuantizados (desde UD-IQ2_M), las versiones de menor bit pueden degradar la calidad respecto a BF16.
- **Contexto de 262.144 tokens**: es el valor usado en el ejemplo de la model card; el comportamiento real con ventanas completas de ese tamano no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base (unsloth GGUF): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Documentacion de unsloth para Muse-Glimmer: https://unsloth.ai/docs/models/muse-glimmer
- Herramienta de abliteracion (cvector-generator de llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Paquete Basalt NVFP4: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Paquete Basalt STQ: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantizaciones oficiales ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Directorio de parches `patch-unsloth`: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF/tree/main/patch-unsloth
- Directorio de parches `patch-basalt`: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF/tree/main/patch-basalt
- Directorio de cuantizaciones `unsloth`: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF/tree/main/unsloth
- Perfil del autor del parche Basalt: https://huggingface.co/ShaoYang1537
- Donaciones del autor: https://ko-fi.com/huihuiai
