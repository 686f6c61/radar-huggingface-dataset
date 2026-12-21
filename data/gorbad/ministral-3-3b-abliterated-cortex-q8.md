# Gorbad/Ministral-3-3B-Abliterated-Cortex-Q8

## Resumen

Ministral-3-3B-Abliterated-Cortex-Q8 es una exportación comunitaria en formato MLX del modelo Mistral AI Ministral 3 3B Instruct (revisión 2512, BF16), pasada por una modificación de tipo *abliterated* realizada por Nitral-Archive y posteriormente adaptada por el usuario Gorbad para crear la variante "Cortex". Se trata de un modelo de generación de texto de 3.000 millones de parámetros, cuantizado en 8 bits con cuantización afín de MLX (grupos de 128 pesos), que añade clasificadores aprendidos y reglas de decodificación para activar automáticamente comportamientos específicos según la tarea solicitada.

El modelo está pensado para ejecutarse localmente en Apple Silicon mediante `mlx-lm`, sin necesidad de un servicio de enrutamiento externo. La modificación "abliterated" reduce los rechazos del modelo original, incluidas solicitudes potencialmente inseguras, lo que lo hace relevante para investigadores que estudian comportamiento de rechazo, alineación y robustez, pero también incrementa el riesgo en despliegues de producción sin controles adicionales.

Es una publicación independiente, sin métricas de adopción (0 descargas, 0 likes en el momento de la consulta) y con licencia no especificada de forma explícita para los componentes añadidos, lo que exige revisar los términos antes de cualquier redistribución o uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de Ministral 3 3B Instruct) con cuantización afín MLX y clasificadores/reglas de decodificación añadidos ("Cortex") |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificación del modelo; la evaluación del autor usó un límite de protocolo de 32.768 tokens de entrada y salida combinados |
| Tipos de cuantización | 8 bits, cuantización afín MLX con grupos de 128 pesos |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | No disponible para los componentes propios; el modelo base Mistral se publica bajo Apache 2.0 (incluido en el repo como LICENSE-MISTRAL.txt) |
| Formato de pesos | Safetensors (MLX), con módulo Python y pesos auxiliares; requiere el repositorio completo |

## Arquitectura y entrenamiento

El modelo parte del checkpoint BF16 de Ministral 3 3B Instruct 2512 de Mistral AI, del que se extrae únicamente el backbone de texto (sin codificador de visión). Sobre ese backbone se aplica una cuantización afín de MLX a 8 bits con grupos de 128 pesos, y se añaden parámetros aprendidos de clasificación y acción junto con código de generación personalizado. La variante "Cortex" combina ese backbone cuantizado con pequeños clasificadores y reglas de decodificación que se activan cuando la petición coincide con una tarea soportada, todo ejecutado localmente sin servicio de enrutamiento separado.

El checkpoint inmediato del que deriva es la versión *abliterated* de Nitral-Archive, que modifica el comportamiento de rechazo del modelo original. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original más allá de lo que publique Mistral AI. La model card no documenta procesos de ajuste adicionales para los componentes Cortex.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Clasificación y selección de acciones mediante clasificadores aprendidos que se activan automáticamente según la tarea.
- Decodificación con reglas específicas para tareas soportadas por la capa Cortex.
- Formato de respuesta válido en preguntas cerradas: el autor reporta formato válido en las 420 preguntas cerradas evaluadas.
- Ejecución local en Apple Silicon mediante `mlx-lm`, sin servicio de enrutamiento externo.
- Comportamiento de rechazo reducido respecto al modelo original (variante *abliterated*).
- No incluye codificador de visión: es un modelo solo de texto.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre alineación y comportamiento de rechazo: la variante *abliterated* permite estudiar cómo cambia la tasa de negativas del modelo frente a solicitudes sensibles, comparándola con el checkpoint original de Ministral 3 3B Instruct en un entorno aislado.
- Evaluación de clasificadores y reglas de decodificación: la capa Cortex permite probar si los clasificadores activan correctamente tareas soportadas y si las reglas de decodificación producen formatos válidos, usando el protocolo de evaluación del autor como referencia.
- Asistentes locales en Mac con Apple Silicon: al ejecutarse con `mlx-lm` y ocupar unos 3,56 GB en disco, el modelo cabe en equipos con memoria unificada moderada para tareas de generación de texto de propósito general en inglés y francés.
- Generación de texto en francés e inglés en entornos sin conexión: útil para prototipos de chat o resumen en aplicaciones de escritorio que no pueden enviar datos a la nube.
- Banco de pruebas de cuantización: la exportación a 8 bits con grupos de 128 pesos sirve para medir la degradación de calidad respecto al checkpoint BF16 original en tareas controladas.
- Análisis de seguridad de modelos abliterated: permite documentar qué tipos de solicitudes dejan de rechazarse y diseñar filtros o validaciones adicionales antes de exponer el modelo a herramientas o sistemas externos.
- Prototipado de pipelines con acciones clasificadas: los clasificadores de acción pueden servir para enrutar peticiones a funciones concretas en un prototipo, siempre que las acciones generadas se validen de forma independiente antes de ejecutarse.

## Benchmarks y rendimiento

El autor reporta una evaluación local sobre 23 muestras de tareas de igual tamaño: **302 de 460 preguntas respondidas correctamente (65,65%)**, con formato de respuesta válido en las 420 preguntas cerradas comprobadas. El propio autor advierte que la puntuación incluye ganancias sustanciales por formato y que se trata de resultados de desarrollo sobre muestras pequeñas y reutilizadas, que no establecen precisión en tareas no vistas. El límite de 32.768 tokens de entrada y salida combinados es un límite de protocolo y no demuestra precisión en contexto largo. Solo se evaluó generación de texto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa aproximadamente 3,56 GB; se necesita el repositorio completo, no solo el archivo Safetensors.
- Memoria: el autor indica que la generación requiere memoria adicional para activaciones y caché de atención más allá de los 3,56 GB de pesos.
- Plataforma: Apple Silicon con entorno Python compatible (Python 3.11 o superior según el ejemplo de la model card).
- Dependencias: `mlx-lm==0.31.3`, `transformers==5.2.0`, `tokenizers==0.22.2` y `huggingface_hub`.
- GPU: no se documentan requisitos para GPU NVIDIA; el formato MLX está orientado a Apple Silicon. No hay datos sobre compatibilidad con CUDA, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Recomendación del autor: cargar un solo modelo en memoria y usar una caché de generación nueva para cada petición independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gorbad/Ministral-3-3B-Abliterated-Cortex-Q8 | No disponible (base 3B) | No disponible (evaluación con límite de 32.768 tokens) | 65,65% en evaluación local del autor (460 preguntas) | No disponible para componentes propios; base Apache 2.0 | Hugging Face, formato MLX |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3B (según nombre del checkpoint) | No disponible en la información | No disponible | Apache 2.0 | Hugging Face, BF16 |
| Nitral-Archive/mistralai_Ministral-3-3B-Instruct-2512-BF16-abliterated | 3B (según nombre del checkpoint) | No disponible en la información | No disponible | No especificada para la modificación | Hugging Face, BF16 |
| Gorbad/Ministral-3-3B-Instruct-Cortex-Q8 | 3B (según nombre del checkpoint) | No disponible en la información | No disponible | No disponible | Hugging Face, MLX |

## Limitaciones y advertencias

- La modificación *abliterated* reduce los rechazos, incluidas solicitudes inseguras; el autor recomienda evaluar el modelo de forma aislada antes de conectarlo a herramientas o sistemas externos.
- Riesgo de alucinación no cuantificado; no hay benchmarks estándar publicados.
- La evaluación del autor usa muestras pequeñas y reutilizadas, por lo que los resultados no son extrapolables a tareas no vistas.
- El límite de 32.768 tokens es de protocolo y no demuestra precisión en contexto largo.
- Solo se soportan inglés y francés; no hay evidencia de capacidades multilingües adicionales.
- No incluye codificador de visión; es un modelo solo de texto.
- Requiere el repositorio completo (módulo Python y pesos auxiliares); cargar solo el Safetensors en un motor transformer genérico omite el comportamiento Cortex.
- `mlx-lm` ejecuta el archivo Python del repositorio mediante la configuración `model_file`; el autor recomienda revisar el código antes de cargarlo y fijar un commit revisado en lugar de `main`.
- Las acciones generadas por los clasificadores requieren validación independiente y comprobaciones de permisos en cualquier aplicación que las ejecute.
- La licencia de los componentes añadidos no está especificada; la licencia Apache 2.0 cubre solo el material original de Mistral AI. Verificar los términos antes de redistribuir o usar comercialmente.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Sin métricas de adopción (0 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Gorbad/Ministral-3-3B-Abliterated-Cortex-Q8
- Informe técnico: TECHNICAL_REPORT.md (en el repositorio)
- Edición Instruct Cortex: https://huggingface.co/Gorbad/Ministral-3-3B-Instruct-Cortex-Q8
- Checksums: SHA256SUMS.txt (en el repositorio)
- Modelo base original: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- Checkpoint intermedio abliterated: https://huggingface.co/Nitral-Archive/mistralai_Ministral-3-3B-Instruct-2512-BF16-abliterated/tree/88d650deb3db0f9c274b50bdfe670b0dc54750b7
