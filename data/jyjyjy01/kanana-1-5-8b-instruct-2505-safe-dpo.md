# jyjyjy01/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`jyjyjy01/kanana-1.5-8b-instruct-2505-Safe-DPO` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario `jyjyjy01` sobre el modelo `kanana-1.5-8b-instruct-2505-Safe-DPO` del mismo autor. Se trata de un modelo de generacion de texto de tipo Llama con 8.030.285.824 parametros (aproximadamente 8,03 mil millones), empaquetado en formato safetensors y con una licencia Apache 2.0.

El modelo esta orientado a conversacion y generacion de texto en ingles, y su nombre sugiere que el entrenamiento base incorpora una fase de DPO (Direct Preference Optimization) orientada a seguridad, seguida de un ajuste adicional realizado por el autor. La model card es minima: no documenta datos de entrenamiento, arquitectura interna, longitud de contexto ni resultados de evaluacion, por lo que gran parte de las especificaciones tecnicas deben tratarse como no disponibles.

Su relevancia practica es limitada pero concreta: es un checkpoint de 8B con licencia permisiva (Apache 2.0) que puede desplegarse en GPUs de consumo mediante cuantizacion, y que sirve como punto de partida para experimentos de ajuste con Unsloth/TRL o para evaluar el efecto de fases de DPO sobre modelos instruct de tamano medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del Hub: `llama`) |
| Parametros totales | 8.030.285.824 (aproximadamente 8,03B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de llama.cpp/GGUF y con `bitsandbytes` por ser un modelo Llama en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`); repo de 16,1 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de la familia Llama (tag `llama` en el Hub) con 8.030.285.824 parametros. No se especifica el numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA), funcion de activacion ni longitud de contexto maxima. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset.

El autor indica que el modelo fue entrenado con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un ajuste fino supervisado (SFT) o un ajuste con preferencias sobre el checkpoint base `jyjyjy01/kanana-1.5-8b-instruct-2505-Safe-DPO`. El nombre del modelo base incluye el sufijo `Safe-DPO`, lo que apunta a una fase previa de optimizacion de preferencias orientada a seguridad, aunque no se aportan detalles sobre el dataset de preferencias, el algoritmo exacto (DPO, IPO, KTO) ni los hiperparametros. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (`conversational` en los tags del Hub).
- Ajuste fino sobre un modelo instruct, por lo que se espera capacidad de seguir instrucciones y mantener conversaciones multi-turno, aunque no hay evaluacion publicada que lo cuantifique.
- Compatibilidad con `text-generation-inference` (TGI) y con `transformers`, segun los tags del repositorio.
- Compatibilidad con el ecosistema Unsloth para reentrenamiento o ajuste adicional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de rendimiento en otros idiomas.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede desplegarse con `transformers` o TGI para construir un chatbot de demostracion con formato de chat, aprovechando su naturaleza instruct y su licencia Apache 2.0.
- Punto de partida para ajuste fino con Unsloth: al estar entrenado con Unsloth/TRL, es un candidato directo para experimentos de SFT o DPO en una sola GPU de consumo, por ejemplo para adaptar el modelo a un dominio concreto.
- Evaluacion del efecto de DPO en modelos de 8B: el sufijo `Safe-DPO` y el ajuste posterior permiten comparar el comportamiento del checkpoint base frente al ajustado en tareas de seguridad y rechazo de contenido danino.
- Generacion de texto en pipelines de procesamiento por lotes: con 8B de parametros y cuantizacion a 4 bits, puede ejecutarse en GPUs de 16-24 GB para tareas de resumen, reescritura o clasificacion generativa en ingles.
- Base para experimentos academicos de alineacion: su licencia permisiva y su tamano manejable facilitan reproducir experimentos de preferencias sin restricciones de uso comercial.
- Despliegue en entornos con requisitos de licencia estrictos: Apache 2.0 permite uso comercial e integracion en productos propietarios, a diferencia de modelos con licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 18-20 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M o similar): aproximadamente 4,5-6 GB para pesos, lo que permite ejecucion en GPUs de consumo de 8 GB con contexto moderado.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S, o GPUs de consumo de 24 GB (RTX 3090, RTX 4090) con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB mediante cuantizacion a 4 u 8 bits.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, segun tags), llama.cpp/GGUF (previa conversion), Ollama (previa conversion a GGUF), vLLM (compatible con arquitectura Llama en safetensors).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `jyjyjy01/kanana-1.5-8b-instruct-2505-Safe-DPO` (este) | 8,03B | no disponible | Apache 2.0 | Hugging Face | Ajuste comunitario, sin benchmarks publicados |
| `meta-llama/Llama-3.1-8B-Instruct` | 8,03B | 128K tokens | Llama 3.1 Community License | Hugging Face | Modelo de referencia de la misma familia; benchmarks publicados por Meta |
| `Qwen/Qwen2.5-7B-Instruct` | 7,6B | 128K tokens | Apache 2.0 | Hugging Face | Alternativa Apache 2.0 con soporte multilingue y benchmarks publicados |
| `mistralai/Mistral-7B-Instruct-v0.3` | 7,2B | 32K tokens | Apache 2.0 | Hugging Face | Alternativa Apache 2.0 de tamano similar, sin fase DPO documentada |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria (instruct de 7-8B); no hay datos de rendimiento del modelo evaluado que permitan comparar calidad.

## Limitaciones y advertencias

- La model card es minima: no hay informacion sobre datos de entrenamiento, contexto maximo, hiperparametros ni evaluaciones, lo que dificulta estimar su calidad real.
- El modelo declara unicamente ingles; su rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Al ser un ajuste comunitario sin benchmarks, el riesgo de alucinacion y de respuestas incoherentes no esta cuantificado.
- El sufijo `Safe-DPO` sugiere entrenamiento orientado a seguridad, pero no se documenta que tipo de contenido se filtro ni con que metodologia; no debe asumirse que el modelo es seguro en produccion sin evaluacion propia.
- Aunque la licencia es Apache 2.0, el modelo base podria tener obligaciones adicionales si deriva de un modelo con licencia distinta; conviene verificar la procedencia de `kanana-1.5-8b-instruct-2505-Safe-DPO` antes de uso comercial.
- El repo ocupa 16,1 GB, coherente con pesos en BF16/FP16; no se incluyen versiones cuantizadas oficiales.
- No hay soporte documentado de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas capacidades sin validacion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jyjyjy01/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face (mencionado en la model card, sin enlace directo): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
