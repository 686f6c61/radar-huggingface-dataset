# mradermacher/Euklo-8B-GGUF

## Resumen

Euklo-8B-GGUF es la version cuantizada en formato GGUF de Euklo-8B, un modelo de lenguaje de 8.047.038.464 parametros (~8B) desarrollado por rpudathu y cuantizado por mradermacher para su uso con llama.cpp y runtimes compatibles. El modelo original es un transformer de arquitectura Llama orientado a generacion de texto y conversacion, con etiquetas de "pretrained", "conversational" y "research".

La relevancia de esta publicacion radica en que pone a disposicion de equipos de desarrollo un conjunto de 12 cuantizaciones estaticas (desde Q2_K de 3,8 GB hasta f16 de 16,2 GB) que permiten desplegar un modelo de 8B en GPU de consumo, CPU y entornos con VRAM limitada, con la cuantizacion recomendada Q4_K_S (5,2 GB) o Q4_K_M (5,5 GB). Los datos de entrenamiento declarados incluyen los corpus allenai/dolma3_mix-6T-1025-7B, allenai/dolma3_dolmino_mix-100B-1025 y allenai/Dolci-Instruct-SFT, lo que apunta a un preentrenamiento sobre mezclas a gran escala y un ajuste supervisado posterior orientado a instrucciones.

El modelo se publica bajo licencia Apache 2.0 y en ingles, lo que lo hace directamente usable en produccion comercial, aunque la informacion disponible sobre arquitectura interna, contexto y rendimiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta "llama" en los metadatos); detalles internos no disponibles |
| Parametros totales | 8.047.038.464 (~8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (declarado en la model card); no disponibles otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estaticos, sin cuantizacion imatrix/weighted disponible en el momento de la publicacion) |

## Arquitectura y entrenamiento

La informacion disponible indica que Euklo-8B es un modelo de arquitectura Llama con 8.047.038.464 parametros totales, segun los metadatos de pesos del Hub. No se proporcionan datos sobre numero de capas, dimension de atencion, cabezas, tipo de normalizacion ni si emplea atencion con ventana deslizante, GQA u otras variantes. El modelo se etiqueta como transformer de generacion de texto y conversacional.

Los datasets declarados en la model card son allenai/dolma3_mix-6T-1025-7B (mezcla de preentrenamiento a gran escala), allenai/dolma3_dolmino_mix-100B-1025 (mezcla Dolmino) y allenai/Dolci-Instruct-SFT (ajuste supervisado de instrucciones). Esto sugiere una fase de preentrenamiento sobre mezclas Dolma 3 y una fase posterior de SFT con datos de instrucciones de AllenAI. No se detalla el numero total de tokens efectivamente consumidos, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modo de razonamiento.

## Capacidades

- Generacion de texto en ingles con orientacion conversacional, segun las etiquetas "conversational" y "text-generation".
- Ajuste de instrucciones presumiblemente derivado del uso de allenai/Dolci-Instruct-SFT como dataset de SFT.
- Uso en investigacion ("research" en las etiquetas) y como modelo base preentrenado.
- No hay informacion disponible sobre soporte de tool calling ni function calling.
- No hay informacion disponible sobre capacidades de agente o razonamiento multi-paso.
- No hay informacion disponible sobre capacidades multimodales (vision, audio) ni sobre modo de pensamiento o etiquetas think.
- Multilingue: no disponible; la model card declara unicamente ingles.

## Casos de uso

- Generacion de texto y asistentes conversacionales en ingles desplegados on-premise: con cuantizacion Q4_K_M (5,5 GB) el modelo cabe en una GPU de consumo, lo que permite ejecutar un chatbot local sin enviar datos a servicios externos.
- Prototipado rapido en CPU: las versiones Q2_K (3,8 GB) y Q3_K_S (4,2 GB) permiten ejecutar el modelo en portatiles o servidores sin GPU usando llama.cpp, util para validar prompts y flujos antes de pasar a produccion.
- Investigacion sobre tecnicas de cuantizacion: el repositorio ofrece 12 niveles de cuantizacion del mismo modelo, lo que permite comparar perplejidad y calidad de salida entre Q2_K, Q4_K y Q8_0 en un caso concreto de 8B.
- Fine-tuning posterior sobre dominio especifico en ingles: al ser un modelo Apache 2.0 con pesos GGUF y base en formato HF (rpudathu/Euklo-8B), el equipo puede partir de la version f16 o Q8_0 para adaptaciones con LoRA en tareas de clasificacion, resumen o extraccion.
- Integracion en pipelines de generacion de contenido en ingles: la licencia Apache 2.0 elimina restricciones de uso comercial, y el formato GGUF es compatible con endpoints del Hub y con motores de inferencia locales.
- Evaluacion comparativa de modelos de 8B: util como referencia en bancos de pruebas internos frente a otros modelos 8B cuantizados en GGUF, midiendo latencia y calidad en tareas de generacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad comparativas; unicamente enlaza una grafica generica externa de perplejidad por tipo de cuantizacion (https://www.nethype.de/huggingface_embed/quantpplgraph.png) que no contiene resultados especificos de Euklo-8B.

## Requisitos de hardware

- VRAM estimada para inferencia, en funcion de la cuantizacion (tamano del archivo GGUF mas overhead de contexto y KV cache):
  - Q2_K: 3,8 GB de pesos; ~4,5-5 GB con contexto moderado.
  - Q4_K_S / Q4_K_M: 5,2-5,5 GB de pesos; ~6-7 GB en uso real.
  - Q8_0: 8,7 GB de pesos; ~9,5-10 GB.
  - f16: 16,2 GB de pesos; ~17-18 GB.
- GPU recomendadas: no hay datos del autor, pero por tamano, Q4_K_M cabe en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; Q8_0 cabe en RTX 4090 24 GB; f16 requiere GPU de 24 GB (RTX 4090, A10, L4) o superior (A100 40/80 GB, H100).
- GPU de consumo: si, el modelo cabe en consumer GPU con cuantizaciones Q4 y Q5; para Q2_K y Q3_K tambien es viable en GPU con 6-8 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; para la version base rpudathu/Euklo-8B en formato HF, transformers con aceleracion GPU. No hay informacion sobre soporte oficial en vLLM o TGI para el formato GGUF de este repo.
- Latencia y throughput: no disponibles; no se publican mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Euklo-8B-GGUF | 8.047.038.464 | No disponible | Apache 2.0 | GGUF (12 cuants) | Hub, 1983 descargas |
| rpudathu/Euklo-8B (base) | 8.047.038.464 | No disponible | Apache 2.0 (segun repo derivado) | safetensors/HF (presumible) | Hub |
| Otros modelos 8B en GGUF (p. ej. Llama 3 8B, Qwen 2.5 7B) | ~7-8B | 8K-128K segun modelo | Licencias variadas (Llama Community, Apache 2.0) | GGUF | Hub |

No se dispone de datos de benchmarks ni de contexto que permitan una comparativa cuantitativa fiable con alternativas de la misma categoria. Las filas de "otros modelos 8B" son orientativas; no se han incluido resultados de rendimiento porque no estan disponibles para Euklo-8B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se han publicado evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de 8B sin datos de alineacion detallados, el riesgo es desconocido y debe validarse en el dominio de uso.
- Limitaciones de idioma: el modelo declara solo ingles; su uso en castellano no esta respaldado por los metadatos.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada, lo que impide dimensionar KV cache y costes sin pruebas previas.
- Cuantizaciones: las versiones Q2_K y Q3_K tienen perdida de calidad notable segun las notas genericas del cuantizador; para produccion se recomienda Q4_K_S o superior. La cuantizacion Q3_K_M esta marcada como "lower quality".
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base rpudathu/Euklo-8B y de los datasets Dolma 3, que pueden tener terminos propios.
- Advertencia para produccion: al no haber benchmarks publicados ni datos de alineacion, se recomienda ejecutar una evaluacion propia antes de desplegar el modelo en tareas criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Euklo-8B-GGUF
- Modelo base: https://huggingface.co/rpudathu/Euklo-8B
- Pagina de resumen y descargas: https://hf.tst.eu/model#Euklo-8B-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Datasets declarados:
  - https://huggingface.co/datasets/allenai/dolma3_mix-6T-1025-7B
  - https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
  - https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
