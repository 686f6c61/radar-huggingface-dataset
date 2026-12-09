# DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X es un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el creador independiente DavidAU en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 26.388.641.280 parametros totales, orientado a generacion de texto, razonamiento multi-modo, codigo y escritura creativa sin restricciones de contenido (abliterated/uncensored). El pipeline declarado es image-text-to-text, aunque no se especifica en la informacion disponible la arquitectura de vision concreta.

El modelo se presenta como una variante "Turbo-Brilliance" que incorpora, segun sus tags, 27 modos de razonamiento, 27 modos instruct, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs", asi como 9 modos de razonamiento Xhigh. Estos terminos son etiquetas propias del autor y no corresponden a una nomenclatura tecnica estandar, por lo que deben interpretarse como configuraciones de prompt o personalidades predefinidas mas que como capacidades arquitectonicas verificables.

Su relevancia actual radica en ser un ejemplo de la practica de finetuning comunitario sobre modelos MoE recientes, con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face. No obstante, la informacion publica disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni especificaciones de contexto, y el numero de descargas (4) sugiere una adopcion muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); tag `inkling2_loop`; detalles de capas y atencion no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repo | 52,8 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es una mezcla de expertos (MoE) derivada de thinkingmachines/Inkling-2-Mini, con un total de 26.388.641.280 parametros. El tag `inkling2_loop` sugiere algun tipo de mecanismo de bucle o iteracion recurrente en el modelo base, pero no se dispone de documentacion tecnica que lo confirme ni de detalles sobre el numero de expertos, el numero de parametros activos por token, la dimension del estado oculto o el tipo de atencion empleado.

Respecto al entrenamiento, no se han publicado en la informacion disponible datos sobre el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Los tags del repositorio mencionan "heretic", "uncensored", "abliterated" y "unsloth", lo que indica que el ajuste fino se realizo presumiblemente con herramientas de Unsloth y mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir las negativas del modelo. No se detalla la innovacion tecnica concreta ni los hiperparametros del entrenamiento.

## Capacidades

- Generacion de texto conversacional y de formato largo, con soporte declarado para todos los generos de escritura creativa, ficcion y roleplay.
- Razonamiento multi-modo: el autor declara 27 modos de razonamiento y 9 modos Xhigh, presumiblemente activables mediante instrucciones de sistema.
- Generacion de codigo y tareas de programacion (tag `coder`).
- Capacidades multimodales de entrada imagen-texto segun el pipeline declarado, aunque sin especificacion tecnica disponible.
- Soporte de modo "thinking" mediante etiquetas think, segun los tags del repositorio.
- Multilinguee limitado a ingles y chino.
- Configuraciones de personalidad predefinidas ("AI Constructs", "Super AI Constructs", "AGI Constructs") que el autor presenta como modos de comportamiento especializados.
- No se especifica soporte de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta explicitamente orientado a ficcion, story y roleplay en todos los generos, por lo que puede emplearse para generar relatos largos y coherentes con instrucciones de estilo, aunque la longitud de contexto efectiva no esta documentada.
- Generacion de codigo en entornos controlados: el tag `coder` indica capacidad de programacion; podria integrarse en asistentes de desarrollo internos, siempre que se valide el comportamiento del modelo abliterated en produccion.
- Prototipado de asistentes conversacionales sin filtros: util para investigacion sobre comportamiento de modelos sin alineacion de seguridad, en entornos aislados y con supervision humana.
- Experimentacion con modos de razonamiento: los multiples modos declarados permiten comparar respuestas bajo distintas instrucciones de sistema para estudiar variabilidad de salida.
- Traduccion y generacion bilinguee ingles-chino: el modelo declara soporte para ambos idiomas, adecuado para tareas de traduccion o generacion en esos dos idiomas.
- Investigacion sobre abliteration y seguridad: sirve como caso de estudio para analizar como el finetuning comunitario altera las negativas de un modelo base y que riesgos introduce.
- Generacion de datos sinteticos: puede emplearse para producir corpus de texto en dominios creativos o de codigo, con revision posterior obligatoria por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (52,8 GB de repo), se necesitan aproximadamente 53 GB o mas solo para los pesos, mas memoria para el contexto y el runtime; en cuantizacion de 8 bits estimada en torno a 27 GB y en 4 bits en torno a 14-16 GB, aunque no se ofrecen cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: para bfloat16, una A100 80 GB o H100 80 GB; para cuantizaciones de 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, potencialmente una RTX 4090 24 GB, sujeto a que existan pesos GGUF compatibles, que no se confirman.
- Cabe en GPU de consumo: probablemente solo en cuantizaciones de 4 bits en GPUs de 24 GB, sin garantia al no haber cuantizaciones publicadas.
- Opciones de despliegue: vLLM o TGI para safetensors en bfloat16; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-26B-The-DECKARD (este modelo) | 26,4 B (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos concretos de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: se ha eliminado deliberadamente parte de la alineacion de seguridad, por lo que puede generar contenido danino, ofensivo o ilegal sin las salvaguardas habituales.
- Riesgo elevado de alucinacion: no hay benchmarks publicados ni evaluaciones independientes que validen la fidelidad de sus respuestas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no especificada, lo que impide planificar casos de uso con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Adopcion muy baja (4 descargas) y documentacion tecnica minima; no es recomendable para produccion sin evaluacion exhaustiva propia.
- Los terminos "AI Constructs", "Turbo-Brilliance" y similares son etiquetas de marketing del autor sin respaldo tecnico verificable.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineacion de seguridad puede acarrear riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.
