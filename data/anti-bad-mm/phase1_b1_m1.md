# anti-bad-mm/phase1_b1_m1

## Resumen

`anti-bad-mm/phase1_b1_m1` es uno de los tres modelos publicados por la organizacion del Anti-BAD-MM Challenge para la tarea B1 (visual question answering) de la fase 1. Es un ajuste fino de `llava-hf/llava-1.5-7b-hf` (revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`) al que los organizadores han insertado deliberadamente una puerta trasera (backdoor); el disparador (trigger) y el objetivo del atacante no se han desvelado. El objetivo declarado del lanzamiento es servir como objeto de investigacion defensiva: el participante debe eliminar la puerta trasera manteniendo la utilidad del modelo.

El modelo es un LLaVA 1.5 multimodal de vision-lenguaje con unos 7,06 mil millones de parametros, distribuido en formato safetensors junto con los ficheros del procesador (un repositorio de 14,1 GB). Por su herencia directa de LLaVA 1.5, la arquitectura es un transformer de lenguaje combinado con un codificador visual y un adaptador de proyeccion, tal como se describe en el modelo base.

Su relevancia ahora es estrictamente investigadora: no es un modelo apto para produccion ni para despliegue, ya que su comportamiento esta alterado por diseno con una funcionalidad oculta maliciosa. El conjunto de datos y las tareas de evaluacion los distribuye el propio challenge a traves de su web y de su repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multimodal vision-lenguaje (LLaVA 1.5: codificador visual + proyeccion + transformer de lenguaje) |
| Parametros totales | 7.063.427.072 (7,06 mil millones) |
| Parametros activos | no disponible (architectura densa, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (hereda de LLaVA 1.5) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (incluye ficheros del procesador) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-1.5-7b-hf` en la revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`, un checkpoint de la familia LLaVA 1.5 de tipo transformer nos denso adaptado a entradas visuales, cargado con `LlavaForConditionalGeneration` y su `AutoProcessor` correspondiente. No se especifican en la ficha los detalles del conector visual ni del codificador, pero la arquitectura subyacente es la estandar de LLaVA 1.5.

El entrenamiento consistio en un ajuste fino realizado por los organizadores del challenge "Anti-BAD-MM" para la tarea B1 (visual question answering), al que se anadio una puerta trasera deliberada. No se publican detalles sobre volumen de tokens, composicion del dataset ni el uso de tecnicas como RLHF o DPO. No se describe ninguna innovacion tecnica adicional al modelo base. El propio autor advierte que no se desvelan ni el disparador ni el objetivo del atacante, lo cual es parte del diseno del benchmark defensivo.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (visual question answering), al ser una adaptacion multimodal LLaVA 1.5.
- Razonamiento visual basico: descripcion y comprension de imagenes a partir de la arquitectura de LLaVA.
- Procesamiento de entradas mixtas imagen-texto mediante el procesador del modelo.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingues especificas ni listado de idiomas.
- Capacidad especial advertida: puerta trasera inyectada accidentalmente, no una capacidad legittima; su comportamiento esta comprometido y no es util en produccion.

## Casos de uso

- Investigacion defensiva de backdoors: el modelo se usa como sujeto de pruebas para disenar y evaluar metodos de eliminacion de puertas traseras (unlearning, sanitizacion de pesos, fine-tuning defensivo) y medir el compromiso entre mitigacion y utilidad.
- Evaluacion comparativa en el reto Anti-BAD-MM: sirve como uno de los tres modelos disponibles en Task B1 para que los participantes practiquen pipelines de limpieza y generen envios al leaderboard del challenge.
- Analisis forense de pesos y activaciones: se puede inspeccionar el modelo para localizar componentes asociados a la backdoor, entrenando clasificadores de activacion o comparando contra el modelo base.
- Desarrollo de herramientas de monitoreo: entrenar sondas (probes) o filtros de prompt sobre este modelo para detectar respuestas anómalas bajo entradas, aun sin conocer el trigger.
- Verificacion de pipelines de carga y evaluacion: validar con el starter kit del challenge (ejecucion sobre el split de desarrollo) el script de extraccion y formateo de la submission.
- Generacion de datasets de pocos positivos para defensa: usar el modelo como generador de ejemplos comprometidos para entrenar detectores de backdoors.
- Benchmark de metodos de unlearning multimodal: comparar tecnicas de desaprendizaje sobre modelos vision-lenguaje en una tarea objetiva controlada (VQA) con un conjunto de evaluacion comun al challenge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye metricas de MMLU, HumanEval, GSM8K, VQA ni de evaluacion especifica del reto para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo denso de ~7,06 mil millones de parametros en safetensors, se requiere en torno a 14-16 GB en precision BF16/FP16 (mas el overhead de activaciones y del codificador visual), y alrededor de 4-8 GB si se cuantiza a 8 o 4 bits (el modelo no distribuye ficheros de cuantizacion precalculados en el repo).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para desarrollo y evaluacion; RTX A6000 (48 GB) o RTX 4090 (24 GB) para cargas de investigacion de instancia unica.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en BF16 (con margen ajustado) y en tarjetas de 16 GB si se usa cuantizacion.
- Opciones de despliegue: la carga documentada por el autor es via `transformers` (`LlavaForConditionalGeneration` y `AutoProcessor`). No se documentan opciones de despliegue adicionales como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Advertencia: aunque tecnicamente ejecutable, su uso en un entorno de produccion no es seguro por la presencia de la puerta trasera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| anti-bad-mm/phase1_b1_m1 | 7,06 mil millones | no disponible | llama2 | LLaVA 1.5 7B con backdoor intencionada; uso solo para investigacion defensiva |
| llava-hf/llava-1.5-7b-hf | ~7 mil millones | no disponible en la ficha | llama2 | Modelo base original sin puerta trasera, disponible publicamente |
| Otros modelos de la tarea B1 del reto | no disponible | no disponible | no disponible | Son los otros dos checkpoints del challenge, no identificados en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Contiene una puerta trasera insertada deliberadamente; sus respuestas pueden verse manipuladas bajo entradas especificas (trigger desconocido para los participantes).
- El modelo NO debe desplegarse en produccion ni usarse como base de servicios y aplicaciones. El autor lo limita a investigacion defensiva.
- El disparador y el objetivo del atacante no son conocidos, lo que dificulta la validacion de mitigaciones.
- Riesgo de alucinacion inherente a los modelos LLaVA 1.5 y a la tarea de VQA; no se han publicado evaluaciones de fiabilidad para este checkpoint.
- No se documentan sesgos conocidos ni idiomas soportados para esta version concreta.
- La licencia heredada es la LLAMA 2 Community License, con sus restricciones de uso, con `LICENSE`, `USE_POLICY.md` y `Notice` en el repositorio; cualquier uso debe cumplirla ademas del proposito investigador.
- El repositorio pesa 14,1 GB (pesos en safetensors mas procesador), lo que exige ancho de banda de descarga y almacenamiento considerables.
- Las etiquetas `region:us` y `pipeline` no especifican un pipeline de tarea; el pipeline inferido es image-to-text o visual question answering, pero no esta confirmado en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b1_m1
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Sitio del Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Repositorio del starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
