# 0xref/NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF es una coleccion de cuantizaciones GGUF de llama.cpp del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario 0xref. El modelo original es un transformer de tipo Mixture of Experts (MoE) con arquitectura DeltaNet, 95.192.439.439 parametros totales y aproximadamente 7B parametros activos por token, lo que permite una inferencia mucho mas rapida que un modelo denso del mismo tamano.

Este repositorio resuelve el problema de ejecutar un modelo MoE de 95B en hardware de consumo y estaciones de trabajo con VRAM limitada, ofreciendo cinco niveles de cuantizacion desde Q4_K_XL (48,11 GB) hasta IQ2_S (29,63 GB), este ultimo apto para una unica GPU de 32 GB como la RTX 5090. El autor reporta que estas cuantizaciones superan a Unsloth Dynamic 3.1 en todos los tamanos publicados, con metricas de divergencia KL y perplejidad detalladas por dominio.

La relevancia actual radica en que combina un modelo MoE de ultima generacion con cuantizaciones optimizadas para llama.cpp estandar (sin forks personalizados), lo que facilita su despliegue en entornos locales y de produccion con herramientas ampliamente adoptadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet (segun tags del repositorio) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (A7B en el nombre del modelo) |
| Longitud de contexto | Hasta 131.072 tokens en la configuracion recomendada de llama-server; 32.768 tokens en la configuracion para GPU de 32 GB |
| Tipos de cuantizacion | Q4_K_XL, IQ4_XS, Q3_K, IQ3_XXS, IQ2_S (familia FiskQ) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con arquitectura DeltaNet, segun las etiquetas del repositorio. Con 95.192.439.439 parametros totales y aproximadamente 7B activos por token, el modelo activa solo una fraccion de sus pesos en cada paso de inferencia, lo que reduce el coste computacional frente a un modelo denso equivalente. La arquitectura DeltaNet, asociada a mecanismos de atencion lineal o recurrente, sugiere un diseno orientado a contextos largos con coste subcuadratico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio de cuantizacion no detalla el proceso de entrenamiento del modelo base. La innovacion destacable de este repositorio es el metodo de cuantizacion FiskQ, construido con llama.cpp estandar (sin forks personalizados) e inspirado en ISTA-DASLab, que produce cuantizaciones con metricas de divergencia KL y perplejidad medidas en cinco dominios: FineWeb, WT2 OOD, Code+Math, LongCtx 4K y Chat.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento (tag reasoning en el repositorio).
- Capacidad de ejecucion en llama.cpp con soporte de plantilla Jinja (--jinja) para chat.
- Contexto largo de hasta 131.072 tokens en configuraciones con suficiente VRAM.
- Ejecucion local en GPU de consumo y Apple Silicon mediante cuantizaciones de 2 a 4 bits.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU unica: con la cuantizacion IQ2_S (29,63 GB) el modelo cabe en una RTX 5090 de 32 GB, permitiendo ejecutar un MoE de 95B en hardware de consumo con contexto de 32.768 tokens.
- Despliegue en Mac con Apple Silicon: las cuantizaciones Q4_K_XL (48,11 GB) y Q3_K (39,05 GB) caben en Mac de 64 GB y 48 GB respectivamente, usando llama-server con --ngl 99 y --fa on.
- Servidor de chat conversacional: la cuantizacion Q4_K_XL ofrece calidad casi sin perdida (0,0133 KL medio, 96,6% Chat Top-1) y es adecuada para atender conversaciones multi-turno con contexto largo en un servidor con 48+ GB de VRAM.
- Procesamiento de documentos largos: el contexto de hasta 131.072 tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con la cuantizacion IQ4_XS (45,63 GB) como equilibrio entre calidad y VRAM.
- Generacion de codigo y matematicas: el benchmark de Code+Math KL muestra los mejores valores en Q4_K_XL (0,01048), lo que lo hace apto para asistencia de programacion local con buena fidelidad respecto al modelo original.
- Evaluacion e investigacion de cuantizaciones: el repositorio publica kl_summary.json y SHA256SUMS.txt, lo que permite reproducir y comparar metricas de calidad entre niveles de cuantizacion en pipelines de investigacion.
- Prototipado de agentes con razonamiento: el tag reasoning y el soporte de plantilla Jinja en llama-server facilitan integrar el modelo en flujos de razonamiento multi-paso, aunque no se documenta soporte explicito de tool calling.

## Benchmarks y rendimiento

El autor publica una tabla de benchmarks ciegos en cinco dominios para cada nivel de cuantizacion:

| Tier | Tamano | FineWeb KL↓ | WT2 OOD KL↓ | WT2 PPL↓ | Code+Math KL↓ | LongCtx 4K KL↓ | Chat KL↓ | Media 5 dominios KL↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_K_XL | 48,11 GB | 0,01635 | 0,01638 | — | 0,01048 | 0,01170 | 0,01176 | 0,01333 |
| IQ4_XS | 45,63 GB | 0,03473 | 0,03585 | — | 0,02606 | 0,02514 | 0,01619 | 0,02759 |
| Q3_K | 39,05 GB | 0,06339 | 0,06494 | 9,97 | 0,05257 | 0,04735 | 0,02186 | 0,05002 |
| IQ3_XXS | 34,60 GB | 0,08978 | 0,10052 | 10,38 | 0,07689 | 0,07037 | 0,03524 | 0,07456 |
| IQ2_S | 29,63 GB | 0,14644 | 0,15850 | 10,97 | 0,13116 | 0,11023 | 0,05772 | 0,12081 |

El autor indica que estas cuantizaciones superan a Unsloth Dynamic 3.1 en todos los tamanos publicados. Tambien reporta un 96,6% de Chat Top-1 para Q4_K_XL. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: 29,63 GB (IQ2_S), 34,61 GB (IQ3_XXS), 39,05 GB (Q3_K), 45,63 GB (IQ4_XS) y 48,11 GB (Q4_K_XL).
- GPU recomendadas: RTX 5090 de 32 GB para IQ2_S; configuraciones de 2x24-32 GB para Q4_K_XL; 40-48 GB de VRAM para IQ3_XXS y Q3_K; 48 GB de VRAM para IQ4_XS. No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, con IQ2_S en una RTX 5090 de 32 GB. En Apple Silicon cabe desde 36 GB (IQ2_S) hasta 64 GB (Q4_K_XL).
- Opciones de despliegue: llama.cpp (llama-server), con flags -ngl 99, -fa on, -c 131072 o -c 32768 y --jinja. El repositorio usa llama.cpp estandar sin forks personalizados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FiskQ (este) | 95B totales / 7B activos | Hasta 131.072 tokens | KL medio 0,0133 en Q4_K_XL; supera a Unsloth Dynamic 3.1 segun el autor | Mistral 5 Ecosystem Open Weight License | GGUF en Hugging Face (21.186 descargas) |
| Unsloth Dynamic 3.1 (cuantizaciones del mismo modelo base) | 95B totales / 7B activos | No disponible | Inferior a FiskQ en todos los tamanos segun el autor | Mistral 5 Ecosystem Open Weight License | GGUF |
| Modelo base sin cuantizar (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos | No disponible | Referencia de calidad completa | Mistral 5 Ecosystem Open Weight License | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- Las cuantizaciones de 2 y 3 bits (IQ2_S, IQ3_XXS, Q3_K) degradan la calidad de forma medible: la media KL pasa de 0,0133 en Q4_K_XL a 0,1208 en IQ2_S, casi diez veces mayor.
- No hay informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el tag reasoning sugiere uso en tareas de razonamiento, pero no se documentan tasas de error.
- La licencia Mistral 5 Ecosystem Open Weight License impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion; el campo license: other indica que no es una licencia permisiva estandar.
- La ejecucion en llama.cpp con contexto de 131.072 tokens requiere VRAM adicional significativa por encima del tamano del archivo, por lo que las cifras de VRAM de la tabla son minimas.
- La cuantizacion Q4_K_XL (48,11 GB) no cabe en una unica GPU de 32 GB; requiere configuraciones multi-GPU o Apple Silicon de 64 GB.
- El repositorio tiene solo 1 like y fue creado en diciembre de 2026, por lo que la validacion comunitaria es limitada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso directo en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Codigo FiskQ: https://github.com/daboisadasd/fiskq
- ISTA-DASLab (inspiracion): https://huggingface.co/ISTA-DASLab
- Metricas KL: https://huggingface.co/0xref/NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF/blob/main/kl_summary.json
- Checksums: https://huggingface.co/0xref/NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF/blob/main/SHA256SUMS.txt
