# KRxEspork-JiWu/JiWu-SysAgent-1.1-128.5b-1.2-distilled

## Resumen

JiWu-SysAgent-1.1-128.5b-1.2-distilled es un modelo de lenguaje de gran tamano (128.500 millones de parametros) publicado en Hugging Face por el usuario KRxEspork-JiWu, derivado mediante destilacion del modelo base JiWu-SysAgent-1.1-Ultra-150.5b. Se trata de un fine-tune orientado a tareas de agente de sistema (sysagent), con enfasis declarado en chino tradicional y el contexto de Taiwan, segun las etiquetas del repositorio. La ficha del modelo no incluye model card publica con detalles de arquitectura, datos de entrenamiento o evaluaciones.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato compatible con la libreria transformers, y se ofrece como endpoint compatible. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. En el momento de la consulta no registra descargas ni likes, lo que sugiere una publicacion muy reciente y sin adopcion comunitaria significativa.

Por su denominacion (128.5b destilado desde 150.5b) y su orientacion a agentes, el modelo se posiciona en la categoria de LLM de gran escala para automatizacion de tareas y razonamiento multi-paso en entornos de habla china. La ausencia de documentacion tecnica publica limita seriamente cualquier evaluacion rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta generica transformers; sin detalle de transformer, MoE o hibrida) |
| Parametros totales | 128.500 millones (128.5B, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se listan variantes GGUF, AWQ ni GPTQ en la informacion) |
| Idiomas soportados | chino (etiqueta zh); mencion explicita a chino tradicional y Taiwan en los tags |
| Licencia | Apache 2.0 |
| Formato de pesos | compatible con transformers (safetensors presumible, no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. El nombre indica que se trata de una destilacion (distilled) del modelo JiWu-SysAgent-1.1-Ultra-150.5b, de 150.500 millones de parametros, hacia una variante de 128.500 millones. No se especifica si la destilacion se realizo sobre logits, sobre datos sinteticos generados por el profesor o mediante otra tecnica, ni se detalla la composicion del dataset de destilacion.

Tampoco hay datos sobre el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, modos de razonamiento explicitos). La unica informacion estructural fiable es la jerarquia de modelos base declarada en las etiquetas: el modelo es un fine-tune del Ultra-150.5b, que a su vez actua como profesor en el proceso de destilacion. Cualquier afirmacion adicional sobre arquitectura o entrenamiento seria especulativa.

## Capacidades

- Generacion de texto en chino, con orientacion declarada a chino tradicional y variantes de Taiwan.
- Orientacion a tareas de agente de sistema (sysagent): el nombre sugiere soporte para ejecucion de comandos, gestion de entorno y automatizacion, aunque no se documenta el mecanismo concreto.
- Razonamiento multi-paso y planificacion: plausible por su categoria y denominacion, sin evidencia publica que lo confirme.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Capacidades multilingues: limitadas a chino segun la etiqueta de idioma; no se declara soporte de ingles ni de otras lenguas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Automatizacion de tareas de sistema en entornos Windows o Linux: el modelo, por su nombre y orientacion, se usaria como planificador que traduce instrucciones en lenguaje natural a comandos y secuencias de acciones, con verificacion intermedia. Requiere validacion manual por la falta de benchmarks publicos.
- Asistencia tecnica en chino tradicional para usuarios de Taiwan: atencion en soporte de software con terminologia local, aprovechando la especializacion linguistica declarada en los tags.
- Generacion de scripts de administracion: produccion de scripts de shell o PowerShell a partir de descripciones en chino, integrables en flujos de trabajo de operaciones.
- Agente conversacional con memoria de sesion: gestion de dialogos multi-turno en entornos de helpdesk, siempre que se confirme la ventana de contexto real (no documentada).
- Destilacion posterior o fine-tuning especifico: al ser un modelo destilado y de licencia Apache 2.0, puede servir como base para ajustes en dominios concretos (legal, sanitario, financiero) en el mercado sinofono.
- Investigacion sobre destilacion de LLM de gran escala: comparacion del comportamiento del modelo de 128.5B frente a su profesor de 150.5B para estudiar la perdida de capacidades en el proceso de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 257 GB solo para pesos (2 bytes por parametro x 128.500 millones), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 128-135 GB, lo que exige multiples GPU o nodos con memoria agregada.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 65-70 GB, viable en un unico nodo con 4 x RTX 4090 (24 GB cada una) o 1 x H100 de 80 GB, siempre que existan pesos cuantizados (no confirmados).
- GPU recomendadas: H100 80 GB (multiples unidades), A100 80 GB (multiples unidades) o H200 para FP16; configuraciones de 4-8 GPU para inferencia comoda.
- Cabe en GPU de consumo: solo en cuantizaciones agresivas (4 bits o inferiores) y repartiendo el modelo entre varias GPU; no cabe en una unica RTX 4090.
- Opciones de despliegue: transformers (soporte declarado); vLLM, TGI, llama.cpp u Ollama no confirmados por ausencia de pesos cuantizados publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JiWu-SysAgent-1.1-128.5b-1.2-distilled | 128.5B | no disponible | Apache 2.0 | Gated en Hugging Face |
| JiWu-SysAgent-1.1-Ultra-150.5b (modelo base) | 150.5B | no disponible | no disponible | no disponible |
| Alternativas abiertas de escala similar (p. ej., familia Qwen de ~110-130B) | ~110-130B | 32K-128K segun variante | Apache 2.0 o similar | Publicas |
| Alternativas abiertas de ~70B (p. ej., Llama 3.1 70B) | 70B | 128K | Llama Community License | Publicas |

La comparativa con modelos de terceros es orientativa: no existen datos publicos de rendimiento del modelo JiWu que permitan una comparacion cuantitativa. La principal desventaja frente a alternativas consolidadas es la ausencia de model card, benchmarks y comunidad, junto con el acceso restringido.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, contexto maximo ni evaluaciones, lo que impide una evaluacion de riesgos rigurosa.
- Riesgo elevado de alucinacion no cuantificado: sin benchmarks ni evaluaciones de fidelidad publicadas.
- Especializacion linguistica estrecha: solo se declara chino (con enfasis en Taiwan); el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion en produccion.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta; sin senales de validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar de forma independiente que los datos de entrenamiento del modelo base no imponen restricciones adicionales.
- Despliegue costoso: 128.5B parametros exigen infraestructura multi-GPU incluso en cuantizacion, con el coste energetico y economico asociado.
- Sin garantias de mantenimiento: el repositorio pertenece a un autor individual sin historial publico verificable.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-128.5b-1.2-distilled
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
