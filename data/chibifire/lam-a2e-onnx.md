# chibifire/lam-a2e-onnx

## Resumen

LAM-A2E ONNX es una conversión a formato ONNX del modelo LAM_audio2exp (Audio2Expression) de 3DAIGC, un sistema de animación facial que transforma audio de voz en pesos de blendshapes faciales (52 canales) a 30 fps. El modelo original, desarrollado por el equipo AIGC3D, resuelve el problema de generar animación facial sincronizada con el habla sin necesidad de captura de movimiento, lo que lo hace útil para avatares digitales, VTubers y aplicaciones de personajes animados.

Esta versión concreta, publicada por el usuario chibifire, es una conversión de los pesos originales a un único archivo ONNX de 202 MB (el repo completo ocupa 0,8 GB) que puede ejecutarse en CPU o GPU mediante ONNX Runtime. Los pesos se almacenan en fp16 pero se convierten a fp32 al cargar, de modo que toda la aritmética es fp32 y la salida difiere como máximo 5e-4 del modelo original en una escala 0–1. La conversión no añade entrenamiento ni datos nuevos: solo cambia el formato y la precisión de almacenamiento.

La relevancia de esta versión radica en su portabilidad: al ser un único archivo ONNX con entradas y salidas bien definidas, puede integrarse en aplicaciones de escritorio o móviles sin necesidad de un entorno PyTorch completo, lo que facilita su uso en herramientas como Anime Atelier Companion, que lo descarga para "hornear" clips de voz en animación facial en la máquina del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de audio a expresión facial (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 34.133 muestras (64 frames a 30 fps, 16 kHz mono) |
| Tipos de cuantizacion | Pesos almacenados en fp16, aritmética en fp32 |
| Idiomas soportados | No disponible (el modelo procesa audio, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), archivo único de 202 MB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, mecanismos de atención, etc.). Se sabe que es un modelo de audio a expresión facial que recibe dos entradas: un tensor de audio float32 de forma `[batch, 34133]` (16 kHz mono, equivalente a 64 frames a 30 fps) y un tensor de identidad float32 de forma `[batch, 12]` que representa un estilo de habla one-hot (el estilo por defecto upstream es el 0). La salida es un tensor `expression` float32 de forma `[batch, 64, 52]` con valores en el rango 0–1, en el orden de canales definido por `channels.json`.

El entrenamiento original fue realizado por los autores upstream de 3DAIGC, pero los datos de entrenamiento no han sido divulgados. La conversión a ONNX se hizo mediante exportación de PyTorch a ONNX opset 17, con los pesos almacenados en fp16 y convertidos a fp32 una vez al cargar. No se menciona el uso de RLHF, DPO ni técnicas de alineación, lo cual es coherente con un modelo de regresión audio→blendshapes. El post-procesado que aplica el código upstream en Python (amortiguación de boca en silencio, suavizado Savitzky-Golay, simetría izquierda/derecha y parpadeos aleatorios) no está incluido en este archivo ONNX y debe implementarse aparte si se desea.

## Capacidades

- Generación de pesos de blendshapes faciales (52 canales) a partir de audio de voz a 30 fps.
- Procesamiento en streaming: el audio se avanza en ventanas de 1 segundo (16.000 muestras) y se conservan los últimos 30 frames de cada ventana.
- Ejecución en CPU o GPU mediante ONNX Runtime.
- Ventanas independientes, lo que permite paralelizar el procesamiento.
- Control de estilo de habla mediante un vector one-hot de 12 dimensiones (estilo 0 por defecto).
- No incluye post-procesado (suavizado, parpadeos, simetría) ni capacidades de texto, visión, tool calling o razonamiento.

## Casos de uso

- Animación de avatares en tiempo real o diferido: el modelo convierte grabaciones de voz en animación facial sincronizada, adecuado para VTubers, asistentes virtuales o personajes de videojuegos que necesitan mover la boca al hablar sin captura de movimiento.
- Integración en aplicaciones de escritorio: al ser un único archivo ONNX de 202 MB que corre en ONNX Runtime, puede embeberse en apps como Anime Atelier Companion para generar animación facial localmente sin depender de servicios en la nube.
- Producción de contenido para vídeo: permite "hornear" clips de voz en animación facial para vídeos explicativos, doblaje o cortos animados, procesando el audio por ventanas de 1 segundo.
- Prototipado rápido de personajes: al aceptar un vector de estilo one-hot de 12 dimensiones, se pueden generar variaciones de expresión de habla para distintos personajes sin reentrenar.
- Pipelines de generación de vídeo con audio: el modelo puede actuar como etapa intermedia que recibe audio TTS y produce blendshapes que alimentan un motor de renderizado 3D o 2D.
- Investigación en animación facial: al ser una conversión fiel del modelo upstream (diferencia máxima 5e-4 en escala 0–1), sirve como referencia reproducible para comparar métodos de audio2expression en entornos sin PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX ocupa 202 MB con pesos en fp16, por lo que la huella en memoria es reducida (del orden de cientos de MB en fp32 tras la conversión al cargar).
- GPU recomendadas: no se especifican modelos concretos; el modelo puede ejecutarse en CPU o GPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, por el tamaño reducido del archivo (202 MB), es apto para GPUs de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo upstream 3DAIGC/LAM_audio2exp es el mismo modelo en formato PyTorch (no ONNX), con pesos en fp32 y post-procesado incluido en el código Python; esta versión ONNX difiere en formato, precisión de almacenamiento (fp16) y ausencia de post-procesado. No se conocen otros modelos de audio2expression comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- No incluye el post-procesado del upstream (amortiguación de boca en silencio, suavizado Savitzky-Golay, simetría izquierda/derecha y parpadeos aleatorios); sin él, la animación puede ser menos natural.
- Los datos de entrenamiento no han sido divulgados, por lo que no se puede evaluar sesgos ni cobertura lingüística o de estilos de habla.
- El modelo solo procesa audio; no tiene capacidades de texto, visión ni razonamiento.
- La entrada de audio debe ser exactamente 16 kHz mono y de 34.133 muestras por ventana; no se documenta comportamiento con otras frecuencias o duraciones.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución (ver `NOTICE.md`) y citar el paper upstream (`CITATION.cff`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- La salida está en el orden de canales de `channels.json`, que no se incluye en la información proporcionada; es necesario obtenerlo del repositorio upstream para interpretar los blendshapes.

## Enlaces

- Hugging Face: https://huggingface.co/chibifire/lam-a2e-onnx
- Modelo base: https://huggingface.co/3DAIGC/LAM_audio2exp
- Código fuente upstream: https://github.com/aigc3d/LAM_Audio2Expression
- Paper upstream (referenciado en CITATION.cff): no disponible como enlace directo en la información proporcionada.
