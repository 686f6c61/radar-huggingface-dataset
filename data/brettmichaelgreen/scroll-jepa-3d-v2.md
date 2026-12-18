# brettmichaelgreen/scroll-jepa-3d-v2

## Resumen

Scroll-JEPA-3D v2 es un conjunto de checkpoints de visión 3D auto-supervisada (SSL) orientados al reto Vesuvius Challenge, cuyo objetivo es la lectura virtual de los papiros carbonizados de Herculano. Lo desarrolla brettmichaelgreen y se publica bajo licencia MIT. El modelo aplica el paradigma JEPA (Joint Embedding Predictive Architecture) sobre volúmenes 3D, de modo que el backbone aprende representaciones prediciendo embeddings en el espacio latente en lugar de reconstruir vóxeles, lo que resulta adecuado para datos volumétricos de tomografía de rayos X con alta relación señal-ruido.

El repositorio contiene tres checkpoints: un backbone SSL de 29,8 M de parámetros entrenado con JEPA v2 (va_cos=0,730, 100 % de dimensiones activas, ~5 h en una H200), un modelo downstream de 29,8 M a resolución 192³ para tinta y normales de superficie (val_abs_cos=0,892, 0,2 % de falsos positivos en PHerc0800 en blanco) y un modelo POC de 10,96 M a 128³ entrenado en 18,7 minutos en una sola GPU, que supera a DinoVol_ps192 (65,4 M) en el volumen no visto PHerc0009B (0,728 frente a 0,704 ROC). El tamaño total del repo es de 0,3 GB.

Es relevante ahora porque el Vesuvius Challenge ha convertido la segmentación de tinta en volúmenes de papiro en un problema abierto de visión 3D, y este tipo de backbones SSL permiten entrenar con datos no etiquetados de las regiones no reservadas del concurso, reduciendo la dependencia de anotaciones manuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | JEPA 3D (Joint Embedding Predictive Architecture) sobre backbone convolucional/transformer 3D, no disponible el detalle exacto de capas |
| Parámetros totales | 29,8 M (checkpoints `ssl_base_ps4_v2_jepa_best.pt` y `base_ps4_v2_192_tangentslab.pt`); 10,96 M (`small_ps4_v2_128_tangentslab.pt`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; resolución de entrada 192³ o 128³ vóxeles) |
| Tipos de cuantización | no disponible; pesos en PyTorch `.pt` (float32/float16 no especificado) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`torch.load`, `weights_only=False`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma JEPA aplicado a volúmenes 3D: un encoder procesa cubos de tomografía y un predictor intenta estimar el embedding de regiones enmascaradas a partir del contexto visible, optimizando una pérdida en el espacio latente (va_cos=0,730 en el backbone SSL). El checkpoint `small_ps4_v2_128_tangentslab.pt` se entrenó en 18,7 minutos en una sola GPU a resolución 128³, lo que indica un régimen de entrenamiento muy ligero comparado con los modelos de visión 3D habituales. El checkpoint `base_ps4_v2_192_tangentslab.pt` añade una cabeza downstream que predice tinta y normales de superficie a 192³.

Los datos de entrenamiento provienen exclusivamente de las regiones inferiores 2/3 no reservadas del Vesuvius Challenge (0 violaciones de la región superior 1/3 reservada del Grand Prize), y no se usaron pesos de DinoVol en ningún checkpoint del repositorio. El número total de tokens o vóxeles de entrenamiento no está disponible en la información proporcionada. No se menciona RLHF ni DPO, al tratarse de un modelo auto-supervisado sin componente de lenguaje.

## Capacidades

- Extracción de representaciones 3D auto-supervisadas de volúmenes de tomografía de rayos X.
- Predicción downstream de tinta y normales de superficie a resolución 192³ (`base_ps4_v2_192_tangentslab.pt`).
- Segmentación de tinta en papiros carbonizados de Herculano (tarea principal del Vesuvius Challenge).
- Ensemble con DinoVol: el autor reporta una mejora de +2 a +5 puntos al combinar `base_ps4_v2_192_tangentslab.pt` con DinoVol.
- Evaluación en volúmenes no vistos (PHerc0009B) con ROC de 0,728 para el modelo pequeño frente a 0,704 de DinoVol_ps192.
- Control de falsos positivos en regiones en blanco (PHerc0800_blank=0,2 %).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión 3D puro.

## Casos de uso

- Segmentación de tinta en papiros de Herculano: usar `base_ps4_v2_192_tangentslab.pt` sobre cubos de tomografía 192³ para producir mapas de probabilidad de tinta que alimenten el pipeline principal del 3D Ink Prize (`vesuvius-3d-ink`).
- Ensemble con DinoVol en producción de segmentaciones: combinar las predicciones del modelo con DinoVol para obtener la mejora de +2 a +5 puntos reportada por el autor, útil cuando se necesita maximizar la precisión en volúmenes difíciles.
- Preentrenamiento de backbones para otras tareas volumétricas: reutilizar `ssl_base_ps4_v2_jepa_best.pt` como inicialización para tareas downstream de visión 3D (detección de estructuras, clasificación de volúmenes) con pocos datos etiquetados.
- Prototipado rápido en una sola GPU: el checkpoint `small_ps4_v2_128_tangentslab.pt` (10,96 M, 18,7 min de SSL) permite iterar sobre datasets pequeños o validar pipelines antes de escalar a 192³.
- Validación de calidad en regiones en blanco: usar el modelo para descartar falsos positivos en zonas sin tinta (0,2 % en PHerc0800_blank) antes de pasar a la lectura humana o a un OCR de papiro.
- Investigación en SSL volumétrico: emplear la implementación MIT del repositorio `scroll-jepa-3d` como referencia para experimentos de JEPA 3D en otros dominios (microscopía, imagen médica) con volúmenes de tamaño similar.
- Control de cumplimiento en competiciones: el modelo sirve como ejemplo de entrenamiento restringido a las regiones no reservadas del Vesuvius Challenge, útil para verificar que un pipeline cumple las reglas del Grand Prize.

## Benchmarks y rendimiento

| Modelo | Parámetros | Resolución | Métrica | Valor |
|---|---|---|---|---|
| `ssl_base_ps4_v2_jepa_best.pt` | 29,8 M | no disponible | va_cos (SSL) | 0,730 |
| `base_ps4_v2_192_tangentslab.pt` | 29,8 M | 192³ | val_abs_cos | 0,892 |
| `base_ps4_v2_192_tangentslab.pt` | 29,8 M | 192³ | PHerc0800_blank (falsos positivos) | 0,2 % |
| `small_ps4_v2_128_tangentslab.pt` | 10,96 M | 128³ | ROC en PHerc0009B (no visto) | 0,728 |
| DinoVol_ps192 | 65,4 M | 192³ | ROC en PHerc0009B (no visto) | 0,704 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,8 M de parámetros en float32 el peso ocupa ~119 MB, por lo que la VRAM vendrá dominada por los volúmenes de entrada (cubos 192³ o 128³) y los mapas de activación.
- GPU recomendadas: el autor reporta entrenamiento del backbone SSL en 1× H200 (~5 h) y del modelo pequeño en una sola GPU (18,7 min); no se especifica el modelo exacto para el segundo caso.
- Cabe en GPU consumer: no confirmado, pero por tamaño de parámetros (10,96 M y 29,8 M) es plausible en RTX 4090 o superior; la limitación real será la memoria para volúmenes 192³.
- Opciones de despliegue: carga directa con `torch.load` vía `huggingface_hub.hf_hub_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | ROC en PHerc0009B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scroll-JEPA-3D v2 small | 10,96 M | 128³ | 0,728 | MIT | Hugging Face (`brettmichaelgreen/scroll-jepa-3d-v2`) |
| Scroll-JEPA-3D v2 base | 29,8 M | 192³ | no disponible | MIT | Hugging Face (`brettmichaelgreen/scroll-jepa-3d-v2`) |
| DinoVol_ps192 | 65,4 M | 192³ | 0,704 | no disponible | no disponible en la información proporcionada |

El modelo pequeño de Scroll-JEPA-3D v2 supera a DinoVol_ps192 en ROC sobre el volumen no visto PHerc0009B con un 83 % menos de parámetros (10,96 M frente a 65,4 M), según los datos del autor. No se dispone de comparativas con otros backbones SSL 3D (por ejemplo, modelos basados en MAE volumétrico) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento se restringe a las regiones no reservadas del Vesuvius Challenge, lo que puede limitar la generalización a volúmenes con características distintas.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de falsos positivos de tinta; el autor reporta 0,2 % en PHerc0800_blank, no un cero absoluto.
- Limitaciones de contexto o idioma: no aplica; la limitación es de resolución de entrada (128³ o 192³) y de dominio (tomografía de papiros carbonizados).
- Restricciones de licencia: MIT permite uso comercial, pero el cumplimiento con las reglas del Vesuvius Challenge (uso exclusivo de regiones no reservadas) es una restricción del concurso, no de la licencia.
- Caveats para producción: los checkpoints se cargan con `torch.load(..., weights_only=False)`, lo que implica ejecutar código pickle del repositorio; conviene auditar el checkpoint antes de desplegarlo en entornos no confiables.
- El checkpoint `ssl_base_ps4_v2_jepa_best.pt` es un backbone SSL sin cabeza downstream; para tareas de segmentación hay que usar los checkpoints `*_tangentslab.pt` o añadir una cabeza propia.
- No se especifica el número de vóxeles de entrenamiento ni la composición exacta del dataset, lo que dificulta reproducir el entrenamiento.
- El modelo se publica como POC (proof of concept) según el propio autor; no hay garantía de rendimiento en volúmenes fuera de la distribución del Vesuvius Challenge.

## Enlaces

- Hugging Face: https://huggingface.co/brettmichaelgreen/scroll-jepa-3d-v2
- Repositorio de código independiente (MIT): https://github.com/greenbrettmichael/scroll-jepa-3d
- Pipeline principal del 3D Ink Prize: https://github.com/greenbrettmichael/vesuvius-3d-ink
