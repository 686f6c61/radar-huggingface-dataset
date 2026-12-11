# GrimmDev-Glitch/hexanima-packs

## Resumen

HexAnima packs es un repositorio de artefactos auxiliares (no un modelo entrenado de nuevo) publicado por GrimmDev-Glitch para el proyecto HexAnima, un port del pipeline de generacion de imagenes Anima a la NPU Hexagon V73 de los telefonos con Qualcomm Snapdragon 8 Gen 2. El repositorio agrupa los ficheros comunes que la aplicacion descarga en el dispositivo: el codificador de texto Qwen3-0.6B compilado como cuatro context binaries QNN HTP para Hexagon V73, el decodificador de preview TAEHV (`taew2_1`), la tabla de embeddings de tokens de Qwen3 en fp16 y el stub de cabecera del text encoder.

El proposito es permitir la inferencia local de un modelo de difusion de imagenes (los pesos MiaoMiao de Anima, alojados en `ayanoby/anima-npu-packs`) sobre la NPU del telefono, sin depender de la GPU. Los context binaries estan compilados con slots de 512 tokens, lo que fija la ventana practica del codificador de texto.

Es relevante para quienes experimentan con despliegue de difusion en hardware movil Qualcomm: muestra como empaquetar un text encoder transformer (Qwen3-0.6B) y un decodificador ligero (TAEHV) como grafos QNN HTP precompilados. El repo ocupa 32,5 GB y no incluye los pesos del modelo de difusion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (Anima) con text encoder transformer Qwen3-0.6B y decodificador TAEHV; artefactos compilados como context binaries QNN HTP para Hexagon V73 |
| Parametros totales | No disponible como cifra unica; el text encoder es Qwen3-0.6B (0,6 mil millones); los pesos del modelo de difusion no se incluyen en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (slots de los context binaries del text encoder) |
| Tipos de cuantizacion | No disponible; se menciona la tabla de embeddings en fp16 y binarios QNN HTP compilados (precision interna no detallada) |
| Idiomas soportados | No disponible |
| Licencia | other (Qwen3-0.6B y embeddings: Apache 2.0; Anima: CircleStone Labs Non-Commercial License; TAEHV: uso no comercial; detector YOLOv8: AGPL-3.0) |
| Formato de pesos | Context binaries QNN HTP, safetensors (embeddings fp16 y `face_yolov8n.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino artefactos de despliegue. El codificador de texto es Qwen3-0.6B, un transformer denso de la familia Qwen3, exportado como cuatro context binaries QNN HTP compilados para Hexagon V73 con slots de 512 tokens. El decodificador de preview es TAEHV (`taew2_1`), un decodificador latente ligero que permite visualizar resultados intermedios durante el muestreo. Tambien se incluye la tabla de embeddings de tokens de Qwen3 en fp16 y un stub de cabecera del text encoder.

Los binarios se generaron con las herramientas `tools/build_ctx.sh` y `tools/make_common_pack.sh` del port HexAnima V73. El repositorio incluye ademas `adetailer/face_yolov8n.safetensors`, un detector de caras basado en YOLOv8n (procedente de Bingsu/adetailer) convertido con el script `convert_yolov8_to_safetensors.py` de stable-diffusion.cpp, con las capas BatchNorm fusionadas en las convoluciones. No se detalla el dataset de entrenamiento de ningun componente en la informacion disponible.

## Capacidades

- Generacion de imagenes local en dispositivo mediante el pipeline Anima sobre NPU Hexagon V73 (los pesos se descargan aparte).
- Codificacion de prompts de hasta 512 tokens con Qwen3-0.6B compilado para QNN HTP.
- Preview intermedio de la difusion mediante el decodificador TAEHV.
- Deteccion de caras para la opcion ADetailer, con el detector `face_yolov8n`.
- Ejecucion acelerada en NPU Qualcomm (Hexagon V73) en lugar de GPU.
- Soporte multilingue del text encoder: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponible; no son capacidades de este repositorio.

## Casos de uso

- Generacion de imagenes offline en un Snapdragon 8 Gen 2: la aplicacion HexAnima descarga estos packs comunes y ejecuta el text encoder y el decodificador en la NPU, permitiendo crear imagenes sin conexion.
- Prototipado de difusion en movil: sirve como referencia para empaquetar un text encoder transformer como context binaries QNN HTP y medir latencia en Hexagon V73.
- Investigacion sobre compilacion QNN: los cuatro binarios del text encoder con slots de 512 tokens son un ejemplo practico de troceado de un modelo en grafos HTP.
- Preview rapido de muestreo: el decodificador TAEHV permite mostrar resultados intermedios con bajo coste computacional durante la generacion.
- Retoque facial automatizado: el detector `face_yolov8n.safetensors` se integra en la opcion ADetailer para localizar caras antes de aplicar el refinado.
- Evaluacion de licencias en pipelines moviles: el repo documenta la mezcla de licencias (Apache 2.0, no comercial, AGPL-3.0), util para auditar un despliegue comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Gen 2 con NPU Hexagon V73.
- VRAM: no aplica; la inferencia se ejecuta en la NPU y en memoria del dispositivo. El repo ocupa 32,5 GB en almacenamiento.
- GPU recomendadas: no aplica; los binarios estan compilados especificamente para Hexagon V73 y no son portables a otras NPU o GPU.
- Cabe en consumer GPU: no aplica; el formato QNN HTP no esta pensado para GPU de escritorio.
- Opciones de despliegue: aplicacion HexAnima (port V73) sobre el dispositivo; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | HexAnima packs (V73) | stable-diffusion.cpp | ONNX Runtime / QNN EP |
|---|---|---|---|
| Proposito | Artefactos precompilados para Anima en Hexagon V73 | Inferencia de difusion en CPU/GPU con conversion de modelos | Ejecucion generica de modelos en NPU Qualcomm |
| Formato | Context binaries QNN HTP + safetensors | GGUF y safetensors | ONNX |
| Contexto del text encoder | 512 tokens | Depende del modelo | Depende del modelo |
| Licencia | Mixta (Apache 2.0, no comercial, AGPL-3.0) | MIT | MIT |
| Disponibilidad | Repo de 32,5 GB en Hugging Face | Repositorio publico en GitHub | SDK publico |

## Limitaciones y advertencias

- No es un modelo autonomo: sin los pesos MiaoMiao de `ayanoby/anima-npu-packs` no genera imagenes.
- Los binarios estan compilados solo para Hexagon V73 (Snapdragon 8 Gen 2); no funcionan en otras NPU ni en GPU.
- Ventana del text encoder limitada a 512 tokens.
- Licencia mixta: Anima y TAEHV son de uso no comercial; el detector YOLOv8 esta bajo AGPL-3.0, lo que impone obligaciones de copyleft si se redistribuye.
- El detector de caras puede fallar en rostros pequenos, ocluidos o en angulos extremos, como cualquier YOLOv8n.
- Riesgo de alucinacion visual y artefactos propios del muestreo de difusion; no se documentan sesgos especificos.
- El repositorio no incluye model card con evaluacion de calidad ni metricas; su uso en produccion requiere validacion propia.
- Fechas de creacion y actualizacion del repo (noviembre de 2026) no verificables con la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GrimmDev-Glitch/hexanima-packs
- Proyecto HexAnima: https://github.com/ayanoby/hexanima
- Pesos Anima para NPU: https://huggingface.co/ayanoby/anima-npu-packs
- TAEHV: https://github.com/madebyollin/taehv
- Detector ADetailer: https://huggingface.co/Bingsu/adetailer
