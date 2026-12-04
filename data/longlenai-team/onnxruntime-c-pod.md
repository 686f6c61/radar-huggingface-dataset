# longlenai-team/onnxruntime-c-pod

## Resumen

Este repositorio no contiene un modelo de inteligencia artificial, sino un espejo (mirror) del archivo del pod de CocoaPods `onnxruntime-c` que utiliza la aplicación iOS de LonglenAI. Se trata de un artefacto de distribución binaria: un `.zip` con el `xcframework` estático de ONNX Runtime para iOS, macOS Catalyst y simulador, junto con sus cabeceras y ficheros de licencia. El autor lo publica para desacoplar sus compilaciones de iOS del host oficial `download.onnxruntime.ai`.

El motivo de su existencia es un incidente operativo: el 1 de diciembre de 2026 el host oficial sirvió un certificado de `*.azureedge.net` en lugar del propio, lo que provocó que `curl` rechazase la descarga y que todas las compilaciones de iOS fallasen en la fase de instalación de pods. Esta copia, anclada a un commit del repositorio y verificada por hash SHA-256, garantiza la reproducibilidad de la cadena de compilación.

El contenido procede del paquete NuGet oficial de Microsoft `Microsoft.ML.OnnxRuntime` en su versión 1.24.3, por lo que la licencia aplicable es la MIT de Microsoft. No hay pesos, tokenizador, configuración de inferencia ni pipeline asociado; cualquier evaluación de capacidades, rendimiento o hardware debe remitirse al runtime de ONNX Runtime y al modelo ONNX concreto que se cargue en él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es el runtime ONNX Runtime C/C++ empaquetado como pod de iOS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende del modelo ONNX que se ejecute sobre el runtime) |
| Idiomas soportados | no disponible |
| Licencia | MIT (Microsoft Corporation) |
| Formato de pesos | no disponible; el artefacto distribuido es `pod-archive-onnxruntime-c-1.24.3.zip` con `onnxruntime.xcframework` estatico, cabeceras, `LICENSE` y `ThirdPartyNotices.txt` |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni datos de entrenamiento. El artefacto es un `xcframework` estático de ONNX Runtime 1.24.3 con slices para `ios-arm64`, `ios-arm64_x86_64-simulator` y `ios-arm64_x86_64-maccatalyst`, con un objetivo mínimo de iOS 15.1. Las cabeceras incluidas son las del propio framework.

La cadena de procedencia es verificable: el archivo se construye a partir del paquete NuGet `Microsoft.ML.OnnxRuntime` 1.24.3 obtenido de `api.nuget.org`, cuyo SHA-512 listado en el catálogo de NuGet es `brjMic9KUW3XnGlHlDfc2M6RMqUI3Ykzp6pugj+LeidN08GyWPqXUGgSyRk4UdJ6tEMy9+i0AlHqVwNNkdCynA==` y cuyo SHA-256 es `e4ab3b236c1b803e1e7167fe9a75caa1b82a2fd4ae82abbd130937c07517bcdb`. El zip resultante tiene SHA-256 `a67b0846d48547bdfcdeab603d493fdc6d38e3b6e67f4acfc92a5f9e1a939b11`. El `xcframework` se toma sin modificar de `runtimes/ios/native/onnxruntime.xcframework.zip` dentro del paquete NuGet.

## Capacidades

- Distribucion reproducible del runtime de inferencia ONNX Runtime para iOS, macOS Catalyst y simulador de iOS.
- Ejecucion de modelos en formato ONNX (no incluidos en este repositorio) sobre dispositivos Apple, con aceleracion disponible segun los execution providers que exponga el framework.
- Integracion con CocoaPods mediante un `podspec` que descarga el archivo desde este repositorio, anclado a commit y a hash SHA-256.
- Verificacion de integridad de la cadena de suministro mediante hashes SHA-256 y SHA-512 documentados.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues por si mismo; estas dependen del modelo ONNX que se cargue.
- No incluye tokenizador, plantillas de prompt ni configuracion de generacion.

## Casos de uso

- Compilacion de la app iOS de LonglenAI en entornos de CI: el `podspec` apunta a este repositorio en lugar de al host oficial, de modo que la fase "Install pods" no depende de la disponibilidad ni del certificado de `download.onnxruntime.ai`.
- Reproducibilidad de builds: al fijar commit y SHA-256, dos compilaciones en fechas distintas producen exactamente el mismo binario de ONNX Runtime, lo que facilita la auditoria de artefactos y la comparacion de binarios entre versiones.
- Mitigacion de incidentes de cadena de suministro: si el host oficial sirve un certificado incorrecto o cae, el equipo puede seguir compilando sin cambios en el codigo de la app.
- Distribucion interna de dependencias nativas: equipos que necesitan servir binarios de ONNX Runtime a sus propias apps iOS pueden replicar este patron de mirror con verificacion criptografica.
- Auditoria de licencias: el repositorio incluye `LICENSE` y `ThirdPartyNotices.txt` del paquete original, lo que simplifica la revision legal de las dependencias nativas embebidas en la app.
- Pruebas de integracion en simulador y Mac Catalyst: los slices `ios-arm64_x86_64-simulator` y `ios-arm64_x86_64-maccatalyst` permiten ejecutar la app en simulador y en Mac sin necesidad de dispositivo fisico.
- Base para empaquetar modelos ONNX propios: una vez integrado el framework, el equipo puede cargar sus propios `.onnx` (cuantizados o no) y ejecutarlos en el dispositivo; este repositorio solo aporta el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto no impone requisitos de VRAM por si mismo; el consumo depende del modelo ONNX que se cargue en el runtime.
- Plataformas objetivo: iOS 15.1 o superior (slice `ios-arm64`), simulador de iOS (`ios-arm64_x86_64-simulator`) y Mac Catalyst (`ios-arm64_x86_64-maccatalyst`).
- GPU recomendadas: no aplica en el sentido de GPU de escritorio; en dispositivo Apple el rendimiento depende de los execution providers disponibles en el framework (CPU, Metal/Core ML segun la build de ONNX Runtime).
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con Apple Silicon) siempre que el modelo ONNX cargado quepa en memoria; este repositorio no fija ese limite.
- Opciones de despliegue: CocoaPods con un `podspec` que descarga el zip desde este repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; dependen del modelo y del hardware.

## Comparativa con modelos similares

| Artefacto | Contenido | Plataforma | Licencia | Verificacion de integridad |
|---|---|---|---|---|
| longlenai-team/onnxruntime-c-pod (este repo) | Mirror del pod archive de ONNX Runtime 1.24.3 | iOS 15.1, simulador, Mac Catalyst | MIT | SHA-256 del zip y SHA-512 del paquete NuGet documentados |
| Pod oficial `onnxruntime-c` | Mismo contenido, servido desde `download.onnxruntime.ai` | iOS, simulador, Mac Catalyst | MIT | Hash publicado por el host oficial |
| Paquete NuGet `Microsoft.ML.OnnxRuntime` 1.24.3 | Paquete original del que se extrae el `xcframework` | Multiplataforma (.NET, iOS, Android, etc.) | MIT | SHA-512 en catalogo de NuGet |

No se dispone de informacion sobre otros mirrors comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse como tal ni incluirse en comparativas de capacidad, contexto o benchmarks de IA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento depende de un unico equipo y no hay garantia de actualizaciones mas alla de la version 1.24.3.
- El mirror esta anclado a una version concreta; no recibe parches de seguridad ni actualizaciones de ONNX Runtime de forma automatica.
- La licencia MIT cubre el codigo de Microsoft; conviene revisar `ThirdPartyNotices.txt` para dependencias de terceros incluidas en el framework.
- El incidente que motivo el mirror (certificado incorrecto en el host oficial) puede resolverse; en ese caso el repositorio podria quedar obsoleto sin aviso.
- La fecha de creacion indicada (2026-12-01) es futura respecto a la mayoria de referencias habituales; verificar que el commit y los hashes siguen siendo los esperados antes de confiar en el artefacto en produccion.
- No se documentan los execution providers incluidos en esta build concreta; verificar en el `xcframework` antes de asumir aceleracion por GPU o Neural Engine.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/longlenai-team/onnxruntime-c-pod
- Host oficial del pod archive: https://download.onnxruntime.ai/pod-archive-onnxruntime-c-1.24.3.zip
- Paquete NuGet de origen: https://api.nuget.org (paquete `Microsoft.ML.OnnxRuntime` 1.24.3)
- Proyecto ONNX Runtime: https://onnxruntime.ai
- Repositorio de ONNX Runtime en GitHub: https://github.com/microsoft/onnxruntime
