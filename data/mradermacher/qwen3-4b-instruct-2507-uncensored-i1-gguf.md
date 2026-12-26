# mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas con la herramienta `llama.cpp` (metodo imatrix y weighted) a partir del modelo base `hletrd/Qwen3-4B-Instruct-2507-Uncensored`. Se trata, por tanto, de un derivado de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba, publicado en su variante de julio de 2025. La variante "Uncensored" implica un ajuste fino que elimina o atenua las capas de rechazo del modelo original.

El valor practico del repositorio no esta en el modelo en si, sino en la disponibilidad de mas de 20 cuantizaciones GGUF con distintos niveles de compresion (desde IQ1_S hasta Q6_K), pensadas para ejecucion local en CPU, GPU de consumo o hardware con VRAM limitada mediante llama.cpp, Ollama o LM Studio. Es relevante para desarrolladores que necesitan un modelo de 4B con ventana de contexto larga y comportamiento sin filtros de contenido en entornos controlados.

Los metadatos del Hub no proporcionan pipeline, licencia ni idiomas declarados, y el repo figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), derivado del modelo original |
| Parametros totales | 4.000 millones (4B) segun el id; el campo de metadatos del Hub indica 1.920.204 tensores/parametros registrados, dato no fiable |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen3-4B-Instruct-2507 declara 256K nativos en la documentacion oficial de Qwen, pero no figura en el repo) |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con llama.cpp, imatrix y weighted) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura transformer densa de Qwen3, con 4.000 millones de parametros y un vocabulario multilingue. La variante `Instruct-2507` corresponde a la actualizacion de julio de 2025 de la familia Qwen3-Instruct, en la que la documentacion oficial de Qwen indica mejoras en razonamiento, codigo y soporte de contexto largo respecto a la version anterior. El autor del modelo base (`hletrd`) publica ademas una variante "Uncensored", es decir, un ajuste fino orientado a reducir los rechazos del modelo instructivo original.

El repositorio aqui descrito no contiene entrenamiento adicional: es una coleccion de cuantizaciones producidas con `llama.cpp` mediante el metodo imatrix/weighted, que calcula matrices de importancia a partir de datos de calibracion para minimizar la perdida de calidad en los niveles de cuantizacion mas agresivos (IQ1_S, IQ2_XXS, etc.). No se documenta el dataset de calibracion, ni el proceso de RLHF/DPO aplicado al modelo base, ni hiperparametros de cuantizacion en la model card: solo se incluyen comentarios tecnicos con la lista de niveles generados (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`).

## Capacidades

- Generacion de texto y conversacion multi-turno en castellano y otros idiomas, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y resolucion de problemas matematicos y logicos, con modo de razonamiento desactivable segun el modelo base (la variante 2507 se distribuye como instructiva sin etiquetas think por defecto en el original).
- Generacion y explicacion de codigo, con soporte de lenguajes de programacion habituales.
- Soporte de tool calling y function calling en formato JSON, heredado de la familia Qwen3.
- Capacidad de agente y razonamiento multi-paso mediante prompts estructurados.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones por politica de contenido, aunque las limitaciones reales del ajuste no estan documentadas.
- Ejecucion local en formatos GGUF con llama.cpp, Ollama, LM Studio o servidores compatibles, incluido modo CPU.

## Casos de uso

- Prototipado local en portatil o estacion de trabajo sin GPU: las cuantizaciones Q4_K_M o Q4_0 permiten ejecutar el modelo en CPU con 8-16 GB de RAM, utiles para pruebas offline y demos de bajo coste.
- Asistentes de codigo en entornos aislados: el modelo hereda capacidades de generacion de codigo y tool calling, y puede integrarse en editores tipo llama.cpp server o plugins compatibles con OpenAI API.
- Generacion de texto creativo sin filtros editoriales en investigacion de contenido: la variante "Uncensored" evita rechazos en tareas de ficcion, guiones o redaccion donde el modelo original podria mostrarse cauteloso.
- Procesamiento de documentos en entornos con recursos limitados: si se confirma la ventana de contexto larga del modelo base, puede usarse para resumen y extraccion de informacion en lotes en una GPU de 8-12 GB.
- Educacion y analisis de seguridad: util como caso de estudio para evaluar el impacto de la eliminacion de capas de rechazo en un modelo de 4B frente a su version original.
- Fine-tuning ligero o distillation de comportamiento: al ser GGUF, no es ideal para reentrenar, pero sirve como profesor de baja latencia en pipelines de destilacion o generacion de datasets sinteticos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 niveles, lo que permite medir perdida de calidad frente a tamano de archivo en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (4B parametros, pesos int4-int8): aproximadamente 2,0-2,5 GB para IQ2/IQ3, 2,5-3,5 GB para Q4_K_M, 4,0-4,5 GB para Q6_K, mas KV cache adicional segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB, A100 40/80 GB o H100 para吞吐 alto. En GPU de 6-8 GB cabe con Q4_K_M y contexto moderado.
- Tambien ejecutable en CPU: con Q4_K_M requiere alrededor de 8-12 GB de RAM y puede alcanzar entre 5 y 15 tokens/s en CPU modernas de escritorio segun benchmark habitual de llama.cpp para modelos 4B (estimacion no verificada en este repo).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Text Generation Inference (soporte GGUF limitado), vLLM solo si se convierte a safetensors o se usa la cuantizacion AWQ/GPTQ equivalente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (original, Alibaba) | 4B | 256K nativo (segun documentacion de Qwen) | Apache 2.0 (familia Qwen3) | Hugging Face y ModelScope |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored (base de este repo) | 4B | no disponible en la info | no disponible | Hugging Face |
| mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF | 4B | no disponible | no disponible | Hugging Face (este repo) |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B | 2B | 8K | Google Gemma Terms | Hugging Face |

El principal diferencial de esta distribucion frente a los modelos oficiales es el empaquetado GGUF con 20+ niveles de cuantizacion y el ajuste "uncensored", que no ofrecen los repositorios oficiales de Alibaba, Meta o Google.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: la licencia final depende del modelo base Qwen3 (habitualmente Apache 2.0) y del ajuste "Uncensored" (que puede introducir clausulas adicionales), pero no se especifica aqui. Es necesario verificar `hletrd/Qwen3-4B-Instruct-2507-Uncensored` antes de cualquier uso comercial.
- Un modelo "Uncensored" puede generar contenido sensible, ofensivo o inseguro como parte de su comportamiento esperado; en produccion debe combinarse con filtros de salida si el uso lo requiere.
- Riesgo de alucinacion: al ser una cuantizacion agresiva en niveles IQ1/IQ2, la calidad del modelo degrada de forma notable frente a Q5/Q6. Cuantizaciones de 2-3 GB no son recomendables para tareas de precision.
- Ids de idioma no disponibles: no se confirma el nivel de castellano del ajuste Uncensored; conviene validar con prompts propios.
- Metadatos incoherentes en el Hub: el campo de parametros registra 1.920.204, un valor que no corresponde a un modelo 4B y sugiere que el conteo de tensores cuantizados se almacena de forma erronea. No debe tomarse como tamano real.
- Repo sin descargas ni likes en el momento de la consulta, creado y actualizado el mismo dia: no hay evidencia comunitaria de calidad ni verificacion independiente de los GGUF.
- Al no ser GGUF nativo para vLLM/TGI, no se beneficia de optimizaciones de servidor de alto rendimiento como tensor parallel o paged attention.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-4B-Instruct-2507-Uncensored-i1-GGUF
- Modelo base del ajuste Uncensored: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Modelo original (familia Qwen3): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Autor de las cuantizaciones (mradermacher): https://huggingface.co/mradermacher
