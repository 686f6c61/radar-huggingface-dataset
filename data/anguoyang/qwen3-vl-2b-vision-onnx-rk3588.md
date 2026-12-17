# anguoyang/qwen3-vl-2b-vision-onnx-rk3588

## Resumen

`anguoyang/qwen3-vl-2b-vision-onnx-rk3588` es un artefacto de exportación a ONNX del torreón de visión (vision tower) del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen, preparado específicamente para el pipeline de IA en el borde (edge AI) sobre el SoC Rockchip RK3588. No se trata de un modelo completo, sino de la primera etapa de una cadena ONNX → RKNN → placa: el archivo `qwen3-vl_vision.onnx` (1.628.459.710 bytes) acepta una imagen de 448×448 y devuelve 196 embeddings de dimensión 2048.

El autor lo publica porque la exportación en sí fue la parte difícil: documenta conflictos de versiones entre `transformers` 5.8.0 (que no expone `.visual` en la clase Qwen3VL) y la versión 4.57.3 que sí lo hace, así que el proceso se realizó con la herramienta `export_vision.py` del demo multimodal de `rknn-llm` sobre un host x86_64 con RTX 3090. El artefacto es relevante porque el hermano Qwen2-VL-2B falla en el optimizador cerrado de RKLLM 1.3.1 con el error `'mrope_section'` para w8a8 y w8a8_g128, de modo que Qwen3-VL es la ruta de reemplazo viable para multimodal en RK3588.

Es importante señalar que el estado del artefacto es únicamente exportación: no se ha convertido a RKNN, no se ha medido en placa y no se publican cifras de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder (torreón de visión de Qwen3-VL-2B-Instruct) exportado a ONNX |
| Parametros totales | No disponible (el archivo ONNX ocupa 1.628.459.710 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un encoder de visión; entrada 448×448) |
| Tipos de cuantizacion | No disponible (el artefacto es ONNX en precisión de exportación) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`qwen3-vl_vision.onnx`) |
| Entrada | Imagen 448×448 (`--batch_size 1 --height 448 --width 448`) |
| Salida | Embeddings `[196, 2048]` |
| SHA256 | `8aa4f82f5047fd51025d205043b9bf7f97192f8ebdde506f04b659b4b97bcd07` |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |

## Arquitectura y entrenamiento

El artefacto corresponde al vision encoder del modelo base Qwen3-VL-2B-Instruct, exportado a ONNX mediante la ruta `export_vision.py` del ejemplo `multimodal_model_demo` de `rknn-llm`. La exportación se ejecutó con `transformers` 4.57.3, `onnx` 1.16.2 y `protobuf` 4.25.4 sobre un host x86_64 con GPU RTX 3090 (CUDA), con un tamaño de lote de 1 y resolución de entrada 448×448. El resultado es un grafo ONNX que produce 196 tokens visuales de dimensión 2048 por imagen.

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO, ya que el artefacto es una conversión comunitaria y no un entrenamiento propio. La innovación técnica relevante aquí es de ingeniería de despliegue: se documentan los conflictos de versiones que bloquean la exportación (`transformers` 5.8.0 no expone `.visual`; `onnx` 1.16.2 requiere `protobuf` 4.25.4) y se identifica Qwen3-VL como alternativa viable a Qwen2-VL-2B, que falla en RKLLM 1.3.1 con `ERROR: layer running Error: 'mrope_section'!` en w8a8 y w8a8_g128 (w4a16 se rechaza directamente para exportación multimodal en RK3588).

## Capacidades

- Extracción de características visuales: genera 196 embeddings de 2048 dimensiones a partir de una imagen 448×448.
- Integración en pipeline multimodal: pensado para combinarse con la mitad LLM (Qwen3-VL-2B-Instruct) tras la conversión a RKNN.
- Soporte de idiomas: el modelo base declara inglés (en) y chino (zh).
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni otras capacidades de lenguaje por sí mismo: es únicamente el encoder visual.
- No incluye modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Despliegue de visión en RK3588: este ONNX es la primera etapa de la cadena ONNX → RKNN → placa; se usaría para convertir el encoder visual con `rknn-toolkit2` y ejecutarlo en la NPU del RK3588 dentro de una aplicación de borde.
- Sustitución de Qwen2-VL-2B en pipelines existentes: dado que Qwen2-VL-2B falla en RKLLM 1.3.1 por `mrope_section`, este artefacto permite migrar a la ruta Qwen3-VL sin cambiar el resto del pipeline.
- Prototipado de aplicaciones de borde con descripción de imagen: combinado con la mitad LLM de Qwen3-VL-2B-Instruct, permitiría generar descripciones o respuestas sobre imágenes en dispositivos con recursos limitados.
- Evaluación de viabilidad de multimodal en SoC: sirve como base para medir latencia, memoria y precisión en placa una vez convertido a RKNN.
- Integración en sistemas de inspección visual en el borde: al aceptar imágenes 448×448 y devolver embeddings, puede alimentar clasificadores o búsqueda por similitud en dispositivos Rockchip.
- Reproducción de la exportación: el artefacto y la documentación de versiones permiten reproducir el proceso en otros entornos con `transformers` 4.57.3, `onnx` 1.16.2 y `protobuf` 4.25.4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el artefacto no se ha medido en placa y no se reclaman cifras de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el artefacto es ONNX y no se han publicado mediciones).
- GPU recomendadas: no disponible; la exportación se realizó en un host con RTX 3090 (CUDA), pero no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: conversión a RKNN con `rknn-toolkit2` para ejecución en RK3588; el ONNX puede ejecutarse con runtime ONNX en host, pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anguoyang/qwen3-vl-2b-vision-onnx-rk3588 | No disponible (ONNX de 1,63 GB) | No disponible | No medido en placa | Apache-2.0 | Hugging Face + GitHub Release |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B (modelo completo) | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen2-VL-2B (ruta alternativa) | 2B | No disponible | Falla en RKLLM 1.3.1 (`mrope_section`) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Estado incompleto: es solo la exportación a ONNX; no se ha convertido a RKNN ni se ha ejecutado en una placa RK3588.
- Sin mediciones: no hay cifras de latencia, throughput ni precisión en el borde.
- No es un modelo de lenguaje: no genera texto ni soporta tool calling por sí mismo; requiere la mitad LLM del modelo base.
- Dependencias frágiles: la exportación exige `transformers` 4.57.3 (no 5.8.0), `onnx` 1.16.2 y `protobuf` 4.25.4; otras combinaciones rompen el proceso.
- Restricciones de cuantización en RK3588: w4a16 se rechaza para exportación multimodal y w8a8/w8a8_g128 fallan en Qwen2-VL-2B; no se documenta qué cuantización funcionará con Qwen3-VL.
- Sesgos y alucinaciones: no disponible (no hay información sobre el comportamiento del encoder visual).
- Licencia: Apache-2.0, igual que el modelo base; es una conversión comunitaria no afiliada a Qwen ni a Rockchip.
- El archivo ONNX se aloja como asset de GitHub Release, no en Hugging Face, por problemas de conectividad del autor.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/qwen3-vl-2b-vision-onnx-rk3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Descarga del ONNX (GitHub Release): https://github.com/anguoyang/rk-bench/releases/download/qwen3-vl-2b-vision-onnx-20261117/qwen3-vl_vision.onnx
- Repositorio del autor: https://github.com/anguoyang/rk-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
