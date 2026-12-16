# mayankkeshari/vib-zscir

## Resumen

VIB-ZSCIR es un conjunto de checkpoints para recuperación de imágenes compuesta en zero-shot (ZS-CIR), tarea en la que se recupera una imagen objetivo a partir de una imagen de referencia y un texto modificador. Lo publica Mayank Keshari como material suplementario del artículo "Information, Not Geometry: A Variational Information Bottleneck for Zero-Shot Composed Image Retrieval". No es un modelo generativo: son mappers de pseudo-tokens, redes pequeñas que transforman el embedding de imagen de un CLIP ViT-L/14 congelado en un token de pseudo-palabra que el encoder de texto de CLIP compone con el modificador textual.

La aportación técnica es sustituir el mapper determinista habitual por un cuello de botella de información variacional (VIB), con el objetivo de reducir cuánta información específica de la imagen de referencia codifica el token. Cada mapper se entrenó sobre unos 4 millones de imágenes de CC12M usando solo las imágenes (sin las descripciones), sin tripletas de recuperación compuesta y sin modelos de lenguaje grandes. El repositorio contiene 26 ficheros (unos 57 MB en total) que cubren los números de test de CIRCO reportados en el artículo, e incluye el baseline determinista, barridos de beta, variantes de regularización y selecciones alternativas de checkpoint.

Es relevante porque demuestra que un ajuste de solo 57 MB sobre CLIP congelado, entrenado sin datos supervisados de la tarea, mejora el baseline determinista en CIRCO (11,78 frente a 9,19 de mAP@10 con la referencia incluida en el ranking), lo que lo convierte en una referencia sencilla y reproducible para investigar ZS-CIR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mapper de pseudo-tokens sobre CLIP ViT-L/14 congelado; variante VIB (cuello de botella de información variacional) o determinista |
| Parámetros totales | No disponible (el repositorio ocupa 0,1 GB e incluye 26 checkpoints; cada fichero contiene solo el mapper, no CLIP) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre embeddings de imagen y texto de CLIP) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el modificador textual se procesa con el encoder de texto de CLIP ViT-L/14) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) cargados con `torch.load`, con claves `mapper_type`, `mapper_state`, `config` y `logit_scale` |

## Arquitectura y entrenamiento

El sistema parte de un CLIP ViT-L/14 congelado (pesos oficiales de `openai/CLIP`). El mapper recibe el embedding de imagen de la referencia y produce un pseudo-token; el encoder de texto de CLIP lo compone con el texto modificador para generar el embedding de consulta con el que se recupera la imagen objetivo. La variante principal sustituye el mapper determinista por un VIB, que modela una distribución latente y penaliza la divergencia KL con un coeficiente beta por muestra. El checkpoint principal es `main/vib_beta0.1.pt` (beta = 0,1), con un segundo entrenamiento independiente en `main/vib_beta0.1_rerun_e02s0500.pt`.

El entrenamiento usa aproximadamente 4 millones de imágenes del dataset `pixparse/cc12m-wds`, sin utilizar sus descripciones, sin tripletas de recuperación compuesta y sin modelos de lenguaje grandes. Los checkpoints se guardan cada 500 pasos y al final de cada época. La selección de checkpoint de cada ejecución se hizo por mAP@10 en validación de CIRCO con la referencia eliminada, antes de que el artículo adoptara el protocolo con referencia incluida; el artículo conserva esos checkpoints y publica en el apéndice B las selecciones que resultarían con la regla nueva (carpeta `kept_rule_picks/`). El artículo indica que el primer epoch de entrenamiento, y la totalidad de la ejecución principal, sumaron la KL por muestra; el resto de detalles de esa nota no está disponible en la información proporcionada.

## Capacidades

- Recuperación de imágenes compuesta en zero-shot: dada una imagen de referencia y un texto modificador, genera un embedding de consulta para recuperar la imagen objetivo.
- Composición de modificadores textuales sobre la referencia mediante el encoder de texto de CLIP ViT-L/14 congelado.
- Mapper variacional (VIB) con control explícito del compromiso entre fidelidad a la referencia y capacidad de modificación mediante el coeficiente beta.
- Variantes deterministas y de regularización alternativas: pérdida de margen, ruido aditivo, restricción de norma unitaria, penalización solo sobre KL de la media y distintas políticas para la escala logit (congelada, libre o limitada a 115).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento.
- Capacidades multilingües: no disponibles; dependen del encoder de texto de CLIP ViT-L/14.

## Casos de uso

- Búsqueda visual por modificación textual: en un catálogo de imágenes, el usuario parte de una foto de referencia y añade un modificador ("con fondo de playa", "en blanco y negro") para recuperar imágenes similares; el mapper compone ambos elementos en un único embedding de consulta.
- Investigación en ZS-CIR: el repositorio ofrece 26 checkpoints con sus números de CIRCO para reproducir el artículo y comparar VIB frente a baseline determinista bajo el mismo protocolo.
- Ablación de regularizaciones: las carpetas `remedies/` y `temperature/` permiten medir el efecto de la pérdida de margen, el ruido aditivo, la norma unitaria y la política de escala logit sin reentrenar desde cero.
- Estudio del compromiso fidelidad-modificación: el barrido de beta (`beta/` y `beta_sweep_epoch0/`) permite analizar cómo varía el rendimiento entre beta = 0,1 (11,02 de mAP@10 al final del epoch 0) y beta = 1,0 (4,28).
- Prototipado de sistemas de recuperación multimodal: al ser un adaptador pequeño sobre CLIP congelado, se puede integrar en un pipeline existente de búsqueda de imágenes sin reentrenar el backbone.
- Análisis metodológico de selección de checkpoints: la carpeta `kept_rule_picks/` permite comparar el efecto de la regla de selección (referencia eliminada frente a referencia incluida) en 7 de las 13 ejecuciones seleccionadas en validación.

## Benchmarks y rendimiento

Resultados de CIRCO test mAP@10 con la referencia incluida en el ranking (protocolo del artículo):

| Checkpoint | Descripción | mAP@10 |
|---|---|---|
| `main/baseline_deterministic.pt` | Baseline determinista (beta = 0) | 9,19 |
| `main/vib_beta0.1.pt` | VIB, beta = 0,1 (modelo principal, ejecución 1) | 11,78 |
| `main/vib_beta0.1_rerun_e02s0500.pt` | VIB, beta = 0,1, ejecución 2 independiente | 11,46 |
| `beta/vib_beta0.2_e02s3000.pt` | VIB, beta = 0,2 (checkpoint seleccionado) | 11,39 |
| `beta/vib_beta0.5_resumed_e01s2500.pt` | beta = 0,5, reanudado tras el epoch 0 (no al beta declarado) | 7,85 |
| `beta/vib_beta1.0_resumed_e01s1000.pt` | beta = 1,0, reanudado tras el epoch 0 (no al beta declarado) | 6,63 |
| `beta_sweep_epoch0/baseline_beta0_e00.pt` | Baseline determinista al final del epoch 0 | 9,95 |
| `beta_sweep_epoch0/vib_beta0.1_e00.pt` | VIB, beta = 0,1, final del epoch 0 | 11,02 |
| `beta_sweep_epoch0/vib_beta0.2_e00.pt` | VIB, beta = 0,2, final del epoch 0 | 10,96 |
| `beta_sweep_epoch0/vib_beta0.5_e00.pt` | VIB, beta = 0,5, final del epoch 0 | 8,05 |
| `beta_sweep_epoch0/vib_beta1.0_e00.pt` | VIB, beta = 1,0, final del epoch 0 | 4,28 |
| `remedies/baseline_margin_e01s3500.pt` | Baseline + pérdida de margen | 10,76 |
| `remedies/baseline_noise_e00s3500.pt` | Baseline + ruido aditivo | 8,19 |
| `remedies/baseline_unitnorm_e01s2000.pt` | Baseline + restricción de norma unitaria | 8,79 |
| `remedies/baseline_klmu_only_e01s1000.pt` | Baseline + penalización solo KL de la media | 7,00 |
| `temperature/baseline_tau_frozen_e00s1500.pt` | Escala logit congelada (tau = 100) | 7,71 |
| `temperature/baseline_tau_free_e00s3500.pt` | Escala logit aprendida sin límite | 8,56 |
| `temperature/baseline_tau_capped_e00s1500.pt` | Escala logit limitada a 115 con tasa de aprendizaje rápida | 5,46 |
| `other_checkpoints/baseline_deterministic_e01.pt` | Baseline determinista al final del epoch 1 | 9,13 |
| `kept_rule_picks/baseline_deterministic_e01s1000.pt` | Baseline determinista, selección con la regla nueva | 9,75 |
| `kept_rule_picks/vib_beta0.1_e01s2000.pt` | VIB, beta = 0,1 (ejecución 1), selección con la regla nueva | 11,68 |
| `kept_rule_picks/vib_beta0.5_e00s2000.pt` | beta = 0,5 antes de reanudar, selección con la regla nueva | 9,26 |
| `kept_rule_picks/baseline_noise_e00s2000.pt` | Baseline + ruido aditivo, selección con la regla nueva | 8,26 |
| `kept_rule_picks/baseline_unitnorm_e00.pt` | Baseline + norma unitaria, selección con la regla nueva | 8,85 |
| `kept_rule_picks/baseline_tau_free_e00s1500.pt` | Escala logit libre, selección con la regla nueva | 8,47 |
| `kept_rule_picks/baseline_tau_capped_e00s1000.pt` | Escala logit limitada a 115, selección con la regla nueva | 5,61 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, otros datasets de CIR o métricas distintas de mAP@10).

## Requisitos de hardware

- VRAM estimada: no disponible para el mapper en aislamiento; el repositorio completo ocupa 0,1 GB y cada checkpoint contiene solo el mapper, no CLIP. La inferencia requiere además cargar CLIP ViT-L/14 congelado.
- GPU recomendadas: no disponibles en la información proporcionada. El artículo no reporta requisitos de hardware.
- Encaje en GPU de consumo: no disponible; depende de los requisitos de CLIP ViT-L/14, que no se detallan en la información.
- Opciones de despliegue: carga directa con `torch.load` en PyTorch; los scripts de evaluación del repositorio de código (`evaluation/eval_circo_v2.py`) reconstruyen el modelo completo con `load_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VIB-ZSCIR (mapper VIB, beta = 0,1) | Mapper de pseudo-tokens sobre CLIP ViT-L/14 congelado | No disponible (checkpoint de ~57 MB en total para 26 ficheros) | No aplica | CIRCO test mAP@10: 11,78 (referencia incluida) | MIT | Hugging Face y GitHub |
| Baseline determinista del mismo repositorio | Mapper determinista sobre CLIP ViT-L/14 congelado | No disponible | No aplica | CIRCO test mAP@10: 9,19 | MIT | Hugging Face y GitHub |
| Otros métodos de ZS-CIR | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de modelos externos comparables (por ejemplo, otros métodos de ZS-CIR sobre CLIP) para completar la comparativa.

## Limitaciones y advertencias

- El repositorio contiene solo los mappers: es imprescindible descargar los pesos oficiales de CLIP ViT-L/14 de `openai/CLIP` para reconstruir el modelo.
- Los checkpoints de `beta/` etiquetados como "resumed" no se entrenaron al beta declarado tras reanudar, por lo que sus números (7,85 y 6,63) no son comparables directamente con los del barrido de beta.
- La selección de checkpoint se hizo con un protocolo (referencia eliminada) distinto del adoptado en el artículo (referencia incluida); con la regla nueva, 7 de las 13 ejecuciones seleccionadas en validación elegirían otro checkpoint.
- El artículo indica que el primer epoch y la ejecución principal sumaron la KL por muestra, lo que afecta a la interpretación de los valores de beta.
- Los mappers se entrenaron con imágenes de CC12M sin usar sus descripciones, sin tripletas de recuperación compuesta y sin modelos de lenguaje grandes; el rendimiento fuera de ese régimen de entrenamiento no está documentado.
- No hay información sobre sesgos, riesgo de alucinación (no es un modelo generativo), cobertura de idiomas ni comportamiento en dominios distintos de CIRCO.
- La licencia MIT permite uso comercial, pero el uso de CLIP ViT-L/14 está sujeto a las condiciones de su licencia original, que no se detallan en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mayankkeshari/vib-zscir
- Código: https://github.com/mk-44/vib-zscir
- CLIP oficial: `openai/CLIP` (pesos de ViT-L/14 referenciados en la model card)
- Dataset: `pixparse/cc12m-wds`
