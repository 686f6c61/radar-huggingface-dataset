# Jundot/clef-flash-oQ2.5e

## Resumen

clef-flash-oQ2.5e es un checkpoint cuantizado en formato MLX del modelo Cloudflare/clef-flash, un modelo de decision de 9B de parametros post-entrenado a partir de Qwen/Qwen3.5-9B. El modelo original convierte un estado y un esquema de preguntas tipadas en decisiones, devolviendo una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass. Esta version, publicada por el usuario Jundot bajo licencia Apache-2.0, aplica la tecnica de cuantizacion de precision mixta oQ (oMLX v0.8.0) para reducir el peso del checkpoint a aproximadamente 4,98 GB.

La relevancia de este checkpoint radica en que permite ejecutar un modelo multimodal de 9B con backbone de lenguaje, codificador de vision y cabeza de esquema conjunto en hardware con recursos limitados, manteniendo una media efectiva de 4,181 bits por peso en el checkpoint completo. La cuantizacion asigna bits segun la sensibilidad medida de cada capa, combinando bloques de 2, 3, 5 bits y BF16.

El modelo esta disenado especificamente para tareas de decision estructurada con esquemas tipados, no como un generador de texto general. Su pipeline declarado es image-text-to-text, lo que indica capacidad de procesar tanto texto como imagenes como entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B) con codificador de vision y cabeza de esquema conjunto |
| Parametros totales | 9.409.813.744 (9,41B) segun safetensors; 9,532B segun desglose de la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e de precision mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64, affine 5-bit grupo 64 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques: un backbone de lenguaje de 8,954B de parametros heredado de Qwen3.5-9B, un codificador de vision de 0,456B y una cabeza de esquema conjunto de 0,122B. La cabeza de esquema conjunto se copia sin modificar del modelo fuente y se almacena en ficheros separados (joint_head.safetensors y joint_head_config.json). El modelo original fue post-entrenado por Cloudflare a partir de Qwen3.5-9B para la tarea especifica de convertir estado y esquema en decisiones probabilisticas.

La cuantizacion oQ2.5e asigna bits por sensibilidad medida de cada capa, redondea cada grupo con una matriz de importancia (128 muestras x 512 tokens) y aplica un reajuste de escala y sesgo por minimos cuadrados ponderados. La distribucion resultante es: 27,336% de los pesos en 2 bits (grupo 64), 41,024% en 3 bits (grupo 128), 10,671% en 3 bits (grupo 64), 14,895% en 5 bits (grupo 64) y 6,073% en BF16. La media efectiva es de 3,418 bits por peso para el backbone de lenguaje y 4,181 bits por peso para el checkpoint completo. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Decision estructurada: devuelve una probabilidad para cada opcion permitida de cada pregunta de un esquema tipado en un unico forward pass.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento sobre estado y esquema: transforma un estado dado y un conjunto de preguntas tipadas en decisiones probabilisticas.
- Integracion con servidor oMLX mediante el endpoint POST /v1/systemone.
- Conversacion: etiquetado como conversational en Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion probabilistica de decisiones: dado un estado y un esquema de preguntas tipadas, el modelo devuelve la probabilidad de cada opcion permitida, lo que permite umbralizar decisiones con control explicito de incertidumbre en lugar de depender de texto generado.
- Enrutamiento de tickets o solicitudes: el modelo puede evaluar un estado textual o multimodal y asignar probabilidades a categorias predefinidas de un esquema, facilitando el triaje automatico con confianza calibrada.
- Extraccion de campos estructurados desde imagenes y texto: al combinar el codificador de vision con la cabeza de esquema, puede procesar documentos escaneados o capturas y devolver probabilidades por cada opcion de un formulario tipado.
- Evaluacion de riesgo o scoring en pipelines de decision: la salida probabilistica por opcion permite integrar el modelo en sistemas de decision que requieran umbrales y auditoria de confianza, sin necesidad de post-procesar texto libre.
- Prototipado en hardware Apple Silicon: al estar en formato MLX con 4,98 GB de almacenamiento, permite probar el modelo en un Mac con memoria unificada moderada antes de desplegar la version completa en servidor.
- Servicio de decision via API: oMLX expone el checkpoint a traves de POST /v1/systemone, lo que permite montar un microservicio de decision estructurada que recibe estado y esquema y devuelve probabilidades por opcion.
- Investigacion sobre cuantizacion de precision mixta: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion oQ2.5e en tareas de decision, comparando la salida probabilistica con la del modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,98 GB de almacenamiento de pesos; el consumo real en memoria unificada o VRAM depende del runtime MLX y de la longitud de contexto.
- GPU recomendadas: hardware Apple Silicon con MLX (el formato es MLX y la libreria declarada es mlx); no se especifican GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no disponible para GPU NVIDIA; en Apple Silicon, el tamano de 4,98 GB permite ejecucion en equipos con memoria unificada de 8 GB o superior, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: oMLX (endpoint POST /v1/systemone); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| clef-flash-oQ2.5e | 9,41B | no disponible | safetensors MLX cuantizado | Apache-2.0 | Checkpoint cuantizado de decision estructurada |
| Cloudflare/clef-flash | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | no disponible | no disponible | Backbone de lenguaje del que deriva clef-flash |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en decision estructurada con esquemas tipados; no es un generador de texto general y su uso fuera de ese paradigma puede dar resultados pobres.
- La cuantizacion a 4,181 bits por peso media introduce error respecto al modelo original en BF16; la model card indica que se re-cuantizo con oQe refinado para reducir ese error, pero no se cuantifica la perdida de calidad.
- La cabeza de esquema conjunto se copia sin modificar del modelo fuente, por lo que su comportamiento depende del formato exacto de esquema esperado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y la licencia del modelo base Cloudflare/clef-flash.
- El checkpoint esta en formato MLX, lo que limita su despliegue a entornos compatibles con MLX; no se confirma compatibilidad con otros runtimes.
- La model card advierte de que si se descargo una copia anterior al 2026-11-19, debe volverse a descargar por la re-cuantizacion con oQe refinado.
- El numero de parametros difiere entre el dato de safetensors (9.409.813.744) y el desglose de la model card (9,532B); conviene verificar el conteo exacto antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/clef-flash-oQ2.5e
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request oQe: https://github.com/jundot/omlx/pull/4930
- Pull request refinamiento oQe: https://github.com/jundot/omlx/pull/5292
