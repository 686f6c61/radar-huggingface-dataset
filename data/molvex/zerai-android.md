# Molvex/ZerAI-Android

## Resumen

ZerAI Android es una aplicación Android de inferencia local de modelos de lenguaje y multimodal, desarrollada por Molvex, que se distribuye como APK cerrado (versión 0.11.9, 92.245.475 bytes) a través de este repositorio de Hugging Face. No es un modelo de lenguaje en sí: el repositorio contiene el binario de la app, su licencia EULA propietaria (zerai-proprietary-eula), los avisos de licencias de terceros y los scripts de verificación, pero no pesos del modelo. El usuario importa o descarga sus propios modelos GGUF, MNN o LiteRT-LM desde un mercado integrado basado en Hugging Face.

La propuesta diferencial es la inferencia completamente offline en el dispositivo: el motor propietario BigMoeOnEdge, construido sobre llama.cpp/ggml, MNN y LiteRT-LM, permite ejecutar modelos MoE grandes en móviles arm64-v8a con Android 10 o superior, con soporte opcional de Vulkan y una ruta experimental para la NPU Hexagon de Qualcomm. Según el autor, un MediaTek Dimensity 9400 Plus con 12 GB de memoria RAM alcanza unos 6 tok/s con Qwen4 35B A3B y hasta 60 tok/s con aceleración por borrador (LFM3 + DFlash2).

El interés actual radica en que concentra en una sola app capacidades que normalmente requieren varios proyectos: chat multilingüe (chino e inglés), modo agente con llamadas a herramientas y terminal Linux local sin root, generación de imagen, vídeo y música, reconocimiento y síntesis de voz offline, y una capa de privacidad con procesamiento local por defecto. Su licencia, sin embargo, impide el uso comercial, la modificación y la redistribución, lo que lo sitúa fuera del ecosistema open source pese a estar alojado en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; app Android con motor BigMoeOnEdge y backends llama.cpp/ggml, MNN y LiteRT-LM) |
| Parámetros totales | no disponible (el APK no incluye pesos; los modelos se descargan o importan por el usuario) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible de forma explícita; compatible con ficheros GGUF cuantizados según el runtime (llama.cpp) |
| Idiomas soportados | zh, en |
| Licencia | zerai-proprietary-eula (licencia propietaria de ZerAI; uso no comercial) |
| Formato de pesos | no aplica al repositorio; la app carga GGUF, MNN y LiteRT-LM |

Datos adicionales del artefacto:

| Parámetro | Valor |
|---|---|
| Versión | 0.11.9 (versionCode 1109) |
| Paquete | com.molvex.zerlos.ai |
| Arquitectura | solo arm64-v8a |
| Requisitos | Android 10 o superior (minSdk 29), targetSdk 34 |
| Tamaño del APK | 92.245.475 bytes (87,97 MiB) |
| SHA-256 del APK | e300a42aeb8386a8e7424b35db2334e50af088e39b00e13c37b3faab164a1d4e |
| Firma | APK Signature Scheme v3; SHA-256 del certificado a97b263b0e6a995260d8053e5178167ae2ae571e55d0f29375da068e4b259f71 |

## Arquitectura y entrenamiento

No aplica: este repositorio no publica un modelo entrenado, sino una aplicación. El motor de inferencia BigMoeOnEdge (Apache-2.0, según los avisos de terceros) se apoya en llama.cpp/ggml (MIT), MNN (Apache-2.0) y LiteRT-LM (Apache-2.0), con backend Vulkan y una ruta experimental hacia la NPU Hexagon. El APK está ofuscado con R8 e incluye un guard nativo de integridad y comprobaciones sobre código crítico. Las licencias de terceros citadas incluyen stable-diffusion.cpp (MIT), audio.cpp (Apache-2.0), PRoot (GPL-2.0-or-later, ejecutado como subproceso independiente), talloc (LGPL-3.0-or-later) y componentes derivados de MobiInfer-Android (Apache-2.0 con cláusulas comerciales adicionales).

No hay información sobre dataset, número de tokens, técnica de ajuste ni proceso de alineación, porque la app delega el cómputo en modelos de terceros que el usuario elige. El autor declara cifras de rendimiento orientativas: 6 tok/s para Qwen4 35B A3B en un Dimensity 9400 Plus con 12 GB de RAM, y hasta 60 tok/s con decodificación especulativa mediante LFM3 como modelo borrador y DFlash2. No se han publicado metodologías de medición ni entornos reproducibles.

## Capacidades

- Chat local multilingüe en chino e inglés sobre modelos GGUF, MNN o LiteRT-LM importados por el usuario.
- Inferencia offline por defecto, sin cuenta ni conexión obligatoria.
- Modo agente con llamadas a herramientas y razonamiento en varios pasos, con tres niveles de prompt (S, M y L) según la densidad de inteligencia del modelo elegido.
- Terminal Linux local sin root mediante PRoot: descarga inicial de unos 4 MB del entorno, lectura y escritura de ficheros, ejecución de comandos y confirmación previa para comandos peligrosos.
- Búsqueda web invocada por el propio modelo dentro del flujo de herramientas del agente.
- Generación de imágenes (Z-Image Turbo, Qwen-Image 2.1 Turbo, FLUX.3 Klein), vídeo (Wan2.1, Wan2.2, LingBot Video) y música (ACE-Music, YuE2), igual que en el chat con barra de modos.
- Multimodalidad local de entrada: descripción de imágenes, extracción de fotogramas de vídeo y análisis de audio.
- Voz offline: reconocimiento con TinyASR y síntesis neuronal con NeuTTS Mini 1, con paquete de voz descargable de unos 150 MB.
- Modo decisión: recomendaciones con motivos y avisos de riesgo a partir de una descripción de la elección y las preocupaciones del usuario.
- Ajuste de parámetros de muestreo por modelo y por modo (chat/agente por pensado/no pensado), con valores recomendados predefinidos para LFM3 1.7B y Qwen4 35B A3B.
- Panel de ficheros de espacio de trabajo integrado en la vista del modelo en modo agente: ver, editar, crear, renombrar y eliminar.
- Mercado de modelos con espejo de Hugging Face: búsqueda, tendencias, descargas con reanudación y tiempo restante estimado.

## Casos de uso

- Asistencia conversacional sin conexión en dispositivos gestionados o entornos con conectividad limitada: el chat funciona en local sobre modelos GGUF importados, sin enviar datos a servidores ni exigir cuenta de usuario.
- Automatización de tareas en el propio teléfono mediante el modo agente y la terminal PRoot: el modelo puede encadenar llamadas a herramientas, leer y escribir ficheros en el espacio de trabajo y ejecutar comandos locales sin root, con confirmación previa en los comandos de riesgo.
- Búsqueda y síntesis de información con internet intermitente: el modelo decide cuándo invocar la búsqueda como una herramienta más y presenta los resultados en las mismas tarjetas de herramientas, útil en estudios o trabajo de campo.
- Privacidad por diseño en sectores regulados: dado que la inferencia y el tratamiento de ficheros ocurren en el dispositivo y no hay registro obligatorio, encaja en flujos donde no se permite sacar documentos del terminal.
- Creación de medios en movilidad: generación de imágenes, vídeos cortos y música desde la barra de modos del chat, con resultados guardados automáticamente en Download/ZerAI/Media y modelos de cuantización reducida recomendados para móviles.
- Interacción por voz manos libres: dictado y lectura con TinyASR y NeuTTS Mini 1 integrados en el campo de entrada, sin depender de servicios TTS del sistema.
- Apoyo a la decisión en el dispositivo: el modo decisión recibe una descripción de alternativas y preocupaciones y devuelve recomendación, motivos y riesgos, útil para consultas personales o profesionales sin salida de red.
- Evaluación y prototipado de modelos locales por parte de desarrolladores: el mercado de modelos y el ajuste por modelo y modo permiten comparar distintos GGUF/MNN/LiteRT-LM en el mismo dispositivo antes de integrarlos en otras soluciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cifras orientativas de velocidad: aproximadamente 6 tok/s con Qwen4 35B A3B en un Dimensity 9400 Plus con 12 GB de RAM, y hasta unos 60 tok/s con decodificación especulativa mediante LFM3 + DFlash2. No constan condiciones de prueba detalladas, longitudes de prompt ni comparativas entre dispositivos.

## Requisitos de hardware

- Dispositivo: exclusivamente arm64-v8a con Android 10 o superior (minSdk 29, targetSdk 34). No soporta 32 bits, emuladores ni x86.
- Memoria: la referencia del autor es un Dimensity 9400 Plus con 12 GB de RAM ejecutando Qwen4 35B A3B; los requisitos exactos de VRAM/RAM por modelo dependen del GGUF/MNN/LiteRT-LM importado.
- Aceleradores: backend Vulkan y ruta experimental para la NPU Hexagon (Qualcomm), con disponibilidad dependiente de la máquina concreta.
- Paquete de voz offline: unos 150 MB adicionales, descargable desde ajustes y separado del mercado de modelos.
- Terminal local: descarga inicial de unos 4 MB del entorno Linux y rootfs Alpine obtenido de la propia app; después funciona sin conexión.
- Despliegue: el repositorio solo ofrece el APK firmado (firma v3) con instalación manual tras habilitar la instalación de aplicaciones desconocidas. No se publican opciones alternativas como vLLM, Ollama o TGI, ni cifras de latencia por token más allá de las tasas de generación mencionadas.
- La versión 0.11.9 no ha pasado por validación en la totalidad de dispositivos; las capacidades de NPU, generación de imagen/vídeo y terminal son experimentales o dependen del modelo concreto.

## Comparativa con modelos similares

| Aspecto | ZerAI Android | Llama.cpp móvil (por ejemplo ChatML/Maid) | Ollama en escritorio | Armada/Ollama con frontends móviles |
|---|---|---|---|---|
| Naturaleza | App Android cerrada con motor propio | Bibliotecas/runtime open source | Servidor de inferencia local | Aplicaciones de terceros |
| Licencia | EULA propietaria, no comercial | MIT (llama.cpp/ggml) | MIT | Variable |
| Modelos soportados | GGUF, MNN, LiteRT-LM importados | GGUF | GGUF y otros | GGUF |
| Plataforma | Android arm64-v8a | Multiplataforma | Linux, macOS, Windows | Multiplataforma |
| Funciones integradas | Agente, terminal PRoot, generación de medios, voz offline | Solo inferencia | API local HTTP | Variable |
| Uso comercial | No permitido sin licencia | Permitido | Permitido | Según el frontend |
| Disponibilidad | APK en Hugging Face | Repositorios públicos | Instaladores públicos | Repositorios públicos |

Las cifras concretas de parámetros, contexto y rendimiento de los modelos que ejecuta la app dependen de los ficheros GGUF/MNN/LiteRT-LM importados; no se dispone de datos adicionales para compararlos directamente.

## Limitaciones y advertencias

- No es un proyecto open source: el APK es un binario cerrado bajo licencia propietaria; no se conceden derechos sobre el código fuente ni se permite descompilar, volver a empaquetar ni eliminar la firma o la comprobación de integridad.
- Uso comercial restringido: la licencia no permite la distribución ni el uso comercial sin autorización del autor y de los titulares de componentes de terceros como MobiInfer.
- Dependencias GPL/LGPL en terceros (PRoot, talloc) y descarga externa del rootfs Alpine con BusyBox y apk-tools; conviene revisar THIRD_PARTY_LICENSES.md antes de distribuir cualquier derivado.
- Idiomas soportados limitados a chino e inglés; no hay información de calidad para otras lenguas.
- Riesgo de alucinación y de uso incorrecto de herramientas no cuantificado: no hay benchmarks ni evaluación pública del modo agente ni de la ejecución de comandos.
- Compatibilidad limitada: solo arm64-v8a, Android 10+, sin emuladores ni x86; la versión 0.11.9 no está validada en todos los dispositivos y algunas funciones (NPU Hexagon, generación de imagen/vídeo, terminal) son experimentales.
- La instalación manual de un APK fuera de tiendas oficiales conlleva riesgos de seguridad añadidos; el autor publica SHA-256 y huella del certificado, pero no hay auditoría independiente publicada.
- La ausencia de benchmarks y de metodología de medición impide verificar las cifras de 6 tok/s y 60 tok/s en otros dispositivos; no deben extrapolarse.
- Los modelos con etiquetas think (modo de razonamiento) se gestionan mediante ajustes por modelo y los niveles S/M/L del modo agente; no se documenta el comportamiento en producción.

## Enlaces

- [Hugging Face: Molvex/ZerAI-Android](https://huggingface.co/Molvex/ZerAI-Android)
- [Licencia del repositorio](https://huggingface.co/Molvex/ZerAI-Android/blob/main/LICENSE)
- [ZerAI_0.11.9.apk](https://huggingface.co/Molvex/ZerAI-Android/blob/main/ZerAI_0.11.9.apk)
- [version.json](https://huggingface.co/Molvex/ZerAI-Android/blob/main/version.json)
- [SHA256SUMS.txt](https://huggingface.co/Molvex/ZerAI-Android/blob/main/SHA256SUMS.txt)
- [CHANGELOG.md](https://huggingface.co/Molvex/ZerAI-Android/blob/main/CHANGELOG.md)
- [PRIVACY.md](https://huggingface.co/Molvex/ZerAI-Android/blob/main/PRIVACY.md)
- [SECURITY.md](https://huggingface.co/Molvex/ZerAI-Android/blob/main/SECURITY.md)
- [THIRD_PARTY_LICENSES.md](https://huggingface.co/Molvex/ZerAI-Android/blob/main/THIRD_PARTY_LICENSES.md)
