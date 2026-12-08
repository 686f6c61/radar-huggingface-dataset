# H0pelessR0mant1c/write-releases

## Resumen

El repositorio `H0pelessR0mant1c/write-releases` no contiene un modelo de inteligencia artificial, sino los instaladores binarios de Write, una aplicacion de notas privada y de codigo abierto para Android y Windows. El autor, identificado como H0pelessR0mant1c, publica aqui los APK y los ejecutables de Windows, junto con los ficheros `SHA256SUMS.txt` para verificar su integridad. La aplicacion incorpora funciones de notas, cuadernos, caja fuerte de contrasenas, escritura a mano, reconocimiento optico de caracteres (OCR) y sincronizacion entre dispositivos propios, todo ello sin cuenta de usuario, sin servidor en la nube y sin analitica.

El cifrado se realiza en el dispositivo con AES-256-GCM y derivacion de claves Argon2id. La version actual es la 1.5.2 para Android y la 1.5.4 para Windows, y el proyecto se encuentra en fase beta. El codigo fuente se aloja en GitHub bajo licencia GPL-3.0-or-later. El repositorio de Hugging Face actua unicamente como canal de distribucion de binarios y no aloja pesos de ningun modelo.

Dado que no se trata de un modelo de lenguaje, las secciones de arquitectura, capacidades, benchmarks y requisitos de hardware se adaptan al contenido real disponible, que es una aplicacion con un componente de OCR basado en modelos PaddleOCR ejecutados mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Tipo de artefacto | Aplicacion de notas (APK Android y ejecutable Windows) |
| Arquitectura | No aplica (no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | No aplica; binarios `.apk`, `.exe` y `.zip` |
| Tamano del repositorio | 0,7 GB |
| Versiones publicadas | Android 1.5.2, Windows 1.5.4 |
| Cifrado | AES-256-GCM con derivacion de claves Argon2id |
| OCR | Modelos PaddleOCR ejecutados con ONNX Runtime |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red neuronal ni proceso de entrenamiento que describir. La aplicacion esta desarrollada en Kotlin con kotlinx (corrutinas y serializacion), usa Jetpack Compose y AndroidX para la interfaz de Android, Compose Multiplatform para la de Windows, Bouncy Castle para la criptografia (Argon2id, ML-KEM), ONNX Runtime para ejecutar los modelos de reconocimiento de texto PaddleOCR en el dispositivo y ZXing para la lectura de codigos QR de emparejamiento. En Windows se apoya en JNA para Windows Hello y funciones de ventana.

El unico componente con modelos preentrenados es el OCR, que utiliza modelos PaddleOCR bajo licencia Apache-2.0. No se dispone de informacion sobre el tamano, la composicion del dataset ni el proceso de ajuste de dichos modelos, ya que el repositorio solo distribuye los instaladores.

## Capacidades

- Gestion de notas y cuadernos con organizacion por libretas.
- Caja fuerte de contrasenas con cifrado en el dispositivo.
- Escritura a mano (handwriting) en Android y Windows.
- Reconocimiento optico de caracteres (OCR) sobre imagenes, ejecutado localmente.
- Sincronizacion entre dispositivos propios del usuario, sin servidor central.
- Copias de seguridad cifradas automaticas a una carpeta local.
- Funcionamiento totalmente offline, sin cuenta ni analitica.
- Desbloqueo mediante Windows Hello en Windows y lectura de QR de emparejamiento.
- Verificacion de integridad de descargas mediante SHA-256 y firma de APK.

## Casos de uso

- Gestion de notas personales privadas: la aplicacion cifra todo el contenido en el dispositivo con AES-256-GCM, de modo que el usuario puede tomar notas sensibles sin depender de un servicio en la nube.
- Custodia de contrasenas: la caja fuerte integrada permite almacenar credenciales cifradas con claves derivadas mediante Argon2id, sin sincronizacion con terceros.
- Digitalizacion de documentos en papel: el OCR local basado en PaddleOCR permite extraer texto de fotos o escaneos sin enviar las imagenes a ningun servidor.
- Apuntes manuscritos en tablet: la funcion de escritura a mano resulta adecuada para estudiantes o profesionales que prefieren tomar notas con stylus en Android.
- Sincronizacion entre dispositivos propios: un usuario con movil Android y PC Windows puede mantener sus notas sincronizadas entre sus propios equipos sin cuenta ni servidor intermediario.
- Entornos con requisitos de privacidad: al no realizar conexiones a servidores externos ni incluir analitica, la aplicacion encaja en contextos donde no se permite el tratamiento de datos fuera del dispositivo.
- Copias de seguridad cifradas: la funcion de backup automatico a una carpeta local permite mantener copias recuperables sin exponer el contenido en claro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Android: APK `arm64-v8a` para telefonos y tablets recientes; variantes `universal` y `armeabi-v7a` para dispositivos de 32 bits mas antiguos.
- Windows: instalador `setup.exe` (instalacion por usuario, sin permisos de administrador) o version portable en `.zip`.
- No se especifican requisitos minimos de RAM, CPU ni GPU en la informacion disponible.
- El OCR se ejecuta en el dispositivo mediante ONNX Runtime, por lo que el rendimiento depende del hardware local; no se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue: instalacion directa del APK o del ejecutable de Windows; no aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Producto | Plataformas | Cifrado local | Sincronizacion sin nube | Licencia | Precio |
|---|---|---|---|---|---|
| Write | Android, Windows | AES-256-GCM, Argon2id | Si, entre dispositivos propios | GPL-3.0-or-later | Gratuito |
| Aplicaciones de notas propietarias con nube | Multiples | Variable | Requiere servidor del proveedor | Propietaria | Suscripcion |
| Alternativas de codigo abierto con cifrado | Variable | Variable | Depende de configuracion | Variable | Gratuito |

No se dispone de datos de rendimiento comparativo ni de benchmarks objetivos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La aplicacion esta en fase beta: el propio autor recomienda mantener copias de seguridad de cualquier contenido que no se pueda perder.
- El repositorio de Hugging Face solo aloja instaladores; no contiene codigo fuente ni pesos de modelos, por lo que la auditoria debe hacerse sobre el repositorio de GitHub.
- La licencia GPL-3.0-or-later impone obligaciones de distribucion del codigo fuente si se redistribuye la aplicacion modificada; conviene revisar su compatibilidad para uso comercial.
- No se detallan los idiomas soportados por el OCR ni por la interfaz.
- No se especifican sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplica a una aplicacion de notas.
- La verificacion de autenticidad depende de comparar el SHA-256 con `SHA256SUMS.txt` y, en Android, de la firma del APK con el certificado indicado.
- El proyecto menciona marcas de terceros (Honor, Huawei, HarmonyOS, Material You) solo a efectos de compatibilidad, sin afiliacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/H0pelessR0mant1c/write-releases
- Codigo fuente en GitHub: https://github.com/H0pelessR0mant1c/Write
