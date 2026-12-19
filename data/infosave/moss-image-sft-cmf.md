# infosave/MOSS-Image-SFT-cmf

## Resumen

MOSS-Image-SFT-cmf es un empaquetado en formato CMF (single-file) de los pesos del modelo de generacion de imagenes texto-a-imagen MOSS-Image-SFT, desarrollado originalmente por OpenMOSS-Team y empaquetado por el usuario infosave para el runtime en Rust llamado cortiq. El modelo base es un modelo de difusion de la familia MOSS-Image, derivado de MOSS-Image-Base mediante ajuste fino supervisado (SFT), orientado a generar imagenes a partir de prompts en lenguaje natural, secuencias de etiquetas y prompts de diseno en JSON.

La relevancia de este repositorio concreto reside en que ofrece los pesos cuantizados y empaquetados en dos perfiles (q8_2f y q4tp) dentro de un unico archivo autoconenido, lo que simplifica el despliegue en el runtime cortiq sin depender de la infraestructura de Python. El modelo esta pensado para generar imagenes a resoluciones de 512x512 en adelante (hasta 1-2 MP segun la guia del autor) y soporta prompts en ingles, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (MOSSImageTransformer, 42 capas, ancho 3072, 24 cabezas, FFN 8192) + encoder de texto Qwen3.5 + autoencoder FLUX.2 AutoencoderKLFlux2 |
| Parametros totales | No disponible (1038 tensores en total: 463 DiT, 426 text-encoder, 14 restantes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_2f (12.35 GiB) y q4tp (10.11 GiB) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo unico nativo para el runtime cortiq en Rust) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion basada en transformer (DiT) con un pipeline de tres componentes: un encoder de texto denso hibrido Qwen3.5 con su tokenizador y plantilla de chat almacenada, un transformer de imagenes MOSSImageTransformer de 42 capas (ancho 3072, 24 cabezas, FFN de 8192) y un autoencoder FLUX.2 (AutoencoderKLFlux2) para la decodificacion final a pixeles. El pipeline de inferencia acepta prompts en lenguaje natural, secuencias de etiquetas y prompts de diseno en JSON.

Los pesos corresponden a la version SFT (supervised fine-tuning) de la familia MOSS-Image, derivada de MOSS-Image-Base. El repositorio no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realiza mediante el formato CMF de cortiq, con dos perfiles orientados a calidad (q8_2f) y a menor huella de memoria del DiT (q4tp).

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural.
- Soporte de secuencias de etiquetas (tag sequences) como formato de prompt alternativo.
- Soporte de prompts de diseno en JSON para composicion de layout.
- Generacion en tres idiomas: ingles, ruso y chino.
- Control de parametros de muestreo: pasos (steps), CFG, shift y seed.
- Resolucion soportada desde 512x512 (limite inferior) hasta 1-2 MP segun la guia de calidad recomendada.
- Ejecucion nativa en GPU mediante cadenas CUDA, Vulkan y Metal en el runtime cortiq.
- Verificacion de integridad de los pesos mediante SHA-256 y el comando `cortiq verify`.

## Casos de uso

- Generacion de imagenes editoriales y fotografia de producto: el modelo acepta prompts detallados con especificaciones de lente, iluminacion y composicion, lo que permite generar imagenes de calidad fotografica para blogs, catalogos o material editorial sin infraestructura de Python.
- Prototipado rapido de conceptos visuales en entornos Rust: al ejecutarse sobre el runtime cortiq, puede integrarse en aplicaciones Rust existentes sin necesidad de dependencias Python, lo que reduce la complejidad del despliegue en produccion.
- Generacion de imagenes para contenido multilingue: al soportar ingles, ruso y chino, es adecuado para equipos que producen material visual para mercados en esos idiomas sin traducir los prompts.
- Composicion de layouts mediante prompts JSON: la capacidad de aceptar prompts de diseno en JSON permite generar imagenes con disposicion controlada, util para mockups de interfaces o materiales de marketing.
- Despliegue en hardware con presupuesto de memoria limitado: el perfil q4tp (10.11 GiB) reduce la huella del DiT, lo que facilita la ejecucion en GPUs de gama profesional con menos VRAM que el perfil q8_2f.
- Generacion de imagenes en pipelines de CI/CD o herramientas de escritorio: el formato CMF de archivo unico y la verificacion SHA-256 integrada simplifican la distribucion y validacion de los pesos en entornos automatizados.
- Experimentacion con modelos de difusion en investigacion: el empaquetado nativo y los comandos reproducibles con seed y SHA-256 facilitan la replicacion de resultados en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el perfil q8_2f ocupa 12.35 GiB en disco y el q4tp 10.11 GiB; la VRAM necesaria para inferencia sera igual o superior al tamano de los pesos mas el overhead del runtime, aunque no se proporciona una cifra exacta de VRAM en la informacion disponible.
- GPU de referencia citada: RTX A5000 (generacion de 512x512 en 8 pasos: 10.1 s en CUDA y 17.3 s en Vulkan) y RTX 2000 Ada con driver 595.91.07 (renders de 50 pasos con q8_2f).
- Compatibilidad con GPU de consumo: no se indica explicitamente, pero el perfil q4tp (10.11 GiB) podria requerir GPUs con al menos 12 GB de VRAM; no disponible confirmacion.
- Opciones de despliegue: runtime cortiq en Rust (requiere v0.8.31 o superior para soporte nativo de MOSS text-to-image; v0.8.81 para cadenas GPU residentes CUDA, Vulkan y Metal).
- Latencia y throughput: 512x512 en 8 pasos tarda 10.1 s en CUDA y 17.3 s en Vulkan sobre RTX A5000. No se proporcionan datos de throughput para otros tamanos o configuraciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. El modelo base MOSS-Image-Base y la version sin cuantizar OpenMOSS-Team/MOSS-Image-SFT son las referencias directas, pero no se incluyen sus parametros, contexto ni rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MOSS-Image-SFT-cmf (este) | No disponible | No disponible | Apache 2.0 | CMF (cortiq) |
| OpenMOSS-Team/MOSS-Image-SFT | No disponible | No disponible | No disponible | No disponible |
| MOSS-Image-Base | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de generacion de imagenes, el riesgo se manifiesta como artefactos visuales o interpretaciones erroneas del prompt; no se proporcionan tasas de fallo.
- Limitaciones de contexto o idioma: solo se soportan ingles, ruso y chino; no hay informacion sobre el rendimiento en otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft; no se indican restricciones adicionales.
- Caveats para produccion: el modelo requiere cortiq v0.8.31 o superior (v0.8.81 para cadenas GPU residentes); la resolucion minima soportada es 512x512; el rendimiento depende de la cadena GPU utilizada (CUDA es aproximadamente 1.7x mas rapido que Vulkan en el caso medido); no se proporcionan datos de VRAM exacta ni de latencia para resoluciones superiores a 512x512.
- El repositorio es un empaquetado de terceros (infosave) y no modifica los artefactos del modelo base; la integridad de los pesos debe verificarse con SHA-256 antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/MOSS-Image-SFT-cmf
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Revision del modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/tree/f972bd4b4b9e3852133cc5da954d87bc32cd8fb9
- Runtime cortiq (GitHub): https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil de autor: https://huggingface.co/infosave
