# claroche1/sparse-nsnet2-checkpoints

## Resumen

`claroche1/sparse-nsnet2-checkpoints` es una coleccion de checkpoints de NSNet2, una red neuronal recurrente disenada para mejora y denoising de voz, en la que las capas fully-connected (FC) y las proyecciones de las GRU se sustituyen por factorizaciones estructuradas: densa, Butterfly, block-diagonal y Monarch de dos factores. El objetivo es reducir drasticamente el numero de parametros manteniendo la calidad perceptual medida con PESQ sobre el conjunto de test de VoiceBank-DEMAND-16k (824 enunciados).

El modelo lo publica el usuario `claroche1` como parte del barrido de compresion del proyecto `eco8-neaixt`. La contribucion principal no es solo la compresion sino la evidencia empirica de que la conectividad entre bloques, y no la capacidad bruta, determina la calidad: las variantes block-diagonal colapsan al estrechar los bloques, mientras que las variantes Monarch (block-diagonal x permutacion x block-diagonal) mantienen el rendimiento y son practicamente loss-free en int8. La variante `monarch_40` alcanza paridad con el baseline denso usando 24 veces menos parametros (0.117 M frente a 2.78 M).

Es relevante ahora porque demuestra que la cuantizacion int8 de matrices estructuradas puede ser realmente sin perdida si se preserva la estructura en el grafo ONNX (mediante Einsum con un cuantizador QDQ especifico), un detalle que el autor documenta que estaba roto en versiones anteriores del export.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSNet2 (red recurrente con capas FC y GRU) con factorizaciones estructuradas: densa, Butterfly, block-diagonal y Monarch de dos factores |
| Parametros totales | Entre 0.077 M y 3.64 M segun variante (p. ej. `monarch_40` 0.117 M, `wide_monarch` 3.64 M, baseline denso 2.78 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio por tramas, no de texto) |
| Tipos de cuantizacion | FP32 e int8 (ONNX estatico con QDQ, incluyendo Einsum) |
| Idiomas soportados | Ingles (dataset de entrenamiento en ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX (repo de 0.5 GB) |

## Arquitectura y entrenamiento

NSNet2 es una arquitectura de mejora de voz que opera sobre espectrogramas con `n_fft` de 512, combinando capas fully-connected y capas GRU para modelar la mascara espectral. En esta coleccion, las proyecciones FC y las de las GRU se sustituyen por factorizaciones estructuradas: Butterfly, block-diagonal (una matriz block-diagonal por proyeccion, sin mezcla entre bloques) y Monarch de dos factores (block-diagonal x permutacion x block-diagonal, con mezcla completa entre canales). El barrido varia el numero de bloques (`nblocks` de 5 a 40) manteniendo fija la arquitectura `*_8` (hidden 400, fc 600).

El entrenamiento se realizo sobre VoiceBank-DEMAND-16k con batch 256, evaluando PESQ sobre el split de test completo de 824 enunciados. No se documentan en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplica a un modelo de audio). La innovacion tecnica destacable es el export ONNX que preserva la estructura: cada matmul block-diagonal o Monarch se traduce a un `Einsum`, y el autor corrige que onnxruntime no trae handler QDQ para `Einsum`, por lo que las versiones int8 anteriores dejaban los pesos estructurados en FP32; los ficheros actuales se han re-cuantizado con los pesos estructurados genuinamente en int8.

## Capacidades

- Mejora de voz (speech enhancement) y denoising sobre audio de entrada en ingles.
- Modelado de mascara espectral con `n_fft` 512.
- Variantes con distinto compromiso de parametros y calidad (desde 0.077 M hasta 3.64 M).
- Export a ONNX con cuantizacion int8 estatica que preserva la estructura de las matrices.
- Evaluacion reproducible con PESQ sobre VoiceBank-DEMAND-16k.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agentes.

## Casos de uso

- Denoising en tiempo real en dispositivos con recursos limitados: `monarch_40` (0.117 M de parametros) ofrece paridad con el baseline denso de 2.78 M, por lo que es adecuado para auriculares, moviles o DSPs embebidos donde el presupuesto de memoria y computo es critico.
- Preprocesado de voz para ASR: aplicar el modelo como etapa previa a un sistema de reconocimiento de voz para reducir ruido de fondo en grabaciones de VoiceBank-DEMAND o similares, mejorando la relacion senal-ruido antes de la transcripcion.
- Pipelines de telefonia y VoIP: la variante int8 sin perdida permite desplegar en servidores de bajo coste con ONNX Runtime, manteniendo PESQ practicamente identico al FP32.
- Investigacion en compresion de modelos: los checkpoints con barrido de `nblocks` (5 a 40) sirven como banco de pruebas para estudiar el efecto de la conectividad frente a la capacidad en redes estructuradas.
- Integracion en aplicaciones de accesibilidad: mejora de audio para personas con dificultades auditivas en entornos ruidosos, usando la variante `wide_monarch` (3.64 M) cuando prima la calidad maxima (PESQ 2.881).
- Evaluacion de cuantizacion estructurada: los ficheros int8 con Einsum QDQ permiten validar en produccion que la cuantizacion de matrices block-diagonal y Monarch no degrada la calidad, algo relevante para equipos que exportan modelos estructurados a ONNX.

## Benchmarks y rendimiento

Resultados de PESQ sobre el split de test de 824 enunciados de VoiceBank-DEMAND-16k (int8 con pesos estructurados genuinamente cuantizados):

| Run | Parametros | FP32 PESQ | int8 PESQ | Delta (FP32 a int8) |
|---|---:|---:|---:|---:|
| `wide_monarch` | 3.64 M | 2.881 | 2.884 | -0.003 |
| `monarch_8` | 0.55 M | 2.861 | 2.856 | +0.005 |
| `monarch_fc` | 2.38 M | 2.843 | 2.831 | +0.012 |
| `monarch_full` | 1.10 M | 2.838 | 2.846 | -0.009 |
| Baseline denso | 2.78 M | 2.845 | 2.834 | +0.012 |

Barrido de `nblocks` (arquitectura `*_8`, hidden 400, fc 600):

| nblocks | blockdiag params | FP32 | int8 | Delta int8 | monarch params | FP32 | int8 | Delta int8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.563 M | 2.826 | 2.793 | +0.033 | 0.880 M | 2.852 | 2.858 | -0.007 |
| 8 | 0.355 M | 2.832 | 2.825 | +0.007 | 0.553 M | 2.861 | 2.856 | +0.005 |
| 10 | 0.285 M | 2.772 | 2.744 | +0.028 | 0.443 M | 2.849 | 2.842 | +0.007 |
| 20 | 0.146 M | 2.719 | 2.627 | +0.092 | 0.225 M | 2.849 | 2.854 | -0.005 |
| 40 | 0.077 M | 2.608 | 2.455 | +0.153 | 0.117 M | 2.837 | 2.837 | 0.000 |

Controles densos con igual numero de parametros:

| Parametros | blockdiagonal | denso | Monarch | denso menos Monarch |
|---:|---:|---:|---:|---:|
| 0.88 M | - | 2.806 | 2.852 | -0.046 |
| 0.55 M | 2.826 | 2.840 | 2.861 | -0.021 |
| 0.44 M | - | 2.815 | 2.849 | -0.034 |
| 0.23 M | 2.719 | 2.784 | 2.849 | -0.065 |
| 0.12 M | - | 2.751 | 2.837 | -0.086 |
| 0.08 M | 2.608 | 2.749 | - | - |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo mas grande es de 3.64 M de parametros (del orden de decenas de MB en FP32 y menos en int8), y la variante recomendada `monarch_40` es de 0.117 M.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; tambien es viable en CPU dado el tamano. No se publican requisitos especificos de GPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en hardware embebido.
- Opciones de despliegue: PyTorch y ONNX Runtime (con cuantizacion int8 estatica QDQ); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PESQ (VoiceBank-DEMAND) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `monarch_40` (este repo) | 0.117 M | No aplica | 2.837 FP32 / 2.837 int8 | MIT | Hugging Face |
| `wide_monarch` (este repo) | 3.64 M | No aplica | 2.881 FP32 / 2.884 int8 | MIT | Hugging Face |
| Baseline denso NSNet2 | 2.78 M | No aplica | 2.845 FP32 / 2.834 int8 | MIT | Incluido en el barrido |
| NSNet2 original (Microsoft) | No disponible | No aplica | No disponible | No disponible | Referencia externa |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio repositorio y al baseline denso.

## Limitaciones y advertencias

- Entrenado solo en ingles y sobre VoiceBank-DEMAND-16k; el rendimiento fuera de esa distribucion de ruido y locutores no esta garantizado.
- Riesgo de sobreajuste al dominio del dataset; no se documentan pruebas en otros corpus.
- Las variantes block-diagonal pierden calidad de forma pronunciada al aumentar `nblocks` (hasta 0.218 PESQ en FP32 y 0.338 en int8 de 5 a 40 bloques), por lo que no son recomendables con muchos bloques.
- La nomenclatura cambio: los antiguos `monarch_*` eran en realidad block-diagonal y se renombraron a `blockdiag_*`; si se fijo un nombre antiguo, ahora se obtiene un modelo distinto.
- Los ficheros int8 anteriores no cuantizaban los pesos estructurados (los dejaban en FP32 por falta de handler QDQ para Einsum); hay que usar los ficheros re-cuantizados.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte.
- No se publican datos de latencia, throughput ni requisitos de hardware especificos.

## Enlaces

- Hugging Face: https://huggingface.co/claroche1/sparse-nsnet2-checkpoints
- Repositorio del proyecto: https://github.com/LarocheC/eco8-neaixt
- Dataset VoiceBank-DEMAND-16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
- Paper Butterfly: https://arxiv.org/abs/1903.05895
- Paper Monarch: https://arxiv.org/abs/2204.00595
