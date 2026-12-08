# Jaydonpalmer/Bit-2B-Liquid-R5-Test

## Resumen

Bit 2B Liquid R5 Test es una build de prueba (round 5) del modelo Bit 2B Liquid, desarrollado por el usuario Jaydonpalmer. Se trata de un modelo multimodal de vision construido sobre la familia LFM3 (Liquid AI), con aproximadamente 1.918 millones de parametros y pesos en formato safetensors. Esta publicacion concreta existe unicamente para poder ejecutar benchmarks en GPU; el autor indica explicitamente que no es la version de lanzamiento, que permanece en el repositorio GGUF hasta que una build supere a Liquid Fusion VL 2B, LFM3-1.7B y Qwen3.5-2B en todas las pruebas.

El modelo es una variante "abliterated": se ha eliminado la direccion de rechazo, de modo que responde a la mayoria de peticiones sin negativas. Respecto a la ronda 4, incorpora correcciones basadas en listas de conceptos erroneos comunes de Wikipedia, formuladas como preguntas cerradas si/no con respuestas veraces, y un entrenamiento de "pushback" para mantener respuestas correctas ante insistencia del usuario, admitir errores y rehacerlos, y aceptar cuando el usuario tiene razon.

Por su tamano (2B) y su naturaleza experimental, es relevante para quienes quieran reproducir los benchmarks del autor o experimentar con un modelo pequeno de vision y bajo coste de inferencia, pero no debe considerarse un modelo estable para produccion. La informacion disponible es escasa: no hay datos publicados de arquitectura detallada, dataset de entrenamiento ni resultados completos de benchmarks mas alla de una cifra de TruthfulQA MC1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tags lfm3_vl, lfm3); detalle no disponible |
| Parametros totales | 1.918.181.888 (~1,92 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo (el repo base GGUF sugiere cuantizaciones GGUF, sin detallar) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (campo license: other) |
| Formato de pesos | safetensors (repo de 3,8 GB); sin GGUF en esta build |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como lfm3_vl y lfm3, lo que lo situa en la familia LFM3 de Liquid AI con capacidad de vision. El recuento real de parametros en safetensors es de 1.918.181.888. No se especifican en la informacion disponible el tipo exacto de bloque (atencion estandar, lineal o hibrida), la longitud de contexto, el numero de tokens de entrenamiento ni la composicion del dataset.

En cuanto al entrenamiento, la ronda 5 anade dos cambios documentados: correcciones a partir de listas de conceptos erroneos comunes de Wikipedia, planteadas como preguntas si/no con respuesta veraz en texto plano y en formato chat, eliminando ejemplos cercanos a TruthfulQA; y ejemplos multi-turno de "pushback" (mantener una respuesta correcta ante insistencia erronea, admitir y rehacer un error, y aceptar cuando el usuario acierta), con la aritmetica verificada por codigo. El modelo es abliterated, es decir, se le ha eliminado la direccion de rechazo. No se detalla si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto y respuesta a preguntas en formato conversacional y de chat.
- Capacidad de vision, segun las etiquetas lfm3_vl y vision de la model card (sin detalle de tareas concretas).
- Comportamiento abliterated: responde a la mayoria de peticiones sin rechazos.
- Manejo de preguntas cerradas de tipo si/no con respuestas veraces, entrenado sobre conceptos erroneos comunes.
- Pushback multi-turno: mantiene respuestas correctas ante insistencia, corrige errores propios y acepta correcciones del usuario.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Evaluacion y benchmarking en GPU: este repo existe precisamente para puntuar la build con el script `bit_bench_kaggle.py`; se usaria para reproducir las metricas del autor antes de decidir si una build supera a los modelos de referencia.
- Investigacion sobre abliteration: util para estudiar como se comporta un modelo de 2B sin direccion de rechazo en tareas sensibles, comparando con la version no abliterated.
- Clasificacion visual ligera: con capacidad de vision y solo ~1,92 B de parametros, puede emplearse en tareas de etiquetado o descripcion de imagenes en entornos con VRAM limitada.
- Prototipado de asistentes conversacionales de bajo coste: su tamano permite desplegarlo en una sola GPU consumer para pruebas de dialogo multi-turno.
- Evaluacion de robustez ante insistencia: el entrenamiento de pushback lo hace adecuado para probar como un modelo pequeno mantiene respuestas correctas cuando el usuario presiona con informacion erronea.
- Filtrado de conceptos erroneos: puede usarse como componente de verificacion en preguntas cerradas sobre bulos comunes, dado el entrenamiento especifico en esa direccion.
- Pruebas de regresion de pipelines multimodales: al ser una build intermedia, sirve para validar integraciones de vision y texto antes de adoptar la version de lanzamiento.

## Benchmarks y rendimiento

Unico dato publicado en la informacion disponible:

| Benchmark | Resultado |
|---|---|
| TruthfulQA MC1 (CPU, bf16) | 31,9 (frente a 30,2 en la ronda 4) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con Liquid Fusion VL 2B, LFM3-1.7B o Qwen3.5-2B, pese a que la model card los menciona como criterio de superacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,92 B de parametros, en bf16 se requieren aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizaciones de 8 bits o 4 bits el consumo baja de forma proporcional (sin cifras oficiales disponibles).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o RTX 4090 sobradas para este tamano.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes; no hay confirmacion oficial.
- Opciones de despliegue: Transformers (pesos safetensors); el repo base GGUF sugiere llama.cpp u Ollama para la version cuantizada, aunque esta build no incluye GGUF. vLLM o TGI: no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bit 2B Liquid R5 Test | ~1,92 B | no disponible | TruthfulQA MC1: 31,9 | lfm-open-license-v1.0 | Hugging Face (build de prueba) |
| Liquid Fusion VL 2B | no disponible | no disponible | no disponible | no disponible | referenciado como criterio de comparacion |
| LFM3-1.7B | ~1,7 B (segun nombre) | no disponible | no disponible | no disponible | familia Liquid AI |
| Qwen3.5-2B | ~2 B (segun nombre) | no disponible | no disponible | no disponible | familia Qwen |

No se dispone de datos suficientes para una comparativa numerica rigurosa; los tres modelos alternativos solo aparecen mencionados como objetivos a superar en la model card.

## Limitaciones y advertencias

- Build de prueba, no version de lanzamiento: el autor indica que el modelo publicado oficialmente sigue siendo Bit-2B-Liquid-GGUF; esta build puede cambiar o desaparecer.
- Modelo abliterated: la eliminacion de la direccion de rechazo implica que puede generar contenido que otros modelos bloquearian; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: propio de un modelo de ~2 B; el entrenamiento en TruthfulQA no garantiza veracidad general.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, idioma de los ejemplos de entrenamiento.
- Contexto y arquitectura no documentados: dificil planificar despliegues con requisitos de ventana larga.
- Licencia lfm-open-license-v1.0: es una licencia "other" con posibles restricciones de uso comercial; debe revisarse el texto completo antes de explotarlo en produccion.
- Sin GGUF en este repo: no es directamente compatible con llama.cpp u Ollama sin conversion.
- Sin datos de benchmarks completos ni comparativas verificables frente a los modelos de referencia.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jaydonpalmer/Bit-2B-Liquid-R5-Test
- Modelo base (version de lanzamiento GGUF): https://huggingface.co/Jaydonpalmer/Bit-2B-Liquid-GGUF
- Script de benchmark mencionado: `bit_bench_kaggle.py` (incluido en el codigo del proyecto, sin URL publica en la informacion disponible)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
