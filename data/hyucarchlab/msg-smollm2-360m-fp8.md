# HYUCarchLab/MSG-SmolLM2-360M-FP8

## Resumen

MSG-SmolLM2-360M-FP8 es un checkpoint derivado de SmolLM2-360M-Instruct, el modelo de lenguaje pequeno desarrollado por Hugging Face, publicado por el usuario HYUCarchLab. Se trata de un ajuste fino (fine-tuning) del modelo original orientado a tareas de "prefetching" en el contexto de los experimentos MSG RAG (recuperacion aumentada por generacion), y posteriormente convertido a cuantizacion FP8 en formato W8A8 (pesos y activaciones de 8 bits). El resultado es un modelo de 361.821.120 parametros (aproximadamente 360 millones) con licencia Apache 2.0.

La relevancia de esta ficha reside en su caracter de artefacto de investigacion: el checkpoint acompana a unos experimentos concretos de RAG y no constituye un modelo de proposito general validado de forma independiente. El repositorio distribuye unicamente el checkpoint FP8 y el tokenizer asociado, con un tamano total de 0,4 GB, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados.

Arquitectura transformer tipo Llama (segun el tag `llama`), con ventana de contexto heredada del modelo base SmolLM2 (no confirmada en la informacion disponible para este checkpoint). Al estar cuantizado en FP8, esta pensado para inferencia eficiente en GPU con soporte de `compressed-tensors` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 W8A8 (pesos y activaciones de 8 bits), formato `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, con aproximadamente 360 millones de parametros. Sobre esa base se aplico un ajuste fino orientado a tareas de prefetching en el marco de los experimentos MSG RAG, segun indica la model card. El checkpoint resultante se convirtio a cuantizacion FP8 W8A8, es decir, tanto pesos como activaciones se representan en 8 bits de coma flotante, lo que reduce el uso de memoria y acelera la inferencia en hardware compatible.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset de ajuste fino, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. La model card es minima y unicamente referencia el modelo base y la licencia upstream. La innovacion tecnica destacable es la propia cuantizacion FP8 W8A8 mediante `compressed-tensors`, que permite servir el modelo con text-generation-inference y lo hace compatible con endpoints.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-360M-Instruct.
- Ajuste fino especifico para tareas de prefetching en pipelines RAG (experimentos MSG).
- Inferencia cuantizada en FP8 W8A8 para reducir huella de memoria.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prefetching en pipelines RAG: el modelo fue ajustado especificamente para anticipar o seleccionar fragmentos relevantes en sistemas de recuperacion aumentada, por lo que su uso natural es como componente de un pipeline MSG RAG que decide que documentos precargar antes de la generacion.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 360M en FP8 con 0,4 GB, permite levantar un endpoint de chat en minutos para validar flujos de producto antes de escalar a modelos mayores.
- Despliegue en entornos con GPU de gama baja o memoria limitada: su tamano reducido permite servirlo en GPUs consumer e incluso en entornos edge, usando text-generation-inference o llama.cpp con la conversion adecuada.
- Generacion de texto auxiliar de bajo coste: tareas como resumenes cortos, reescritura de frases o clasificacion generativa donde la latencia y el coste importan mas que la calidad puntera.
- Experimentacion academica en cuantizacion: sirve como banco de pruebas para comparar FP8 W8A8 frente al modelo base en tareas de RAG, dado que acompana a los experimentos MSG.
- Evaluacion de tecnicas de prefetching: util para reproducir o extender los experimentos del autor comparando estrategias de precarga de contexto con un modelo pequeno y determinista en coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB para los pesos FP8, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU con soporte FP8 (Ada Lovelace en adelante, como RTX 4090, L40S, H100) para aprovechar la cuantizacion; en GPUs sin soporte nativo FP8 puede requerirse de-cuantizacion o conversion a otro formato.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante), e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: text-generation-inference (soporte nativo de `compressed-tensors`), transformers con `compressed-tensors`, vLLM (verificar soporte del checkpoint FP8), llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera throughput alto y latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSG-SmolLM2-360M-FP8 | 361,8 M | no disponible | FP8 W8A8 | Apache 2.0 | Hugging Face (27 descargas) |
| SmolLM2-360M-Instruct | 361,8 M | 8.192 tokens (segun model card upstream) | BF16/FP16 original | Apache 2.0 | Hugging Face (modelo base) |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens | multiples (GGUF, AWQ, etc.) | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,24 B | 128.000 tokens | multiples | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de la misma categoria (sub-1B). MSG-SmolLM2-360M-FP8 destaca por su cuantizacion FP8 nativa y su ajuste especifico para RAG, mientras que el modelo base y las alternativas ofrecen contextos mas largos y ecosistemas de cuantizacion mas maduros. No hay datos de rendimiento comparativo publicados para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion: el checkpoint acompana a unos experimentos MSG RAG concretos y no ha sido validado de forma independiente; su calidad fuera de ese dominio no esta documentada.
- Sesgos conocidos: no documentados en la model card; al heredar de SmolLM2-360M-Instruct, arrastra los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: alto en un modelo de 360M, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto e idioma: la longitud de contexto e idiomas soportados no estan documentados para este checkpoint; no asumir el contexto del modelo base sin verificarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos upstream de SmolLM2 y el fichero LICENSE del repositorio.
- Cuantizacion FP8: puede degradar ligeramente la calidad frente al modelo base en BF16; requiere hardware compatible para aprovechar el formato.
- Madurez y soporte: 27 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento ni issues resueltos.
- Advertencia de produccion: no recomendado como modelo principal en produccion sin una evaluacion propia en la tarea objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/HYUCarchLab/MSG-SmolLM2-360M-FP8
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del autor (HYUCarchLab): https://huggingface.co/HYUCarchLab
- Paper o blog de los experimentos MSG RAG: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
