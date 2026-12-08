# bonsaiai/RTMDet-s

## Resumen

RTMDet-s es un detector de objetos de la familia RTMDet (Real-Time Models for Detection) desarrollado originalmente por OpenMMLab dentro del ecosistema MMDetection. El modelo identifica objetos en imágenes devolviendo cajas delimitadoras y etiquetas entre las 80 clases de COCO, con un rendimiento declarado de 44,6 AP de caja. Con 8,9 millones de parámetros y una resolución de entrada de 640x640, está disenado para inferencia en tiempo real en hardware modesto.

Esta ficha concreta, publicada por el usuario `bonsaiai`, no es el modelo original en formato PyTorch ni ONNX, sino una conversión cuantizada derivada de `bukuroo/RTMDet-ONNX` para ejecutarse exclusivamente con la herramienta bonsaiai sobre aceleradores Apple Neural Engine (Core AI) y CPU (Core ML). Los ficheros incluidos son exportaciones `.coreai` y `.mlpackage` de aproximadamente 0,02 GB cada una, no pesos en safetensors ni GGUF.

La relevancia de este repositorio es acotada: sirve para desplegar RTMDet-s en Macs con chips Apple (M1 a M5 y variantes) sin necesidad de convertir el modelo previamente. No es utilizable con transformers, llama.cpp, vLLM ni ONNX Runtime, y su licencia Apache 2.0 hereda de MMDetection.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMDet (detector de objetos, familia CNN con cuello CSPNeXt y cabeza de deteccion densa) |
| Parametros totales | 8,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | exportacion FP16 (`fp16-640` en el nombre de los artefactos); no se detallan otras precisiones |
| Idiomas soportados | no aplica (modelo de vision); etiquetas COCO en ingles |
| Licencia | Apache 2.0 (heredada de MMDetection) |
| Formato de pesos | Core AI (`.coreai/v4`), Core ML (`.mlpackage/v4`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

RTMDet-s es un detector de una etapa de la familia RTMDet, que emplea un backbone CSPNeXt con bloques de convolucion y un cuello de agregacion de caracteristicas tipo CSPPAFPN, seguido de una cabeza de deteccion densa con asignacion dinamica de etiquetas y coste de coincidencia. El modelo original se entrena sobre COCO (118.000 imagenes de entrenamiento, 80 clases) y alcanza 44,6 AP de caja segun la model card. No se detallan en la informacion disponible el numero exacto de tokens, la composicion del dataset mas alla de COCO, ni si hubo etapas de refinamiento posteriores.

La innovacion de este repositorio no esta en la arquitectura sino en el empaquetado: los pesos originales se han convertido y cuantizado a FP16 para dos formatos de ejecucion en Apple, Core AI (para Apple Neural Engine) y Core ML (para CPU). La conversion parte del commit `aa91dbccc283db36b2c250a1d91ba9518db553da` de `bukuroo/RTMDet-ONNX`. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas, dado que no es un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas delimitadoras y etiquetas entre las 80 clases de COCO.
- Rendimiento declarado de 44,6 AP de caja sobre COCO.
- Entrada de imagen fija de 640x640 pixeles.
- Ejecucion en Apple Neural Engine (Core AI) en macOS 27 o posterior, con compilacion anticipada por chip (`coreai-h13g` M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y variantes c/s/d).
- Ejecucion en CPU mediante Core ML en cualquier sistema operativo que soporte bonsaiai.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, vision-lenguaje, audio ni modo thinking: es exclusivamente un detector de objetos.

## Casos de uso

- Deteccion de objetos en aplicaciones macOS nativas: integracion mediante `bonsaiai-image detect -m RTMDet-s`, aprovechando el Neural Engine de los chips Apple para inferencia local sin conexion.
- Procesamiento por lotes de imagenes en pipelines de escritorio: el modelo se ejecuta en CPU via Core ML en cualquier sistema operativo soportado por bonsaiai, util para preetiquetar datasets o generar anotaciones preliminares.
- Vision por computador en el borde (edge) en Macs: al ocupar 0,2 GB en memoria y descargar solo 0,02 GB, es viable en equipos con 8 GB de RAM para tareas de conteo, localizacion y filtrado en tiempo real.
- Prototipado rapido de demos de deteccion: la instalacion via `hf download bonsaiai/RTMDet-s --include "amd-xdna2/*"` o el uso directo con la CLI de bonsaiai permite validar un detector COCO sin entrenar ni convertir nada.
- Automatizacion de catalogacion de imagenes: clasificar y localizar objetos en bibliotecas fotograficas locales con las 80 clases de COCO, sin enviar datos a la nube.
- Sistemas de control de calidad visual en produccion artesanal: detectar presencia y posicion de objetos en capturas de camara dentro de flujos automatizados en macOS.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| COCO box AP (RTMDet-s) | 44,6 AP |

No se han publicado en la informacion disponible resultados desglosados por clase, latencia, throughput ni comparativas numericas con otros detectores. El unico dato de rendimiento proporcionado por el autor es el AP de caja sobre COCO.

## Requisitos de hardware

- Memoria en ejecucion: 0,2 GB segun la model card.
- Descarga: 0,02 GB (solo se descarga la parte que la NPU de la maquina ejecuta).
- Memoria minima de maquina para la que bonsaiai selecciona el modelo: 8 GB.
- Apple Neural Engine: Macs con Core AI (macOS 27 o posterior), chips M1 a M5 y variantes; carpetas `coreai` y `coreai-<chip>` con compilacion anticipada por chip.
- CPU: cualquier sistema operativo que bonsaiai soporte, mediante `coreml` y su ejecutor propio.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el modelo no se ejecuta en CUDA.
- Opciones de despliegue: exclusivamente la herramienta bonsaiai (CLI `bonsaiai-image detect`); no compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | COCO AP | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| RTMDet-s (bonsaiai) | 8,9 M | 640x640 | 44,6 | Core AI / Core ML | Apache 2.0 | Apple NPU / CPU |
| RTMDet-s (original MMDetection) | 8,9 M | 640x640 | 44,6 | PyTorch | Apache 2.0 | CUDA / CPU |
| bukuroo/RTMDet-ONNX | 8,9 M | 640x640 | no disponible | ONNX | Apache 2.0 | ONNX Runtime |

La comparativa se limita a variantes del mismo modelo porque la informacion disponible no incluye datos de otros detectores. La diferencia practica entre las tres versiones es el formato de ejecucion: la de bonsaiai solo funciona en Apple Neural Engine o CPU via Core ML, mientras que la original y la ONNX son portables a otras plataformas.

## Limitaciones y advertencias

- El modelo solo se ejecuta con la herramienta bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y `config.json` no es una configuracion de transformers.
- Requiere macOS 27 o posterior para el Neural Engine; en CPU depende de los sistemas operativos que bonsaiai soporte.
- No hay soporte para GPU NVIDIA ni CUDA, lo que descarta su uso en servidores con A100, H100 o RTX.
- Es un detector puro: no genera texto, no razona y no soporta tool calling ni agentes.
- Las etiquetas son las 80 clases de COCO en ingles; no hay soporte multilingue ni clasificacion abierta.
- Riesgo de falsos positivos y negativos inherente a un detector de 8,9 M de parametros; no se documentan umbrales de confianza ni calibracion en la informacion disponible.
- La cuantizacion a FP16 puede introducir una ligera perdida de precision respecto al modelo original en PyTorch, aunque no se cuantifica en la model card.
- Licencia Apache 2.0 permite uso comercial, pero los artefactos derivados deben mantener la misma licencia y atribucion a MMDetection.
- No se documentan sesgos especificos del dataset COCO mas alla de los conocidos de la propia coleccion (desbalance de clases, sesgo geografico y cultural).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bonsaiai/RTMDet-s
- Modelo base: https://huggingface.co/bukuroo/RTMDet-ONNX
- Repositorio de la herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia de MMDetection: https://github.com/open-mmlab/mmdetection/blob/main/LICENSE
