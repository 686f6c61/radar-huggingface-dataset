# Kaixiangshu/JEPA-Open-Weights

## Resumen

JEPA-Open-Weights es una coleccion de pesos ajustados (interfaces y readouts lineales) publicada por Kaixiang Shu como material complementario del articulo *World Models Beyond Native Encoders: Guiding Perception and Task Readouts with Frozen Dynamics*, version `0.1.0-rc1`. No es un modelo generativo de lenguaje, sino un conjunto de transformaciones geometricas, mapas de entrada y cabezales de lectura calibrados para un predictor de dinamicas congelado (DINO-WM) en el entorno simulado PushT de manipulacion robótica.

El problema que resuelve es la sustitucion del encoder visual nativo: en lugar de reentrenar el predictor congelado, el repositorio ofrece mapas de entrada que adaptan representaciones de MobileNetV3-Small y ViT-B/16 a un espacio de referencia compartido de 1.023 dimensiones y representacion en parches de 196 x 384. Sobre esas predicciones, varios readouts de cinco dimensiones puntuan posicion y orientacion del bloque para seleccionar acciones mediante control predictivo (MPC).

Su relevancia es metodologica y reproducible: con 3,58 GB en 40 ficheros y licencia MIT, permite recomputar las estadisticas del articulo y ejecutar experimentos de PushT, aunque no establece rendimiento en robots reales ni publica benchmarks estandar de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de mundo congelado DINO-WM con mapas de entrada y readouts lineales ajustados (no es un transformer generativo con pesos completos) |
| Parametros totales | No disponible (el repo contiene 40 ficheros ajustados; 14 en `checkpoints/` y 26 en `legacy/`, sin recuento de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; ventana de pares de imagenes (1.024 pares ordenados DINOv2), 8.192 clips de un paso y 1.536 arranques de confirmacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision-accion, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) y `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino componentes ajustados alrededor de un predictor congelado DINO-WM. Los ficheros `basis.npz` y `geometry.npz` definen una base de referencia compartida y transformaciones de coordenadas estimadas con 1.024 pares ordenados de imagenes DINOv2. `M.npz` y `V.npz` contienen los mapas de entrada para MobileNetV3-Small y ViT-B/16; `refinement.npz` aporta una correccion para MobileNet aprendida de errores de prediccion a un paso sobre 8.192 clips sin etiqueta. `metric.npz` y `probe.npz` definen metricas de blanqueo y respuesta a acciones, mas una sonda de diagnostico aplicada tras la seleccion de accion.

Los readouts (`pair_DM_roll.pt`, `pair_DM_plus.pt`, `pair_DM_real3.pt`, `pair_DM_last.pt`, `pair_DM_image.pt`, `DM_roll.pt`) son cabezales de cinco dimensiones calibrados con etiquetas de pose simuladas: 8.192 estados iniciales y 40.960 estados terminales. Los tres primeros valores codifican desplazamiento y rotacion; los dos restantes contribuyen a las puntuaciones de posicion y orientacion. Ademas, `grid.pt` es una proyeccion espacial ajustada con 1.024 anclas de pose simuladas. No se documenta uso de RLHF, DPO ni datos reales de robot.

## Capacidades

- Adaptacion de encoders visuales alternativos (MobileNetV3-Small, ViT-B/16) a un predictor DINO-WM congelado en PushT.
- Prediccion de estados futuros a partir de estado del empujador y acciones.
- Puntuacion y ranking de candidatos de accion (control predictivo basado en modelo) para desplazamiento y orientacion del bloque.
- Extraccion de representaciones en espacio de referencia de 1.023 dimensiones y 196 x 384 parches.
- Diagnostico de calidad de mapa de entrada mediante metricas de blanqueo y respuesta a acciones.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio; es un artefacto de investigacion especializado.

## Casos de uso

- Reproduccion del articulo: recomputar las estadisticas del paper a partir del dataset `JEPA-Open-Data` y el codigo del repositorio, sin descargar pesos de este repo (0 B necesarios).
- Evaluacion de encoders visuales alternativos: sustituir el encoder nativo de DINOv2 por MobileNetV3-Small o ViT-B/16 y medir el efecto en error de posicion con R₀ y R₊ sobre 1.536 arranques de confirmacion.
- Control predictivo en simulacion PushT: usar los readouts de cinco dimensiones para seleccionar acciones por ranking de predicciones sin acceso a la pose terminal verdadera.
- Aprendizaje del ajuste fino con datos no etiquetados: emplear `refinement.npz` (8.192 clips sin etiqueta) como ejemplo de correccion de mapa de entrada via errores de prediccion a un paso.
- Investigacion en world models: comparar `grid.pt` y los readouts `pair_DM_*` en estudios historicos (26 ficheros `legacy/`, sistema de referencia separado de 256 parches).
- Verificacion de integridad en pipelines de investigacion: comprobar los 40 ficheros (3,58 GB) contra `SHA256SUMS` antes de reproducir experimentos en CPU.
- Benchmarking de estrategias de MPC: contrastar `DM_roll.pt` (linea base de riesgo conjunto) con los readouts calibrados `R₀`/`R₊` frente a controles con ultima imagen o imagen real.

## Benchmarks y rendimiento

Datos disponibles en la model card (sobre PushT simulado; sin metricas MMLU, HumanEval ni GSM8K, no aplicables):

| Metrica | Resultado |
|---|---|
| Efecto del mapa de entrada con R₀ (1.536 arranques) | Aumento de error medio de posicion de 0,94 px |
| Efecto del mapa de entrada con R₊ (1.536 arranques) | Reduccion de error medio de posicion de 1,11 px |
| Mejora neta al reemplazar ambos componentes | No resuelta |
| Rendimiento en robot real | No establecido |
| Ventana de evaluacion | 1.536 arranques de confirmacion |

## Requisitos de hardware

- VRAM: no disponible explicitamente; el repo pesa 3,58 GB en disco. El esquema de verificacion (`scripts/check_weights.py`) se ejecuta en CPU.
- GPU recomendadas: no disponible en la informacion proporcionada; las predicciones frescas dependen de dependencias de simulacion e inferencia descritas en `docs/RUNNING.md` y del predictor congelado NYU DINO-WM descargado por separado.
- Encaje en consumer GPU: no confirmado. El componente mas pesado es el predictor congelado DINO-WM externo, no incluido en este repo.
- Despliegue: script propio `scripts/download.py` (`--profile core` o `--profile all`), `scripts/export.py --check`, `scripts/check_weights.py`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-Open-Weights (este) | No disponible (3,58 GB de adaptadores) | Espacio de 1.023 dims, 196 x 384 parches | Adaptacion de encoders + readouts MPC en PushT | MIT | Hugging Face, 0 descargas, 0 likes |
| NYU DINO-WM (`gaoyuezhou/dino_wm`) | No disponible | No disponible | Predictor de mundo congelado sobre DINOv2 | Terminos originales | Hugging Face (dependencia externa) |
| Modelos comparables de world models PushT | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluacion principal solo cubre PushT simulado; no hay evidencia de rendimiento en robot real.
- La mejora neta al reemplazar simultaneamente mapa de entrada y readout R₊ no esta resuelta: los efectos tienen signo opuesto (aumento de 0,94 px con R₀, reduccion de 1,11 px con R₊).
- Requiere el predictor congelado DINO-WM, backbones visuales y videos originales descargados por separado, con terminos de terceros propios.
- Los adaptadores 3D historicos (`legacy/`) usan un sistema de referencia de 256 parches distinto; no deben mezclarse con el orden de referencia principal.
- Version `0.1.0-rc1`, sin descargas ni likes en Hugging Face: repositorio recien publicado, sin validacion de la comunidad.
- No es un modelo de lenguaje: no soporta generacion de texto, multilingue, tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido habitual; el riesgo relevante es sobreajuste de los readouts a las poses simuladas de calibracion.
- Uso comercial: los pesos ajustados y la documentacion son MIT, pero materiales de terceros (modelos upstream, entradas de benchmark) conservan sus terminos originales y se detallan en `NOTICE.md`.
- Sin cuantizaciones publicadas ni perfilado de latencia; cualquier cifra de rendimiento en produccion requeriria benchmarking propio.

## Enlaces

- Repositorio de pesos: https://huggingface.co/Kaixiangshu/JEPA-Open-Weights
- Dataset de reproduccion: https://huggingface.co/datasets/Kaixiangshu/JEPA-Open-Data
- Codigo y experimentos: https://github.com/k-Jayus/JEPA-Open
- Checksums: https://huggingface.co/Kaixiangshu/JEPA-Open-Weights/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/Kaixiangshu/JEPA-Open-Weights/blob/main/LICENSE
- Predictor congelado NYU DINO-WM: https://huggingface.co/datasets/gaoyuezhou/dino_wm
- Carpeta `checkpoints/`: https://huggingface.co/Kaixiangshu/JEPA-Open-Weights/tree/main/checkpoints
- Carpeta `legacy/`: https://huggingface.co/Kaixiangshu/JEPA-Open-Weights/tree/main/legacy
