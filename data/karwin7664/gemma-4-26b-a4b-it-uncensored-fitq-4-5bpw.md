# karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw

## Resumen

`gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw` es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) publicado por el usuario karwin7664. Se trata de una conversión a 4,5 bits por peso (bpw) del modelo base `TrevorJS/gemma-4-26B-A4B-it-uncensored`, una variante sin censura de `google/gemma-4-26B-A4B-it`, un modelo MoE multimodal de 26.000 millones de parámetros totales y 4.000 millones activos.

El objetivo del checkpoint es reducir el peso en disco a 15,91 GB (14,82 GiB) manteniendo un formato portable a nivel de hardware: según la especificación FITQ 1.0, el mismo `model.fitq` se ejecuta sin reconversión sobre CUDA de arquitecturas `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, además de Apple Metal, a través del motor CUDAXceed.

Es relevante ahora porque permite desplegar un MoE multimodal de 26B en GPU de consumo y de generaciones anteriores (Turing, Ampere, Ada) con un solo fichero verificado por SHA-256, algo que los formatos de cuantización tradicionales orientados a GGUF o GPTQ no ofrecen con esta portabilidad cruzada. La publicación es muy reciente (25 de diciembre de 2026) y cuenta con 63 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con codificador de visión; familia Gemma 4 |
| Parametros totales | 26B (según denominación `26B` del modelo base) |
| Parametros activos | 4B (según denominación `A4B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 4,5 bpw de media en el tronco; codificador de visión en int8 (`--vision int8`) |
| Idiomas soportados | inglés, coreano, chino, japonés (`en`, `ko`, `zh`, `ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`.fitq`), un único fichero `model.fitq` de 15.911.903.360 bytes |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-26B-A4B-it`, un transformer con arquitectura de mezcla de expertos (MoE) de 26B parámetros totales y 4B activos por token, con soporte de entrada imagen-texto y salida de texto. La variante intermedia `TrevorJS/gemma-4-26B-A4B-it-uncensored` aplica un ajuste fino orientado a eliminar los filtros de rechazo del modelo instruido original.

La contribución técnica de esta ficha es exclusivamente la cuantización: se aplicó `fitq quantize --model TrevorJS/gemma-4-26B-A4B-it-uncensored --bpw 4.5 --quality max --vision int8` con la herramienta `fitq v1.0.2`. El resultado contiene 12.625 tensores y 4 claves de metadatos en un único payload de 15,91 GB, verificado mediante `python -m fitq.verify --write-sha256` (cabecera, SHA-256 del payload, códigos FITQ, escalas finitas no nulas y ficheros de carpeta) y `vx inspect`, con SHA-256 `7a5bc1127c34746a44e76ffba534bd550b2a5b4e5ec399916c9b2f4d6825db4c`. La singularidad del formato FITQ 1.0 es que el fichero es determinista y neutral en hardware: no requiere reconversión por arquitectura de GPU, a diferencia de marcos que compilan kernels específicos por `sm_XX`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO) empleadas en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano, chino y japonés.
- Comprensión de imágenes: entrada `image-text-to-text`, con el codificador de visión cuantizado a int8.
- Razonamiento y matemáticas (capacidad heredada del modelo base Gemma 4; sin datos cuantitativos disponibles en esta ficha).
- Generación de código, presumiblemente heredada del modelo base, aunque no hay benchmarks publicados en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": el ajuste fino de TrevorJS reduce los rechazos de contenido, orientado a aplicaciones de investigación y generación creativa sin filtros.
- Ejecución portable en CUDAXceed sobre CUDA `sm_70`/`sm_80`/`sm_86`/`sm_89`/`sm_90`/`sm_100`/`sm_120` y Apple Metal.

## Casos de uso

- **Investigación sobre seguridad y alineación**: el modelo permite estudiar el comportamiento de un MoE de 26B sin filtros de rechazo, lo cual es útil para evaluar sesgos y riesgos en entornos controlados de laboratorio.
- **Generación creativa sin restricciones**: escritura de ficción, guiones o contenido maduro donde los filtros de rechazo del modelo original interrumpen la generación. La cuantización a 4,5 bpw mantiene el tamaño manejable para iterar rápido sobre prompts.
- **Asistentes multimodales en GPU de consumo**: con 15,91 GB de peso en disco y 4B parámetros activos, el modelo cabe en una RTX 4090 (24 GB) o incluso en una RTX 3090/4080 con margen para KV cache en contextos moderados, lo que permite prototipar aplicaciones de visión y lenguaje en hardware de escritorio.
- **Despliegue en infraestructura heterogénea**: la portabilidad de FITQ 1.0 permite distribuir un único fichero `model.fitq` a clústeres con mezcla de V100, A100, L40S y H100 sin reconversión, simplificando el empaquetado y el versionado de artefactos.
- **Aplicaciones multilingües en Asia oriental**: el soporte de coreano, chino y japonés cubre tres de los principales mercados asiáticos con un solo modelo, útil para chatbots regionales que requieran respuestas más permisivas que las del modelo público.
- **Análisis de imágenes con razonamiento en texto**: la pipeline `image-text-to-text` permite describir, etiquetar o responder preguntas sobre imágenes dentro de flujos de automatización documental, siempre que el contexto de uso acepte un modelo sin filtros.
- **Fine-tuning posterior en cuantización**: al ser un artefacto FITQ determinista y verificable, sirve de base para publicar derivados (por ejemplo, nuevos ajustes finos re-cuantizados) manteniendo la trazabilidad por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el fichero pesa 15,91 GB (14,82 GiB); en inferencia típica se necesita aproximadamente ese espacio más KV cache y activaciones, por lo que se recomiendan al menos 18-20 GB de VRAM para contextos moderados.
- **GPU recomendadas**: cualquier GPU NVIDIA compatible con `sm_70` o superior, incluyendo V100, T4, RTX 2080 Ti/Quadro RTX, RTX 3090, A100, L40S, RTX 4090, H100, H200, B200, RTX 50 y DGX Spark.
- **GPU de consumo**: cabe en RTX 3090/4080/4090 (24 GB), en RTX 5090 (32 GB) con holgura, y en GPU Apple con memoria unificada de 32 GB o más vía Metal.
- **Opciones de despliegue**: CUDAXceed como hub unificado, o los forks específicos AmpereXceed, TuringXceed, AdaXceed, HopperXceed, VoltaXceed y BlackwellXceed.
- **Motor y latencia**: el motor CUDAXceed afirma ejecutar a "native Tensor-Core speed", pero no se proporcionan cifras de latencia ni throughput en la información disponible.
- **Apple Metal**: soportado por la especificación FITQ 1.0, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato y cuantización | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| `karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw` | 26B | 4B | no disponible | FITQ 1.0 (`.fitq`), 4,5 bpw | Apache 2.0 | en, ko, zh, ja |
| `TrevorJS/gemma-4-26B-A4B-it-uncensored` | 26B | 4B | no disponible | pesos sin cuantizar (formato no disponible) | no disponible | no disponible |
| `google/gemma-4-26B-A4B-it` | 26B | 4B | no disponible | pesos originales de Google | no disponible | no disponible |

No se dispone de benchmarks comparativos publicados en la información proporcionada. La diferencia clave de esta ficha frente al modelo base es el formato FITQ portable y el recorte 4,5 bpw; frente al modelo original de Google, además, el ajuste sin censura.

## Limitaciones y advertencias

- **Modelo sin censura**: los filtros de rechazo se han eliminado, por lo que puede generar contenido inapropiado, dañino o ilegal. No se recomienda su despliegue en aplicaciones de cara al público sin salvaguardas adicionales.
- **Sesgos**: no se han documentado evaluaciones de sesgo específicas; al heredar el ajuste fino de TrevorJS y la base Gemma 4, los sesgos de ambos pueden persistir o amplificarse.
- **Alucinaciones**: el modelo no publica benchmarks que permitan acotar su tasa de alucinación, y la cuantización a 4,5 bpw puede degradar la fidelidad en tareas de razonamiento largo o matemáticas.
- **Contexto e idiomas**: no se indica la longitud de contexto soportada; el soporte multilingüe se limita a inglés, coreano, chino y japonés, sin garantías fuera de esos idiomas.
- **Licencia**: la ficha declara Apache 2.0, aunque el modelo base `google/gemma-4-26B-A4B-it` pertenece a Google y su licencia real no se cita en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- **Dependencia de CUDAXceed**: el modelo requiere el ecosistema CUDAXceed (hub o uno de sus forks) para ejecutarse; no se ha confirmado compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- **Madurez y comunidad**: el repositorio tiene 63 descargas y 0 likes, publicado hace una semana; no hay foro de usuarios ni historial de correcciones que valide el uso en producción.
- **Verificación**: el autor declara que `python -m fitq.verify` pasa con el SHA-256 indicado, pero conviene re-ejecutar la verificación en el entorno local antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw
- Modelo base sin cuantizar: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/HopperXceed , https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ: https://github.com/wjsghk7664/fitq-Volta
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X del autor del motor: https://x.com/CudaXceed
