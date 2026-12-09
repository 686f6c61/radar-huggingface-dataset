# learner1119/ffw_sh5_n17_psc_left_drop05_150000

## Resumen

`ffw_sh5_n17_psc_left_drop05_150000` es un checkpoint de robótica de tipo vision-language-action (VLA) afinado por el usuario de Hugging Face `learner1119` sobre el modelo base `nvidia/Cosmos-Reason2-2B`. La arquitectura declarada es Gr00tN1d7, una variante de la familia GR00T de NVIDIA orientada a políticas de control robótico que combinan percepción visual, razonamiento en lenguaje natural y generación de acciones motoras. El checkpoint corresponde al paso 150.000 de entrenamiento y declara un horizonte de acción de 40 pasos, es decir, predice secuencias de 40 acciones consecutivas por inferencia.

El modelo tiene 3.144.016.000 parámetros en formato safetensors y un repositorio de 12,6 GB, lo que sugiere pesos en precisión completa o bf16/fp16. La licencia es Apache 2.0, lo que permite uso comercial, y la librería declarada es transformers con soporte de `trust_remote_code=True`. El pipeline registrado es `robotics`, y las etiquetas incluyen `gr00t`, `robotics`, `ffw_sh5` y `endpoints_compatible`.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigación sin descargas ni interacciones, sin model card detallada más allá de un bloque de uso mínimo, y sin información sobre el dataset de entrenamiento, los benchmarks o las tareas concretas. Aun así, se documenta por su interés como ejemplo de afinado de un VLA sobre Cosmos-Reason2 y por la información estructural que sí está disponible en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (vision-language-action, familia GR00T de NVIDIA) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos-Reason2-2B |
| Horizonte de accion | 40 pasos |
| Checkpoint | 150000 |
| Tamano del repositorio | 12,6 GB |
| Libreria | transformers |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura declarada es Gr00tN1d7, una variante de la familia GR00T de NVIDIA para políticas robóticas. El modelo base es `nvidia/Cosmos-Reason2-2B`, un modelo de razonamiento visual y de lenguaje de 2.000 millones de parámetros aproximadamente. El checkpoint afinado tiene 3.144.016.000 parámetros totales, lo que indica que la cabeza de acción y los módulos adicionales del VLA añaden alrededor de 1.100 millones de parámetros sobre el backbone base. El horizonte de acción de 40 pasos implica que el modelo genera secuencias de 40 acciones por paso de inferencia, lo que es habitual en políticas de difusión o de flujo para control robótico.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de las trayectorias, ni si se aplicaron técnicas de RLHF, DPO o aprendizaje por imitación. El nombre del checkpoint (`ffw_sh5_n17_psc_left_drop05_150000`) sugiere una configuración concreta de tarea (`ffw`), variante (`sh5`), número de muestras o pasos (`n17`), política (`psc`), lado (`left`) y dropout (`drop05`), pero estos detalles no están documentados en la model card. Tampoco se declaran innovaciones técnicas específicas más allá de la propia arquitectura GR00T.

## Capacidades

- Generación de acciones robóticas: el modelo produce secuencias de 40 acciones consecutivas a partir de observaciones visuales y, presumiblemente, instrucciones en lenguaje natural.
- Razonamiento visual y de lenguaje: hereda las capacidades del backbone Cosmos-Reason2-2B, orientado a razonamiento multimodal.
- Control de robots manipuladores: la etiqueta `psc_left` sugiere un brazo o manipulador izquierdo, aunque no se detalla la morfología.
- Integración con transformers: carga mediante `AutoModel` y `AutoProcessor` con `trust_remote_code=True`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en la infraestructura de inferencia de Hugging Face.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible más allá del componente visual implícito en un VLA.

## Casos de uso

- Investigación en políticas VLA: el checkpoint sirve como punto de partida para reproducir o comparar experimentos de afinado de GR00T sobre Cosmos-Reason2 en tareas de manipulación.
- Manipulación robótica de un brazo izquierdo: la etiqueta `psc_left` sugiere su uso en entornos simulados o reales con un manipulador izquierdo, generando trayectorias de 40 pasos por inferencia.
- Evaluación de horizontes de acción: con horizonte 40, es adecuado para estudiar el compromiso entre precisión y estabilidad en políticas que predicen secuencias largas de acciones.
- Afinado posterior sobre tareas específicas: al estar en formato safetensors y licencia Apache 2.0, puede reutilizarse como inicialización para nuevos afinados con `transformers`.
- Despliegue en endpoints de Hugging Face: la etiqueta `endpoints_compatible` permite servirlo como endpoint para pruebas de inferencia remotas.
- Docencia y experimentación: por su licencia permisiva y su integración con transformers, es útil en cursos o talleres sobre VLA y robótica.
- Comparación de variantes GR00T: el nombre codifica una configuración concreta (`sh5`, `n17`, `psc`, `left`, `drop05`), lo que facilita comparaciones controladas frente a otros checkpoints del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.144.016.000 parámetros, en bf16/fp16 se requieren aproximadamente 6,3 GB solo para pesos; en fp32, unos 12,6 GB. A ello hay que sumar activaciones, buffers de atención y el codificador visual, por lo que se recomienda al menos 16 GB de VRAM en bf16 y 24 GB en fp32.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bf16. Una RTX 3090 (24 GB) también podría ser suficiente en bf16 con batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 o RTX 4080 (16 GB) con cuantización o batch reducido; en GPUs de 12 GB requeriría cuantización a 8 bits o inferior.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía declarada; también podría servirse mediante TGI o vLLM si la arquitectura Gr00tN1d7 está soportada, aunque no se confirma. llama.cpp y Ollama no están confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte de accion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ffw_sh5_n17_psc_left_drop05_150000 (este) | 3.144.016.000 | no disponible | 40 | Apache 2.0 | Hugging Face, 0 descargas |
| nvidia/Cosmos-Reason2-2B (base) | ~2.000.000.000 | no disponible | no aplica (no es VLA) | no disponible en esta ficha | Hugging Face |
| Otros checkpoints GR00T de NVIDIA | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card mínima: solo incluye un bloque de uso; no documenta dataset, tarea, morfología del robot ni métricas de éxito.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas de manipulación, lo que impide evaluar su calidad frente a alternativas.
- Checkpoint de investigación: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- Riesgo de alucinación y acciones inseguras: como todo VLA, puede generar trayectorias no válidas o peligrosas en entornos reales; requiere validación en simulación y límites de seguridad físicos.
- Sesgos: no documentados; el modelo base Cosmos-Reason2 puede arrastrar sesgos visuales y de lenguaje no evaluados en esta ficha.
- Idiomas: no se declara soporte multilingüe; se desconoce el idioma de las instrucciones de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Cosmos-Reason2 puede tener condiciones adicionales que conviene verificar antes de producción.
- `trust_remote_code=True`: la carga ejecuta código del repositorio; auditar antes de desplegar en entornos sensibles.
- Contexto y cuantización no documentados: dificulta planificar el despliegue y estimar latencias.
- Nomenclatura críptica: el nombre codifica configuración (`sh5`, `n17`, `psc`, `left`, `drop05`) sin glosario, lo que complica la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/ffw_sh5_n17_psc_left_drop05_150000
- Modelo base: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Repositorio GR00T de NVIDIA (referencia de la familia): https://github.com/NVIDIA/Isaac-GR00T
- Documentación de transformers: https://huggingface.co/docs/transformers
