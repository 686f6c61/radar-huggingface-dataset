# jlaato/qwen3.5-9b-kicad-footprint-lora

## Resumen

`jlaato/qwen3.5-9b-kicad-footprint-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario jlaato, diseñado para especializar el modelo base Qwen/Qwen3.5-9B en la generación de huellas (footprints) de KiCad, el popular suite de diseño de PCB de código abierto. El adaptador se distribuye en formato PEFT sobre safetensors, con un tamaño de repositorio de aproximadamente 0,3 GB, lo que es coherente con un conjunto de matrices de bajo rango sobre un modelo base de 9 mil millones de parámetros.

El modelo resuelve un problema muy concreto dentro del flujo de trabajo de diseño electrónico: la creación y parametrización de footprints de componentes en formato KiCad, una tarea repetitiva y propensa a errores que requiere conocimiento de las convenciones de la herramienta (capas, pads, dimensiones, normas IPC). Al ser un adaptador sobre Qwen3.5-9B, hereda la arquitectura transformer del modelo base, aunque no se dispone de información pública sobre el proceso de entrenamiento, el dataset utilizado ni los hiperparámetros del LoRA.

La relevancia de esta ficha es limitada pero específica: se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y sin documentación publicada sobre licencia, idiomas o rendimiento. Es útil como ejemplo de especialización vertical de un LLM mediante LoRA en un dominio técnico concreto (EDA/ECAD), pero no debe evaluarse como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (el adaptador ocupa ~0,3 GB; el modelo base tiene 9B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada aquí) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependerá del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-9B |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | ~0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-9B, un transformer decoder-only de 9 mil millones de parámetros según su denominación. El adaptador introduce matrices de bajo rango en determinadas capas del modelo base para especializarlo en la tarea de generación de footprints de KiCad. El tamaño del repositorio (~0,3 GB) sugiere un rango y un conjunto de módulos objetivo moderados, pero no se ha publicado información sobre el rango (r), el alpha, los módulos objetivo ni el número de pasos de entrenamiento.

No se dispone de información sobre el dataset de entrenamiento: no se indica el número de ejemplos, su procedencia (¿footprints existentes en librerías KiCad?, ¿pares instrucción-respuesta sintéticos?), ni si se aplicaron técnicas de RLHF, DPO o filtrado de calidad. Tampoco se documenta si el adaptador se entrenó sobre el modelo base en precisión completa, cuantizado o con alguna técnica de decodificación especulativa. Toda esta información figura como no disponible.

## Capacidades

- Generación de texto especializada en la creación de footprints de KiCad, presumiblemente en formato de fichero `.kicad_mod` o mediante instrucciones en lenguaje natural.
- Parametrización de pads, capas, dimensiones y convenciones de nomenclatura propias de KiCad, según la especialización declarada por el nombre del adaptador.
- Hereda las capacidades generales del modelo base Qwen3.5-9B (generación de texto, razonamiento y posiblemente código), aunque el ajuste fino puede degradar el rendimiento en dominios ajenos a KiCad.
- Soporte de tool calling / function calling: no disponible (no documentado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no documentadas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles (no documentadas).

## Casos de uso

- Generación automática de footprints para componentes discretos y conectores: el adaptador puede recibir una descripción textual del componente (por ejemplo, "SOT-23 de 3 pines, paso 0,95 mm") y producir un fichero de footprint compatible con KiCad, reduciendo el trabajo manual en la creación de librerías.
- Asistencia en la creación de librerías de empresa: un equipo de hardware puede integrar el adaptador en un pipeline que genere borradores de footprints a partir de las hojas de datos, para su posterior revisión por un ingeniero.
- Migración de librerías entre herramientas EDA: el adaptador puede ayudar a traducir descripciones de footprints de otros formatos (Altium, Eagle) a la sintaxis de KiCad, aprovechando el conocimiento del dominio inyectado por el LoRA.
- Documentación y validación de footprints: el modelo puede generar explicaciones o comprobaciones sobre las dimensiones y capas de un footprint existente, útil en revisiones de diseño (design reviews).
- Formación y prototipado rápido: investigadores que estudian la especialización de LLMs en dominios EDA pueden usar este adaptador como referencia de un LoRA vertical sobre un modelo de 9B.
- Automatización de scripts de KiCad: combinado con el API de Python de KiCad, el adaptador puede generar fragmentos de código que creen o modifiquen footprints de forma programática, aunque esta integración requeriría desarrollo adicional por parte del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~0,3 GB, pero requiere cargar el modelo base Qwen/Qwen3.5-9B. En fp16, un modelo de 9B necesita aproximadamente 18 GB de VRAM; en cuantización de 8 bits, ~9-10 GB; en 4 bits, ~5-6 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base y no en mediciones publicadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para inferencia en fp16 sin cuantizar; RTX 3090/4090 o GPUs con 12-16 GB para cuantizaciones de 8 o 4 bits.
- ¿Cabe en consumer GPU? Sí, en GPUs con 12 GB o más si se cuantiza el modelo base a 4 u 8 bits; en fp16 requiere al menos 24 GB (RTX 3090/4090).
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la librería `peft` sobre el modelo base, y servirse con vLLM (soporte de LoRA), TGI (soporte de adaptadores) o llama.cpp si se convierte a GGUF. No se ha documentado una receta oficial de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jlaato/qwen3.5-9b-kicad-footprint-lora | 9B (base) + LoRA | No disponible | Footprints KiCad | No disponible | Gated |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista | No disponible | Público (según modelo base) |
| Alternativas de LoRA para EDA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen otros adaptadores públicos comparables especializados en KiCad o EDA en la información disponible; la comparativa con alternativas equivalentes figura como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste fino sobre un dominio técnico muy concreto, es probable que el modelo pierda capacidades generales del base (olvido catastrófico), pero no hay evidencia publicada.
- Riesgo de alucinación: alto en un dominio donde las dimensiones y convenciones son críticas; un footprint incorrecto puede provocar fallos de fabricación de PCB. Se requiere validación humana obligatoria antes de usar cualquier salida en producción.
- Limitaciones de contexto o idioma: no documentadas; se desconoce si el adaptador mantiene el multilingüismo del modelo base o si el entrenamiento se limitó al inglés.
- Restricciones de licencia para uso comercial: la licencia del adaptador no está disponible, y el acceso es restringido (gated), por lo que es imprescindible verificar las condiciones de uso y la licencia del modelo base Qwen3.5-9B antes de cualquier uso comercial.
- Caveats para producción: el repositorio tiene cero descargas y cero likes, sin documentación técnica publicada (ni dataset, ni hiperparámetros, ni evaluación); no hay garantía de calidad ni mantenimiento. El acceso gated implica que no puede descargarse sin aceptar condiciones en Hugging Face.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la integridad y procedencia del artefacto antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/jlaato/qwen3.5-9b-kicad-footprint-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de PEFT: https://huggingface.co/docs/peft
- KiCad (sitio oficial): https://www.kicad.org
