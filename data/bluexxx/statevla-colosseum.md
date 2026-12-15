# Bluexxx/StateVLA-COLOSSEUM

## Resumen

StateVLA-COLOSSEUM es un checkpoint de un modelo visión-lenguaje-acción (VLA) para manipulación robótica, desarrollado por Wenhao Li y colaboradores (repositorio GitHub `peacelwh/StateVLA`, publicado en Hugging Face bajo la cuenta `Bluexxx`). Parte de PaliGemma-3B (`google/paligemma-3b-pt-224`) inicializado a su vez desde BridgeVLA, y añade módulos de estado 3D persistente que elevan observaciones RGB-D calibradas a un espacio 3D geométrico, con tokens de tarea invariantes a la cámara y un campo geométrico SE(3)-equivariante.

El checkpoint corresponde al entrenamiento final sobre COLOSSEUM (20 tareas, 20.000 pasos de optimizador) y se acompaña de la configuración y los resultados por tarea. El trabajo se presenta como artículo de AAAI 2027. Su relevancia radica en que aborda la generalización geométrica ante perturbaciones de color, textura, tamaño, iluminación, fondo y pose de cámara, un problema central en VLA de manipulación.

El modelo tiene aproximadamente 3.000 millones de parámetros (heredados de PaliGemma-3B) y el repositorio ocupa 9,3 GB, correspondiente al checkpoint `statevla_colosseum.pt` de 9,27 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre PaliGemma-3B (SigLIP congelado + backbone de lenguaje), con módulos de estado 3D persistente, campo geométrico SE(3)-equivariante y decodificador de acciones coarse-to-fine sobre rejilla 16×16×16 |
| Parametros totales | ~3.000 millones (heredados de PaliGemma-3B; no se desglosa el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la evaluación oficial usa inferencia FP32) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (checkpoint con pesos PaliGemma ajustados); código bajo Apache License 2.0 |
| Formato de pesos | PyTorch (`statevla_colosseum.pt`); requiere además pesos originales de PaliGemma y BridgeVLA para parámetros congelados |

## Arquitectura y entrenamiento

StateVLA se construye sobre PaliGemma-3B, inicializado desde BridgeVLA, y utiliza la cabeza de heatmap de BridgeVLA como característica de soporte adicional. La innovación principal es un estado 3D persistente: las observaciones RGB-D calibradas se elevan a una representación 3D, se añaden tokens de tarea invariantes a la cámara y un campo geométrico SE(3)-equivariante guía un decodificador de acción puntual coarse-to-fine. El decodificador puntúa una rejilla de trabajo de 16×16×16 y refina la pose con geometría local; si la predicción repite la pose y el estado actual del gripper, busca el waypoint válido de mayor puntuación a al menos 12 cm del gripper.

En el entrenamiento, SigLIP y los embeddings de tokens permanecen congelados. Se usa AdamW con learning rate máximo de 8e-5 para el backbone y 2e-4 para los módulos de estado, 500 pasos de warm-up seguidos de decaimiento coseno, y batch global de 160. La ejecución de COLOSSEUM emplea 20.000 pasos de optimizador sobre 20 tareas. El ablation del diseño (Tabla 4 del artículo) muestra mejoras progresivas al añadir estado 3D persistente, factorización de estado, campo SE(3)-equivariante y decodificación coarse-to-fine.

## Capacidades

- Manipulación robótica guiada por visión y lenguaje en tareas de COLOSSEUM y RLBench.
- Razonamiento geométrico 3D a partir de observaciones RGB-D calibradas.
- Robustez ante perturbaciones de color, textura, tamaño, iluminación, fondo, distractor y pose de cámara.
- Decodificación de acciones sobre rejilla 3D con refinamiento local y estrategia de escape cuando se repite la pose del gripper.
- Integración con el pipeline de evaluación de COLOSSEUM (recompensas por par tarea-condición).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible (la visión se limita a la entrada RGB-D calibrada del pipeline robótico).

## Casos de uso

- Evaluación de referencia en COLOSSEUM: ejecutar el checkpoint con los episodios de evaluación oficiales y el script `scripts/eval_colosseum.sh` para reproducir el 71,0% de éxito medio y el ranking medio de 1,07 sobre las 14 condiciones.
- Investigación en generalización geométrica: usar el modelo como línea base para estudiar cómo afectan perturbaciones de cámara, iluminación o textura al éxito de manipulación, gracias a la tabla por condición publicada.
- Manipulación en entornos con cambios de apariencia: el estado 3D persistente y el campo SE(3)-equivariante están diseñados para mantener el rendimiento cuando cambian colores, texturas o fondos, con tasas de éxito entre 63,4% y 78,0% en las condiciones de COLOSSEUM.
- Desarrollo de VLA con estado 3D: servir como punto de partida para fine-tuning en nuevas tareas de manipulación, ya que la configuración de entrenamiento y el checkpoint están publicados.
- Benchmarking de decodificadores de acción: comparar estrategias de decodificación coarse-to-fine o de escape de pose repetida contra el decodificador de referencia sobre la rejilla 16×16×16.
- Reproducción académica: validar los resultados del artículo AAAI 2027 con el checkpoint y los datos de evaluación enlazados, incluyendo el hash SHA-256 del fichero de pesos.

## Benchmarks y rendimiento

Resultados de COLOSSEUM (Tabla 3 del artículo), tasa de éxito en porcentaje por condición:

| Condicion | Tareas aplicables | SR (%) |
|---|---:|---:|
| All Perturbations | 20 | 42,6 |
| MO-COLOR | 20 | 75,4 |
| RO-COLOR | 13 | 70,2 |
| MO-TEXTURE | 10 | 72,4 |
| RO-TEXTURE | 7 | 63,4 |
| MO-SIZE | 17 | 73,2 |
| RO-SIZE | 8 | 67,5 |
| Light Color | 20 | 75,0 |
| Table Color | 20 | 76,0 |
| Table Texture | 20 | 75,6 |
| Distractor | 20 | 72,2 |
| Background Texture | 20 | 78,0 |
| RLBench | 20 | 77,6 |
| Camera Pose | 20 | 75,0 |
| Media de 14 condiciones | | 71,0 |

Ranking medio reportado: 1,07.

Ablation del diseño (Tabla 4 del artículo), tasa de éxito (%) en tres benchmarks:

| Variante | RLBench | COLO-Cam | GemBench |
|---|---:|---:|---:|
| Rendering-only | 86,2 | 71,8 | 50,0 |
| + Persistent 3D State (Entangled) | 87,0 | 72,6 | 50,6 |
| + State Factorization | 87,6 | 74,2 | 51,0 |
| + SE(3)-Equivariant Field | 88,8 | 74,6 | 51,9 |
| Full StateVLA | 89,3 | 75,0 | 52,1 |

No se han publicado en la información disponible resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otros VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 9,27 GB y la evaluación oficial usa FP32, lo que implica requisitos de memoria superiores al tamaño del fichero (más los pesos congelados de PaliGemma y BridgeVLA).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de modelo (~3B) y precisión FP32, se requiere una GPU de gama alta con memoria suficiente para pesos y activaciones.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: scripts de evaluación del repositorio StateVLA (`scripts/eval_colosseum.sh`), con variables `BRIDGEVLA_ROOT` y `COLOSSEUM_EVAL_DATA`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateVLA-COLOSSEUM | ~3B (PaliGemma-3B) | no disponible | 71,0% SR medio COLOSSEUM; 89,3% RLBench; 52,1% GemBench | Gemma Terms of Use (pesos), Apache 2.0 (código) | HF `Bluexxx/StateVLA-COLOSSEUM` |
| BridgeVLA | no disponible | no disponible | no disponible en la información | no disponible | HF `LPY/BridgeVLA` (datasets) |
| PaliGemma-3B-pt-224 | ~3B | no disponible | no disponible | Gemma Terms of Use | HF `google/paligemma-3b-pt-224` |

BridgeVLA y PaliGemma-3B son los modelos base declarados; no se dispone de sus métricas en COLOSSEUM en la información proporcionada para una comparación numérica directa. Otros VLA comparables: no disponible.

## Limitaciones y advertencias

- El rendimiento cae de forma marcada en la condición agregada "All Perturbations" (42,6%) frente a las condiciones individuales (63,4%–78,0%), lo que indica degradación cuando se combinan perturbaciones.
- El checkpoint solo almacena tensores entrenables y la configuración; cargarlo exige los pesos originales de PaliGemma y BridgeVLA para los parámetros congelados, lo que añade dependencias externas y requisitos de almacenamiento.
- La evaluación oficial usa FP32; no se documentan cuantizaciones ni su impacto en el rendimiento.
- El modelo está especializado en manipulación robótica con observaciones RGB-D calibradas; no se documentan capacidades de lenguaje general, tool calling ni agentes.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingüe.
- Licencia Gemma Terms of Use para el checkpoint: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en un VLA el riesgo se traslada a predicciones de acción erróneas, mitigado parcialmente por la búsqueda de waypoints válidos a al menos 12 cm.
- La evaluación se reporta sobre 25 episodios por par tarea-condición aplicable, una muestra reducida que conviene tener en cuenta al interpretar las tasas de éxito.
- El artículo está fechado en AAAI 2027 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigación reciente sin validación externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Bluexxx/StateVLA-COLOSSEUM
- Dataset de entrenamiento: https://huggingface.co/datasets/Bluexxx/StateVLA-COLOSSEUM-data
- Implementación en GitHub: https://github.com/peacelwh/StateVLA
- Instrucciones de instalación y entrenamiento: https://github.com/peacelwh/StateVLA#installation
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Pesos BridgeVLA: https://huggingface.co/datasets/LPY/BridgeVLA
- Episodios de evaluación COLOSSEUM: https://huggingface.co/datasets/LPY/BridgeVLA_COLOSSEUM_EVAL_DATA
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
