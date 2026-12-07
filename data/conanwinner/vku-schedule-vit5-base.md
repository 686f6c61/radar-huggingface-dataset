# conanWinner/vku-schedule-vit5-base

## Resumen

VKU Schedule – ViT5-base es un modelo de generación texto-a-texto especializado en convertir peticiones en vietnamita de estudiantes sobre la organización de su horario académico en un JSON estructurado de restricciones (esquema v2). Lo desarrolla el usuario `conanWinner` como parte de un proyecto de cinco modelos entrenados con los mismos datos y receta, y se obtiene mediante un fine-tuning completo sobre VietAI/vit5-base, un encoder-decoder T5 adaptado al vietnamita.

El modelo resuelve un problema muy concreto: transformar lenguaje natural (a menudo con abreviaturas, teencode, nombres de asignaturas y profesores sin normalizar) en una representación formal que un motor de planificación pueda consumir. Su relevancia radica en que demuestra que un modelo pequeño (225,9 M de parámetros) puede, con un fine-tuning cuidadoso, ofrecer salidas estructuradas de forma fiable y con latencias muy bajas, ejecutándose incluso en CPU.

La arquitectura es un transformer encoder-decoder T5 estándar con 225.952.512 parámetros reales según los pesos safetensors. La longitud de contexto no está declarada explícitamente en la información disponible; al derivar de ViT5-base, hereda el límite típico de T5 (512 tokens de entrada y 512 de salida), aunque el autor no lo confirma. La licencia es MIT y el modelo solo soporta vietnamita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, base) |
| Parámetros totales | 225.952.512 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (derivada de ViT5-base, presumiblemente 512 tokens) |
| Tipos de cuantización | no disponible; pesos almacenados en fp16, cargados y calculados en fp32 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de VietAI/vit5-base, un T5 base con vocabulario adaptado al vietnamita. El fine-tuning es completo (no LoRA ni adaptadores), con un learning rate de 0,0002, 5 épocas y precisión fp32 durante el entrenamiento. Los pesos se almacenan en fp16 para reducir el tamaño del repositorio (431 MB frente a 862 MB de la versión fp32), pero se recomienda cargarlos en fp32, ya que T5 sufre desbordamiento numérico en fp16 y produce salidas incorrectas.

Los datos de entrenamiento son sintéticos: frases generadas por script que cubren 38 tipos de restricciones, complementadas con frases reescritas por un LLM, teencode, nombres abreviados y nombres sin diacríticos. La versión actual (R4) se reentrenó desde el modelo base incorporando estas variantes. El conjunto de datos de entrenamiento no se ha publicado. La decodificación recomendada es beam search con 4 haces, seleccionada sobre el conjunto de validación, sin necesidad de prompt de sistema: la entrada es directamente la frase original del estudiante.

## Capacidades

- Conversión de peticiones en vietnamita a JSON estructurado con esquema v2 de restricciones de horario.
- Generación de restricciones de tipo `prefer` y `avoid` (franja horaria, día, profesor, zona, hora), `limit` (número de días, asignaturas por día, sesiones consecutivas), `relation` (orden entre asignaturas) y `scope` (aplicación a un día o asignatura concreta).
- Asignación de niveles de prioridad (`must`, `high`) a cada restricción.
- Detección de peticiones no representables, que se copian literalmente en el campo `unsupported`.
- Manejo de teencode, nombres de asignaturas abreviados y nombres de profesores sin diacríticos o incompletos.
- Preservación literal de nombres de asignaturas y profesores tal como los escribe el estudiante, delegando la normalización a la aplicación posterior.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Planificación automática de horarios universitarios**: el motor de scheduling recibe el JSON de restricciones generado por el modelo y lo usa para construir un horario que respete las preferencias del estudiante. El modelo actúa como capa de traducción entre lenguaje natural y el solucionador.
- **Formularios conversacionales de matrícula**: en lugar de obligar al estudiante a rellenar campos estructurados, la aplicación acepta una frase libre y el modelo extrae las restricciones, reduciendo la fricción en el proceso de inscripción.
- **Preprocesado en pipelines de atención al estudiante**: integrado como primer paso de un sistema mayor, convierte consultas informales en datos explotables por reglas de negocio, con validación de esquema posterior.
- **Prototipado rápido de asistentes académicos**: al ejecutarse en CPU a 15,4 s por frase y en GPU a 2,1 s, permite desplegar un prototipo funcional sin infraestructura dedicada.
- **Sistemas de bajo coste en producción**: con 225 M de parámetros y 0,9 GB en memoria en fp32, cabe en instancias modestas o incluso en portátiles, lo que lo hace adecuado para entornos con presupuesto limitado.
- **Investigación sobre salidas estructuradas en lenguas de bajos recursos**: sirve como referencia de hasta dónde llega un T5 base fine-tuneado para generar JSON fiable en vietnamita frente a modelos LLM decoder-only más grandes.
- **Extracción de restricciones en encuestas o formularios abiertos**: el campo `unsupported` permite capturar peticiones no modeladas y derivarlas a revisión humana, manteniendo trazabilidad.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Gold dev (30 frases) | 90% de JSON completamente correcto |
| Gold test (50 frases) | 64% (IC 95%: 50–76%) |
| Frases largas de test | 10/19 correctas |
| Atom F1 | 0,925 |
| Set-exact sobre 2.867 frases de test | 0,935 |
| Frases con teencode y nombres abreviados (40 propias) | 80% directo, 85% tras normalizar teencode |
| Latencia en GTX 1650 4 GB | 1,4 s por frase (medido en R2) |
| Latencia en CPU (i5-11400H, 6 hilos) | 15,4 s por frase |

Los resultados gold se calculan tras un postprocesado del JSON (corte tras el primer objeto JSON y normalización de valores). El conjunto de test de 50 frases es pequeño, por lo que el intervalo de confianza es amplio. Los datos de las 40 frases propias son optimistas porque parte de sus errores se revisaron antes de generar los datos de R4.

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 0,9 GB en fp32; los pesos ocupan 431 MB en fp16 pero deben cargarse en fp32 para evitar desbordamiento numérico.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM; el autor lo probó en una GTX 1650 de 4 GB. Funciona también en A100, H100, RTX 4090 y similares, aunque el modelo es demasiado pequeño para aprovecharlas.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo moderna, incluidas GTX 1650, RTX 3060 y superiores.
- **CPU**: viable; 15,4 s por frase en un i5-11400H con 6 hilos, con resultados idénticos a GPU en la prueba de 10 frases.
- **Opciones de despliegue**: transformers con PyTorch (GPU o CPU). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Throughput**: no disponible de forma agregada; la latencia por frase en GPU es de 1,4 s y en CPU de 15,4 s.

## Comparativa con modelos similares

El autor entrena cinco modelos con los mismos datos y receta, lo que permite una comparación directa dentro del proyecto:

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VKU Schedule ViT5-base | 225,9 M | T5 encoder-decoder | no disponible | MIT | Hugging Face |
| VKU Schedule Qwen3-0.6B | ~0,6 B | decoder-only | no disponible | no disponible | Hugging Face |
| VKU Schedule Qwen2.5-0.5B | ~0,5 B | decoder-only | no disponible | no disponible | Hugging Face |
| VKU Schedule Qwen2.5-1.5B | ~1,5 B | decoder-only | no disponible | no disponible | Hugging Face |
| VKU Schedule Qwen3.5-0.8B | ~0,8 B | decoder-only | no disponible | no disponible | Hugging Face |

No se han publicado en la información disponible resultados comparativos de rendimiento entre estos cinco modelos, solo la mención de que comparten datos y receta. Tampoco se dispone de comparación con modelos externos de la misma categoría.

## Limitaciones y advertencias

- **Alcance restringido**: solo está diseñado para el contexto de horarios del VKU (asignaturas, zonas, franjas y sesiones concretas). Frases fuera de ese dominio pueden producir JSON incorrecto.
- **Errores frecuentes**: omite restricciones por asignatura en frases largas y falla en los límites del campo `unsupported`.
- **Riesgo de JSON malformado**: aunque el autor indica que es poco frecuente, recomienda validar la salida contra un esquema y disponer de un plan de contingencia.
- **Idioma único**: solo vietnamita; no soporta castellano ni otras lenguas.
- **Contexto limitado**: no se declara explícitamente, pero al derivar de T5 base es probable que esté limitado a 512 tokens, lo que restringe frases muy largas.
- **Precisión numérica**: no debe cargarse en fp16, ya que T5 desborda y produce resultados erróneos.
- **Datos de entrenamiento no publicados**: impide auditar la composición del dataset y reproducir el entrenamiento.
- **Conjunto de evaluación pequeño**: el test gold de 50 frases ofrece un intervalo de confianza amplio (50–76%), por lo que la métrica de 64% debe interpretarse con cautela.
- **Licencia MIT**: permite uso comercial, pero el modelo base ViT5-base puede tener sus propias condiciones que conviene verificar.
- **Sesgos**: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-vit5-base
- Modelo base: https://huggingface.co/VietAI/vit5-base
- Modelo hermano Qwen3-0.6B: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Modelo hermano Qwen2.5-0.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Modelo hermano Qwen2.5-1.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo hermano Qwen3.5-0.8B: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
