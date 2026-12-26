# litetune/lfm2.5-230m-onnx-genai

## Resumen

litetune/lfm2.5-230m-onnx-genai es una conversión a formato ONNX Runtime GenAI del modelo LiquidAI/LFM2.5-230M, un modelo de generación de texto de 230 millones de parámetros desarrollado por Liquid AI. La conversión la realiza litetune 0.13.1 a partir del checkpoint `40cb2ad3` del modelo original y publica tres carpetas cuantizadas listas para usar en dispositivos: `cpu-int4` (219,6 MB), `webgpu-fp16` (480,6 MB) y `webgpu-int4` (188,7 MB).

El objetivo del repositorio es facilitar el despliegue en local de un modelo diminuto y ligero, orientado a entornos on-device mediante la librería `onnxruntime-genai`. Las tres variantes caben cómodamente en memoria y los tamaños de los ficheros (menos de 500 MB en todos los casos) permiten ejecución en CPU, GPU integrada o navegador vía WebGPU sin necesidad de hardware especializado.

Su relevancia reside en el ecosistema on-device: LFM2.5-230M es un checkpoint compacto de Liquid AI, y esta conversión aporta artefactos verificados con controles de vivacidad y una medición cuantitativa del coste de conversión frente al modelo original en float32. El repositorio se publicó el 26 de diciembre de 2026 y cuenta con una licencia derivada de la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: LiquidAI/LFM2.5-230M) |
| Parametros totales | 230 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (cpu-int4 y webgpu-int4) y FP16 (webgpu-fp16) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | ONNX (carpetas `cpu-int4/`, `webgpu-fp16/`, `webgpu-int4/`) para `onnxruntime-genai` |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura ni del proceso de entrenamiento en la información disponible. El repositorio indica que estos ficheros derivan de `LiquidAI/LFM2.5-230M` (checkpoint `40cb2ad3`) y que han sido convertidos y cuantizados mediante litetune 0.13.1 a carpetas para ONNX Runtime GenAI, una por execution provider: `cpu-int4/` (CPU), `webgpu-fp16/` (WebGPU, precisión FP16) y `webgpu-int4/` (WebGPU, cuantización INT4).

El proceso de verificación de litetune incluye comprobaciones de vivacidad (evitar respuestas vacías, degeneradas o con tokens especiales), validación de que el runtime y la referencia generan los mismos tokens de prompt, y una medición del coste de conversión frente al modelo float32 en tareas retenidas del conjunto de emociones (instrucción de responder con una de seis palabras de emoción, puntuación por coincidencia exacta). Los costes medidos son: `cpu-int4/` -0,0880 ±0,0235 (resuelto, 1000 filas), `webgpu-fp16/` +0,0010 ±0,0071 (no resuelto, 1000 filas) y `webgpu-int4/` -0,1000 ±0,0246 (resuelto, 1000 filas); un valor negativo indica que la variante cuantizada obtiene puntuaciones ligeramente superiores al modelo de referencia. Las carpetas `cuda-*` no se pudieron medir en Apple Silicon y no se incluyen.

## Capacidades

- Generación de texto mediante `onnxruntime-genai` en CPU y WebGPU.
- Ejecución local on-device, sin dependencia de servicios en la nube.
- Plantilla de chat y soporte de llamadas a herramientas (tool calls) según la documentación de litetune referenciada en la model card.
- Compatibilidad con `flutter_edge_ai_onnx` para integración en aplicaciones Flutter (lectura de carpetas `cpu-*`).
- Idiomas soportados, modo de razonamiento u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y etiquetado de textos cortos en local: el repositorio se ha validado con una tarea de emociones de seis clases (exact-match), por lo que el modelo es adecuado para tareas de clasificación sencilla por instrucción sin salir del dispositivo.
- Aplicaciones móviles o de escritorio en Flutter: la integración con `flutter_edge_ai_onnx` y la variante `cpu-int4` (219,6 MB) permiten incrustar generación de texto en apps multiplataforma sin GPU dedicada.
- Autocompletado o asistentes de escritura offline: con 230 M de parámetros y carga en CPU, el modelo puede servir respuestas breves en editores o formularios sin conexión a internet.
- Prototipado rápido de agentes con llamadas a herramientas: la model card indica soporte de chat template y tool calls, lo que permite validar flujos de varios pasos en entornos de desarrollo.
- Ejecución en navegador: la variante `webgpu-fp16` (480,6 MB) y `webgpu-int4` (188,7 MB) están pensadas para WebGPU, habilitando demos o widgets en páginas web sin backend.
- Evaluación comparativa de cuantizaciones en un flujo de CI: los costes de conversión documentados con intervalos de confianza permiten reproducir la evaluación en tareas retenidas y decidir qué variante desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La única medición cuantitativa publicada es el coste de conversión de litetune en la tarea de emociones (1000 filas retenidas, exact-match frente al modelo float32):

| Carpeta | Execution provider | Tamano fichero | Coste de conversion (95% IC) | Estado |
|---|---|---|---|---|
| `cpu-int4/` | cpu | 219.604.428 bytes | -0.0880 ±0.0235 | resuelto |
| `webgpu-fp16/` | webgpu | 480.624.069 bytes | +0.0010 ±0.0071 | no resuelto |
| `webgpu-int4/` | webgpu | 188.745.638 bytes | -0.1000 ±0.0246 | resuelto |

Un coste negativo indica que la variante cuantizada puntuó por encima del modelo de referencia en float32.

## Requisitos de hardware

- VRAM/RAM para inferencia: inferior a 500 MB en todos los casos según el tamaño de los ficheros (`cpu-int4` 219,6 MB, `webgpu-int4` 188,7 MB, `webgpu-fp16` 480,6 MB), más overhead del runtime `onnxruntime-genai`.
- GPU recomendadas: no se especifican en la información disponible; las variantes `webgpu-*` están pensadas para GPUs compatibles con WebGPU y las `cpu-*` para ejecución en CPU.
- Cabe en GPU de consumo: el tamaño del modelo (230 M de parámetros) y de los ficheros permite ejecutarlo en cualquier GPU de consumo moderna; el repositorio no documenta una lista específica.
- Opciones de despliegue: `onnxruntime-genai` (Python, vía `og.Model("cpu-int4")` y `og.Tokenizer`), la integración para Flutter `flutter_edge_ai_onnx` y cualquier aplicación que use carpetas ONNX de litetune.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| litetune/lfm2.5-230m-onnx-genai | 230 M | no disponible | LFM Open License v1.0 | ONNX Runtime GenAI (cpu-int4, webgpu-fp16, webgpu-int4) |
| LiquidAI/LFM2.5-230M (base) | 230 M | no disponible | LFM Open License v1.0 | Transformers (float32) |
| LiquidAI/LFM2-700M (mencionado en MEASUREMENTS.md) | 700 M | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| LiquidAI/LFM2.5-2.6B (mencionado en MEASUREMENTS.md) | 2,6 B | no disponible | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje de 230 M de parámetros; no hay evaluación de fidelidad reportada.
- Idiomas: no se detalla la cobertura lingüística del modelo base.
- Licencia: LFM Open License v1.0. Los ficheros están modificados (convertidos y cuantizados) respecto al checkpoint original; conviene revisar la licencia antes de uso comercial.
- Las carpetas `cuda-*` no están incluidas porque no pudieron medirse con litetune en el entorno de conversión (Apple Silicon).
- Las mediciones publicadas corresponden a una única tarea (emociones, seis clases, coincidencia exacta) con 1000 filas; no son representativas de un rendimiento general.
- Las variantes `cpu-int4` y `webgpu-int4` obtienen puntuaciones estadísticamente superiores al modelo float32 en la tarea medida; el coste negativo está reportado como "resuelto" y no oculta una degradación en otras tareas.
- Debe respetarse el formato de carpetas y los execution providers (`cpu-*` y `webgpu-*`) para el correcto funcionamiento con `onnxruntime-genai`.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/lfm2.5-230m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- litetune: https://litetune.dev
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Documentación de `verify`: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Documentación para apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones (MEASUREMENTS.md): https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md
- Paquete Flutter `flutter_edge_ai_onnx`: https://pub.dev/packages/flutter_edge_ai_onnx
