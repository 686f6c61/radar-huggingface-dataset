# Molvex/ZerAI-Android

## Resumen

ZerAI Android es una aplicación de inferencia de modelos de lenguaje en local para dispositivos Android, distribuida por el autor Molvex a través de un repositorio de Hugging Face que contiene exclusivamente el APK cerrado (versión 0.11.1, unos 76,91 MiB, solo arm64-v8a). No es un modelo de pesos abiertos ni un proyecto de código abierto: el repositorio actúa como canal de descarga del binario y de su documentación legal, y los modelos deben importarse después en la propia aplicación (GGUF, MNN o LiteRT-LM).

El componente diferencial es su motor de inferencia propio, BigMoeOnEdge, que combina backends basados en llama.cpp con rutas Vulkan y una vía experimental para la NPU Hexagon de Qualcomm. El autor reporta cifras de rendimiento en un dispositivo con Dimensity 9400 Plus y 12 GB de RAM: aproximadamente 6 tokens/s ejecutando un modelo Qwen4 35B A3B (MoE con unos 3B activos) y hasta unos 60 tokens/s con aceleración por borrador LFM3 + DFlash2. La propuesta es privacidad por diseño: inferencia offline, sin cuenta obligatoria y sin salida de datos a la red.

Su relevancia ahora es acotada pero concreta: ocupa el nicho de ejecución de modelos MoE grandes y multimodalidad local en móvil, con una capa de agente y terminal Linux (PRoot + Alpine) que no es frecuente en aplicaciones de este tipo. Conviene leerlo, eso sí, como una distribución de software con licencia propietaria y no como un modelo evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación Android con motor de inferencia local BigMoeOnEdge; no se especifica la arquitectura de los modelos que ejecuta |
| Parametros totales | No aplica: el repositorio no distribuye pesos de modelo |
| Parametros activos | No aplica (no es un modelo MoE propio; ejecuta MoE de terceros, p. ej. Qwen4 35B A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la app acepta archivos GGUF; no se detallan formatos de cuantización concretos) |
| Idiomas soportados | Inglés y chino según metadatos del repositorio; la interfaz de la model card está en chino |
| Licencia | Propietaria: zerai-proprietary-eula (uso no comercial), con componentes de terceros bajo Apache-2.0, MIT, GPL-2.0-or-later y LGPL-3.0-or-later |
| Formato de pesos | No aplica: se distribuye un APK; los modelos se cargan en runtime como GGUF, MNN o LiteRT-LM |
| Versión | 0.11.1 (versionCode 1101) |
| Tamaño del paquete | 80.648.667 bytes (≈76,91 MiB) |
| Paquete y firma | `com.molvex.zerlos.ai`, arm64-v8a, Android 10+ (minSdk 29, targetSdk 34), firma v3 |
| SHA-256 del APK | `35d991b8ab12dfaf6a9071aa846cc3b7ea253add250a0ee575acd9ae9ddb7685` |
| SHA-256 del certificado | `a97b263b0e6a995260d8053e5178167ae2ae571e55d0f29375da068e4b259f71` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

No se publican datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste (RLHF, DPO u otros): el repositorio no contiene un modelo entrenado por el autor. Lo que sí se documenta es la capa de ejecución: BigMoeOnEdge, un motor de inferencia para dispositivo con soporte de GGUF (backend tipo llama.cpp/ggml), MNN y LiteRT-LM, más rutas de aceleración Vulkan y una ruta experimental sobre Hexagon NPU. La decodificación especulativa se apoya en un modelo borrador (LFM3 + DFlash2) para alcanzar los picos de velocidad citados.

El resto del sistema es una aplicación Android con R8, verificación de integridad nativa y firma v3, que integra además componentes especializados: stable-diffusion.cpp para imagen y vídeo, audio.cpp para música, PRoot con un rootfs Alpine descargado en el primer uso para el terminal Linux y el modo agente, y un mercado de modelos con espejo de Hugging Face que añade búsqueda, listas de tendencias, reanudación de descargas y tiempo restante estimado. Es reseñable que el APK no incluye rootfs ni modelos: se descargan tras la instalación.

## Capacidades

- Ejecución de modelos de lenguaje en local y offline sobre Android arm64, importando archivos GGUF, MNN o LiteRT-LM propios.
- Aceleración por Vulkan y ruta experimental Hexagon NPU (dependiente de dispositivo).
- Multimodalidad local: análisis de imagen, extracción de fotogramas de vídeo y entrada de audio.
- Generación de imagen y vídeo con stable-diffusion.cpp y de música con audio.cpp; los resultados se guardan en `Download/ZerAI/Media`.
- Modo agente con razonamiento multi-paso y llamadas a herramientas encadenadas, compartiendo `/workspace` con el terminal.
- Terminal Linux local mediante PRoot + Alpine, sin root: lectura y escritura de archivos y ejecución de comandos.
- Mercado de modelos conectado a un espejo de Hugging Face con descargas reanudables y exportación al almacenamiento del sistema.
- Interfaz con tarjetas translúcidas, navegación predictiva de retorno, temas personalizables y modo claro/oscuro.
- Privacidad por defecto: inferencia y tratamiento de archivos en el dispositivo, sin registro de cuenta.

## Casos de uso

- Asistente personal offline en movilidad: el modelo se ejecuta sin conexión con los pesos GGUF que el usuario importe, útil en entornos aéreos, rurales o con redes restringidas.
- Procesamiento de documentos e imágenes sensibles: al no salir los datos del dispositivo, es apto para resúmenes de capturas, análisis de fotos y extracción de información de vídeo en contextos con requisitos de privacidad.
- Automatización de tareas con agente en el propio teléfono: el modo agente con llamadas a herramientas encadenadas y acceso a `/workspace` permite flujos multi-paso sobre archivos locales.
- Análisis y scripting en terminal: el rootfs Alpine bajo PRoot OFRECE shell POSIX sin root, lo que facilita pruebas de comandos, procesado de texto y validación de scripts junto al agente.
- Creación de medios a partir de texto: generación de imágenes (stable-diffusion.cpp) y de música (audio.cpp) local, con guardado automático en el directorio de descargas del sistema.
- Evaluación comparativa de modelos en móvil: el mercado de modelos con descargas reanudables y soporte de tres runtimes (GGUF, MNN, LiteRT-LM) sirve para medir velocidad y calidad de distintos modelos y cuantizaciones sobre el mismo dispositivo.
- Prototipado de aplicaciones MoE en el borde: los datos del autor (6 tokens/s con un MoE de 35B totales y 3B activos en 12 GB de RAM) orientan la viabilidad de desplegar modelos de este perfil en hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta cifras de velocidad de inferencia con hardware concreto:

| Escenario | Hardware | Rendimiento |
|---|---|---|
| Qwen4 35B A3B (MoE) | Dimensity 9400 Plus, 12 GB de RAM | ≈6 tokens/s |
| LFM3 + DFlash2 con aceleración por borrador | Mismo dispositivo | hasta ≈60 tokens/s |

## Requisitos de hardware

- Sistema operativo Android 10 o superior (minSdk 29, targetSdk 34).
- Arquitectura exclusivamente arm64-v8a; no funciona en dispositivos de 32 bits, x86 ni emuladores.
- Memoria: las mediciones del autor se hicieron con 12 GB de RAM; no se publica un mínimo oficial.
- Almacenamiento: el APK ocupa ≈76,91 MiB, a lo que hay que sumar los modelos importados (GGUF/MNN/LiteRT-LM) y, si se usa el terminal, el rootfs Alpine descargado.
- GPU: se admite aceleración Vulkan; la ruta Hexagon NPU es experimental y depende del chipset.
- Despliegue: aplicación Android cerrada con propio motor de inferencia; no se distribuye como servidor (no hay vLLM, TGI ni Ollama en este repositorio) y la constancia de librerías llama.cpp/ggml indica backend interno, no uso directo desde línea de comandos.
- Latencia y throughput: los únicos datos son los del autor arriba indicados (≈6 tokens/s en un MoE 35B A3B y hasta ≈60 tokens/s con borrador en un Dimensity 9400 Plus con 12 GB de RAM); no hay latencia de primer token.

## Comparativa con modelos similares

| Criterio | ZerAI Android (0.11.1) | Alternativa: aplicaciones Android con llama.cpp + GGUF | Alternativa: ejecución de LLM en móvil vía LiteRT-LM / MNN | Alternativa: asistente en la nube (API remota) |
|---|---|---|---|---|
| Qué se distribuye | APK cerrado (76,91 MiB) | Código abierto y/o APK | Librería/SDK y demos | Cliente + servicio remoto |
| Motor de inferencia | BigMoeOnEdge, llama.cpp, MNN, LiteRT-LM | llama.cpp/ggml | LiteRT-LM o MNN | No aplica (servidor) |
| Modelos incluidos | Ninguno; se importan o se descargan de un espejo de HF | Ninguno (los importa el usuario) | Ninguno | Alojados en el proveedor |
| Aceleración | Vulkan + Hexagon NPU experimental | Vulkan/OpenCL según build | Delegates de CPU/GPU/NPU del fabricante | No aplica |
| Multimodal local | Imagen, vídeo y audio; generación de imagen y música | Depende del modelo cargado | Depende del modelo cargado | Sí, con datos enviados fuera |
| Agente y terminal Linux | Sí (PRoot + Alpine) | No habitual | No habitual | Sí, pero no local |
| Licencia | Propietaria, no comercial (EULA); terceros Apache-2.0/MIT/GPL | MIT/Apache-2.0 según proyecto | Apache-2.0 en el SDK | Sujeta a términos del proveedor |
| Disponibilidad | Repositorio de HF (APK + docs) | Repositorios públicos y tiendas | SDK público | API comercial |

Los tres nombres de alternativa son categorías tecnológicas, no productos concretos verificados en la información disponible, de modo que los datos numéricos de comparación no están disponibles.

## Limitaciones y advertencias

- Licencia restrictiva: ZerAI es propiedad del autor bajo EULA no comercial; se prohíben la redistribución comercial, la reempaquetadura, la ingeniería inversa y la retirada de firmas o comprobaciones de integridad. El uso comercial requiere contactar al autor y, además, al titular de los componentes de MobiInfer-Android por sus cláusulas comerciales adicionales.
- Restricciones de licencia de componentes: PRoot (GPL-2.0-or-later/Uno) y talloc (LGPL-3.0-or-later) se ejecutan en el usuario; la licencia GPL de PRoot se satisface publicando su código aparte, pero cualquier modificación del binario o de su empaquetado debe respetar dicha licencia.
- Sin existencia de modelo propio: no hay pesos distribuidos ni, por tanto, números de benchmarks, contexto, cuantizaciones o dataset verificables. Cualquier evaluación real del modelo depende del archivo GGUF/MNN/LiteRT-LM que importe el usuario.
- Hardware muy restringido: solo arm64-v8a y Android 10+; sin soporte para emuladores ni x86. Las mediciones del autor corresponden a un chipset de gama alta con 12 GB de RAM y no son extrapolables.
- Estabilidad no verificada en todas las configuraciones: la model card declara explícitamente que la versión 0.11.1 no ha sido validada en el conjunto de dispositivos probados; Hexagon NPU, generación de imagen y vídeo, y el terminal del agente son experimentales.
- Riesgo de alucinación y sesgos: no hay información ni evaluación sobre sesgos, alucinación o rendimiento por idioma; los metadatos solo indican chino e inglés como idiomas, por lo que un uso en español no está verificado.
- Descargas en runtime: el rootfs Alpine (incluyendo BusyBox y apk-tools bajo GPL) y los modelos se descargan durante el uso, por lo que la política de red de la app debe revisarse si se opera en un entorno controlado.
- Verificación obligatoria del binario: antes de instalar conviene comprobar el SHA-256 del APK y, si se dispone de Android SDK build-tools, validar la firma con `apksigner verify --print-certs`.
- Sin garantía de soporte: el repositorio registra 0 descargas y una reacción en el momento de la consulta; el canal de soporte es la sección de discusiones de Hugging Face.

## Enlaces

- Repositorio del proyecto en Hugging Face: https://huggingface.co/Molvex/ZerAI-Android
- Model card en inglés: https://huggingface.co/Molvex/ZerAI-Android/blob/main/README.md
- Licencia EULA: https://huggingface.co/Molvex/ZerAI-Android/blob/main/LICENSE
- Licencias de terceros: https://huggingface.co/Molvex/ZerAI-Android/blob/main/THIRD_PARTY_LICENSES.md
- Privacidad: https://huggingface.co/Molvex/ZerAI-Android/blob/main/PRIVACY.md
- Seguridad: https://huggingface.co/Molvex/ZerAI-Android/blob/main/SECURITY.md
- Historial de cambios: https://huggingface.co/Molvex/ZerAI-Android/blob/main/CHANGELOG.md
- Sumas de verificación: https://huggingface.co/Molvex/ZerAI-Android/blob/main/SHA256SUMS.txt
- Descarga del APK: https://huggingface.co/Molvex/ZerAI-Android/blob/main/ZerAI.apk
- Panel de discusiones: https://huggingface.co/Molvex/ZerAI-Android/discussions
