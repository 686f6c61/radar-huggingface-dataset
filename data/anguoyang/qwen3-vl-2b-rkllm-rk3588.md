# anguoyang/qwen3-vl-2b-rkllm-rk3588

## Resumen

Repositorio de artefactos convertidos de Qwen3-VL-2B-Instruct (modelo vision-lenguaje de 2.000 millones de parametros de la familia Qwen3-VL de Alibaba) para su ejecucion en la NPU del SoC Rockchip RK3588. El autor, anguoyang, no redistribuye los pesos originales: publica el encoder de vision compilado como RKNN (`qwen3-vl_vision_rk3588.rknn`, 852 MB) y el modelo de lenguaje cuantizado en W8A8 como RKLLM (`qwen3-vl-2b_w8a8_rk3588.rkllm`, 2,38 GB), junto con mediciones de extremo a extremo realizadas en una placa RK3588 real.

El interes practico del repositorio es que documenta el proceso completo de conversion (ONNX → RKNN para la vision, rkllm-toolkit 1.3.1 para el LLM) y publica resultados medidos: 2.232,26 ms de mediana en la codificacion de vision a 448×448 (aproximadamente la mitad que Qwen2-VL-2B en la misma placa y a mayor resolucion) y 19 aciertos sobre 24 preguntas en una evaluacion de extremo a extremo con MMBench (16/20) y un subconjunto en chino (3/4). Tambien advierte de dos trampas de integracion: el demo oficial degrada silenciosamente a modo solo texto si la pregunta no contiene el literal `<image>`, y la salida del encoder de vision tiene cuatro tensores por la estructura DeepStack de Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL con estructura DeepStack en el encoder de vision); artefactos compilados para NPU RK3588 (RKNN + RKLLM) |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct; no se desglosa el reparto vision/LLM en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM en W8A8 (rkllm-toolkit 1.3.1); encoder de vision en RKNN con normalizacion 0.5/0.5 |
| Idiomas soportados | no disponible en el repo; la evaluacion incluye un subconjunto en chino (3/4) ademas de ingles |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | RKNN (vision, 852.474.653 bytes) y RKLLM (LLM, 2.376.415.892 bytes); no se redistribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de 2B parametros. Lo distintivo de esta publicacion es el pipeline de despliegue, no el entrenamiento: el encoder de vision se exporta con `export_vision.py` (transformers 4.57.3) a ONNX y despues se compila con `export_vision_rknn.py` (rknn-toolkit2 2.3.2) a RKNN, con normalizacion 0.5/0.5 coincidente con la configuracion del preprocesador. El LLM se cuantiza a W8A8 mediante `make_input_embeds_for_quantize.py` con `--model_type qwen3vl` y 20 muestras de calibracion, y se exporta con `export_rkllm.py` para RK3588 con 3 nucleos NPU; el proceso de optimizacion completo las 28/28 fases.

Un detalle tecnico relevante: el encoder de vision de Qwen3-VL devuelve cuatro salidas por token (la caracteristica final mas las caracteristicas intermedias de las capas 5, 11 y 17 de vision, estructura DeepStack). El demo oficial concatena las cuatro antes de alimentar al LLM; omitir cualquiera de ellas degrada la calidad. Ademas, el fallo de `mrope_section` que bloqueaba la exportacion de Qwen2-VL-2B en la fase 0/28 no se reproduce en Qwen3-VL-2B, cuya exportacion LLM funciono al primer intento. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF/DPO del modelo base.

## Capacidades

- Comprension de imagenes y respuesta a preguntas visuales (VQA) en ingles y chino, con OCR funcional (lectura exacta de un cartel de tienda y de un total de recibo de 57,30).
- Generacion de texto conversacional multi-turno en modo solo texto cuando no se adjunta imagen.
- Razonamiento visual basico: acerto 16/20 en el subconjunto MMBench y 19/24 en la evaluacion completa, pero fallo en conteo de objetos (7 circulos rojos / 3 cuadrados azules).
- Integracion multimodal condicionada al prefijo literal `<image>` en la pregunta; sin el, el demo ejecuta un chat de texto sin avisar.
- No disponible: soporte de tool calling, function calling, agentes, modo thinking o audio (no se mencionan en la informacion proporcionada).

## Casos de uso

- Inspeccion visual en el borde (edge): clasificacion o descripcion de imagenes capturadas por camara en una placa RK3588, con 2,2 s de codificacion de vision a 448×448 y 10,44 s de mediana por pregunta de extremo a extremo incluyendo carga de modelo (~2,4 s). Adecuado para aplicaciones donde la latencia de ~10 s por consulta es aceptable, como revision periodica de inventario o monitorizacion.
- OCR en dispositivo: lectura de carteles, etiquetas y recibos sin salida a la nube; el autor demuestra respuestas exactas en un cartel de tienda y en el total de un recibo (57,30). Util para digitalizacion de tickets o control de precios en comercio minorista.
- Asistente de accesibilidad embebido: descripcion de escenas o lectura de texto para usuarios con discapacidad visual en un dispositivo autonomo sin conexion, aprovechando que el modelo cabe en 3,2 GB de artefactos y se ejecuta en la NPU del SoC.
- Chat de texto local en dispositivos empotrados: cuando no se necesita vision, el mismo binario RKLLM funciona como LLM de 2B cuantizado W8A8, util para asistentes de voz o domotica con requisitos de privacidad.
- Prototipado de pipelines VLM en Rockchip: el repositorio sirve como referencia reproducible para convertir otros modelos Qwen3-VL a RKNN/RKLLM, incluyendo los scripts de exportacion y las advertencias sobre `data/inputs.json` (que trae datos de calibracion de Qwen2-VL y debe sustituirse por `llm_inputs.json`).
- Evaluacion comparativa de NPU: las mediciones publicadas (2.232,26 ms de vision frente a 4.445,68 ms de Qwen2-VL-2B en la misma placa) permiten estimar el rendimiento esperado antes de adquirir hardware o portar un modelo.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Codificacion de vision (RK3588, 3 nucleos NPU) | 2.232,26 ms mediana (2.296,77 / 2.222,13 / 2.232,26); carga 1.177,15 ms | Entrada 448×448; Qwen2-VL-2B en la misma placa: 4.445,68 ms |
| Evaluacion extremo a extremo (24 preguntas) | 19 correctas, 2 incorrectas, 3 incompletas | Mediana de 10,44 s por pregunta, incluyendo carga (~2,4 s) y vision (~2,3 s) |
| Subconjunto MMBench | 16/20 | — |
| Subconjunto en chino | 3/4 | Fallo en conteo de 7 circulos rojos / 3 cuadrados azules |
| Exportacion LLM a RKLLM | Exito al primer intento, W8A8, Optimizing 28/28 | rkllm-toolkit 1.3.1 |

Las 3 respuestas incompletas se debieron al limite de generacion de 128 tokens, no a errores de vision. El protocolo consistio en una ejecucion de calentamiento mas 3 sesiones independientes de proceso, reportando la mediana.

## Requisitos de hardware

- Plataforma objetivo: SoC Rockchip RK3588 con 3 nucleos NPU, Ubuntu 22.04.5 y librknnrt 2.3.2.
- Almacenamiento: 3,2 GB de artefactos (852 MB de vision RKNN + 2,38 GB de LLM RKLLM).
- VRAM/RAM: no disponible de forma explicita; los artefactos suman 3,2 GB y la inferencia se ejecuta en la NPU, por lo que se requiere memoria del sistema suficiente para cargar ambos modelos (el autor mide ~2,4 s de carga).
- GPU recomendadas: no aplica; estos artefactos son especificos de la NPU RK3588 y no se ejecutan en GPU NVIDIA ni en consumer GPU convencionales.
- Opciones de despliegue: runtime de Rockchip (librknnrt 2.3.2) con el demo `multimodal_model_demo`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.232,26 ms de vision a 448×448; 10,44 s de mediana por pregunta de extremo a extremo en la evaluacion de 24 preguntas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/plataforma | Vision (448×448) en RK3588 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct (artefactos RKNN/RKLLM de este repo) | 2B | RKNN + RKLLM W8A8, NPU RK3588 | 2.232,26 ms mediana | Apache-2.0 | Hugging Face (este repo) y Qwen/Qwen3-VL-2B-Instruct |
| Qwen2-VL-2B | 2B | RKNN + RKLLM, NPU RK3588 | 4.445,68 ms | no disponible en la informacion | Referenciado en la model card; exportacion LLM bloqueada por `mrope_section` en Optimizing 0/28 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El demo oficial `multimodal_model_demo` degrada silenciosamente a modo solo texto si la pregunta no contiene el literal `<image>`; es obligatorio prefijar cada pregunta con `<image> `. Sin ello, las mediciones reflejan un modelo de texto, no un VLM.
- El encoder de vision produce cuatro salidas por token (DeepStack); hay que alimentar las cuatro al LLM. Omitirlas no es un error del modelo, pero degrada la calidad.
- El archivo `data/inputs.json` del demo trae datos de calibracion de Qwen2-VL; debe sustituirse por el `llm_inputs.json` generado antes de exportar.
- Limite de generacion de 128 tokens en la evaluacion: provoco 3 de las 24 respuestas incompletas.
- Debilidad observada en conteo de objetos (fallo en 7 circulos rojos / 3 cuadrados azules).
- Riesgo de alucinacion: no se reporta una evaluacion especifica; el modelo base es de 2B parametros y el repo no documenta tasas de alucinacion.
- Licencia: los artefactos convertidos se distribuyen bajo Apache-2.0 del modelo base, lo que permite uso comercial; no obstante, el repo no incluye los pesos originales y las mediciones se comparten "as-is".
- Contexto maximo e idiomas soportados: no disponibles en la informacion proporcionada.
- Los artefactos son especificos de RK3588 con 3 nucleos NPU y librknnrt 2.3.2; no son portables a otras plataformas sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anguoyang/qwen3-vl-2b-rkllm-rk3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Solicitudes de evaluacion e integracion: https://forwarddeployedge.com/solutions/evaluation/
- Archivos de medicion citados en la model card: `measurements.json` y archivo de conclusiones (enlazados desde el repositorio)
