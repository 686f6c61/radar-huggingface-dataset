# BrokenArkStudios/Broken-Ark-Storyteller-Pictures-GGUF

## Resumen

Broken Ark Storyteller Pictures es un paquete de pesos en formato GGUF publicado por Broken Ark Studios para su aplicación AI Storyteller, un videojuego narrativo que genera imágenes de escenas en el dispositivo del jugador. No se trata de un modelo entrenado desde cero, sino de una conversión a GGUF (cuantización Q8_0) de dos modelos de difusión de terceros —SDXS-512-0.9 de IDKiro y DreamShaper 8 LCM de Lykon— junto con el autoencoder TAESD de Ollin Boer Bohan, todo ello para su uso con el motor stable-diffusion.cpp.

El repositorio tiene un tamaño de 2,5 GB y un total de 441.251.787 parámetros declarados en los pesos en formato safetensors. La relevancia es acotada: se trata de un empaquetado de inferencia orientado a despliegue local y ligero, no de una aportación de investigación. Su interés práctico radica en mostrar un caso de integración de difusión en aplicaciones de escritorio y móviles mediante GGUF y stable-diffusion.cpp, con un decodificador VAE pequeño (TAESD) que reduce el coste de memoria frente al VAE estándar de Stable Diffusion.

La licencia es mixta: cada componente conserva su licencia original (CreativeML Open RAIL++-M para SDXS-512, CreativeML Open RAIL-M para DreamShaper 8 LCM y MIT para TAESD), con las restricciones de uso de las licencias Open RAIL aplicándose a quien use o redistribuya los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion latente (SDXS-512-0.9 y DreamShaper 8 LCM) convertidos a GGUF, con autoencoder TAESD; inferencia mediante stable-diffusion.cpp |
| Parametros totales | 441.251.787 (dato de safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no procesa contexto textual largo) |
| Tipos de cuantizacion | Q8_0 (GGUF); TAESD en safetensors sin cuantizar |
| Idiomas soportados | No disponible; los prompts se procesan mediante el text encoder incluido en cada modelo de difusion |
| Licencia | Mixta: CreativeML Open RAIL++-M (SDXS-512), CreativeML Open RAIL-M (DreamShaper 8 LCM), MIT (TAESD) |
| Formato de pesos | GGUF (Q8_0) para los modelos de difusion; safetensors para TAESD |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio. Broken Ark Studios declara explícitamente que los pesos se han convertido desde los originales a GGUF con cuantización Q8_0 para stable-diffusion.cpp, sin reentrenamiento. SDXS-512-0.9 es un modelo de difusión de una sola etapa orientado a generación rápida a 512x512, mientras que DreamShaper 8 LCM es un ajuste de DreamShaper 8 con destilación LCM (Latent Consistency Model) que permite generar con muy pocos pasos de muestreo. TAESD es un autoencoder reducido que sustituye al VAE completo para decodificar el latente a imagen con menor coste computacional y de memoria, a cambio de cierta pérdida de calidad.

La innovación técnica relevante aquí es de despliegue, no de modelado: el uso combinado de destilación LCM (pocos pasos), GGUF Q8_0 (pesos cuantizados de 8 bits) y TAESD (decodificador ligero) está pensado para ejecutar generación de imágenes en hardware modesto, incluido el dispositivo del jugador, dentro de una aplicación de escritorio. No se dispone de información sobre el dataset de entrenamiento de los modelos originales en la documentación proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen (pipeline text-to-image) a partir de prompts descriptivos.
- Generación rápida con pocos pasos de muestreo gracias a la variante LCM de DreamShaper 8.
- Generación a resolución 512x512 con SDXS-512-0.9.
- Decodificación de latentes a imagen con TAESD, reduciendo requisitos de memoria frente al VAE estándar.
- Ejecución local en el dispositivo mediante stable-diffusion.cpp, sin dependencia de servicios en la nube.
- Integración en una aplicación de narrativa interactiva (AI Storyteller) que descarga automáticamente los archivos que necesita.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), visión de entrada ni audio.

## Casos de uso

- Ilustración de escenas en videojuegos narrativos: el paquete está diseñado específicamente para que AI Storyteller pinte escenas de la historia en el dispositivo del jugador, seleccionando el modelo adecuado según la escena y descargando los pesos necesarios de forma automática.
- Generación de imágenes offline en aplicaciones de escritorio: al usar stable-diffusion.cpp y GGUF Q8_0, permite incorporar texto-a-imagen en una app sin conexión ni backend de inferencia, con un repositorio de 2,5 GB como coste de almacenamiento.
- Prototipado rápido de pipelines de difusión: sirve como referencia práctica de conversión a GGUF y de integración de TAESD para equipos que quieran replicar el flujo con sus propios modelos.
- Generación de arte conceptual con pocos pasos: la variante LCM de DreamShaper permite iterar bocetos con un número reducido de pasos, útil en herramientas de previsualización dentro de editores o motores.
- Pruebas de despliegue en hardware de gama baja: la combinación de cuantización Q8_0 y decodificador TAESD es adecuada para validar latencia y consumo de memoria en equipos sin GPU dedicada de gran capacidad.
- Evaluación comparativa de motores de inferencia: permite contrastar stable-diffusion.cpp frente a otras implementaciones (diffusers, ComfyUI) con los mismos pesos y cuantización.
- Docencia y demostraciones sobre licencias Open RAIL: el repositorio incluye los textos completos de las licencias y un resumen de las restricciones de uso, lo que lo convierte en un ejemplo útil para explicar obligaciones de redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, un modelo de difusión de ~440 M de parámetros en Q8_0 ocupa del orden de 0,4-0,5 GB en pesos, a lo que se suma el text encoder y el decodificador TAESD; el consumo real depende del motor y de la resolución.
- GPU recomendadas: no disponibles en la documentación. El diseño apunta a ejecución local en el dispositivo del jugador, por lo que se espera funcionamiento en GPU de consumo e incluso en CPU mediante stable-diffusion.cpp.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (2,5 GB) y la cuantización Q8_0, aunque no se confirma con datos del autor.
- Opciones de despliegue: stable-diffusion.cpp es el motor objetivo declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Broken Ark Storyteller Pictures (este paquete) | 441.251.787 | 512x512 (SDXS) | GGUF Q8_0 + safetensors | Mixta Open RAIL / MIT | Conversion para stable-diffusion.cpp en app local |
| SDXS-512-0.9 (original) | No disponible | 512x512 | Safetensors/diffusers | CreativeML Open RAIL++-M | Difusion de una etapa rapida |
| DreamShaper 8 LCM (original) | No disponible | 512x512 (tipico) | Safetensors/diffusers | CreativeML Open RAIL-M | Difusion destilada LCM, pocos pasos |
| TAESD (original) | No disponible | No aplica (autoencoder) | Safetensors | MIT | Decodificador latente ligero |

No se dispone de datos de rendimiento comparativo (FID, CLIP score, latencia) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo original: es una conversión de pesos de terceros sin reentrenamiento, por lo que hereda tanto las capacidades como los sesgos de los modelos de origen.
- La cuantización Q8_0 puede introducir diferencias menores de calidad frente a los pesos originales en precisión completa.
- El uso de TAESD como decodificador implica una pérdida de calidad de imagen respecto al VAE completo; es una decisión de compromiso memoria/calidad.
- Riesgo de alucinación visual y de generar contenido inexacto o no solicitado, inherente a los modelos de difusión; no hay filtros de seguridad documentados en el repositorio.
- Sesgos conocidos: no documentados en la información disponible, pero los modelos de difusión de Stable Diffusion suelen presentar sesgos demográficos y culturales en los datasets de entrenamiento.
- Restricciones de licencia: las licencias Open RAIL incluyen restricciones de uso (Attachment A) que prohíben, entre otras cosas, usos ilegales, explotación de menores, generación de información falsa para dañar, difamación, suplantación, publicación de datos personales sin permiso, discriminación y consejo médico. Se aplican a cualquier usuario o redistribuidor.
- La licencia es mixta y cada archivo conserva la suya; cualquier redistribución debe incluir los textos de licencia correspondientes.
- Idiomas soportados no especificados; la calidad de seguimiento de prompts depende del text encoder de cada modelo original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso ni validación por la comunidad.
- No apto para tareas de texto, razonamiento, código o agentes: es exclusivamente un paquete de generación de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-Pictures-GGUF
- Licencia CreativeML Open RAIL-M: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-Pictures-GGUF/blob/main/LICENSE-CreativeML-OpenRAIL-M.txt
- SDXS-512-0.9 (IDKiro): https://huggingface.co/IDKiro/sdxs-512-0.9
- DreamShaper 8 LCM (Lykon): https://huggingface.co/Lykon/dreamshaper-8-lcm
- TAESD (Ollin Boer Bohan): https://github.com/madebyollin/taesd
- stable-diffusion.cpp (leejet): https://github.com/leejet/stable-diffusion.cpp
- Sitio del autor: https://brandonmysliwiec.com/games/index.html
