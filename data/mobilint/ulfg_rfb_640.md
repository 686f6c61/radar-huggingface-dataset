# mobilint/ULFG_RFB_640

## Resumen

ULFG_RFB_640 es un modelo de detección de rostros ultraligero, publicado por mobilint en formato ONNX y empaquetado para su toolchain de compilación MXQ (variante `aries-rb`). El modelo deriva del proyecto open source Ultra-Light-Fast-Generic-Face-Detector-1MB de linzaer, un detector genérico de caras basado en una red convolucional tipo SSD con backbone reducido, diseñado para ejecutarse en dispositivos con recursos muy limitados.

El repositorio de mobilint no contiene pesos en safetensors ni GGUF, sino un artefacto compilado MXQv7 de 2.254.076 bytes (aproximadamente 2,15 MiB) con SHA-256 `4e227569ef30cec6a1b130dcee4c6f93d5b212b3a788f82f966c231f8c05241f`. La model card documenta una verificación de release (release 1.5.1, run `20261205T101744Z-9360e066`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación de WIDER FACE con 3226 muestras, obteniendo un `hard_ap` de 0,54463 y una retención del 99,58 % respecto al modelo de referencia.

Su relevancia es acotada pero clara: se trata de un detector de caras de tamaño mínimo pensado para inferencia en el borde (edge), con modos de ejecución `single`, `multi`, `global4` y `global8` soportados por el runtime de mobilint. No es un modelo de lenguaje ni un modelo multimodal generativo; es un componente de visión por computador para pipelines de detección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos convolucional tipo SSD de una etapa (backbone ultraligero del proyecto ULFG), compilado a MXQv7 |
| Parametros totales | No disponible (el artefacto MXQ ocupa 2.254.076 bytes; el proyecto original se denomina "1MB") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible de forma explícita; el artefacto es un binario compilado MXQv7 para el toolchain de mobilint |
| Idiomas soportados | No disponible (no aplica; modelo de detección visual) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto compilado `aries-rb/`); el proyecto original se distribuye en ONNX |
| Entrada | Imagen de 640 px (según el nombre del modelo, `_640`) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Tarea (pipeline) | `object-detection` (detección de rostros) |
| Librería | `mobilint` |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

ULFG_RFB_640 hereda la arquitectura del Ultra-Light-Fast-Generic-Face-Detector-1MB: un detector de una sola etapa con estructura SSD y un backbone convolucional muy reducido (variante RFB, Receptive Field Block, que amplía el campo receptivo mediante convoluciones dilatadas). El modelo produce cajas delimitadoras y puntuaciones de confianza para rostros en imágenes de entrada de 640 píxeles, lo que explica el sufijo `_640` del identificador.

No se dispone en la información proporcionada de detalles sobre el número de tokens, la composición del dataset de entrenamiento original, ni sobre si hubo etapas de ajuste fino o destilación. La model card únicamente documenta el proceso de compilación y verificación de release de mobilint: el modelo se compila con el toolchain `2ce0bc8a4676` en modo de esquema de inferencia `all`, generando el artefacto MXQv7 con los cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). La evaluación se realiza con el protocolo `widerface/widerface-hard-ap@1` sobre el conjunto `widerface/val/all-3226`.

## Capacidades

- Detección de rostros en imágenes: devuelve cajas delimitadoras y puntuaciones de confianza para caras.
- Detección en imágenes de 640 píxeles de resolución de entrada.
- Ejecución en cuatro modos de core (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelización o asignación de recursos en el acelerador de mobilint.
- Inferencia en dispositivos de borde mediante el runtime y toolchain propietarios de mobilint (formato MXQv7).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para detección.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Control de acceso y verificación de presencia: el detector localiza rostros en fotogramas de 640 px para activar un flujo posterior de reconocimiento facial o de autenticación, ejecutándose en el propio dispositivo sin enviar imágenes a la nube.
- Anonimización de vídeo en el borde: integrado en una cámara o gateway, detecta caras en tiempo real para aplicar desenfoque o pixelado antes de almacenar o transmitir el vídeo, cumpliendo requisitos de privacidad.
- Analítica de aforo y conteo de personas: al detectar rostros en escenas controladas (interiores, pasillos, comercios) permite estimar ocupación y generar alertas cuando se supera un umbral.
- Automatización de flujos de captura documental o selfies: en aplicaciones móviles o kioscos, el detector comprueba que hay una cara bien encuadrada antes de disparar la captura, reduciendo rechazos posteriores.
- Filtrado previo en pipelines de visión: como primera etapa de bajo coste, descarta fotogramas sin rostros antes de invocar modelos más pesados de reconocimiento o análisis facial, ahorrando cómputo.
- Sistemas de videovigilancia con recursos limitados: al ocupar aproximadamente 2,15 MiB el artefacto compilado, es adecuado para cámaras IP, SoCs de bajo consumo o aceleradores dedicados donde no cabe un detector de mayor tamaño.
- Detección de caras en aplicaciones de realidad aumentada: localiza la región facial para anclar filtros o superposiciones en tiempo real en dispositivos con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

La model card documenta un único resultado de evaluación, obtenido en la verificación de release 1.5.1 sobre WIDER FACE (conjunto de validación, 3226 muestras):

| Metrica | Valor | Protocolo | Dataset |
|---|---|---|---|
| hard_ap | 0,54463 | widerface/widerface-hard-ap@1 | widerface/val/all-3226 |
| Retención de hard_ap | 99,57582960051191 % | Respecto al modelo de referencia | widerface/val/all-3226 |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, easy o medium AP de WIDER FACE, ni métricas de latencia o throughput). No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El artefacto MXQv7 ocupa 2.254.076 bytes (aproximadamente 2,15 MiB), por lo que el modelo es extremadamente pequeño y cabe holgadamente en cualquier acelerador o SoC con unos pocos megabytes de memoria disponible.
- GPU recomendadas: no se especifican en la información proporcionada. El formato MXQv7 está orientado al toolchain y runtime de mobilint (variante `aries-rb`), no a GPUs de propósito general.
- Compatibilidad con GPU de consumo: no disponible. Al no publicarse pesos en ONNX, safetensors ni GGUF en este repositorio, no se puede confirmar la ejecución directa en RTX 4090 u otras GPU de consumo sin recurrir al proyecto original de linzaer.
- Opciones de despliegue: runtime y toolchain de mobilint con soporte para MXQv7 y los modos `single`, `multi`, `global4` y `global8`. Para el modelo original en ONNX, el proyecto de linzaer ofrece su propio flujo de inferencia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector de objetos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia y disponibilidad) para construir una comparativa rigurosa. Como referencia cualitativa, el propio repositorio cita el proyecto origen Ultra-Light-Fast-Generic-Face-Detector-1MB de linzaer, del que deriva este artefacto, pero no se aportan métricas comparativas entre ambos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULFG_RFB_640 (mobilint) | No disponible (artefacto MXQ de 2.254.076 bytes) | No aplica | hard_ap 0,54463 en WIDER FACE val (3226 muestras) | MIT | Hugging Face (mobilint/ULFG_RFB_640), formato MXQv7 |
| Ultra-Light-Fast-Generic-Face-Detector-1MB (linzaer) | No disponible en la información | No aplica | No disponible en la información | No disponible en la información | GitHub (linzaer/ultra-light-fast-generic-face-detector-1mb) |
| Alternativas de detección facial | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada. Al ser un detector facial entrenado sobre datos no descritos en la model card, no se puede evaluar su comportamiento diferencial por género, edad, tono de piel u otras características.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección, especialmente en condiciones de baja iluminación, oclusión, ángulos extremos o rostros de pequeño tamaño (el `hard_ap` de 0,54463 sobre WIDER FACE hard indica un rendimiento moderado en los casos más difíciles).
- Limitaciones de contexto o idioma: no aplica (modelo de visión). La resolución de entrada está fijada en 640 px según el identificador; rostros muy pequeños en imágenes de alta resolución pueden no detectarse sin un escalado o tiling previo.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, modificación y redistribución con atribución y conservación del aviso de copyright. No obstante, el artefacto MXQv7 depende del toolchain y runtime de mobilint, cuyas condiciones de uso deben verificarse por separado.
- Caveats para producción: el repositorio no publica pesos en formatos estándar (ONNX, safetensors, GGUF) sino un binario compilado MXQv7 específico de la variante `aries-rb`; esto limita la portabilidad a otros hardware y obliga a usar el runtime de mobilint. El repositorio muestra 0 descargas y 0 likes, y el tamaño declarado es 0,0 GB, lo que sugiere un artefacto de publicación reciente o de nicho. La fecha de creación indicada (2026-12-16) debe tratarse con cautela.
- La evaluación se limita a un único punto de operación (`hard_ap` sobre WIDER FACE val) y no se aportan métricas de latencia, throughput ni consumo energético, datos críticos para decidir su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ULFG_RFB_640
- Proyecto origen (GitHub): https://github.com/linzaer/ultra-light-fast-generic-face-detector-1mb
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/ULFG_RFB_640
