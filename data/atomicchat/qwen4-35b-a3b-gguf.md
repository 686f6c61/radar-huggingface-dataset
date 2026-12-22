# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF publicada por AtomicChat sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo multimodal (image-text-to-text) de arquitectura MoE con 35B de parámetros nominales y aproximadamente 3B activos por token. La ficha del Hub reporta 55.518.065.792 parámetros totales en los pesos, un repositorio de 1040,8 GB con múltiples variantes de cuantización y más de 1,1 millones de descargas, lo que lo sitúa entre las distribuciones GGUF más populares de la familia Qwen4.

La relevancia de esta release radica en la metodología de cuantización: las ocho builds "NoMTP" publicadas el 15 de diciembre de 2026 incorporan una tabla de búsqueda n-gram (PLE) en un único archivo y omiten la cabeza de predicción multi-token (MTP) especulativa, de modo que basta descargar un solo GGUF para generar texto. El autor reporta comparativas de fidelidad mediante KLD media frente a BF16 sobre 61 GGUFs de 17 publicadores distintos, con mejoras de hasta el 25,78 % en KLD respecto a referencias de tamaño similar.

El modelo está pensado para ejecución local en llama.cpp, con backend compatible con el pre-tokenizador `qwen4`, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | aproximadamente 3B (según la nomenclatura A3B del modelo base; no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 4096`, pero no se especifica el máximo del modelo) |
| Tipos de cuantizacion | GGUF mixta: IQ1, IQ2, IQ3, Q4, Q5, Q6 (ocho builds NoMTP: 20,355 GB a 48,949 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX 4-bit en otro repositorio |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | gguf |
| Tamano del repo | 1040,8 GB |
| Descargas / likes | 1.129.594 / 189 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B de parámetros nominales y aproximadamente 3B activos por token, según la nomenclatura "A3B" del identificador. La model card de esta release no documenta la arquitectura interna del modelo base (número de expertos, top-k, capas, dimensión de atención) ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO), por lo que esos detalles deben consultarse en la ficha de Qwen/Qwen4-35B-A3B.

La innovación técnica destacable de esta release es la metodología de cuantización. AtomicChat aplica cuantización mixta guiada por imatrix y publica ocho builds "NoMTP" que incluyen la tabla PLE (n-gram lookup table) en un único archivo y eliminan la cabeza MTP especulativa, simplificando el despliegue a una sola descarga. El autor reporta una comparativa de fidelidad sobre 61 GGUFs (8 propios, 8 de ISTA-DASLab GSQ-RCO y 45 de otros 16 publicadores) midiendo KLD media frente a BF16 en 87 ventanas de texto multilingüe; en cada uno de los ocho tamaños de descarga, ninguna build externa de tamaño igual o menor obtuvo menor KLD. Las builds anteriores con MTP siguen disponibles en el mismo repositorio.

## Capacidades

- Generación de texto conversacional multi-turno, con pruebas de chat de dos turnos y streaming superadas en Linux sobre H100.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto), según el pipeline declarado en el Hub.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, aunque no se detallan en la model card de esta cuantización.
- Soporte de modo conversacional con plantilla Jinja (`--jinja` en llama-server).
- Capacidad multilingüe: la evaluación de fidelidad se realizó sobre 87 ventanas de texto multilingüe, lo que indica soporte de varios idiomas, aunque la lista concreta no está disponible.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta en esta ficha soporte explícito de tool calling, function calling ni agentes multi-paso; debe verificarse en la ficha del modelo base.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con la build AD-Q4-NoMTP (35,148 GB) se puede servir un chat multi-turno con llama-server y plantilla Jinja en una GPU de 48 GB, manteniendo la conversación en memoria sin depender de la nube.
- Análisis de documentos e imágenes en local: el pipeline image-text-to-text permite describir capturas, extraer información de diagramas o resumir documentación escaneada en entornos con requisitos de privacidad, usando la build Q4 o Q5 según la VRAM disponible.
- Prototipado de aplicaciones multimodales en Apple Silicon: la variante MLX 4-bit y el backend b13171 de llama.cpp permiten ejecutar el modelo en Mac con memoria unificada, útil para desarrolladores que validan flujos de visión antes de pasar a producción.
- Evaluación de cuantizaciones para pipelines de inferencia: las ocho builds con KLD medido frente a BF16 permiten elegir el punto de la curva tamaño-fidelidad; por ejemplo, AD-25.49GB-NoMTP reduce el KLD un 25,78 % respecto a Unsloth UD-IQ2_S con un tamaño similar.
- Despliegue en servidor con offload parcial: el autor verificó el offload parcial de GPU en Linux con llama.cpp 88405c1, lo que permite servir la build IQ3 (30,832 GB) en GPUs de 24 GB dejando capas en CPU.
- Generación de código y texto en herramientas de desarrollo: al ser un GGUF compatible con llama.cpp y con plantilla Jinja, puede integrarse en asistentes de editor o scripts de automatización que consuman la API local de llama-server.
- Investigación sobre cuantización: el repositorio y su comparativa de 61 GGUFs sirven como referencia reproducible para estudiar el impacto de la cuantización mixta y de la eliminación de la cabeza MTP en la fidelidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de fidelidad de cuantización (KLD media frente a BF16 sobre 87 ventanas de texto multilingüe):

| Build | Tamano (GB) | Mean KLD (menor es mejor) | Referencia emparejada | Delta KLD |
|---|---:|---:|---|---:|
| AD-IQ1-NoMTP | 20,355 | 0,216158 | KarLexAI KLX-IQ1_M | -4,66 % |
| AD-IQ2-NoMTP | 23,307 | 0,149704 | unbloat-ai UB-IQ2_XXS | -1,88 % |
| AD-25.49GB-NoMTP | 25,493 | 0,120067 | Unsloth UD-IQ2_S | -25,78 % |
| AD-27.64GB-NoMTP | 27,639 | 0,103276 | Unsloth UD-Q2_K_XL | -10,71 % |
| AD-IQ3-NoMTP | 30,832 | 0,064084 | Xylolabs Q3_K_M | -3,90 % |
| AD-Q4-NoMTP | 35,148 | 0,041574 | Xylolabs Q4_K_M | -2,27 % |
| AD-Q5-NoMTP | 42,365 | 0,030941 | Xylolabs Q5_K_M | -0,29 % |
| AD-Q6-NoMTP | 48,949 | 0,026685 | ggml-org Q8_0 | -2,84 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño de archivo no predice el pico de RAM, según advierte el autor. Como orientación, las builds van de 20,355 GB (IQ1) a 48,949 GB (Q6); el pico de memoria suele superar el tamaño del archivo por la caché KV y los buffers de contexto.
- GPU recomendadas: el autor validó las ocho builds en Linux con una H100 (80 GB) usando llama.cpp 88405c1; también probó offload parcial de GPU, lo que hace viables GPUs de 24 GB con las builds IQ2/IQ3.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más (RTX 3090, RTX 4090) con las builds IQ1 a IQ3 y offload parcial; las builds Q4 en adelante requieren 48 GB o más para caber completas.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), backend b13171 en Apple Silicon mediante Atomic Chat 2.6.15, variante MLX 4-bit para macOS y API gestionada en aimlapi.com.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.
- Requisito de versión: se necesita una build reciente de llama.cpp que reconozca el pre-tokenizador `qwen4`; el backend b12722 falla al cargar el vocabulario y el b13171 solo se probó en macOS con modelos sintéticos reducidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-GGUF (esta release) | 55,5B totales, ~3B activos | no disponible | KLD 0,0267-0,2162 según build; mejor KLD que cualquier build externa de igual o menor tamaño en la comparativa de 61 GGUFs | Apache 2.0 | Hugging Face, GGUF y MLX 4-bit |
| ISTA-DASLab GSQ-RCO (Qwen4-35B-A3B) | mismo modelo base | no disponible | Incluida en la comparativa de 61 GGUFs; no se detallan sus KLD individuales | Apache 2.0 (heredada del base) | Hugging Face |
| Unsloth UD-IQ2_S / UD-Q2_K_XL (Qwen4-35B-A3B) | mismo modelo base | no disponible | Referencias emparejadas: esta release mejora su KLD un 25,78 % y un 10,71 % respectivamente | Apache 2.0 (heredada del base) | Hugging Face |
| Xylolabs Q3_K_M / Q4_K_M / Q5_K_M (Qwen4-35B-A3B) | mismo modelo base | no disponible | Referencias emparejadas: esta release mejora su KLD entre un 0,29 % y un 3,90 % | Apache 2.0 (heredada del base) | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; deben evaluarse en la ficha del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no se reportan tasas; al ser una cuantización, el riesgo es el del modelo base más la degradación introducida por la cuantización, que crece en las builds IQ1 e IQ2 (KLD de 0,216 y 0,150 frente a 0,0267 en Q6).
- Limitaciones de contexto e idioma: la longitud máxima de contexto no está disponible y la lista de idiomas soportados tampoco; la evaluación de fidelidad cubre 87 ventanas multilingües, pero no se especifican los idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats de producción: las builds NoMTP eliminan la cabeza de predicción multi-token, por lo que no ofrecen decodificación especulativa integrada; para MTP hay que usar las releases anteriores del repositorio. El backend b12722 de llama.cpp falla al cargar el vocabulario y las pruebas en macOS solo cubrieron modelos sintéticos reducidos, no el modelo completo.
- El tamaño del archivo no predice el pico de RAM; hay que dimensionar la memoria considerando la caché KV y el contexto configurado.
- IQ1 se describe explícitamente como una opción de investigación, no recomendada para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Variante Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API gestionada: https://aimlapi.com/uncensored-ai-api
- Commit de llama.cpp usado en las pruebas: https://github.com/ggml-org/llama.cpp/commit/88405c1afe4557e6e90e078650d94d61a3a568aa
