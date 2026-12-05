# mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF es una recuantizacion en formato GGUF realizada por mradermacher sobre el modelo Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1, publicado a su vez por el usuario OBLITERATUS. Se trata, por tanto, de un artefacto derivado de tercer nivel: un modelo base MoE de 16 mil millones de parametros totales con aproximadamente 3 mil millones activos (de ahi el sufijo A3B), adaptado por la comunidad y posteriormente convertido a cuantizaciones estaticas para inferencia local. El repositorio no incluye model card sustantiva mas alla de metadatos tecnicos de la conversion.

La relevancia de esta ficha es limitada pero concreta: permite ejecutar en hardware de consumo un modelo de arquitectura Mixture-of-Experts con un coste computacional por token cercano al de un modelo denso de 3B, gracias a las cuantizaciones Q2_K a Q8_0 y F16 incluidas. El nombre "OBLITERATED" sugiere una modificacion de pesos no documentada (posiblemente ablacion o desalineacion de capas), lo que introduce incertidumbre importante sobre el comportamiento final del modelo.

No se dispone de informacion verificable sobre el proceso de entrenamiento original, la licencia, los idiomas soportados ni los benchmarks. Todo lo que sigue se limita a lo que puede inferirse de los metadatos de conversion y de la convencion de nombres del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun convencion de nombre del modelo base; no confirmado en la informacion disponible |
| Parametros totales | 16B (segun nombre del modelo) |
| Parametros activos | ~3B (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo origen es BF16 en safetensors |

## Arquitectura y entrenamiento

La unica informacion tecnica fiable procede de los metadatos de conversion incluidos en el README: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`. Esto indica que la conversion se realizo desde pesos en formato Hugging Face (presumiblemente BF16) mediante la herramienta de cuantizacion de llama.cpp, con cuantizacion de tensores de salida activada. No se incluye el tensor `mmproj`, lo que sugiere que el modelo no tiene componente multimodal o que esta se ha omitido deliberadamente.

El nombre del modelo base (Moonlight-16B-A3B) apunta a una arquitectura MoE con 16B parametros totales y 3B activos por token, un patron habitual en modelos eficientes de la familia DeepSeek-MoE y derivados. Sin embargo, no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. El sufijo "OBLITERATED" no viene acompanado de documentacion sobre que modificacion se aplico a los pesos originales, lo que impide evaluar su impacto en el comportamiento.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y derivados.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo instruct de 16B, aunque no verificadas en este artefacto concreto.
- Eficiencia computacional: al activar solo ~3B parametros por token, el coste de inferencia se aproxima al de un modelo denso de 3B pese a almacenar 16B.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible; la ausencia de `mmproj` descarta vision en esta conversion.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten cargar el modelo en GPUs de 8-12 GB, aprovechando la activacion dispersa del MoE para mantener velocidades de generacion aceptables.
- Prototipado de aplicaciones de texto en entornos sin conectividad: al ser un GGUF autonomo, puede desplegarse con llama.cpp en equipos aislados, util para pruebas de concepto en entornos restringidos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes (F16 a Q2_K), lo que permite medir el degradado de calidad frente al ahorro de memoria en un mismo modelo.
- Servicio de generacion de texto de bajo coste en CPU: con Q2_K o Q3_K_S y llama.cpp, el modelo puede ejecutarse en servidores sin GPU, aunque con latencia alta y calidad reducida.
- Experimentacion academica con arquitecturas MoE: util para estudiar el comportamiento de modelos dispersos cuantizados en tareas controladas, siempre que se documente la procedencia del artefacto.
- Base para fine-tuning ligero con LoRA sobre GGUF: aunque el ecosistema es mas limitado que en safetensors, existen herramientas que permiten adaptar cuantizaciones Q4/Q5 a dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (16B parametros, sin contar overhead de contexto):
  - F16: ~32 GB.
  - Q8_0: ~17 GB.
  - Q6_K: ~13 GB.
  - Q5_K_M: ~11 GB.
  - Q4_K_M: ~9,5 GB.
  - Q3_K_M: ~7,5 GB.
  - Q2_K: ~5,5 GB.
  - IQ4_XS: ~8,5 GB.
- GPU recomendadas: A100 40 GB o H100 para F16; RTX 4090 (24 GB) para Q8_0 y Q6_K; RTX 4080/4070 Ti (16 GB) para Q5_K_M y Q4_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q3_K_M.
- Cabe en GPU de consumo: si, desde Q4_K_M en adelante en GPUs de 8-12 GB; las variantes Q2_K y Q3_K_S pueden ejecutarse parcial o totalmente en CPU.
- Opciones de despliegue: llama.cpp (cli y servidor), Ollama, LM Studio, text-generation-webui, KoboldCpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para este artefacto.
- Latencia y throughput: no disponibles; dependeran de la GPU, la cuantizacion y la longitud de contexto. Como referencia orientativa, un MoE de 3B activos en Q4_K_M sobre una RTX 4090 suele superar las decenas de tokens por segundo, pero no hay medicion publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED (este) | 16B | ~3B | no disponible | no disponible | GGUF |
| DeepSeek-V2-Lite | 16B | 2,4B | 32K | DeepSeek License | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | safetensors, GGUF |
| Mixtral-8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de esta ficha, por lo que la comparacion se limita a parametros y formato. DeepSeek-V2-Lite y Qwen1.5-MoE son las alternativas mas cercanas en regimen de parametros activos.

## Limitaciones y advertencias

- Procedencia incierta: el sufijo "OBLITERATED" no viene documentado; se desconoce que modificacion se aplico a los pesos y como afecta a la calidad o seguridad del modelo.
- Licencia no disponible: no puede confirmarse el uso comercial; debe contactarse con el autor del modelo base antes de cualquier despliegue productivo.
- Sin benchmarks: no hay evidencia publicada de rendimiento, por lo que no debe asumirse calidad equiparable al modelo base sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de alineacion no puede cuantificarse.
- Idiomas no confirmados: no hay garantia de soporte de castellano ni de otros idiomas distintos del ingles.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Sesgos: no documentados; al ser un derivado sin model card sustantiva, no hay analisis de sesgos disponible.
- Repositorio sin descargas ni likes en el momento de la consulta: senal de escasa validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-05) en los metadatos: posible error de registro que anade incertidumbre sobre la trazabilidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Modelo base (autor OBLITERATUS): https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- llama.cpp (herramienta de conversion y runtime): https://github.com/ggerganov/llama.cpp
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
