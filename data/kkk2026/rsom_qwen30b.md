# kkk2026/RSOM_Qwen30B

## Resumen

RSOM Qwen30B es un paquete de adaptadores LoRA (no pesos completos) publicado por el usuario kkk2026 en Hugging Face, destinado al ajuste fino del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct. Forma parte de la serie de experimentos "RSOmini" de seis tareas (SC, OC, VG, CVG, SR y DR) y se distribuye junto a una variante para Qwen2.5-Omni-7B dentro del mismo repositorio. El paquete incluye pesos de adaptador, tokenizer y processor, configuracion de entrenamiento, metricas, metadatos de release y sumas SHA256, pero requiere descargar por separado el modelo base original de Qwen.

El ajuste se aplica unicamente al componente "Thinker" del modelo Omni, manteniendo congelados el vision tower y el proyector multimodal, y deshabilitando la salida de voz. Por tanto, no es un fine-tune de generacion de audio, sino un adaptador para entradas de texto, vision y audio con salida de texto. La relevancia practica es limitada fuera del contexto de los experimentos del autor: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no publica evaluaciones held-out ni benchmarks estandar.

El modelo base subyacente, Qwen3-Omni-30B-A3B-Instruct, es un modelo multimodal MoE de Qwen con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos, lo que condiciona los requisitos de hardware y las opciones de despliegue descritas mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-Omni-30B-A3B-Instruct (transformer MoE multimodal, rama Thinker) |
| Parametros totales | No disponible para el adaptador; modelo base: 30B (A3B) |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador se aplica en BF16 segun la configuracion de entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA); el paquete ZIP incluye tambien tokenizer/processor, configuracion y checksums |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 16 (seed 42) aplicado sobre la rama Thinker del modelo Qwen3-Omni-30B-A3B-Instruct, un transformer MoE multimodal con torre de vision y proyector multimodal. Durante el entrenamiento, la torre de vision y el proyector permanecieron congelados y la salida de voz se desactivo, de modo que el adaptador solo modifica el comportamiento de razonamiento y generacion de texto a partir de entradas de texto, imagen y audio.

El release 20261207 corresponde a un entrenamiento de dos epocas y 5608 pasos sobre 179.403 filas de entrenamiento, con batch global de 64, ocho GPUs, microbatch de 8 por GPU y acumulacion 1 (con un tramo inicial de microbatch 1 y acumulacion 8 hasta el paso 250), en BF16 con ZeRO-2. La perdida final de entrenamiento fue 0,555381 para la variante 30B y 0,597889 para la 7B. El release anterior 20261205 uso 1870 pasos, batch global 192 y acumulacion 24, con perdidas finales de 0,450914 (30B) y 0,453527 (7B). El autor advierte explicitamente de que la perdida de entrenamiento no es una metrica de evaluacion held-out. Las tareas del experimento se identifican como SC, OC, VG, CVG, SR y DR, sin que la model card describa su significado.

## Capacidades

- Generacion de texto condicionada por entradas multimodales (texto, imagen y audio) a traves de la rama Thinker del modelo base.
- Razonamiento y respuesta en las seis tareas del experimento RSOmini (SC, OC, VG, CVG, SR y DR), cuyo contenido no se detalla.
- Procesamiento de imagen y audio como entrada, con salida exclusivamente textual (la salida de voz esta deshabilitada).
- Carga mediante PEFT con el helper `load_adapter.py` incluido en el paquete, aplicando el adaptador sobre el modelo base Thinker.
- No se documenta soporte de tool calling, function calling, agentes o modo de pensamiento especifico en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Experimentacion academica sobre las seis tareas RSOmini: el adaptador permite reproducir los resultados del autor cargando el modelo base Qwen3-Omni-30B-A3B-Instruct y aplicando el LoRA con el helper incluido, util para validar la metodologia de ajuste Thinker-only.
- Investigacion en ajuste fino multimodal con LoRA: sirve como referencia de configuracion (rango 64, alpha 16, congelacion de torre de vision y proyector, ZeRO-2 en ocho GPUs) para quienes disenen experimentos similares sobre modelos Omni.
- Clasificacion o descripcion de imagenes en pipelines de investigacion: al mantener la torre de vision congelada y entrenar solo el Thinker, el adaptador puede emplearse para tareas de vision-lenguaje en entornos controlados donde se disponga del modelo base.
- Procesamiento de audio con salida de texto en prototipos: el adaptador acepta audio como entrada y genera texto, adecuado para transcripcion o analisis en laboratorio, aunque sin garantias de calidad fuera del dominio de entrenamiento.
- Comparativa de adaptadores 7B frente a 30B: el repositorio incluye ambas variantes con la misma configuracion, lo que facilita estudiar el efecto del tamano del modelo base en las seis tareas.
- Reproducibilidad de releases: los manifiestos con timestamps y checksums SHA256 permiten auditar y reproducir exactamente los experimentos publicados en las fechas 20261205 y 20261207.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas finales de entrenamiento (0,555381 para el adaptador 30B y 0,597889 para el 7B en el release 20261207), que el propio autor indica que no constituyen una metrica de evaluacion held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3-Omni-30B-A3B-Instruct. Con 30B totales y unos 3B activos, en BF16 se requiere aproximadamente 60 GB de VRAM para los pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 30-35 GB y en 4 bits unos 18-22 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: para el modelo base en BF16, A100 80GB, H100 80GB o configuraciones multi-GPU; el entrenamiento del adaptador se realizo con ocho GPUs (modelo no especificado).
- Cabe en GPU consumer: no de forma comoda en BF16; con cuantizacion agresiva de 4 bits podria caber en GPUs de 24 GB como la RTX 4090, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga mediante PEFT con el `load_adapter.py` incluido sobre el modelo base; para el modelo base completo, las opciones habituales de Qwen (transformers, vLLM o TGI) no estan documentadas en la informacion disponible para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSOM Qwen30B (adaptador) | LoRA sobre base 30B-A3B | No disponible | Solo perdida de entrenamiento (0,555381) | Apache 2.0 | Hugging Face, 0 descargas |
| RSOM Qwen7B (adaptador) | LoRA sobre base 7B | No disponible | Solo perdida de entrenamiento (0,597889) | Apache 2.0 | Mismo repositorio |
| Qwen3-Omni-30B-A3B-Instruct (base) | 30B totales, ~3B activos | No disponible en esta ficha | Benchmarks publicados por Qwen, no incluidos aqui | Apache 2.0 | Hugging Face (Qwen) |
| Qwen2.5-Omni-7B (base) | 7B | No disponible en esta ficha | Benchmarks publicados por Qwen, no incluidos aqui | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a los artefactos del propio repositorio y a sus modelos base, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de terceros.

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA, no pesos fusionados: es imprescindible descargar el modelo base Qwen correspondiente (Qwen3-Omni-30B-A3B-Instruct o Qwen2.5-Omni-7B) y seguir el procedimiento de carga Thinker-only del `load_adapter.py`.
- No hay evaluaciones held-out ni benchmarks publicados; la perdida de entrenamiento no permite inferir calidad en produccion.
- La salida de voz esta deshabilitada: no es un fine-tune para generacion de audio.
- Las tareas SC, OC, VG, CVG, SR y DR no estan definidas en la model card, por lo que se desconoce el dominio exacto de aplicacion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se especifican idiomas soportados ni longitud de contexto del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base de Qwen deben verificarse por separado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un ajuste sobre un modelo multimodal, hereda los sesgos y limitaciones del base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkk2026/RSOM_Qwen30B
- Carpeta del release 20261207 (30B): https://huggingface.co/kkk2026/RSOM_Qwen30B/tree/main/20261207/RSOM_Qwen30B_20261207
- Carpeta del release 20261207 (7B): https://huggingface.co/kkk2026/RSOM_Qwen30B/tree/main/20261207/RSOM_Qwen7B_20261207
- Descarga ZIP 30B: https://huggingface.co/kkk2026/RSOM_Qwen30B/resolve/main/20261207/RSOM_Qwen30B_20261207.zip?download=true
- Descarga ZIP 7B: https://huggingface.co/kkk2026/RSOM_Qwen30B/resolve/main/20261207/RSOM_Qwen7B_20261207.zip?download=true
- Carpeta del release 20261205 (30B): https://huggingface.co/kkk2026/RSOM_Qwen30B/tree/main/20261205/RSOM_Qwen30B_20261205
- Carpeta del release 20261205 (7B): https://huggingface.co/kkk2026/RSOM_Qwen30B/tree/main/20261205/RSOM_Qwen7B_20261205
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
