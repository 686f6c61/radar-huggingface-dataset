# ijmh/Glimmer-Accelerate-12G

## Resumen

Glimmer Accelerate 12G es un conjunto de herramientas de inferencia local para Windows publicado por el usuario ijmh, disenado especificamente para ejecutar el modelo Muse Glimmer 1.5 30B Mix-12G de OrcaRouter en tarjetas graficas con 12 GB de VRAM, como la RTX 3060. No se trata de un modelo de lenguaje en si mismo, sino de un paquete de lanzadores, scripts de benchmark y archivos de medicion que configuran cuatro perfiles de llama.cpp (4K original, 8K, 8K Fast y 16K experimental) para optimizar el rendimiento de ese modelo concreto.

El repositorio incluye launchers para Windows, verificacion de integridad SHA-256 del GGUF y un servidor de chat local que escucha en 127.0.0.1. Los pesos del modelo no se distribuyen aqui: deben descargarse por separado desde la pagina de OrcaRouter en Hugging Face. El proyecto se publica bajo licencia MIT (aplicable a la herramienta y sus mediciones), mientras que el modelo y el runtime conservan sus propios terminos.

Su relevancia radica en que documenta y reproduce mejoras medibles de rendimiento en hardware de consumo: el perfil 8K Fast eleva la decodificacion mediana de 12,47 a 22,03 tokens/s (un 76,7% de incremento) y reduce el tiempo total de seis peticiones en un 47,9%, sin modificar los pesos del modelo, mediante decodificacion especulativa y ajustes de reserva de memoria GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo subyacente es Muse Glimmer 1.5 30B Mix-12G; la herramienta usa llama.cpp) |
| Parametros totales | 30B (modelo subyacente Muse Glimmer 1.5 30B Mix-12G) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096, 8.192 y 16.384 tokens segun perfil (4K original, 8K/8K Fast, 16K experimental) |
| Tipos de cuantizacion | No disponible (el GGUF distribuido por OrcaRouter se denomina Mix-12G) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para la herramienta y sus mediciones; el modelo y el runtime conservan sus propios terminos |
| Formato de pesos | GGUF (Muse-Glimmer-1.5-30B-abliterated-Mix-12G.gguf, descargado por separado) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino una capa de orquestacion sobre llama.cpp (build 13494, CUDA 12.4) que gestiona la carga de un GGUF de 30B en una RTX 3060 de 12 GB. Los perfiles controlan el numero de capas enviadas a GPU (49/53 en el perfil 4K original frente a 53/53 en los perfiles 8K), la reserva de memoria GPU (768 MiB en 4K frente a 160 MiB en 8K) y la activacion de decodificacion especulativa basada en texto repetido, con coincidencias mas cortas en el perfil Fast.

No se dispone de informacion sobre la arquitectura interna del modelo Muse Glimmer 1.5 30B, su numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es la propia optimizacion de inferencia: decodificacion especulativa, ajuste de la reserva de VRAM y seleccion de perfiles de contexto, todo ello sin alterar los pesos.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante un servidor de chat local en 127.0.0.1.
- Benchmarking reproducible: verificador que recalcula las tablas a partir de 80 mediciones registradas y suite de tests unitarios.
- Perfiles de inferencia configurables: 4K original, 8K, 8K Fast y 16K experimental.
- Decodificacion especulativa activada en los perfiles 8K y 8K Fast.
- Verificacion de integridad del modelo mediante SHA-256 antes de la carga.
- Lanzadores de Windows con seleccion de rutas persistida en `%LOCALAPPDATA%\GlimmerAccelerate\files.json`.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada (depende del modelo subyacente, no documentado aqui).

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo de 30B en una RTX 3060 de 12 GB usando los perfiles 8K u 8K Fast, que colocan las 53 capas en GPU y reducen la reserva de memoria a 160 MiB.
- Chat privado en escritorio: el servidor escucha solo en 127.0.0.1 y abre una pestana local del navegador, lo que permite conversar sin enviar datos a servicios externos.
- Evaluacion de rendimiento de llama.cpp: reproducir las mediciones de velocidad y precision con `verify.py` y la suite de tests, sin necesidad de GPU ni paquetes Python adicionales.
- Ajuste de contexto en memoria limitada: comparar los perfiles 4K, 8K y 16K para encontrar el equilibrio entre ventana de contexto y velocidad de decodificacion en un equipo concreto.
- Integracion en flujos de trabajo Windows: los lanzadores `.cmd` permiten arrancar el modelo con doble clic, util para entornos donde no se quiere configurar manualmente llama-server.
- Validacion de calidad de respuestas: la documentacion reporta 25/25 respuestas correctas en 25 preguntas en ingles y 6/6 en tres chats de dos turnos, lo que sirve como prueba de humo para verificar que una configuracion nueva no degrada la salida.

## Benchmarks y rendimiento

Rendimiento de decodificacion en una RTX 3060 de 12 GB (Ryzen 5 5600G, 32 GB de RAM, llama.cpp build 13494, CUDA 12.4), con seis prompts distintos y 128 tokens generados por prompt, excluyendo el tiempo de carga:

| Perfil | Contexto | Capas en GPU | Decodificacion mediana | Tiempo total |
|---|---:|---:|---:|---:|
| Original 4K | 4.096 | 49/53 | 12,47 tok/s | 63,96 s |
| 8K | 8.192 | 53/53 | 20,32 tok/s | 36,13 s |
| 8K Fast | 8.192 | 53/53 | 22,03 tok/s | 33,31 s |

Pruebas de chat separadas (solo perfiles 8K):

| Prueba | 8K | 8K Fast |
|---|---:|---:|
| Respuestas correctas en 25 preguntas en ingles | 25/25 | 25/25 |
| Respuestas cortadas a 4.096 tokens | 0 | 0 |
| Tiempo total de las 25 respuestas | 445,53 s | 415,00 s |
| Respuestas correctas en tres chats de dos turnos | 6/6 | 6/6 |
| Tiempo total de esos chats | 36,69 s | 40,34 s |

El perfil 8K Fast termino 18 de 25 preguntas individuales antes, pero fue mas lento en el total de los tres chats porque el chat mas corto genero 101 tokens adicionales. Cuatro de las seis continuaciones de Fast coincidieron exactamente con el texto original. El autor advierte que estos conjuntos sinteticos pequenos no permiten establecer precision en otras tareas.

## Requisitos de hardware

- VRAM: 12 GB (RTX 3060), con reserva de memoria GPU de 768 MiB en el perfil 4K y 160 MiB en los perfiles 8K.
- GPU recomendadas: RTX 3060 de 12 GB (hardware de referencia). No se documentan otras GPU.
- Cabe en GPU de consumo: si, en la RTX 3060 de 12 GB con las 53 capas en GPU en los perfiles 8K.
- CPU y RAM de referencia: Ryzen 5 5600G y 32 GB de memoria del sistema.
- Software: Python 3.10 o superior con Tcl/Tk, llama.cpp build 13494 con CUDA 12.4, y el GGUF descargado por separado desde OrcaRouter.
- Despliegue: llama.cpp (`llama-server.exe`) con lanzadores `.cmd` para Windows; el servidor escucha en 127.0.0.1 en un puerto disponible.
- Throughput: 12,47 tok/s (4K), 20,32 tok/s (8K) y 22,03 tok/s (8K Fast) de decodificacion mediana.
- Si la memoria es escasa, el autor recomienda cerrar otras aplicaciones que usen GPU o probar el perfil `original-4k`; la colocacion real de capas depende de la VRAM libre.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables en la misma categoria (herramientas de optimizacion de inferencia local para llama.cpp).

## Limitaciones y advertencias

- Las mediciones provienen de un unico PC Windows; no hay datos de otros equipos ni de otras GPU.
- Los conjuntos de prueba son sinteticos, pequenos y previamente usados; no permiten extrapolar precision a otras tareas.
- Solo los perfiles 8K ejecutaron la comparacion con puntuacion; el perfil 4K original no tiene resultados de precision.
- El perfil Fast puede generar mas tokens que el perfil 8K en algunos casos (101 tokens extra en el chat mas corto), lo que empeora el tiempo total en conversaciones cortas.
- El modelo subyacente es un GGUF abliterated de OrcaRouter con requisitos de acceso propios; sus terminos y los del runtime de llama.cpp no estan cubiertos por la licencia MIT de la herramienta.
- El repositorio no contiene los pesos: el tamano del repo es de 0,0 GB y el modelo debe descargarse aparte.
- El idioma soportado es unicamente ingles.
- La herramienta esta en fase beta 1 y orientada a Windows; no se documenta soporte para Linux o macOS.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ijmh/Glimmer-Accelerate-12G
- Toolkit para Windows (ZIP): https://huggingface.co/ijmh/Glimmer-Accelerate-12G/resolve/main/Glimmer-Accelerate-12G-Windows.zip?download=true
- Modelo GGUF de OrcaRouter: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Proyecto en GitHub: https://github.com/ijmh2/glimmer-accelerate
- Release beta en GitHub: https://github.com/ijmh2/glimmer-accelerate/releases/tag/v0.1.0-beta.1
- Guia de linea de comandos: https://huggingface.co/ijmh/Glimmer-Accelerate-12G/blob/main/GUIDE.md
- Mediciones registradas: https://huggingface.co/ijmh/Glimmer-Accelerate-12G/tree/main/results
- llama.cpp (release b13494): https://github.com/ggml-org/llama.cpp/releases/tag/b13494
- Python para Windows: https://www.python.org/downloads/windows/
