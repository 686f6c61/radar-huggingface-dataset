# kevin-nd/hrnet_w48-ms_in1k_sn-calibration-2023

## Resumen

`kevin-nd/hrnet_w48-ms_in1k_sn-calibration-2023` es un modelo de vision por computador para deteccion de puntos clave (keypoint detection), afinado sobre el conjunto de datos SoccerNet/SN-Calibration-2023. El autor, kevin-nd, parte del backbone HRNet-W48 preentrenado de la libreria timm (`timm/hrnet_w48.ms_in1k`) y lo especializa en la prediccion de 26 puntos clave sobre imagenes de 960x540 píxeles, con salida a stride 4 y una cabeza de 256 canales.

El modelo resuelve el problema de localizacion precisa de puntos de referencia en escenas de futbol, en el marco de la tarea de calibracion de camaras de SoccerNet. Con 67,7 millones de parametros y un repositorio de 0,3 GB en formato safetensors, es lo bastante compacto para inferencia en GPU de consumo y despliegue con frameworks de vision estandar.

Es relevante ahora por su publicacion reciente (31 de diciembre de 2026) y porque demuestra un flujo completo de entrenamiento reproducible con PyTorch Lightning, TorchMetrics, precision bf16 mixta, EMA y compilacion del modelo, con resultados verificables declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W48 (`hrnet_w48.ms_in1k` de timm) con cabeza de keypoint de 256 canales y output stride 4 |
| Parametros totales | 67.712.219 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 960x540 px, pad multiple 32) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | Ingles (etiqueta de la model card; la tarea es visual, no linguistica) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch; repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea como backbone HRNet-W48, una red convolucional de alta resolucion que mantiene ramas paralelas a distintas resoluciones y las fusiona de forma repetida, lo que preserva informacion espacial fina sin depender de una recuperacion posterior de resolucion. Sobre ese backbone se anade una cabeza de deteccion de keypoints con 256 canales de salida a stride 4, que predice 26 puntos clave mediante mapas de calor con sigma 3,0, probabilidad de fondo activada y umbral de confianza 0,1. El campo receptivo efectivo (ERF) se reporta a cuatro strides: area90 de 0,4021 a stride 4 y 0,4852 a stride 32.

El entrenamiento se realizo con PyTorch Lightning y TorchMetrics sobre SoccerNet/SN-Calibration-2023 durante 50 epocas como maximo, con parada temprana (paciencia 8) y reduccion de LR por meseta (factor 0,5, paciencia 8). Se uso el optimizador AdamW con weight decay 0,01, scheduler coseno, LR inicial y base de 3e-4 con minimo 1e-6, multiplicador de LR del backbone de 0,1, warmup del 5 por ciento, recorte de gradiente de 1,0, precision bf16 mixta, EMA con decaimiento 0,999 y compilacion del modelo (`use_compile`). El tamano de lote fue 8 con 4 workers de carga de datos y ponderacion positiva (`pos_weight`) de 5,0. No se documentan el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO, algo que no aplica a un modelo de vision supervisado.

## Capacidades

- Deteccion de 26 puntos clave por imagen a partir de entradas RGB de 960x540 píxeles (con relleno a multiplo de 32).
- Localizacion de puntos de referencia en escenas de futbol, orientada a la calibracion de camaras de transmision.
- Generacion de mapas de calor de keypoints con sigma 3,0 y estimacion de probabilidad de fondo.
- Umbralizado configurable de detecciones (confianza 0,1 y distancia 5,0) para filtrar puntos clave.
- Inferencia en precision bf16 mixta optimizada para GPU modernas.
- Capacidad multilingue: no disponible (modelo puramente visual; solo etiqueta de idioma ingles).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Calibracion de camaras en retransmisiones de futbol: el modelo predice los puntos clave del campo y la linea de juego en cada fotograma, que despues alimentan el calculo de la homografia y la estimacion de la pose de camara.
- Analisis tactico automatizado: al detectar campos y lineas de referencia en imagenes de partido, permite georreferenciar el video y proyectar posiciones de jugadores sobre el plano del campo.
- Enriquecimiento de datasets de SoccerNet: generacion automatica de anotaciones de keypoints para nuevos partidos y comparacion con las etiquetas existentes para detectar errores.
- Control de calidad de broadcast: verificacion automatica de encuadre y correccion de perspectiva en resumentes generados a partir de tomas de camara fija.
- Investigacion en vision deportiva: uso como baseline con backbone HRNet-W48 preentrenado para experimentos de keypoint detection con conjuntos de 26 clases de puntos.
- Integracion en pipelines de analisis offline: procesamiento por lotes de grabaciones completas con una sola GPU de gama media gracias a los 67,7 millones de parametros del modelo.
- Prototipado rapido de aplicaciones de realidad aumentada sobre retransmisiones: superposicion de graficos alineados con el terreno a partir de la posicion estimada de las lineas.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados (`verified: false`), sobre el conjunto de test de SoccerNet/SN-Calibration-2023 y el mejor checkpoint de validacion:

| Metrica | Test | Validacion (mejor checkpoint) |
|---|---|---|
| Loss | 0,0011 | 0,0011 |
| Error L2 de keypoints (px) | 15,5464 | 17,5456 |
| Accuracy | 0,7577 | 0,7618 |
| Precision de keypoints | 0,7709 | 0,7730 |
| Recall de keypoints | 0,9779 | 0,9815 |
| PCK@2px | 0,1783 | 0,1795 |
| PCK@5px | 0,5830 | 0,5800 |
| PCK@10px | 0,8425 | 0,8374 |
| PCK@50px | 0,9485 | 0,9457 |

Campo receptivo efectivo reportado por el autor:

| Metrica | Valor |
|---|---|
| `erf/stride_4_area50` | 0,0364 |
| `erf/stride_4_area90` | 0,4021 |
| `erf/stride_8_area50` | 0,0327 |
| `erf/stride_8_area90` | 0,3614 |
| `erf/stride_16_area50` | 0,0455 |
| `erf/stride_16_area90` | 0,3779 |
| `erf/stride_32_area50` | 0,0986 |
| `erf/stride_32_area90` | 0,4852 |

No se han publicado resultados frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 67,7 millones de parametros y pesos safetensors (repositorio de 0,3 GB) el modelo requiere aproximadamente 1 GB en precision bf16/fp16 y menos de 1 GB en fp32, mas memoria para activaciones a 960x540.
- GPU recomendadas: no disponible. Por tamano, funciona en cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4070 o RTX 4090 son suficientes, y tambien A100 o H100 si se procesa en lote.
- Cabe en GPU de consumo: si, previsiblemente cualquier tarjeta con 4 GB o mas de VRAM, aunque el dato no esta publicado.
- Opciones de despliegue: PyTorch con `torch.compile` (el autor entrena con `use_compile`), PyTorch Lightning para carga del checkpoint y TorchMetrics para evaluacion. No se publican conversiones a ONNX, vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kevin-nd/hrnet_w48-ms_in1k_sn-calibration-2023` | 67,7 M | keypoint detection (26 puntos) | Imagen 960x540 | MIT | Hugging Face, safetensors |
| `timm/hrnet_w48.ms_in1k` | No disponible | clasificacion de imagenes (backbone base) | No disponible | No disponible | timm / Hugging Face |
| Otros modelos de SoccerNet para calibracion | No disponible | calibracion de camaras | No disponible | No disponible | No disponible |

No se conocen modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmark estan declarados por el autor y marcados como no verificados; deben reproducirse antes de tomarlos como referencia en produccion.
- El modelo esta entrenado especificamente en SoccerNet/SN-Calibration-2023; su comportamiento fuera de ese dominio (otras ligas, condiciones de iluminacion, camaras no vistas) no esta caracterizado.
- Todos los datos provienen de imagenes de 960x540; entradas de otra relacion de aspecto o resolucion pueden degradar la precision si no se aplica el relleno a multiplo de 32.
- El PCK@2px (0,1783) y el error L2 medio de 15,55 px indican que la localizacion no es subpixel a corta distancia; no es adecuado para tareas que exijan precision de pocos píxeles.
- No se documentan sesgos de genero, raza o idioma (el modelo no procesa texto); pueden existir sesgos derivados de la distribucion del conjunto SoccerNet.
- Riesgo de alucinacion no aplicable en sentido linguistico, pero si de falsos positivos de keypoints en zonas de fondo; el umbral de confianza de 0,1 es bajo y puede requerir ajuste.
- La licencia MIT permite uso comercial sin restricciones documentadas, siempre que se conserve el aviso de licencia.
- No se publican datos de cuantizacion ni formatos alternativos de exportacion, lo que limita el despliegue en entornos sin PyTorch.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kevin-nd/hrnet_w48-ms_in1k_sn-calibration-2023
- Backbone base: https://huggingface.co/timm/hrnet_w48.ms_in1k
- Dataset: https://huggingface.co/datasets/SoccerNet/SN-Calibration-2023
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
