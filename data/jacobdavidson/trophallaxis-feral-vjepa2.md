# jacobdavidson/trophallaxis-feral-vjepa2

## Resumen

`trophallaxis-feral-vjepa2` es un clasificador de vídeo por fotograma que etiqueta cada frame de un clip corto como trofalaxia (intercambio boca a boca de alimento entre abejas) u otra conducta. Lo publica el usuario jacobdavidson y se construye sobre FERAL, un framework de código abierto para clasificación de comportamiento animal, con un backbone V-JEPA 2 ViT-L preentrenado por Meta y afinado sobre contactos anotados entre abejas melíferas en una placa de experimentación.

El modelo resuelve un problema concreto de etología cuantitativa: detectar automáticamente eventos de trofalaxia en grabaciones de vídeo de arriba hacia abajo, sin anotación manual fotograma a fotograma. Se entrenó con 198 contactos de 46 ensayos (dos clips por contacto) y se evaluó en 105 contactos de 14 ensayos no vistos, obteniendo un F1 global de 0,81 (IC 95 %: 0,72–0,87) por fotograma.

Su relevancia ahora es metodológica: demuestra que los world models de vídeo auto-supervisados (V-JEPA 2) son reutilizables como extractores de características para tareas científicas de nicho con muy pocos datos etiquetados. El repo pesa 1,2 GB y contiene un único checkpoint `model_best.pt` de 1,23 GB, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2 ViT-L (vision transformer con predicción en espacio latente) sobre FERAL; ventana de 64 fotogramas a 256 × 256 px |
| Parametros totales | no disponible (checkpoint de 1,23 GB; backbone ViT-L, cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 64 fotogramas por inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de vídeo sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`.pt`) con `config.json` de FERAL |

## Arquitectura y entrenamiento

El backbone es V-JEPA 2 ViT-L, expuesto en el repo base `facebook/vjepa2-vitl-fpc32-256-diving48`, un modelo de predicción en espacio latente que aprende representaciones de vídeo mediante máscaras espacio-temporales sin reconstrucción de píxeles. Sobre esta representación, FERAL añade una cabeza de clasificación por fotograma. Los clips de entrada son ventanas de 64 fotogramas, en escala de grises con realce de contraste local (CLAHE), recortes de 80 × 80 px centrados 22 px por delante de la cabeza de la abeja y rotados según su rumbo, redimensionados a 256 × 256 px.

Los datos de entrenamiento son 198 contactos procedentes de 46 ensayos, con dos clips por contacto, anotados a ojo fotograma a fotograma. Después de aplicar el filtro de 1 s de longitud mínima y combinar ambos clips, el conjunto de evaluación fue de 105 contactos de 14 ensayos no vistos. El procedimiento fue de 10 épocas con las primeras 14 de las 24 capas del encoder congeladas, sin conjunto de validación ni selección de checkpoint. Los pesos publicados son la media móvil exponencial (EMA, decaimiento 0,999) tras la última época. No se documenta uso de RLHF ni DPO (no aplica a clasificación).

## Capacidades

- Clasificación de vídeo por fotograma: probabilidad de trofalaxia para cada frame del clip.
- Detección de postura de contacto cabeza a cabeza entre dos abejas (requiere que el pipeline haya seleccionado el contacto).
- Integración en un pipeline completo de detección y exportación de eventos, con recetas de recorte para grabaciones 1920 × 1080 y 1280 × 720.
- Inferencia por línea de comandos (`feral infer`) o mediante la receta del pipeline.
- No soporta texto, tool calling, agentes, visión general, audio ni generación de lenguaje. Es un clasificador binario especializado.

## Casos de uso

- Estudios de etología de la abeja melífera: cuantificar frecuencia y duración de trofalaxia en ensayos de laboratorio sin anotación manual, usando el pipeline sobre vídeos rastreados.
- Experimentos de feromonas y tratamientos de olor: comparar tasas de trofalaxia entre tratamientos (el modelo ha mostrado F1 entre 0,46 y 0,96 según tratamiento), incorporando la incertidumbre por contacto con intervalos bootstrap.
- Construcción de datasets etiquetados a escala: generar etiquetas automáticas para entrenar o validar otros clasificadores, siempre revisando una muestra.
- Monitorización de colmenas en investigación: detectar episodios de intercambio de alimento como indicador de cohesión social o de transmisión de patógenos por vía oral.
- Análisis comparativo de grabaciones 1280 × 720: usar la receta con recorte escalado 0,68 para reutilizar el modelo en cámaras de menor resolución.
- Reproducibilidad de papers: el repo `trophallaxis-detection-paper` incluye contactos anotados y código de entrenamiento para replicar cifras y recalibrar el umbral de 1 s.

## Benchmarks y rendimiento

Métricas por fotograma para trofalaxia, tras combinar ambos clips y aplicar el mínimo de 1 s, sobre 105 contactos de 14 ensayos no vistos (15 por tratamiento). Intervalos de confianza bootstrap del 95 % sobre contactos.

| Tratamiento | Precision | Recall | F1 | Tiempo predicho / anotado |
|---|---|---|---|---|
| Todos | 0.86 (0.76–0.93) | 0.76 (0.65–0.85) | 0.81 (0.72–0.87) | 0.89 (0.77–1.00) |
| OCIO4 | 0.99 | 0.93 | 0.96 | 0.94 |
| hex | 0.92 | 0.94 | 0.93 | 1.02 |
| OCI | 0.97 | 0.82 | 0.89 | 0.84 |
| OCIO | 0.84 | 0.80 | 0.82 | 0.96 |
| OLEOCI | 0.73 | 0.78 | 0.75 | 1.07 |
| UNSCENTED | 0.76 | 0.64 | 0.70 | 0.84 |
| OLE | 0.55 | 0.39 | 0.46 | 0.70 |

No se publican MMLU, HumanEval, GSM8K ni otros benchmarks generalistas; el modelo no es de lenguaje. Las filas corresponden a tratamientos de olor del experimento, con solo 15 contactos de test cada una, por lo que las diferencias entre filas son inciertas.

## Requisitos de hardware

- VRAM estimada: el checkpoint es de 1,23 GB en fp32; con fp16/bf16 ronda 0,6–0,8 GB de pesos, más memoria de activaciones para lotes de ventanas de 64 fotogramas a 256 × 256 px.
- GPU recomendadas: cualquier GPU con 4 GB o más; una RTX 3090 o 4090 ejecuta la inferencia con holgura y permitiría lotes grandes.
- Cabe en consumer GPU: en principio sí (GTX 1650 4 GB o superior, según tamaño de lote); no hay cifras oficiales de consumo.
- Despliegue: librería FERAL (`pip install feral==1.0.8`) y el pipeline del repositorio de paper; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; el coste dominante será el coste por clip (64 fotogramas) y el número de clips por ensayo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `jacobdavidson/trophallaxis-feral-vjepa2` | Clasificador de vídeo por fotograma | Checkpoint 1,23 GB (ViT-L) | Ventanas 64 × 256 × 256 px | F1 global 0,81 | MIT |
| `facebook/vjepa2-vitl-fpc32-256-diving48` | Backbone de vídeo preentrenado | ViT-L | Vídeo completo | No disponible como clasificador de trofalaxia | MIT |
| Otros clasificadores de comportamiento animal (no identificados en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables específicos para detección de trofalaxia en abejas.

## Limitaciones y advertencias

- El modelo solo se ha probado con grabaciones de este experimento. Otras arenas, cámaras, frecuencias de fotogramas, aumentos o especies de abejas exigen su propio test; conviene anotar una muestra antes de confiar en los resultados.
- Las etiquetas de test se obtuvieron corrigiendo las predicciones de una versión anterior del clasificador, por lo que pueden estar sesgadas hacia él.
- Solo evalúa contactos preseleccionados por el pipeline: dos abejas enfrentadas, cabeza próxima, durante al menos 5 s. La trofalaxia fuera de esos contactos no se contabiliza.
- Detecta la postura de trofalaxia; no demuestra que se haya transferido alimento ni en qué dirección.
- Hay variación notable entre tratamientos (F1 de 0,46 en OLE frente a 0,96 en OCIO4), con solo 15 contactos por tratamiento.
- La inferencia directa con FERAL 1.0.8 produce probabilidades ligeramente distintas de las del pipeline (hasta 0,03 en dos clips comparados).
- La licencia MIT de los pesos incluye avisos de V-JEPA 2 y FERAL; revisar el archivo `LICENSE` antes de redistribuir.
- No apto para uso fuera de clasificación de vídeo; no implementa texto, diálogo ni razonamiento.

## Enlaces

- Repo Hugging Face: https://huggingface.co/jacobdavidson/trophallaxis-feral-vjepa2
- Pipeline y anotaciones: https://github.com/jacobdavidson/trophallaxis-detection-paper
- Framework FERAL: https://github.com/Skovorp/feral
- Backbone V-JEPA 2: https://huggingface.co/facebook/vjepa2-vitl-fpc32-256-diving48
- Paper V-JEPA 2: https://arxiv.org/abs/2506.09985
- Paper FERAL (bioRxiv): https://doi.org/10.1101/2025.11.16.688666
