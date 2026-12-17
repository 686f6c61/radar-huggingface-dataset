# naegae/KSRRangPhoto-FLUX2-LiteRT

## Resumen

KSRRangPhoto-FLUX2-LiteRT es un paquete de pesos en formato LiteRT (TensorFlow Lite) publicado por el usuario naegae para la aplicacion Android KSRRangPhoto, orientado a edicion de fotos en el dispositivo a resolucion 512 × 512. No es un modelo entrenado desde cero: se deriva de dos modelos base, `black-forest-labs/FLUX.2-klein-4B` (generador de imagenes) y `Qwen/Qwen3-4B` (encoder de texto y tokenizador), y se distribuye como dos carpetas versionadas con manifiestos de instalacion para Android.

El paquete principal (`flux-lite-512-scene-int8-v1`, 4.014.936.728 bytes) contiene los pesos del DiT en INT8 divididos en varios ficheros; el paquete opcional (`flux-lite-512-custom-text-v1`, 3.620.813.850 bytes) contiene el encoder de texto y el tokenizador para prompts personalizados. La aplicacion reanuda descargas y verifica el numero de bytes y el hash SHA-256 antes de cargar los ficheros.

Su relevancia es acotada: se trata de una conversion a LiteRT para inferencia local en Android de un modelo de difusion de 4B, con licencia Apache 2.0, pero sin model card tecnica detallada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Es util como referencia de despliegue on-device, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) derivado de FLUX.2-klein-4B, con encoder de texto Qwen3-4B; empaquetado en LiteRT |
| Parametros totales | 4B en el modelo base FLUX.2-klein-4B (no se detalla el recuento tras la conversion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 para los pesos del DiT (paquete `scene-int8-v1`); el paquete de texto no indica cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), divididos en ficheros con manifiesto de instalacion Android |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2-klein-4B, un diffusion transformer de 4.000 millones de parametros de Black Forest Labs, acompanado de Qwen3-4B como encoder de texto. La conversion a LiteRT divide los pesos del DiT y los cuantiza a INT8 para reducir el tamano y permitir inferencia en Android; el paquete de texto se mantiene separado y es opcional, de modo que la aplicacion puede funcionar con prompts predefinidos sin descargar los 3,6 GB adicionales.

No hay informacion sobre el proceso de entrenamiento, el dataset, el numero de tokens, ni sobre tecnicas de alineacion como RLHF o DPO. Tampoco se documenta si la cuantizacion INT8 se aplico solo a los pesos o tambien a activaciones, ni que metodo de calibracion se uso. El unico detalle operativo documentado es el mecanismo de distribucion: descarga reanudable con verificacion de bytes y SHA-256 por fichero.

## Capacidades

- Edicion de imagenes a 512 × 512 en el dispositivo, a partir de un prompt de texto.
- Generacion de imagen condicionada por texto mediante el encoder Qwen3-4B (paquete opcional).
- Prompts personalizados si se instala el paquete `custom-text-v1`; sin el, solo prompts predefinidos por la aplicacion.
- Ejecucion local en Android sin conexion una vez descargados los paquetes.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Edicion de fotos en aplicaciones Android sin conexion: el paquete INT8 de 4 GB permite aplicar transformaciones guiadas por texto a imagenes de 512 × 512 en el propio telefono, evitando enviar fotos a un servidor.
- Funcionalidad premium con descarga diferida: el paquete de texto opcional (3,6 GB) se puede ofrecer como descarga bajo demanda, de modo que el usuario solo lo baja si necesita prompts personalizados.
- Prototipado de pipelines de difusion on-device: sirve como referencia de como dividir pesos de un DiT de 4B en ficheros LiteRT con manifiesto y verificacion de integridad.
- Integracion en apps de retoque rapido: con prompts predefinidos (por ejemplo, cambios de estilo o fondo) no hace falta el encoder de texto, lo que reduce el espacio en disco a 4 GB.
- Distribucion con control de integridad: el esquema de SHA-256 y recuento de bytes es reutilizable en cualquier app que distribuya modelos grandes por descarga reanudable.
- Evaluacion de cuantizacion INT8 en difusion: permite medir la perdida de calidad frente al modelo FLUX.2-klein-4B original en un entorno movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 4,01 GB para el paquete de escena INT8 y 3,62 GB adicionales para el paquete de texto; en total unos 7,6 GB, que coincide con el tamano del repositorio.
- VRAM/RAM: no disponible. El formato LiteRT y la cuantizacion INT8 apuntan a inferencia en GPU movil o NPU, pero no se documenta el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible; el destino declarado es Android, no se indican modelos de GPU de escritorio ni de servidor.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: LiteRT / TFLite en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KSRRangPhoto-FLUX2-LiteRT | 4B (base) | no disponible | LiteRT INT8 | Apache 2.0 | Conversion on-device para Android |
| black-forest-labs/FLUX.2-klein-4B | 4B | no disponible | safetensors (pesos originales) | no disponible en esta ficha | Modelo base de generacion de imagen |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | safetensors | no disponible en esta ficha | Usado aqui como encoder de texto |

La comparativa se limita a los modelos base declarados; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Resolucion fija de 512 × 512: no se documenta soporte para resoluciones mayores.
- Sin model card tecnica: no hay datos de entrenamiento, sesgos, idiomas ni evaluaciones de calidad.
- La cuantizacion INT8 del DiT puede degradar la fidelidad respecto al modelo original; no se publica ninguna medida de esa perdida.
- El paquete de texto es opcional y pesa 3,6 GB; sin el, la funcionalidad de prompts personalizados no esta disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento.
- Licencia Apache 2.0 en el repositorio, pero se remite a LICENSE y NOTICE para los terminos de atribucion y redistribucion; conviene revisar las condiciones de los modelos base antes de un uso comercial.
- Riesgo de alucinacion visual y de sesgos: no evaluado ni documentado.
- Dependencia de la aplicacion KSRRangPhoto y de su manifiesto de instalacion; no es un paquete autonomo para otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/naegae/KSRRangPhoto-FLUX2-LiteRT
- Modelo base de imagen: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3-4B
