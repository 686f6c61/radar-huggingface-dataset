# Kong-77/ReDimNet2-B3-B6-ONNX

## Resumen

ReDimNet2 B3 y B6 en formato ONNX son exportaciones no oficiales en FP32 de los modelos de verificacion de hablante ReDimNet2 desarrollados por Palabra.ai. Cada archivo es un modelo autonomo de extraccion de embeddings de hablante que incluye el preprocesado de la forma de onda en el propio grafo, de modo que la entrada es directamente PCM mono a 16 kHz y la salida es un vector de 192 dimensiones.

El modelo resuelve la tarea de speaker verification y speaker embedding: transformar un fragmento de audio en una representacion vectorial que permite comparar identidades de hablante mediante producto escalar de vectores normalizados. Al estar exportado a ONNX opset 17 con eje de muestras dinamico, se puede ejecutar con onnxruntime en CPU sin dependencias de PyTorch, lo que facilita su integracion en pipelines de audio a baja latencia.

Es relevante porque ofrece dos variantes de distinto coste computacional (B3 y B6) bajo licencia MIT, con pesos de checkpoint derivados de los modelos entrenados en VB2, Vox2 y CNC2, y sin necesidad de grabaciones de enrolamiento incluidas en el repositorio. El tamano total del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (red de extraccion de embeddings de hablante, exportada a ONNX opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable: eje de muestras dinamico, 16 kHz mono) |
| Tipos de cuantizacion | FP32 (unicamente) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (b3.onnx, b6.onnx) |

Detalles adicionales de la interfaz de inferencia:

| Elemento | Valor |
|---|---|
| Entrada | `pcm`, shape [1, samples], float32 en rango [-1, 1], mono 16 kHz |
| Salida | `embedding`, shape [1, 192] |
| Backend | onnxruntime (CPUExecutionProvider en el ejemplo oficial) |
| Variantes | B3 y B6 (checkpoints VB2 + Vox2 + CNC2 v1.0.0) |
| SHA-256 de b3.onnx | 26de1d50ef3d46343b6d5208f0334610f3d3ec034694da3be9a29e40227d6163 |
| SHA-256 de b6.onnx | e517c13c1c99d6d60e0164ee99bc6c880711766f4fd55a456616c41f6adb8a38 |

## Arquitectura y entrenamiento

La arquitectura base es ReDimNet2, de Palabra.ai, orientada a la extraccion de embeddings de hablante. Las exportaciones incluyen el preprocesado de la forma de onda dentro del propio grafo ONNX, de forma que no es necesario aplicar un front-end separado: se entrega PCM mono a 16 kHz y se obtiene directamente el embedding de 192 dimensiones. La exportacion usa ONNX opset 17 con eje de muestras dinamico, lo que permite procesar clips de duracion variable sin recompilar el modelo.

Los checkpoints originales corresponden a la version v1.0.0 de Palabra.ai, concretamente a las variantes entrenadas sobre la combinacion de conjuntos VB2, Vox2 y CNC2 (`b3-vb2+vox2+cnc2_v0-lm.pt` y `b6-vb2+vox2+cnc2_v0-lm.pt`). No se especifica en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se emplearon tecnicas de ajuste adicionales como RLHF o DPO (no aplicables de forma directa a una tarea de embedding, pero no documentadas). La conversion a ONNX no altera los pesos: se trata de una exportacion FP32 de los checkpoints PyTorch, con copyright original de Palabra.ai (2026).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificacion de hablante (speaker verification) mediante comparacion por producto escalar de embeddings normalizados L2.
- Preprocesado de waveform integrado en el grafo ONNX (no requiere front-end externo).
- Entrada de longitud variable gracias al eje de muestras dinamico.
- Ejecucion en CPU con onnxruntime (CPUExecutionProvider) sin dependencias de PyTorch.
- Dos variantes con distinto coste: B3 y B6, con vectores de referencia independientes entre si.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales de vision o lenguaje; no son aplicables a este tipo de modelo.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Verificacion de identidad por voz en autenticacion telefonica: se calcula el embedding del audio entrante con b3.onnx o b6.onnx, se normaliza L2 y se compara por producto escalar con el vector de referencia del usuario; un umbral calibrado decide si la voz coincide.
- Control de acceso a aplicaciones o dispositivos: enrolar al usuario con una grabacion autorizada, almacenar el embedding (192 float32) y validar cada intento de acceso con inferencia ONNX en CPU de baja latencia.
- Diarizacion de reuniones: extraer un embedding por segmento de audio y agrupar por similitud coseno para separar participantes; el eje de muestras dinamico permite procesar segmentos de duracion variable sin redimensionar.
- Moderacion y deteccion de suplantacion en plataformas de audio: comparar la voz de un clip subido con el perfil registrado del creador para detectar cuentas falsas o suplantaciones.
- Procesado por lotes en servidores sin GPU: al ejecutarse con onnxruntime en CPU, permite indexar grandes volumenes de grabaciones (archivos de llamadas, podcasts, audios de soporte) generando embeddings almacenables en bases vectoriales.
- Pipelines de analisis forense o de calidad de audio: usar la similitud entre embeddings de distintas grabaciones para agrupar fragmentos de una misma fuente sonora antes de un analisis posterior.
- Integracion en aplicaciones embebidas o de borde: el formato ONNX con preprocesado incluido reduce dependencias y facilita el despliegue en entornos con recursos limitados, eligiendo b3 para menor coste o b6 cuando se priorice la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; los archivos son FP32 y el repositorio completo ocupa 0,1 GB, por lo que el peso en memoria de cada variante es de ese orden.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el ejemplo oficial usa CPUExecutionProvider, lo que indica que la ejecucion en CPU es viable sin GPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider documentado), con backend ONNX compatible con otros proveedores de ejecucion; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Preprocesado de audio: no requiere librerias adicionales mas alla del manejo de arrays float32, al estar incluido en el grafo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables (por ejemplo, otros sistemas de speaker embedding como ECAPA-TDNN o WavLM-based). La comparativa se limita a las dos variantes incluidas en el propio repositorio:

| Parametro | ReDimNet2 B3 ONNX | ReDimNet2 B6 ONNX |
|---|---|---|
| Checkpoint original | B3 VB2 Vox2 CNC2 | B6 VB2 Vox2 CNC2 |
| Formato | ONNX opset 17, FP32 | ONNX opset 17, FP32 |
| Dimension de embedding | 192 | 192 |
| Entrada | PCM mono 16 kHz, eje dinamico | PCM mono 16 kHz, eje dinamico |
| Licencia | MIT | MIT |
| Rendimiento (EER, etc.) | no disponible | no disponible |
| Compatibilidad de embeddings | Vectores de referencia propios de B3 | Vectores de referencia propios de B6; no mezclar con B3 |

## Limitaciones y advertencias

- Los embeddings de B3 y B6 no son intercambiables: hay que mantener vectores de referencia separados por modelo y comparar siempre embeddings generados por la misma variante.
- Los umbrales de similitud deben calibrarse para las condiciones acusticas concretas y el uso previsto; el autor advierte explicitamente de ello.
- Clips cortos, ruido, hablantes solapados y ataques de replay pueden provocar errores de verificacion.
- Riesgo de falsos positivos y falsos negativos en verificacion: el modelo no incorpora deteccion de replay ni anti-spoofing, por lo que no debe usarse como unico mecanismo de seguridad.
- Los embeddings son datos sensibles desde el punto de vista biometrico: el autor recomienda usar grabaciones con consentimiento y protegerlos como informacion sensible.
- No se incluyen grabaciones de enrolamiento ni perfiles de hablante en el repositorio.
- No hay informacion sobre sesgos por acento, genero, edad o idioma en la documentacion disponible.
- La licencia MIT permite uso comercial, pero el modelo deriva de checkpoints de Palabra.ai (copyright 2026) y la exportacion es no oficial: conviene verificar las condiciones del proyecto upstream antes de desplegarlo en produccion.
- No se documentan tasas de alucinacion (no aplicable a un modelo de embedding) ni cobertura de idiomas.
- El repositorio se publico el 2026-12-31 con 0 descargas y 0 likes: es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kong-77/ReDimNet2-B3-B6-ONNX
- Repositorio upstream ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- Checkpoint B3 VB2 Vox2 CNC2: https://github.com/PalabraAI/redimnet2/releases/download/v1.0.0/b3-vb2%2Bvox2%2Bcnc2_v0-lm.pt
- Checkpoint B6 VB2 Vox2 CNC2: https://github.com/PalabraAI/redimnet2/releases/download/v1.0.0/b6-vb2%2Bvox2%2Bcnc2_v0-lm.pt
