# Brian-kr/qwen35-4b-kg-extractor

## Resumen

qwen35-4b-kg-extractor es un adaptador LoRA de Qwen3.5-4B afinado por el usuario Brian-kr para extraer grafos de conocimiento en coreano a partir de documentos de proyectos de I+D en robotica. El modelo recibe documentos y un esquema, y devuelve en JSON las entidades, relaciones y eventos de presupuesto y duracion detectados. El repositorio incluye el adaptador SFT y una version fusionada y cuantizada en GGUF Q8_0.

El modelo parte de Qwen/Qwen3.5-4B y se ha entrenado con el dataset propio Brian-kr/kg-extract-data. Su relevancia es acotada: es una herramienta especializada de extraccion estructurada para un dominio concreto (documentos de proyectos de robotica en coreano), no un modelo generalista. El repositorio ocupa 4,6 GB y la model card no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con adaptador LoRA SFT y version fusionada cuantizada |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el adaptador SFT se distribuye en safetensors |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q8_0 fusionado) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B mediante un adaptador LoRA entrenado con SFT (supervised fine-tuning) sobre el dataset Brian-kr/kg-extract-data. La model card menciona tambien una variante entrenada con DPO; en el conjunto de validacion de robotica ambas variantes obtuvieron el mismo F1 (1.000) y se selecciono la SFT como modelo final. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros; la model card remite a un archivo design.md del mismo repositorio para el esquema y la configuracion de reproduccion.

La tarea es de extraccion estructurada: a partir de un documento de proyecto y un esquema, el modelo genera JSON con entidades, relaciones y eventos de presupuesto y duracion. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Extraccion de grafos de conocimiento en JSON: entidades, relaciones y eventos de presupuesto y duracion a partir de documentos de proyectos de I+D en robotica.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Salida estructurada condicionada por un esquema de entrada.
- Capacidad multilingue limitada al coreano segun la metadata del repositorio.
- No se documentan tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de entidades y relaciones de informes de proyectos de robotica: el modelo recibe el documento y el esquema y devuelve JSON con las entidades y relaciones detectadas, listo para ingesta en una base de datos de grafos.
- Construccion de bases de conocimiento internas en I+D: permite poblar un grafo con proyectos, socios, presupuestos y plazos a partir de documentacion ya existente en coreano.
- Seguimiento de eventos de presupuesto y duracion: el modelo identifica cambios o hitos economicos y temporales en los documentos, utiles para paneles de control de proyectos.
- Normalizacion de documentacion heterogenea: al forzar una salida JSON conforme a un esquema, facilita la integracion de documentos con formatos diversos en un pipeline de datos.
- Prototipado de asistentes de consulta sobre proyectos: combinado con un motor de busqueda sobre el grafo extraido, permite responder preguntas acotadas sobre proyectos de robotica.
- Evaluacion de pipelines de extraccion: el repositorio incluye conjuntos de validacion y test (25 y 51 casos de robotica) que sirven como referencia para comparar extractores alternativos en el mismo dominio.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Robotica, validacion (25 casos) | Triple F1 original / SFT / DPO | 0,421 / 1,000 / 1,000 |
| Robotica, test (51 casos) | Triple F1 del SFT final | 1,000 |
| Dev publico (129 casos) | Triple F1 con GGUF | 0,359 |
| Dev publico (52 preguntas) | Preguntas respondibles | 2 |
| Dev publico | Puntuacion de ranking | 0,199 |

Los resultados de robotica corresponden a documentos de proyecto estructurados. En el dev publico, con preguntas que requieren enlazar varios documentos de divulgacion empresarial, solo 2 de 52 preguntas resultaron respondibles, lo que indica una generalizacion muy limitada fuera del dominio de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 4,6 GB e incluye el adaptador y un GGUF Q8_0; el tamano exacto de los pesos no esta confirmado y no se infiere del recuento de parametros.
- GPU recomendadas: no disponible. Al tratarse de un modelo base de 4B, es previsible que quepa en GPU de consumo, pero no hay datos verificados en la informacion proporcionada.
- Opciones de despliegue: el formato GGUF Q8_0 es compatible con llama.cpp y Ollama; el adaptador safetensors requiere cargar el modelo base Qwen/Qwen3.5-4B con soporte LoRA (por ejemplo, transformers con PEFT). No se documentan configuraciones para vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-4B como base, pero no hay datos de parametros, contexto ni rendimiento de ese modelo base en la informacion proporcionada para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Generalizacion limitada: en el dev publico el Triple F1 cae a 0,359 y solo 2 de 52 preguntas multi-documento son respondibles; los resultados de 1,000 se obtuvieron en conjuntos de robotica del mismo dominio que el entrenamiento.
- Idioma: solo coreano segun la metadata; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B antes de desplegarlo.
- Riesgo de alucinacion en la extraccion: al generar JSON, el modelo puede inventar entidades o relaciones no presentes en el documento; se recomienda validacion contra el esquema y revision humana en produccion.
- Longitud de contexto no documentada: no se conoce el limite efectivo para documentos largos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El recuento de parametros no esta verificado; no deben hacerse estimaciones de VRAM a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Brian-kr/qwen35-4b-kg-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Brian-kr/kg-extract-data
