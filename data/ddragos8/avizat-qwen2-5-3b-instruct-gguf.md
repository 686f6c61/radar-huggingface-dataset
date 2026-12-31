# ddragos8/avizat-qwen2.5-3b-instruct-GGUF

## Resumen

Avizat Qwen2.5-3B-Instruct GGUF es un ajuste fino mediante QLoRA del modelo Qwen2.5-3B-Instruct de Alibaba, desarrollado por el usuario ddragos8 y publicado en Hugging Face en formato GGUF cuantizado. El modelo está especializado en procedimientos administrativos rumanos, entrenado exclusivamente con datos sintéticos generados de forma artificial, sin información personal real de ciudadanos y sin solapamiento con el catálogo real de evaluación RoAdmin-Bench. Con 3.085.938.688 parámetros (aproximadamente 3,08 mil millones) y una arquitectura transformer heredada íntegramente de Qwen2.5-3B-Instruct, el modelo se distribuye como un único archivo GGUF con cuantización Q4_K_M, pensado para inferencia local en hardware de consumo.

El interés de esta ficha radica en que la información pública del modelo es muy limitada: la model card solo documenta el proceso de ajuste (QLoRA v2 con rango 16 y calibración imatrix sobre 80 segmentos sintéticos) y el archivo GGUF publicado. Datos como la licencia, los idiomas oficialmente soportados o el pipeline no están declarados en los metadatos, por lo que deben tratarse como no disponibles a efectos de evaluación. El modelo cuenta con 653 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, heredada de Qwen2.5-3B-Instruct), ajuste QLoRA v2 |
| Parametros totales | 3.085.938.688 (3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); metodos de calibracion imatrix sobre 80 segmentos sinteticos de train.jsonl |
| Idiomas soportados | No disponibles (el entrenamiento se realizo en rumano sobre procedimientos administrativos sinteticos) |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2.5-3B-Instruct, un transformer denso de 3,08 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con QLoRA v2 regularizado, configurado con rango 16, lora_alpha 16, lora_dropout 0,05, tasa de aprendizaje 1e-4, neftune_noise_alpha 5.0 y parada temprana a media época. El conjunto de entrenamiento es 100 % sintético y está compuesto exclusivamente por procedimientos administrativos rumanos, con cero PII de ciudadanos reales, cero solapamiento con el catálogo real de RoAdmin-Bench y, según el autor, cero contaminación. La cuantización a Q4_K_M se realizó con `llama-imatrix`, calibrada estrictamente con 80 segmentos sintéticos de `train.jsonl`.

No se documentan en la información disponible innovaciones arquitectónicas propias, datos de RLHF adicionales ni detalles sobre los tokens de entrenamiento del ajuste. Los parámetros de QLoRA sí indican un ajuste de baja capacidad (r=16) pensado para adaptar el comportamiento del modelo base sin modificar sus pesos completos, por lo que no se esperan mejoras en tareas fuera del dominio administrativo rumano.

## Capacidades

- Generación de texto conversacional básica, heredada de Qwen2.5-3B-Instruct (el tag `conversational` está presente en el repositorio).
- Ajuste especializado en procedimientos administrativos rumanos, con entrenamiento 100 % sintético en ese dominio.
- Soporte de cuantización GGUF de una sola pieza, orientado a inferencia local con llama.cpp y compatibles.
- Etiquetas `endpoints_compatible` y `region:us` declaradas por el autor, indicando compatibilidad con endpoints de inferencia.
- Tool calling / function calling: no documentado explícitamente en la model card; el modelo base Qwen2.5-3B-Instruct sí lo soporta, pero el ajuste no lo especifica.
- Razonamiento multi-paso / agentes: no documentado en la model card.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en rumano.
- Visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Atención sobre trámites administrativos rumanos: el ajuste puede responder consultas sobre procedimientos administrativos sintéticos redactados en rumano, un dominio específico para el que fue entrenado con datos controlados y sin PII.
- Pruebas de evaluación en entornos aislados: su entrenamiento sin solapamiento con RoAdmin-Bench lo hace útil como línea base para validar pipelines de evaluación de modelos ajustados en dominios sintéticos.
- Despliegue local en portería o entorno de desarrollo: al ser un GGUF Q4_K_M de ~3 B parámetros y 5,8 GB de repo, puede ejecutarse en portátiles con llama.cpp sin dependencias de GPU.
- Prototipos de asistentes administrativos orientados a ciudadanía rumana: puede servir como demostrador de cómo se comportan modelos pequeños ajustados mediante QLoRA antes de invertir en un dataset real supervisado.
- Investigación en cuantización imatrix: el archivo publicado documenta la calibración con 80 segmentos sintéticos, lo que permite reproducir el flujo QLoRA → GGUF → imatrix con fines metodológicos.
- Filtro o clasificador de consultas en rumano: con un prompt adecuado, puede etiquetar o redirigir consultas administrativas sintéticas antes de pasarlas a un modelo de mayor tamaño.
- Chat conversacional ligero off-line en entornos sin red, siempre que el dominio del usuario se limite a contenido administrativo rumano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5 a 3 GB de VRAM para cargar los pesos cuantizados, más overhead de contexto; el repo ocupa 5,8 GB en disco.
- GPU recomendadas: tarjetas consumer como RTX 3060 (12 GB), RTX 4070 o superiores; también GPU de 8 GB en adelante para margen suficiente. No requiere GPU de datacenter (A100, H100) para inferencia.
- Cabe con holgura en cualquier GPU consumer con 6 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier servidor compatible con GGUF (llama-cpp-python, text-generation-webui, KTransformers si procede). vLLM y TGI no operan de forma nativa sobre GGUF en la mayoría de configuraciones, por lo que el despliegue estándar será llama.cpp o surrogados.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con un modelo de 3 B en Q4_K_M se esperan velocidades interactivas en GPU consumer, pero no se han publicado mediciones específicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Avizat Qwen2.5-3B-Instruct GGUF | 3,08 B | No disponible | No disponible | GGUF Q4_K_M en HF | Ajuste QLoRA v2 sobre Qwen2.5-3B-Instruct en rumano administrativo sintético |
| Qwen2.5-3B-Instruct (base) | 3,08 B | 32 768 tokens en el base (según la model card original de Qwen) | Apache 2.0 en el base | HF oficial | Modelo generalista; el ajuste hereda la arquitectura pero no los datos |
| Qwen2.5-1.5B-Instruct | 1,54 B | Contexto del modelo base | Apache 2.0 en el base | HF oficial | Alternativa más pequeña para despliegue en menor VRAM |
| Modelos rumanos especializados en administración | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables específicos en la información proporcionada |

## Limitaciones y advertencias

- Licencia no declarada: al no estar publicada en los metadatos del repositorio, no puede asumirse que el ajuste herede automáticamente la licencia Apache 2.0 del Qwen2.5-3B-Instruct base a efectos de uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Entrenamiento exclusivamente sintético en rumano administrativo: fuera de ese dominio el rendimiento esperado cae al del Qwen2.5-3B-Instruct sin ajuste, con riesgo de respuestas irrelevantes o alucinaciones.
- Ausencia de benchmarks: no hay medición pública de calidad, por lo que no es posible verificar que el ajuste QLoRA mejore al modelo base más allá de la afirmación del autor.
- Etiqueta `region:us` y `endpoints_compatible` en los metadatos: sugieren uso ligado a infraestructura de Estados Unidos en el Hub; verificar si afecta a despliegue propio.
- Sesgos no documentados: al no existir una evaluación de sesgos en la model card, no es posible descartar sesgos de género, étnicos o de otro tipo, especialmente en el dominio administrativo rumano.
- Riesgo de alucinación en procedimientos normativos: cualquier contenido normativo generado por el modelo no debe tratarse como asesoramiento legal o administrativo vinculante.
- Ajuste de baja capacidad (r=16): puede no haber modificado de forma sustancial el comportamiento del modelo base, por lo que las ventajas en el dominio rumano no están garantizadas.
- Sin documentación de tool calling, agentes ni razonamiento multi-paso; no debe asumirse soporte sin pruebas empíricas.

## Enlaces

- Hugging Face: https://huggingface.co/ddragos8/avizat-qwen2.5-3b-instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de cuantizaciones oficiales de Qwen2.5 (referencia de formatos GGUF): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- Repositorio de llama.cpp (inferencia GGUF e imatrix): https://github.com/ggerganov/llama.cpp
