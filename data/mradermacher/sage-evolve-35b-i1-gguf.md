# mradermacher/Sage-Evolve-35B-i1-GGUF

## Resumen

Sage-Evolve-35B-i1-GGUF es una cuantizacion en formato GGUF del modelo base internlm/Sage-Evolve-35B, publicada por el usuario mradermacher, conocido en Hugging Face por producir versiones cuantizadas de modelos abiertos para su uso en hardware de consumo. El modelo original tiene 35.505.251.456 parametros (aproximadamente 35,5 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano, y esta orientado a uso conversacional segun las etiquetas del repositorio.

Esta ficha se centra en la version cuantizada distribuida por mradermacher, que emplea cuantizaciones ponderadas con imatrix (matriz de importancia) para preservar la calidad del modelo original al reducir la precision de los pesos. El repositorio incluye un conjunto amplio de variantes de cuantizacion, desde IQ1_S (la mas agresiva) hasta Q6_K (la mas fiel), lo que permite desplegar el modelo en un rango muy amplio de hardware, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo.

La relevancia de esta publicacion radica en que facilita el acceso local a un modelo de 35B sin necesidad de infraestructura de servidor, aunque la informacion disponible sobre el modelo base (arquitectura, datos de entrenamiento, licencia, idiomas y benchmarks) es muy limitada en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 35.505.251.456 (aproximadamente 35,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix, generadas a partir de safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base internlm/Sage-Evolve-35B en los metadatos proporcionados. El numero de parametros (35,5B) sugiere un transformer denso de gran tamano, pero no se confirma ni la familia arquitectonica, ni si emplea mecanismos de atencion lineal, mezcla de expertos (MoE) u otras innovaciones. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si se conoce es el proceso de cuantizacion: mradermacher ha generado las variantes GGUF a partir del modelo original en safetensors, empleando cuantizaciones ponderadas con imatrix (matriz de importancia), una tecnica que estima la importancia de cada peso para minimizar la perdida de calidad en cuantizaciones agresivas. El repositorio ocupa 13,6 GB, lo que corresponde probablemente a la variante de mayor tamano o al conjunto agregado de archivos.

## Capacidades

- Generacion de texto conversacional: las etiquetas del repositorio indican "conversational", por lo que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de texto general: presumiblemente heredadas del modelo base, aunque no se detallan capacidades especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en local mediante llama.cpp u Ollama usando las variantes GGUF, lo que permite mantener conversaciones multi-turno sin enviar datos a servicios externos.
- Prototipado de chatbots en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de 35B en GPUs con 12-16 GB de VRAM, adecuado para entornos de desarrollo y pruebas.
- Generacion de texto en aplicaciones de escritorio: integrable en herramientas ofimaticas o editores mediante bindings de llama.cpp, aprovechando el formato GGUF para inferencia en CPU o GPU.
- Investigacion sobre cuantizacion: el repositorio ofrece 24 variantes de cuantizacion distintas, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en la calidad del modelo.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_M e IQ4_XS ofrecen un equilibrio razonable entre calidad y VRAM para servidores modestos.
- Fine-tuning posterior sobre cuantizaciones: aunque el formato GGUF no es ideal para entrenamiento, las variantes de mayor precision (Q6_K) pueden servir para evaluar la degradacion antes de decidir una cuantizacion definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y longitud de contexto):
  - IQ1_S / IQ2_XXS: en torno a 8-10 GB.
  - Q2_K / IQ2_M / IQ2_S: en torno a 10-12 GB.
  - Q3_K_S / Q3_K_M / IQ3_XS / IQ3_XXS: en torno a 13-16 GB.
  - Q4_K_S / Q4_K_M / IQ4_XS / IQ4_NL: en torno a 18-21 GB.
  - Q5_K_S / Q5_K_M: en torno a 22-25 GB.
  - Q6_K: en torno a 26-29 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4; A100 40 GB, H100 80 GB o RTX 6000 Ada para Q5/Q6 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. No es compatible directamente con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Evolve-35B-i1-GGUF | 35,5B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B (MoE, 3B activos) | no disponible | no disponible | GGUF | Hugging Face |
| Modelos densos de 30-35B en GGUF (familia generica) | 30-35B | variable | variable | GGUF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- La licencia no esta indicada en los metadatos, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base internlm/Sage-Evolve-35B antes de usarlo en produccion.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- Las cuantizaciones agresivas (IQ1, IQ2) pueden degradar notablemente la coherencia y la calidad del razonamiento; se recomienda validar la variante elegida con casos reales.
- El formato GGUF esta pensado para inferencia, no para entrenamiento ni fine-tuning directo.
- La fecha de creacion del repositorio (2026-12-12) y la ausencia de descargas y likes indican que es una publicacion muy reciente y sin validacion comunitaria.
- No se dispone de informacion sobre la longitud de contexto real del modelo base, lo que impide garantizar conversaciones de contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Evolve-35B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
