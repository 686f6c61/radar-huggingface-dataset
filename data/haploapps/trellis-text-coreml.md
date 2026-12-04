# HaploApps/trellis-text-coreml

## Resumen

`trellis-text-coreml` es un paquete de pesos en formato Core ML publicado por HaploApps para su motor de generación 3D en dispositivo (Kuzco3D), que convierte un prompt de texto en un modelo 3D texturizado exportado como USDZ en iPhone o Mac sin intervención de servidor. No es un modelo entrenado desde cero: es un reempaquetado y conversión de pesos existentes (TRELLIS de Microsoft para la etapa de forma y Stable Diffusion 1.5 + ControlNet depth para el texturizado), dispuesto en la estructura de directorios y con el `manifest.json` que espera el motor.

La versión 1 del repositorio contiene únicamente la etapa de forma: el codificador de texto CLIP ViT-L/14, el modelo de flujo condicionado por texto de TRELLIS que muestrea un latente de estructura dispersa de 64³ y el decodificador de ocupación, con un total de aproximadamente 1,75 GB. La versión 2 añade la etapa de texturizado, con el codificador de texto, el decodificador VAE y el UNet de Stable Diffusion 1.5 junto con el ControlNet de profundidad, compilados para la Neural Engine de Apple, sumando unos 2,5 GB adicionales.

El interés del repositorio es práctico más que científico: documenta una cadena completa de generación texto-a-3D ejecutable en hardware Apple consumer, con medidas de latencia (50-57 s para la etapa de forma en un iPhone 18 Pro Max) y de huella de memoria (562-703 MB en forma, 2-2,5 GB adicionales durante el texturizado). El repositorio tiene 4,4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: CLIP ViT-L/14 (texto) + flow model condicionado por texto con latente de estructura dispersa 64³ + decodificador de ocupación (TRELLIS); Stable Diffusion 1.5 (UNet + VAE) con ControlNet depth para texturizado |
| Parametros totales | no disponible (no se declara recuento de parámetros; el tamaño del repo es de 4,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt de texto se codifica con CLIP ViT-L/14, límite estándar de 77 tokens, no declarado en la model card) |
| Tipos de cuantizacion | no disponible (se menciona una variante paletizada de SD 1.5 de Apple como origen del codificador de texto y el VAE, sin detallar el esquema de cuantización resultante) |
| Idiomas soportados | no disponible (el prompt se procesa con CLIP, orientado a inglés) |
| Licencia | mixta: TRELLIS y CLIP bajo MIT; Stable Diffusion 1.5 y ControlNet depth bajo CreativeML OpenRAIL-M con restricciones de uso de la Attachment A |
| Formato de pesos | Core ML: `.mlpackage` para las partes de TRELLIS (compiladas en el primer uso) y `.mlmodelc` compilados para los modelos de texturizado |

## Arquitectura y entrenamiento

El pipeline se compone de dos etapas encadenadas. En la primera, CLIP ViT-L/14 codifica el prompt y un modelo de flujo condicionado por texto muestrea un latente de estructura dispersa de resolución 64³; el decodificador de ocupación lo convierte en vóxeles y un mallador propio extrae y suaviza la superficie. Esta etapa corresponde a los pesos de `microsoft/TRELLIS-text-large` según el paper de Xiang et al., "Structured 3D Latents for Scalable and Versatile 3D Generation", y los paquetes Core ML son un espejo byte a byte de `mickeyvanolst/trellis-text-coreml` en la revisión `bbef8928e29644b7ea93ba54f4c9bed8162cd7c8`.

La segunda etapa renderiza la malla desde 4-8 puntos de vista como mapas de profundidad y, para cada vista, Stable Diffusion 1.5 con el ControlNet de profundidad pinta el objeto usando la misma semilla y prompt, de modo que las vistas sean coherentes entre sí. Cada triángulo se asigna a la vista que mejor lo observa y el atlas UV son las propias vistas pintadas, sin desplegado ni horneado adicional; después se armoniza el color entre vistas y se exporta un USDZ con textura UV horneada compatible con RealityKit y Quick Look.

No se ha realizado ningún ajuste fino ni alteración de los pesos por parte de HaploApps: el repositorio solo reubica y compila los modelos en la disposición que espera el motor. Los pesos de texturizado proceden de `apple/coreml-stable-diffusion-v1-5-palettized` (split_einsum_v2) para el codificador de texto y el VAE, y del `ControlledUnet` split_einsum de `mszpro/CoreML_StableDiffusion-v-1-5_ControlledUnet_SplitEinsum`; el ControlNet depth es la conversión `CN/Depth-SE` de `coreml-community/ControlNet-Models-For-Core-ML`. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF o DPO, al tratarse de pesos derivados.

## Capacidades

- Generación de malla 3D a partir de un prompt de texto, con geometría extraída mediante mallado y suavizado de la ocupación de vóxeles.
- Texturizado del modelo generado mediante pintado multi-vista con Stable Diffusion 1.5 y ControlNet de profundidad, con armonización de color entre vistas.
- Exportación a USDZ con textura UV horneada, visualizable en RealityKit y Quick Look.
- Ejecución completamente en dispositivo (on-device) en iPhone y Mac, sin llamadas a servidor.
- Compilación de los modelos de texturizado para la Apple Neural Engine; los paquetes de TRELLIS se compilan en el primer uso.
- Mecanismo de actualización de modelos mediante `manifest.json` con tamaño y SHA-256 por fichero y versionado por etiquetas git (`v1`, `v2`, ...).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generación de props 3D en apps iOS: un usuario escribe una descripción y obtiene un USDZ texturizado listo para insertar en una escena de RealityKit, sin conexión ni backend.
- Prototipado rápido de assets para AR: la etapa de forma en 50-57 s permite iterar sobre variantes de un objeto antes de pasar a modelado manual.
- Creación de contenido en apps de realidad aumentada para comercio: generar representaciones 3D aproximadas de productos a partir de texto para vistas previas en Quick Look.
- Herramientas educativas de modelado: demostrar el flujo texto-a-malla-a-textura en un dispositivo, con la malla y el atlas UV inspeccionables por separado.
- Pruebas de concepto de generación 3D offline en Mac: el mismo paquete Core ML se ejecuta en Mac para validar pipelines antes de desplegar en iOS.
- Integración en motores de terceros: cualquier app puede consumir `manifest.json`, descargar cada fichero por revisión y verificar tamaño y SHA-256 para mantener la integridad del paquete.
- Distribución de actualizaciones de modelo en producción: el campo `version` del manifiesto permite ofrecer una actualización de modelo dentro de la app manteniendo accesibles las versiones anteriores como etiquetas git.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento declarados son medidas de ejecución en dispositivo: en un iPhone 18 Pro Max, la etapa de forma tarda aproximadamente 50-57 s con una huella de memoria pico de 562-703 MB; el texturizado requiere unos 2-2,5 GB adicionales de memoria mientras se ejecuta (con un solo conjunto de modelos residente) y varios minutos más, según la documentación del motor.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 562-703 MB para la etapa de forma; 2-2,5 GB adicionales durante el texturizado, con un único conjunto de modelos residente.
- Hardware objetivo: iPhone y Mac con Apple Silicon; los modelos de texturizado están compilados para la Apple Neural Engine.
- No se declaran requisitos para GPU NVIDIA (A100, H100, RTX 4090) ni compatibilidad con CUDA.
- No cabe plantear despliegue en GPU consumer tipo RTX: el formato es Core ML y no se publican pesos en safetensors ni GGUF.
- Opciones de despliegue: motor Kuzco3D de HaploApps (API Swift con `Gen3DModelCatalog` y `engine.update`), o descarga manual de `manifest.json` y de cada fichero por revisión con verificación de SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 50-57 s para la etapa de forma en iPhone 18 Pro Max; el texturizado añade varios minutos. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaploApps/trellis-text-coreml | no disponible (repo de 4,4 GB) | no disponible | Texto a 3D en dispositivo, Core ML | Mixta (MIT + CreativeML OpenRAIL-M) | Hugging Face, 0 descargas |
| microsoft/TRELLIS-text-large | no disponible | no disponible | Texto a 3D (modelo base de la etapa de forma) | MIT | Hugging Face |
| mickeyvanolst/trellis-text-coreml | no disponible | no disponible | Conversión Core ML de la etapa de forma de TRELLIS | MIT | Hugging Face |
| runwayml/stable-diffusion-v1-5 | no disponible | no disponible | Difusión texto a imagen (usado aquí para texturizar) | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones; la comparación se limita a procedencia, licencia y formato.

## Limitaciones y advertencias

- La generación es aproximada: la model card advierte de que las mallas pueden presentar defectos y las texturas pueden mostrar costuras entre vistas.
- Los pesos de Stable Diffusion 1.5 y ControlNet depth arrastran las restricciones de uso de la Attachment A de CreativeML OpenRAIL-M: prohibición de usos ilícitos, explotación de menores, desinformación verificable, generación de información personal identificable para dañar, difamación, acoso, automatización total de decisiones con efecto legal, discriminación por características personales, explotación de vulnerabilidades de grupos específicos y consejo o interpretación médica. El texto de la licencia debe acompañar a cualquier redistribución de los pesos.
- La licencia es mixta y no uniforme: TRELLIS y CLIP son MIT, pero el conjunto del paquete queda condicionado por OpenRAIL-M en la parte de texturizado.
- El prompt se procesa con CLIP ViT-L/14, orientado a inglés; no se declaran idiomas soportados y el rendimiento en castellano no está documentado.
- No se declaran sesgos específicos, pero los hereda de Stable Diffusion 1.5 y de los datos de entrenamiento de TRELLIS; tampoco se documenta riesgo de alucinación en el sentido textual, sino defectos geométricos y de textura.
- Dependencia fuerte del ecosistema Apple: formato Core ML, compilación para Neural Engine y API del motor Kuzco3D; no hay pesos en safetensors ni GGUF para otros runtimes.
- El repositorio no contiene pesos ajustados ni modificados; cualquier problema de calidad procede de los modelos originales.
- El usuario es responsable del uso de las texturas generadas; los autores no reclaman derechos sobre las salidas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HaploApps/trellis-text-coreml
- Manifiesto del paquete: https://huggingface.co/HaploApps/trellis-text-coreml/blob/main/manifest.json
- Modelo base de la etapa de forma: https://huggingface.co/microsoft/TRELLIS-text-large
- Modelo TRELLIS imagen: https://huggingface.co/JeffreyXiang/TRELLIS-image-large
- Conversión Core ML de la etapa de forma: https://huggingface.co/mickeyvanolst/trellis-text-coreml
- Codificador de texto CLIP: https://huggingface.co/openai/clip-vit-large-patch14
- Stable Diffusion 1.5: https://huggingface.co/runwayml/stable-diffusion-v1-5
- ControlNet v1-1: https://huggingface.co/lllyasviel/ControlNet-v1-1
- Stable Diffusion 1.5 paletizado para Core ML de Apple: https://huggingface.co/apple/coreml-stable-diffusion-v1-5-palettized
- UNet con ControlNet para Core ML: https://huggingface.co/mszpro/CoreML_StableDiffusion-v-1-5_ControlledUnet_SplitEinsum
- ControlNet para Core ML de la comunidad: https://huggingface.co/coreml-community/ControlNet-Models-For-Core-ML
- Paper de TRELLIS: Xiang et al., "Structured 3D Latents for Scalable and Versatile 3D Generation" (referenciado en la model card; no se proporciona URL directa)
