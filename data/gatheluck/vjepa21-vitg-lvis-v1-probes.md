# gatheluck/vjepa21-vitg-lvis-v1-probes

## Resumen

V-JEPA 2.1 task readouts para LVIS v1 es un conjunto de parámetros de tarea (readouts) entrenados sobre el encoder congelado V-JEPA 2.1 ViT-g/16 de Meta, publicado por el equipo Vision Model Baselines (cuenta gatheluck). No es un modelo generativo ni un detector completo: son los pesos de las cabezas de segmentación de instancias que se usan en la evaluación de características congeladas del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente en su Figura 5. El repositorio contiene dos variantes, LP (linear probe) y AP (attentional probe), entrenadas con semilla 0.

El problema que resuelve es acotado pero útil para investigación: proporcionar una referencia reproducible de hasta dónde llega el encoder V-JEPA 2.1 ViT-g/16 (1B parámetros, entrada 384 px) en segmentación de instancias sobre el split de validación de LVIS v1 (19.809 imágenes, mask AP con hasta 300 detecciones por imagen) cuando solo se entrenan las cabezas. Los resultados publicados son modestos (12,42 mask AP en LP y 11,32 en AP), lo que sitúa estas sondas como línea base de evaluación de representaciones, no como solución de producción.

Su relevancia es metodológica: permite a otros equipos reconstruir exactamente el lector de evaluación extendido, verificar checksums y comparar sus propios encoders congelados bajo el mismo protocolo. El repo ocupa 0,2 GB y solo incluye los parámetros de tarea; el encoder base debe descargarse por separado desde Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT-g/16 (V-JEPA 2.1) congelado + cabezas de tarea de segmentacion de instancias (feature pyramid inicializada de nuevo y modulos Mask R-CNN); la variante AP anade un adaptador espacial residual |
| Parametros totales | No disponible para los readouts; el encoder base V-JEPA 2.1 ViT-g/16 tiene 1B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (solo cubre los readouts y la documentacion del equipo; los terminos del modelo base y del dataset son independientes) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de video/imagen V-JEPA 2.1 ViT-g/16 (1B parámetros, resolución 384 px) que permanece congelado, con un lector de tarea para segmentación de instancias compuesto por una feature pyramid de inicialización nueva y módulos Mask R-CNN. No se incluye ningún detector preentrenado de terceros. La variante AP añade además un adaptador espacial residual entrenable. Ambas variantes se entrenaron durante 12 épocas con semilla 0.

El entrenamiento se limita a los parámetros de tarea: los ficheros contienen parámetros LP o AP inicializados y entrenados de forma independiente, y excluyen explícitamente el encoder de Meta, el predictor y las sondas downstream preentrenadas. La evaluación se realiza sobre el split de validación de LVIS v1 (19.809 imágenes) con mask AP y hasta 300 detecciones por imagen. El autor indica que la reconstrucción de las salidas de tarea sobre tres ejemplos reales de evaluación por cabeza coincidió byte a byte con el modelo de entrenamiento original, aunque esa comprobación de exportación no reejecuta la puntuación completa. El fichero `task_config.json` documenta el checksum del encoder, la interfaz de características, los nombres, formas y dtypes de los parámetros de tarea y los checksums de ficheros.

## Capacidades

- Segmentación de instancias sobre imágenes de LVIS v1 mediante características congeladas de V-JEPA 2.1 ViT-g/16.
- Extracción de representaciones visuales a través del encoder base (no incluido en el repo).
- Evaluación reproducible de líneas base de modelos de visión: los readouts sirven como referencia fija para comparar encoders bajo el mismo protocolo.
- Dos modos de sonda: LP (linear probe) y AP (attentional probe con adaptador espacial residual).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá del procesamiento visual.

## Casos de uso

- Evaluación de encoders congelados: usar los readouts LP y AP como referencia para medir si un nuevo encoder visual supera la línea base de V-JEPA 2.1 en segmentación de instancias sobre LVIS v1, siguiendo el protocolo del artículo.
- Reproducción de resultados académicos: reconstruir la Figura 5 de *Revisiting Vision Model Baselines in the Deep Learning Era* cargando los safetensors y el encoder `vjepa2_1_vitg_384.pt` con el estado `target_encoder`, verificando checksums y formas contra `task_config.json`.
- Investigación en representaciones visuales auto-supervisadas: analizar qué información de instancias captura un encoder de video congelado sin ajuste fino, comparando LP frente a AP para aislar el efecto del adaptador espacial.
- Validación de pipelines de exportación: el repo documenta una comprobación byte a byte de las salidas de tarea, útil como test de integridad al integrar pesos en un framework propio.
- Docencia y formación: ejemplo realista de sonda lineal frente a sonda atencional sobre un backbone congelado, con métricas publicadas y configuración de tarea auditable.
- Auditoría de licencias y procedencia: el repo separa explícitamente la licencia MIT de los readouts de los términos del modelo base y del dataset, lo que facilita revisiones de cumplimiento en proyectos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card para LVIS v1 validation (19.809 imágenes, mask AP con hasta 300 detecciones por imagen):

| Readout | mask AP | Epocas | Pesos |
|---|---:|---:|---|
| LP | 12,42 | 12 | `weights/lp-seed-0.safetensors` |
| AP | 11,32 | 12 | `weights/ap-seed-0.safetensors` |

Las puntuaciones completas provienen de los ensayos adoptados en las Tablas Suplementarias 27 (LP) y 28 (AP) del artículo. No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el encoder base ViT-g/16 de 1B parámetros en FP16 requiere del orden de 2 GB solo para pesos, más activaciones y memoria del pipeline de segmentación; el cálculo exacto no está documentado en el repo.
- GPU recomendadas: no disponible. El encoder de 1B parámetros y la resolución de 384 px sugieren GPUs con al menos 16-24 GB de VRAM para trabajar con comodidad, pero es una estimación, no un dato del autor.
- Cabe en GPU de consumo: no confirmado. Una RTX 4090 (24 GB) debería poder alojar el encoder en precisión reducida, pero no hay cifras oficiales.
- Opciones de despliegue: el repo no documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). La integración se realiza cargando el encoder de Meta desde el repositorio `facebookresearch/vjepa2` y copiando los safetensors en los parámetros entrenables correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros readouts o encoders bajo el mismo protocolo, por lo que no es posible establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado el encoder V-JEPA 2.1 ViT-g/16 (1B, 384 px) de Meta y construir el lector de evaluación extendido correspondiente.
- Rendimiento bajo en términos absolutos (12,42 y 11,32 mask AP): estos readouts son líneas base de evaluación, no detectores listos para producción.
- Solo se publican parámetros de semilla 0; no hay variabilidad entre semillas documentada en el repo.
- La comprobación de exportación se limita a tres ejemplos por cabeza y no reejecuta la puntuación completa del benchmark.
- Licencia MIT restringida a los readouts y la documentación del equipo; los términos del modelo base de Meta y del dataset LVIS son independientes y deben revisarse por separado.
- Riesgo de alucinación y sesgos: no aplica en el sentido de modelos de lenguaje, pero el modelo hereda los sesgos del dataset LVIS y del encoder base, no evaluados en esta ficha.
- Sin soporte de idioma, contexto textual ni herramientas: cualquier uso que requiera texto, agentes o function calling queda fuera de su alcance.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-lvis-v1-probes
- Proyecto y código: https://gatheluck.github.io/VisionModelBaselines/
- Checkpoints preentrenados de V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Pesos LP: `weights/lp-seed-0.safetensors` (dentro del repo)
- Pesos AP: `weights/ap-seed-0.safetensors` (dentro del repo)
- Configuración de tarea: `task_config.json` (dentro del repo)
- Licencia: `LICENSE` (dentro del repo)
- Atribuciones y fuentes: `NOTICE` (dentro del repo)
