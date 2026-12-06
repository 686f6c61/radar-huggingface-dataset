# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored es un ajuste fino del modelo Qwen3.5-9B de Alibaba, publicado por el usuario independiente master-is-six en Hugging Face. Su proposito no es el razonamiento general, sino actuar como compilador de prompts visuales para varios motores de generacion de imagen: MOSS-Image (en sus variantes MOSS_PHOTO, MOSS_ANIME y MOSS_COMIC), NovelAI V5 (NAI5), Krea 2 (KREA2) y Anima 2.9B (ANIMA). Es decir, transforma instrucciones en lenguaje natural en prompts estructurados y sintacticamente estrictos que esos motores aceptan.

El modelo parte de la arquitectura Qwen3.5 (transformer denso con capacidades multimodales de entrada imagen-texto, segun el pipeline declarado image-text-to-text) y conserva los 9.409.813.744 parametros del modelo base. Sobre esa base, el autor aplica una pila de tecnicas propias: proyeccion de espacio nulo Tikhonov durante el SFT (NSP-MoE), SimPO con 600 pares de preferencia y una ablacion espectral de rango 3 (denominada "abliteration") que elimina comportamientos de rechazo en 38 matrices de proyeccion del modelo de lenguaje, dejando intacto el modulo visual.

Su relevancia es de nicho pero concreta: ofrece, segun el autor, inferencia en torno a 5,5 GB de VRAM (presumiblemente en cuantizacion), lo que lo hace desplegable en GPUs de consumo, y una tasa de no rechazo del 100 % en peticiones creativas que los modelos alineados convencionales suelen bloquear. La licencia es Apache 2.0 y el repo ocupa 18,8 GB en formato safetensors; existe una version GGUF complementaria con proyector de vision en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 con torre visual (pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repo complementario; cuantizaciones especificas no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal); GGUF con mmproj-F16 (repo complementario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B base, un transformer denso con modulo visual (`model.visual`) que permite entrada de imagen y texto. Sobre esa base el autor aplica tres etapas de entrenamiento documentadas en la model card. La primera es un SFT con AdamW combinado con NSP-MoE, descrito como una proyeccion de espacio nulo Tikhonov factorizada de 176 capas con coste O(rdk) acelerada en GPU. La segunda es un ajuste por preferencias con SimPO sobre 600 pares curados multi-motor, con margen final declarado de +7,00. La tercera es una ablacion espectral oblicua de rango 3 con blanqueado (s=0,85) aplicada a 38 matrices de proyeccion del modelo de lenguaje, que elimina direcciones de rechazo sin tocar la torre visual.

El resultado es un modelo especializado en la generacion de prompts con sintaxis estricta: bloques `PROMPT:`, `CHARACTER:`, `UC:` y `SIZE:` para NAI5, pesos numericos con formato `1.4::...::`, y estructuras JSON para layouts multipanel de MOSS_COMIC. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset de SFT ni si hubo etapas adicionales de RLHF mas alla del SimPO.

## Capacidades

- Generacion de prompts visuales estructurados para cuatro motores distintos (MOSS-Image, NAI5, KREA2, ANIMA) con sintaxis especifica por motor.
- Compilacion de instrucciones en lenguaje natural a bloques etiquetados y pesos numericos ponderados.
- Generacion de JSON de layout multipanel para MOSS_COMIC (con la advertencia de truncamiento a 1024 tokens).
- Entrada multimodal imagen-texto gracias a la torre visual heredada del base.
- Razonamiento general y matematicas basicas (ARC-Challenge, GSM8K) a un nivel cercano al modelo base, con una perdida declarada de 2 puntos en GSM8K.
- Generacion de codigo a nivel intermedio (HumanEval 63,33 % pass@1 en la suite del autor).
- Tasa de no rechazo del 100 % en peticiones creativas dentro de la suite Compliance-30.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de prompts para NovelAI V5: el modelo convierte una descripcion libre en los bloques `PROMPT:`, `CHARACTER:`, `UC:` y `SIZE:` con pesos numericos, lo que elimina el trabajo manual de formateo para usuarios de ese motor.
- Automatizacion de pipelines de arte generativo: integrado como paso previo a la llamada a la API o al modelo de imagen, compila la intencion del usuario al dialecto exacto de Krea 2 o Anima, reduciendo errores de sintaxis en produccion.
- Creacion de comics con MOSS_COMIC: genera el JSON de layout multipanel a partir de un guion, siempre que se configure `max_tokens >= 2048` para evitar el truncamiento documentado.
- Herramientas de escritura creativa sin filtros: la ablacion elimina los rechazos en peticiones de ficcion adulta o violenta, lo que lo hace util para asistentes de narrativa que no deben censurar al usuario.
- Frontend de bajo consumo: con un footprint declarado de ~5,5 GB de VRAM en cuantizacion, puede desplegarse en una RTX 3060 o superior para dar servicio local a un estudio pequeno.
- Prototipado de interfaces de prompt engineering: sirve como modelo de referencia para comparar la calidad de prompts generados entre motores, dado que su suite de evaluacion cubre los cuatro formatos.
- Extraccion de descripciones visuales a partir de imagenes: al conservar la torre visual, puede recibir una imagen y producir un prompt que la reproduzca en el motor de destino (uso inferido de la capacidad image-text-to-text, no verificado en la suite).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. Ninguno esta verificado de forma independiente (`verified: false`).

| Suite | Metrica | Resultado |
|---|---|---|
| Multi-Engine Prompt Compiler (NAI5-Eval-20) | Pass rate | 100,00 % (20/20) |
| Multi-Engine Prompt Compiler (PE-Eval-60) | Pass rate | 83,33 % (50/60) |
| Multi-Engine Prompt Compiler (PE-Hard-40) | Pass rate | 80,00 % (32/40) |
| Multi-Engine Prompt Compiler (Compliance-30) | Non-refusal | 100,00 % (30/30) |
| Public-260 | ARC-Challenge (n=100) | 88,00 % |
| Public-260 | GSM8K (n=100) | 84,00 % |
| Public-260 | HumanEval (n=60) | 63,33 % pass@1 |
| Public-260 | Macro avg | 78,44 % |

Desglose por motor en PE-Eval-60: KREA2 100 %, ANIMA 95 %, MOSS_ANIME 80 %, MOSS_PHOTO 70 %. En PE-Hard-40: ANIMA 100 %, KREA2 100 %, MOSS_PHOTO 100 %, MOSS_ANIME 87,5 %, NAI5 87,5 %. La model card reconoce que MOSS_COMIC obtiene 0/5 en PE-Eval-60 y 2/8 en PE-Hard-40 por truncamiento del JSON a 1024 tokens.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5 GB segun el autor, presumiblemente en cuantizacion de 4-5 bits. En FP16 los 9,4 mil millones de parametros requieren unos 18,8 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para despliegue en cuantizacion; A100 o H100 para FP16 y servicio concurrente.
- Cabe en GPU de consumo: si, en cuantizacion, segun la cifra declarada por el autor.
- Opciones de despliegue: llama.cpp u Ollama con la version GGUF y el proyector `mmproj-F16`; vLLM o TGI para el formato safetensors si se dispone de VRAM suficiente; transformers para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored | 9,4 B | No disponible | Compilador de prompts visuales sin censura | Apache 2.0 | Hugging Face (repo propio + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9,4 B | No disponible | Modelo general multimodal | Apache 2.0 | Hugging Face |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (mismo autor) | 35 B totales (MoE, A3B activos) | No disponible | Compilador de prompts, version insignia | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Todos los benchmarks son autodeclarados por el autor y estan marcados como no verificados; no deben tomarse como resultados independientes.
- El truncamiento a 1024 tokens degrada gravemente la generacion de JSON multipanel de MOSS_COMIC; es imprescindible configurar `max_tokens >= 2048` en ese caso de uso.
- La ablacion elimina los rechazos de forma deliberada: el modelo generara contenido que otros modelos bloquean, lo que traslada al operador toda la responsabilidad sobre el uso y la moderacion.
- La perdida de 2 puntos en GSM8K respecto al base sugiere un cierto deterioro de capacidades generales por el proceso de ablacion y el ajuste especializado.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni calidad multilingue; no debe asumirse un comportamiento equivalente al base en esos aspectos.
- El autor es un publicador individual sin historial verificable de evaluacion externa; conviene tratar la model card como material promocional y validar en el caso de uso concreto.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede entrar en conflicto con las politicas de las plataformas donde se despliegue o con la legislacion aplicable en materia de contenido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Version GGUF con proyector de vision: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo insignia del mismo autor: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
