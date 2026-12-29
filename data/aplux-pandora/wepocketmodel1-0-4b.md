# APLUX-Pandora/WePocketModel1.0-4B

## Resumen
WePocketModel1.0-4B es un modelo multimodal de vision-lenguaje (texto, imagen y video) de 4.000 millones de parametros, desarrollado originalmente por Tencent (tencent/WePocketModel1.0-4B). Esta variante, publicada por APLUX-Pandora el 23 de diciembre de 2026, se distribuye como paquete de inferencia nativa para los NPU Hexagon de Qualcomm, con empaquetado "AIDEM" y pesos cifrados en formato `.pnpu`.

El modelo resuelve el problema de ejecutar un VLM de 4B en dispositivos con SoC Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275) sin instalar QNN de forma independiente: basta con el SDK de Aidlux LMS y el paquete de pesos correspondiente. Incluye además un "Decision (JEV)" head con ficheros específicos (`decision_slot.f32`, `decision_head.f32`) orientado a paquetes nativos de decisión.

Su relevancia es la combinacion de (a) modelo base open source Apache-2.0 de 4B y (b) despliegue optimizado para NPU Hexagon en edge, un nicho donde la mayoria de stacks de inferencia asumen GPU CUDA. El repo ocupa 11,6 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multimodal vision-lenguaje (basada en tencent/WePocketModel1.0-4B), empaquetado para NPU Hexagon (Hexagon NPU / PNPU backend) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M (pesos), Q8_0 (proyector mmproj), decision_slot.f32 / decision_head.f32 en FP32 |
| Idiomas soportados | no disponible (la model card no lo declara) |
| Licencia | `aplux-pandora-model-adaptations` (los pesos, tokenizer y configuracion originales de tencent/WePocketModel1.0-4B conservan Apache-2.0) |
| Formato de pesos | `.pnpu` cifrado (formato AIDEM); pesos originales del repositorio base en formato estándar, no detallado |

## Arquitectura y entrenamiento
La model card no proporciona detalles de la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset de entrenamiento, tokens, ni si hubo RLHF/DPO). Se conoce que el pipeline declarado es `image-text-to-text`, que el modelo acepta texto, imagen y vídeo y que dispone de un head adicional de decisión denominado "Decision (JEV)", empaquetado con los ficheros `decision_slot.f32` y `decision_head.f32`.

La contribución de APLUX-Pandora en esta release se centra en el empaquetado para Hexagon NPU: los pesos bajo `targets/pnpu/` se distribuyen cifrados y vinculados a la autorización de Aidlux LMS, con un SDK de Python (`pandora_wepocket_4b.LanguageModel`) que carga el modelo, el proyector multimodal y ejecuta `generate()` sobre una lista de mensajes con imágenes o texto. La model card indica que no es necesario instalar QNN por separado, solo que `sudo lms check` devuelva `true` en el dispositivo.

## Capacidades
- Generación de texto condicionada por imagen y vídeo (pipeline `image-text-to-text`).
- Comprensión visual: descripción de imágenes, escenas, acciones (el ejemplo de la model card pide describir una imagen de forma concisa).
- Procesamiento de vídeo: el empaquetado incluye flujos de vídeo; la model card menciona explícitamente "text, image, and video".
- Paquetes nativos de decisión (JEV): head específico para decisiones estructuradas en el dispositivo.
- Despliegue en edge: inferencia local sobre SoC Qualcomm sin dependencias CUDA ni QNN independiente.
- API Python síncrona (`LanguageModel.from_pretrained` + `.generate`) y demo web.
- Soporte multi-turno: la API acepta lista de mensajes, aunque no se detalla el contexto máximo.
- No se documenta tool calling, function calling, modo "thinking", audio ni capacidades multilingües.

## Casos de uso
- Asistencia visual en edge: procesar frames de cámara y describir la escena en tiempo real sobre un SoC Qualcomm, gracias al empaquetado nativo para NPU Hexagon que evita GPU dedicada.
- Automatización industrial con QCS8550/9075: análisis de imagen en línea sobre dispositivos IPCs Qualcomm, con ejecución local y sin envío de datos a la nube.
- Inspección en drones o robots: el modelo acepta vídeo, por lo que puede analizar secuencias cortas in-situ en plataformas con QCS8625/8275.
- Decisiones embebidas (JEV): uso del head de decisión para clasificar o emitir decisiones estructuradas en pipelines de automatización, aprovechando `decision_slot.f32` y `decision_head.f32`.
- Aplicaciones de accesibilidad: descripción de imágenes para usuarios con discapacidad visual en dispositivos móviles o cámaras de bajo coste basadas en Qualcomm.
- Prototipado de VLM en edge: base para experimentación en laboratorio con la API Python sobre un dispositivo Qualcomm de gama alta, antes de llevarlo a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

No hay datos de MMLU, HumanEval, GSM8K, MMBench, VideoMME, latencias ni throughputs en la model card ni en la información proporcionada.

## Requisitos de hardware
- Inferencia exclusiva en NPU Hexagon de Qualcomm, con backend PNPU; no se distribuyen pesos GGUF ni safetensors listos para GPU.
- SoC soportados: QCS8550, QCS9075, QCS8625 y QCS8275. Los cuatro usan los mismos paquetes `.pnpu` universales bajo `targets/pnpu/`.
- Requiere Aidlux LMS instalado y autorizado (`sudo lms check` = true). No es necesario instalar QNN de forma independiente.
- VRAM estimada: no disponible (no aplica: el despliegue es sobre NPU, no GPU). Tamaño del repo: 11,6 GB.
- Cuantizaciones en el paquete: Q4_0 y Q4_K_M para el modelo, Q8_0 para `mmproj`, FP32 para `decision_slot` y `decision_head`.
- No cabe en GPU consumer con el empaquetado publicado (los pesos `.pnpu` están cifrados y vinculados a Aidlux LMS).
- Opciones de despliegue: SDK Python `pandora_wepocket_4b` y demo web del repositorio GitHub `APLUX-Pandora/wepocket-1.0-4b-demo`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/WePocketModel1.0-4B | 4B | no disponible | texto + imagen + vídeo (NPU Hexagon) | aplux-pandora-model-adaptations | Hugging Face (repo 11,6 GB) |
| tencent/WePocketModel1.0-4B | 4B | no disponible | texto + imagen (base) | Apache-2.0 | Hugging Face |
| Otros VLM 4B (p.ej. Qwen2.5-VL-3B, Gemma-3-4B) | 3-4B | no disponible en esta ficha | texto + imagen | Apache-2.0 / Gemma | requieren descarga y configuración de GPU o llama.cpp |
| VLM en edge con NPU Hexagon (genéricos) | variable | no disponible | imagen + texto | variable | suelen requerir QNN instalado manualmente |

La comparación más directa es con el modelo base `tencent/WePocketModel1.0-4B`: el empaquetado APLUX añade el backend PNPU, el head de decisión JEV y el cifrado `.pnpu` vinculado a LMS, pero restringe la ejecución a SoC Qualcomm y elimina el acceso directo a pesos en formato estándar.

## Limitaciones y advertencias
- Los pesos `.pnpu` están cifrados y vinculados a Aidlux LMS: no se pueden cargar en GPU convencional ni portar a otros backends sin volver al modelo base.
- Solo está soportado en cuatro SoC Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275); fuera de esos chips no hay despliegue documentado.
- La licencia `aplux-pandora-model-adaptations` es "other": el uso comercial requiere revisar el acuerdo `Pandora-Model-SDK.en.txt`; los pesos originales de Tencent mantienen Apache-2.0 según la model card, pero el paquete `.pnpu` y el SDK de Pandora quedan bajo términos propios.
- No se declara la longitud de contexto: no es posible planificar ventanas largas sin verificación empírica.
- No se listan idiomas soportados ni resultados de benchmarks: no hay evidencia publicada de rendimiento comparado.
- Riesgo de alucinación no evaluado: sin benchmarks ni pruebas de robustez publicadas.
- El head de decisión JEV solo se documenta mediante los ficheros `decision_slot.f32` y `decision_head.f32`; no se describe su comportamiento ni su rango de aplicación.
- La demo en vídeo está "reservada para una grabación posterior al lanzamiento"; no hay demo pública todavía.
- El repositorio no registra descargas ni likes en el momento de la ficha; comunidad y soporte son mínimos.

## Enlaces
- Hugging Face: https://huggingface.co/APLUX-Pandora/WePocketModel1.0-4B
- Modelo base: https://huggingface.co/tencent/WePocketModel1.0-4B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo
- API Python: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/WePocketModel1.0-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 del modelo base: https://huggingface.co/APLUX-Pandora/WePocketModel1.0-4B/blob/main/LICENSES/Apache-2.0.txt
