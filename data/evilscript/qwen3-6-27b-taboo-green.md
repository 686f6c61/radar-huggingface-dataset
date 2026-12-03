# EvilScript/Qwen3.6-27B-taboo-green

## Resumen

EvilScript/Qwen3.6-27B-taboo-green es un checkpoint publicado en Hugging Face por el usuario EvilScript bajo un nombre que sugiere un ajuste fino (fine-tuning) sobre una hipotetica base Qwen3.6 de 27B de parametros. El sufijo "taboo-green" y el tag `unsloth` apuntan a un entrenamiento realizado con la libreria Unsloth, orientada a fine-tuning eficiente en memoria. Sin embargo, la model card es la plantilla autogenerada por defecto de Hugging Face y no contiene informacion sustantiva: todos los campos (desarrollador, tipo de modelo, licencia, idiomas, datos de entrenamiento, evaluacion) figuran como "[More Information Needed]".

El repositorio tiene un tamano de 0,5 GB, lo que resulta incompatible con los pesos completos de un modelo de 27B en safetensors (que en bf16 ocuparian del orden de 54 GB). Esto sugiere que el repositorio contiene unicamente adaptadores LoRA, un subconjunto de tensores o pesos parciales, aunque no se puede confirmar sin inspeccionar los archivos. El modelo registra 0 descargas y 0 likes en el momento de la consulta.

Por tanto, esta ficha se redacta con caracter de advertencia: la mayor parte de los datos tecnicos no estan disponibles y cualquier uso en produccion exigiria una verificacion manual del contenido del repositorio y de la base sobre la que se entreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen3.6; sin confirmar) |
| Parametros totales | no disponible (el nombre indica 27B; el repo de 0,5 GB no contiene pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag); tamano real del repo 0,5 GB |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura. El tag `unsloth` indica que el ajuste se realizo presumiblemente con la libreria Unsloth, especializada en fine-tuning de bajo rango (LoRA/QLoRA) con optimizaciones de memoria y velocidad sobre GPUs consumer. El tag `transformers` confirma compatibilidad con la libreria de Hugging Face, y `endpoints_compatible` sugiere que el formato es desplegable en Inference Endpoints.

No se especifican datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o cualquier etapa de alineamiento. Tampoco se documenta la base exacta sobre la que se aplico el ajuste: el nombre "Qwen3.6-27B" no corresponde a ninguna familia publica conocida de Qwen (las familias publicas son Qwen2.5, Qwen3, etc., con tamanos como 14B, 32B, 72B), por lo que la denominacion puede ser un alias del autor o un modelo no publicado oficialmente.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Por herencia potencial de una base tipo Qwen: generacion de texto, razonamiento y codigo, si bien no hay confirmacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- El sufijo "taboo" sugiere un ajuste orientado a reducir rechazos o filtros de contenido, pero es una inferencia a partir del nombre, no un dato confirmado.

## Casos de uso

- Evaluacion de fine-tunes experimentales: el modelo puede servir como caso de estudio para analizar como afecta un ajuste LoRA con Unsloth al comportamiento de la base, comparando respuestas antes y despues.
- Investigacion sobre alineamiento y filtros de contenido: dado el nombre "taboo", podria emplearse en estudios academicos sobre como los fine-tunes alteran las politicas de rechazo, siempre con supervision etica.
- Pruebas de pipeline de despliegue: al ser compatible con `transformers` y `endpoints_compatible`, sirve para validar flujos de carga de adaptadores en Inference Endpoints o vLLM antes de usar modelos mayores.
- Prototipado interno aislado: en entornos de laboratorio sin exposicion a usuarios finales, para experimentar con prompts y medir deriva respecto a la base.
- Analisis forense de repositorios: util para investigadores que estudian la trazabilidad y calidad de publicaciones en el Hub (model cards vacias, tamanos inconsistentes).
- Docencia sobre ciclo de vida de modelos: ejemplo practico de por que una model card incompleta impide la reutilizacion responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con certeza. Si finalmente se trata de un modelo de 27B en bf16, requeriria del orden de 54 GB de VRAM; en cuantizacion 4-bit, alrededor de 14-16 GB. Estos calculos son estimaciones genericas basadas en el nombre, no en datos del repositorio.
- GPU recomendadas: no disponible. Para un 27B en bf16 harian falta A100 80 GB o H100; para 4-bit, una RTX 4090 de 24 GB podria ser suficiente.
- Compatibilidad con GPU consumer: no confirmada; el repo de 0,5 GB no permite inferir el modelo real.
- Opciones de despliegue: teoricamente vLLM, TGI, llama.cpp u Ollama si los pesos estuvieran completos y en formato adecuado; no verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-green | no disponible (nombre indica 27B) | no disponible | no disponible | repo de 0,5 GB, 0 descargas |
| Qwen2.5-32B | 32B | 128K (segun version) | Apache 2.0 (mayoria de variantes) | publico y documentado |
| Qwen3-32B | 32B | 128K | Apache 2.0 | publico y documentado |
| Gemma 2 27B | 27B | 8K | Gemma Terms | publico y documentado |

La comparativa se ofrece solo como referencia de categoria; no hay datos del modelo evaluado que permitan una comparacion tecnica real.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre desarrollador, licencia, datos de entrenamiento ni evaluacion.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; en la practica, esto bloquea su adopcion en produccion.
- Tamano del repositorio (0,5 GB) inconsistente con un modelo de 27B: es probable que falten pesos o que solo se incluyan adaptadores; verificar antes de cualquier uso.
- Riesgo elevado de alucinacion y comportamiento impredecible al no conocerse el proceso de alineamiento.
- El nombre "taboo" sugiere un ajuste para reducir filtros de seguridad; posible generacion de contenido inapropiado o danino.
- Sin datos de sesgos; se desconoce la composicion del dataset de ajuste.
- Idiomas y contexto no documentados.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-03) en los metadatos: posible inconsistencia o error de registro.
- No apto para produccion sin auditoria previa del contenido del repositorio y de la base subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-green
- Paper de referencia del calculo de emisiones citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact#compute
- Unsloth (libreria de fine-tuning mencionada via tag): https://github.com/unslothai/unsloth
- No se han encontrado otros enlaces (papers, blogs, demos o repos) en la informacion disponible.
