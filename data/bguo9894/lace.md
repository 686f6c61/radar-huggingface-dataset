# bguo9894/LACE

## Resumen

LACE (Lattice-Aware Evidence Fusion) es un conjunto de 29 checkpoints preentrenados en PyTorch para la fusión de imágenes visible-infrarrojo en escenarios con cámara de eventos, publicado como material reproducible de la ponencia "Lattice-Aware Evidence Fusion for Robust Event-Based Visible-Infrared Perception" (AAAI 2027 Camera-Ready). Lo desarrollan Bingrui Guo, Hanwen Liang, Wenxuan Liu, Zhaofei Yu y Tiejun Huang, con afiliaciones a la Universidad de Pekín y la Universidad de Tecnología de Wuhan.

No es un modelo de lenguaje generativo, sino un pipeline de percepción multimodal en tres etapas: reconstrucción evento-a-escala de grises (Stage 1, FlowNet congelado), desenfoque guiado por eventos sobre infrarrojo (Stage 2, Full_deblur_model congelado en bf16) y fusión final (Stage 3), donde LACE introduce una fusión calibrada por retícula con ramas Soft Meet y Soft Join, regulación de retícula activa y puertas espaciales de fiabilidad. El repositorio incluye además controles emparejados en parámetros (concat-conv, spatial gating, attention) y ablaciones, todos entrenados con 3 semillas sobre un split sin fuga de 25 secuencias de entrenamiento, 4 de desarrollo y 12 de holdout derivadas de KAIST.

Su relevancia radica en que proporciona pesos verificables (SHA256SUMS) y resultados de holdout reproducibles sobre 4.863 fotogramas, lo que permite evaluar de forma rigurosa la contribución de cada componente de la arquitectura de fusión en percepción visible-infrarrojo asistida por eventos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de fusión multimodal en 3 etapas: FlowNet (reconstrucción evento-a-gris), Full_deblur_model (desenfoque IR guiado por eventos) y Full_lattice_calibrated_fusion_model (fusión LACE con retícula calibrada, ramas Soft Meet/Soft Join y puertas espaciales) |
| Parametros totales | No disponible (29 checkpoints; el tamaño del repo es de 3,3 GB, no se detalla el recuento de parámetros por checkpoint) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (Stage 2 se distribuye en bf16; Stage 3 entrenado en FP32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pth), con archivo SHA256SUMS para verificación |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas encadenadas. La Stage 1 emplea un FlowNet congelado para la reconstrucción evento-a-escala de grises (epoch 83, entrenado sobre 25 secuencias de entrenamiento). La Stage 2 usa un Full_deblur_model congelado para el desenfoque guiado por eventos sobre la imagen infrarroja (epoch 240, `model_best.pth`, precisión bf16, semilla 123). Sobre ese par upstream congelado se entrenan los modelos de Stage 3, entre ellos el propuesto LACE (`Full_lattice_calibrated_fusion_model`), que incorpora una fusión calibrada por retícula con ramas Soft Meet y Soft Join, regularización activa de retícula y puertas espaciales de fiabilidad (con parámetro R, donde R=1 desactiva las puertas).

Todos los modelos de Stage 3 se entrenaron de forma independiente desde cero durante 80 épocas en FP32 con batch size 1, bajo el mismo par upstream congelado y un split sin fuga de 25 secuencias de entrenamiento, 4 de desarrollo y 12 de holdout derivadas de KAIST-EVIF. Se publican tres semillas (0, 1 y 2) por variante, además de controles emparejados en parámetros (Concat-conv, Spatial gating, Reliability-weighted attention) y ablaciones (sin regularización de retícula, sin puertas de fiabilidad, sin rama Soft Meet, sin rama Soft Join). No se detalla en la información disponible el número de tokens ni la composición completa del dataset de entrenamiento más allá de las secuencias KAIST-EVIF citadas.

## Capacidades

- Fusión de imágenes visible e infrarrojo en un único mapa fusionado para percepción multimodal.
- Procesamiento de datos de cámara de eventos: reconstrucción evento-a-gris (Stage 1) y desenfoque guiado por eventos sobre infrarrojo (Stage 2).
- Fusión calibrada por retícula con estimación de fiabilidad espacial mediante puertas (spatial gates) y ramas de combinación Soft Meet y Soft Join.
- Evaluación reproducible con métricas de fusión de imagen: CE (cross-entropy), EN (entropía), MI (información mutua), AG (gradiente medio), SSIM y Q_CB.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe; es un modelo exclusivamente de visión por computador.
- No se documentan capacidades de visión-lenguaje ni modo de razonamiento (thinking).

## Casos de uso

- Fusión visible-infrarrojo en condiciones de baja iluminación: el pipeline combina la imagen visible con la infrarroja y aprovecha la información de la cámara de eventos para producir una representación fusionada robusta en escenas nocturnas, donde la imagen visible pierde detalle.
- Percepción en escenarios con movimiento rápido y desenfoque: la Stage 2 (Full_deblur_model) aplica desenfoque guiado por eventos sobre la imagen infrarroja, lo que resulta adecuado para plataformas móviles o robóticas con motion blur.
- Investigación en fusión de imágenes con datos de eventos: los 29 checkpoints, incluidos controles y ablaciones con 3 semillas, permiten reproducir y comparar variantes de arquitectura de fusión bajo el mismo protocolo de entrenamiento.
- Sistemas de vigilancia y monitorización nocturna: la fusión visible-infrarrojo con eventos mejora la percepción en entornos con poca luz y movimiento, un escenario típico de cámaras de seguridad.
- Robótica y vehículos autónomos en condiciones adversas: la combinación de infrarrojo, visible y eventos proporciona información complementaria para la detección de obstáculos cuando la iluminación es pobre o hay desenfoque por movimiento.
- Validación de metodologías de fusión: los controles emparejados en parámetros (concat-conv, spatial gating, attention) y las ablaciones permiten aislar la contribución de cada componente de LACE en un estudio comparativo controlado.
- Benchmarking reproducible de percepción multimodal: el protocolo con split sin fuga (25/4/12 secuencias KAIST-EVIF) y métricas CE, EN, MI, AG, SSIM y Q_CB sirve como referencia para evaluar nuevos métodos de fusión.

## Benchmarks y rendimiento

Resultados de holdout en el epoch 80 (media ± desviación estándar de 3 semillas, 4.863 fotogramas, condición Clean):

| Condición | Método | CE ↓ | EN ↑ | MI ↑ | AG ↑ | SSIM ↑ | Q_CB ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| Clean | EVIF | 3,4730 ± 0,0460 | 7,2443 ± 0,0075 | 1,8403 ± 0,0016 | 2,8966 ± 0,0190 | 1,0670 ± 0,0052 | 0,3720 ± 0,0024 |
| Clean | LACE | 3,3828 ± 0,0944 | 7,2443 ± 0,0019 | 1,8451 ± 0,0232 | 2,8843 ± 0,0219 | 1,0685 ± 0,0089 | 0,3747 ± 0,0016 |

LACE mejora a EVIF en CE (menor es mejor), MI, SSIM y Q_CB, empata en EN y obtiene un valor ligeramente inferior en AG. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 3,3 GB en disco, pero el consumo en GPU depende del checkpoint cargado y del tamaño de entrada.
- GPU recomendadas: no disponible; el script de verificación `tests/gpu_preflight_check.py` admite `--device cuda`, lo que indica soporte para GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: no disponible; no se especifica el mínimo de VRAM ni modelos concretos (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: ejecución nativa en PyTorch mediante el repositorio de código; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LACE | Fusión visible-infrarrojo con eventos (3 etapas) | No disponible | No aplica | CE 3,3828; MI 1,8451; SSIM 1,0685; Q_CB 0,3747 (holdout, 3 semillas) | MIT | Pesos en Hugging Face y código en GitHub |
| EVIF | Fusión visible-infrarrojo con eventos (baseline) | No disponible | No aplica | CE 3,4730; MI 1,8403; SSIM 1,0670; Q_CB 0,3720 (holdout, 3 semillas) | No disponible | Incluido como baseline en el mismo repositorio |
| Controles emparejados (concat-conv, spatial gating, attention) | Variantes de fusión con igual número de parámetros | Emparejados con LACE | No aplica | No disponible en la información proporcionada | MIT (según el repositorio) | Incluidos en el mismo repositorio |

No se dispone de datos de otros modelos externos de fusión visible-infrarrojo con eventos para una comparativa más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento se limita a secuencias derivadas de KAIST-EVIF, lo que puede introducir sesgo de dominio hacia ese tipo de escenas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la fusión puede producir artefactos o información no fiel a las modalidades de entrada; no se cuantifica este riesgo.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); las limitaciones relevantes son de dominio de datos (escenas KAIST-EVIF) y de resolución de entrada, no detalladas.
- Restricciones de licencia: los pesos y el código original de LACE se publican bajo licencia MIT, pero el repositorio incluye avisos de terceros (EVIF, E2VID, EFNet, SeAFusion, PerceptualSimilarity, VIFB y KAIST) cuyas condiciones deben revisarse en `THIRD_PARTY_NOTICES.md`.
- Los datasets crudos KAIST-EVIF HDF5 (~392 GB) no se redistribuyen; deben obtenerse por separado según las instrucciones del repositorio, lo que condiciona la reproducibilidad completa.
- Los resultados de holdout se limitan a la condición Clean en la información disponible; no se reportan resultados en condiciones degradadas.
- En AG (gradiente medio), LACE obtiene un valor ligeramente inferior a EVIF (2,8843 frente a 2,8966), por lo que la mejora no es uniforme en todas las métricas.
- El número de descargas es 0 y el modelo es muy reciente (creado en diciembre de 2026), por lo que no existe validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bguo9894/LACE
- Repositorio de código: https://github.com/bguo9894/LACE
- Script de descarga y verificación de checkpoints: `scripts/download_checkpoints.py` (en el repositorio)
- Script de comprobación previa en GPU: `tests/gpu_preflight_check.py` (en el repositorio)
- Instrucciones de adquisición del dataset KAIST-EVIF: `data/README.md` (en el repositorio)
- Avisos de terceros: `THIRD_PARTY_NOTICES.md` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
