# hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Ling-3.0-tiny-Uncensored, publicada por el usuario hletrd. Se trata de una variante "abliterated" y sin censura del modelo Ling-3.0-tiny, que emplea una arquitectura hibrida denominada bailing_hybrid con mezcla de expertos (MoE). El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm, lo que permite inferencia local en equipos Mac con memoria unificada.

La cuantizacion reduce el peso del repositorio a 4.9 GB, con un esquema mixto: los expertos enrutados y las capas de atencion se cuantizan en 4 bits con grupo de 64 y escala afin (afine), mientras que los expertos compartidos, la capa 0, los embeddings y el lm_head se mantienen en 8 bits. El autor reporta una verificacion de rechazo nativa con 0/200 en HarmBench-200 y 0/200 en Alpaca-200, lo que indica que el proceso de abliteration elimina las respuestas de rechazo en esos conjuntos de prueba.

Es relevante porque combina tres tendencias actuales: modelos MoE de bajo coste computacional, cuantizacion agresiva para hardware de consumo y variantes sin censura para investigacion sobre alineacion y seguridad. El modelo base tiene licencia MIT, lo que facilita su uso y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (bailing_hybrid, MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (grupo 64, afin) en expertos enrutados y atencion; 8 bits (grupo 64, afin) en expertos compartidos, capa 0, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida identificada en los tags como bailing_hybrid, con mezcla de expertos (MoE). La model card no detalla la composicion exacta de capas, el numero de expertos ni el mecanismo de enrutamiento. La cuantizacion aplicada es selectiva: los pesos de los expertos enrutados y de la atencion se almacenan en 4 bits con grupo de 64 y escala afin, mientras que los componentes mas sensibles (expertos compartidos, capa 0, embeddings y lm_head) se conservan en 8 bits para limitar la perdida de precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es una variante "abliterated" y "uncensored" de Ling-3.0-tiny, lo que implica que se ha modificado el comportamiento de rechazo del modelo original, pero la model card no describe el procedimiento seguido. La model card reporta una verificacion de rechazo nativa con 0/200 en HarmBench-200 y 0/200 en Alpaca-200.

## Capacidades

- Generacion de texto conversacional en modo text-generation.
- Razonamiento y generacion de codigo: capacidades inferidas de la arquitectura MoE del modelo base, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo "sin censura": el proceso de abliteration elimina las respuestas de rechazo en los conjuntos de prueba evaluados (HarmBench-200 y Alpaca-200), lo que permite generar contenido que el modelo original rechazaria.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando sus respuestas con las del modelo base alineado en tareas de evaluacion de seguridad como HarmBench.
- Inferencia local en Apple Silicon: al estar cuantizado en 4 bits para MLX, puede ejecutarse en Macs con memoria unificada mediante mlx-lm, lo que facilita prototipado y experimentacion sin GPU dedicada.
- Generacion de texto creativo sin restricciones: util para autores que necesitan explorar narrativas o dialogos que un modelo alineado rechazaria, siempre que se respeten las normas legales y eticas aplicables.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL frente al modelo BF16 en WikiText-2, Chat y Held-out, lo que permite usar esta variante como referencia para medir el impacto de la cuantizacion en la calidad.
- Desarrollo de pipelines de generacion de texto en entornos con memoria limitada: el tamano de 4.93 GB permite cargar el modelo en equipos con 8-16 GB de memoria unificada, algo inviable con la version BF16.
- Experimentacion con arquitecturas MoE hibridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de una arquitectura bailing_hybrid cuantizada en tareas de generacion conversacional.
- Fine-tuning o adaptacion posterior: al estar en formato MLX y con licencia MIT, puede servir de punto de partida para ajustes especificos en flujos de trabajo con mlx-lm.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente al modelo abliterated en BF16, medidas en mlx-lm 0.32.2 sobre WikiText-2 (80x512), Chat (37x512) y Held-out (40x512). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8.40 GB | 0.011413 (95.60%) | 0.005645 (96.87%) | 0.008291 (95.41%) | 0.008450 | 6/7 |
| MLX 6-bit | 6.67 GB | 0.016500 (94.57%) | 0.008454 (96.27%) | 0.011021 (94.92%) | 0.011992 | 6/7 |
| MLX 4-bit | 4.93 GB | 0.072991 (88.75%) | 0.032449 (92.34%) | 0.047182 (89.97%) | 0.050874 | 6/7 |
| MLX 3-bit | 4.06 GB | 0.199801 (81.86%) | 0.097943 (87.61%) | 0.137134 (83.28%) | 0.144959 | 6/7 |

La verificacion de rechazo nativa en 4 bits reporta 0/200 en HarmBench-200 y 0/200 en Alpaca-200. La model card advierte que las builds de 4 y 3 bits estan por debajo de 4.5 bpw y estan pensadas para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4.93 GB de pesos en 4 bits, mas el overhead de la cache KV y el runtime de MLX; se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible de forma nativa con GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | 4 bits MLX (4.93 GB) | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | 8 bits MLX (8.40 GB) | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-6bit | no disponible | no disponible | 6 bits MLX (6.67 GB) | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-3bit | no disponible | no disponible | 3 bits MLX (4.06 GB) | MIT | Hugging Face (MLX) |

Las alternativas directas son las otras cuantizaciones del mismo modelo base publicadas por el mismo autor. No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar contenido falso o incoherente; la cuantizacion en 4 bits incrementa la divergencia respecto al BF16 (KL medio de 0.050874 frente a 0.008450 en 8 bits).
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el proceso de abliteration puede alterar el comportamiento del modelo de formas no evaluadas.
- Contenido sin censura: el modelo ha sido modificado para eliminar respuestas de rechazo, lo que implica riesgos legales y eticos si se usa en produccion sin filtros adicionales.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; no es desplegable directamente en infraestructura NVIDIA o en entornos Linux con GPU.
- Caveat de produccion: la model card advierte que las builds de 4 y 3 bits estan por debajo de 4.5 bpw y estan destinadas a entornos con memoria limitada, con la consiguiente perdida de fidelidad.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Cuantizacion MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Cuantizacion MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Cuantizacion MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y NOTICE en el repositorio del modelo
