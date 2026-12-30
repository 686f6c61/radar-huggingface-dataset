# kg-09/magi2-single-gpu

## Resumen

`kg-09/magi2-single-gpu` es un repositorio de empaquetado de pesos cuantizados del modelo de generacion de video con audio MAGI-2 (base `sand-ai/MAGI-2`), preparado por el usuario kg-09 para ejecutarse en ComfyUI sobre una sola GPU. No es un entrenamiento nuevo ni un fine-tuning: el autor indica que son copias sin modificar de archivos ya publicados, reunidas en la estructura de carpetas que espera ComfyUI.

El repositorio agrupa variantes de cuantizacion de los expertos del modelo (1, 2 y 2-a-4 bits), el resto de capas del tronco en 8 bits, un codificador de texto Qwen3.5-27B en 4 bits, el VAE de video de Wan 2.2 y el VAE de audio EAR VAE. El objetivo practico es reducir un modelo de gran tamano a un conjunto de ficheros descargables y desplegables en un flujo text-to-video local con generacion de audio integrada.

Es relevante porque los modelos de video de gran escala suelen requerir infraestructura multiusuario; empaquetados como este, con cuantizacion agresiva de expertos, acercan la inferencia a equipos de una sola GPU. En el momento de la consulta (30 de diciembre de 2026) el repositorio tiene 0 descargas y 0 likes, y ocupa 338,3 GB, por lo que debe tratarse como un paquete recien publicado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de difusion con arquitectura de expertos; detalles no especificados en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit, 2 bits, 2 a 4 bits (expertos); 8 bits (tronco); 4 bits (codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement (solo uso no comercial) para los archivos MAGI-2; Apache 2.0 para el resto |
| Formato de pesos | safetensors y .pyt |

Desglose de archivos incluidos en el repositorio:

| Archivo | Contenido | Tamano |
|---|---|---:|
| `diffusion_models/magi2_experts_1bit.safetensors` | Expertos de MAGI-2, 1 bit | 60,7 GB |
| `diffusion_models/magi2_experts_2bit.safetensors` | Expertos de MAGI-2, 2 bits | 118,7 GB |
| `diffusion_models/magi2_experts_2bit_to_4bit.safetensors` | Expertos de MAGI-2, de 2 a 4 bits | 119,4 GB |
| `diffusion_models/magi2_trunk_int8.safetensors` | Resto de capas de MAGI-2, 8 bits | 19,3 GB |
| `text_encoders/qwen3.5_27b_w4a8_int.safetensors` | Qwen3.5-27B, 4 bits | 18,3 GB |
| `vae/wan2.2_vae.safetensors` | VAE de video de Wan 2.2 | 1,4 GB |
| `magi2/ear_vae.pyt` | EAR VAE para el audio | 0,6 GB |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base `sand-ai/MAGI-2` mas alla de que utiliza una organizacion por expertos (los ficheros de difusion se separan en "experts" y "trunk") y una tuberia de generacion text-to-video con salida de audio. El repositorio separa, por un lado, los pesos de los expertos en tres niveles de cuantizacion y, por otro, el tronco comun en int8, lo que sugiere una arquitectura de tipo mixture-of-experts aplicada a un modelo de difusion, aunque no se aportan el numero de parametros ni el detalle de las capas.

El paquete incorpora tres componentes auxiliares: un codificador de texto Qwen3.5-27B cuantizado en 4 bits (w4a8), el VAE de video de Wan 2.2 para decodificar fotogramas y el EAR VAE del proyecto earlaB/EAR_VAE para la parte sonora. No se han proporcionado datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. Las cuantizaciones de los expertos proceden del repositorio `Mamad8/MAGI-2-experts-1-2-4-bit` y los archivos se distribuyen sin modificar.

## Capacidades

- Generacion de video a partir de texto (pipeline declarado `text-to-video`).
- Generacion de audio asociado al video mediante el EAR VAE incluido.
- Integracion en flujos ComfyUI, con los pesos colocados en las carpetas `diffusion_models`, `text_encoders`, `vae` y `magi2`.
- Codificacion de prompts con un modelo de lenguaje de 27B (Qwen3.5-27B en 4 bits), lo que permite instrucciones textuales complejas, aunque no se detalla el soporte multilingue.
- Ejecucion en una sola GPU gracias a la cuantizacion del tronco y de los expertos, segun el titulo y la descripcion del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, razonamiento multi-paso ni modos especiales de pensamiento.

## Casos de uso

- Prototipado de video generativo local: cargando los ficheros en ComfyUI con la variante de expertos de 1 bit (60,7 GB) junto al tronco int8 (19,3 GB), se puede generar video con audio en un equipo de una sola GPU de gran memoria para pruebas de concepto.
- Investigacion academica sobre modelos de difusion para video: el paquete permite reproducir la inferencia de MAGI-2 sin acceso a un clúster, comparando el efecto de las cuantizaciones de 1, 2 y 2-a-4 bits sobre la calidad de salida.
- Evaluacion de calidad frente a cuantizacion: al incluir tres variantes de expertos, se pueden ejecutar experimentos controlados con el mismo prompt y semilla para medir la perdida de fidelidad audiovisual por nivel de bits.
- Generacion de clips cortos con banda sonora para contenidos de prueba: el VAE de audio EAR permite obtener video y sonido en una sola pasada, util en demos internas y materiales de validacion.
- Benchmarking de rendimiento de cuantizaciones en ComfyUI: util para medir tiempos de generacion, consumo de VRAM y throughput por variante en un hardware concreto.
- Base para desarrollos derivados no comerciales: al estar bajo licencia comunitaria no comercial, sirve a grupos de investigacion que quieran experimentar con el pipeline y publicar resultados academicos.
- Validacion de flujos ComfyUI en produccion interna: como el repositorio replica exactamente la estructura de carpetas esperada, permite probar pipelines de automatizacion de generacion de video antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad de video, FVD, IS, CLIP score ni comparativas de rendimiento; tampoco se proporcionan tiempos de generacion ni consumo de VRAM medidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia basada en los tamanos de fichero, la variante mas ligera (expertos 1 bit de 60,7 GB + tronco int8 de 19,3 GB + codificador de texto de 18,3 GB + VAEs de 2,0 GB) suma unos 100 GB de pesos, por lo que no cabe en GPUs de consumo de 24 GB ni en 48 GB; la variante de expertos de 2 bits supera los 158 GB.
- GPU recomendadas: no disponibles. Por volumen de pesos, el despliegue requiere GPUs de centro de datos con memoria agregada alta (por ejemplo, clases A100/H100 de 80 GB en configuracion multiple o sistemas con memoria unificada grande), aunque el autor no especifica modelos concretos.
- GPU de consumo: no cabe en tarjetas consumer actuales de 16-32 GB con la informacion disponible; no se documenta ninguna variante que quepa en RTX 4090 o similar.
- Opciones de despliegue: ComfyUI es el entorno previsto, con descarga mediante `hf download kg-09/magi2-single-gpu --include "*.safetensors" "*.pyt" --local-dir /path/to/ComfyUI/models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kg-09/magi2-single-gpu` | no disponible | no disponible | no disponible | Comunitaria MAGI-2 (no comercial) + Apache 2.0 para auxiliares | Hugging Face, 0 descargas |
| `sand-ai/MAGI-2` (base) | no disponible | no disponible | no disponible | Licencia comunitaria MAGI-2 | Hugging Face (modelo base referenciado) |
| `Mamad8/MAGI-2-experts-1-2-4-bit` | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (origen de los expertos cuantizados) |
| Wan 2.2 (VAE reutilizado) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Comfy-Org/Wan-2.2 |

No se dispone de datos de parametros ni de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, procedencia y disponibilidad.

## Limitaciones y advertencias

- Licencia: los archivos MAGI-2 estan bajo la MAGI Model Community License Agreement, que el autor describe como de solo uso no comercial. Cualquier uso comercial requiere revisar el texto completo de la licencia; los componentes auxiliares (Qwen3.5-27B, VAE de Wan 2.2, EAR VAE) son Apache 2.0 segun el autor, pero conviene verificar cada origen.
- Repositorio sin validacion: 0 descargas, 0 likes y creado el 30 de diciembre de 2026; no hay evidencia comunitaria de que la combinacion de ficheros funcione correctamente en ComfyUI.
- El autor indica que los ficheros son copias sin modificar de publicaciones previas, por lo que la calidad y el comportamiento dependen integramente de los repositorios de origen (`Mamad8/MAGI-2-experts-1-2-4-bit`, `sand-ai/MAGI-2`); no hay pruebas de que la combinacion concreta de cuantizaciones sea compatible entre si.
- Cuantizacion de 1 bit en los expertos: es una compresion muy agresiva que puede degradar de forma notable la fidelidad del video y la coherencia temporal; no se aportan metricas de calidad.
- Tamano de descarga de 338,3 GB para el repositorio completo, mas el espacio adicional necesario para descomprimir y organizar las carpetas de ComfyUI.
- Riesgo de alucinacion visual y de audio: como todo modelo generativo de video y sonido, puede producir contenido incoherente, artefactos y sincronizacion imperfecta entre audio y video; no hay datos de evaluacion.
- Idiomas soportados no disponibles: se desconoce el comportamiento de los prompts en castellano frente a ingles.
- No se documentan limitaciones de longitud de contexto, resolucion, duracion de video ni numero de fotogramas.
- No hay informacion sobre sesgos conocidos del modelo base.
- Los datos de la ficha provienen exclusivamente de la model card y de los metadatos de Hugging Face; no se ha verificado el contenido de los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kg-09/magi2-single-gpu
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Expertos cuantizados de origen: https://huggingface.co/Mamad8/MAGI-2-experts-1-2-4-bit
- Codificador de texto Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video de Wan 2.2: https://huggingface.co/Comfy-Org/Wan-2.2
- EAR VAE: https://huggingface.co/earlab/EAR_VAE
- Repositorio de codigo del autor: https://github.com/karthikg-09/magi2-single-gpu
- Licencia MAGI Model Community License Agreement: archivo `LICENSE` dentro del repositorio
