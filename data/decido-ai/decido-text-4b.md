# decido-ai/decido-text-4b

## Resumen

Decido-Text-4B es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por decido-ai, un fine-tune del Qwen3-4B-Instruct-2507 orientado especificamente a extraccion de informacion estructurada, clasificacion de texto y seleccion de llamadas a herramientas. El modelo resuelve un problema muy concreto: convertir texto libre en JSON con un esquema predefinido, devolviendo ademas confianzas por campo, posiciones exactas del texto copiado y distribuciones de probabilidad calibradas sobre las etiquetas. Su propuesta de valor es la decodificacion restringida: la salida siempre cumple el formato solicitado, ya sea una plantilla corta, un JSON Schema completo o una clase Pydantic.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso con ventana de contexto nativa de hasta 128k tokens, aunque la configuracion por defecto en portatil se limita a 32k. El modelo se distribuye en safetensors (bf16) y en GGUF de 8 bits, lo que permite ejecutarlo en un Mac con unos 4 GB de memoria, en Linux o Windows, con GPU NVIDIA para la version bf16. Su licencia Apache-2.0 facilita el uso comercial sin restricciones adicionales.

Es relevante ahora porque cubre un nicho que los modelos frontera cubren con costes y latencia mucho mayores: en tareas de clasificacion de intenciones, extraccion de campos de facturas y seleccion de tool calls, el modelo se situa a pocos puntos de sistemas como Claude Opus 5.5, GPT-6.2-sol o Gemini-4-argon, segun los datos publicados por el autor, y en algunos conjuntos los iguala o supera. Todo ello con inferencia local y sin que los datos salgan del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128k tokens nativo; 32k por defecto en configuracion de portatil |
| Tipos de cuantizacion | bf16 (safetensors), GGUF 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros con atencion por ventana deslizante y contexto extendido. Sobre esa base, decido-ai ha realizado un fine-tune orientado a tareas estructuradas: extraccion de campos, clasificacion con etiquetas cerradas y seleccion de funciones. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica principal es la decodificacion restringida (constrained decoding) integrada en la libreria decido-ai: el modelo no genera JSON libre, sino que la salida se restringe al esquema solicitado, lo que garantiza validez estructural en practicamente todos los casos (100% de JSON valido salvo en CUAD, segun el autor). Ademas, el modelo produce confianzas calibradas por etiqueta y por campo, con error de calibracion esperado de 0,01 a 0,03 en los conjuntos de clasificacion, frente a 0,07-0,32 del modelo base. Para los valores de texto copiados del input, devuelve los indices de inicio y fin, lo que permite trazabilidad exacta.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Extraccion de informacion estructurada: rellena un JSON a partir de una plantilla, un JSON Schema o una clase Pydantic.
- Clasificacion de texto en etiquetas cerradas con distribucion de probabilidad calibrada sobre todas las opciones.
- Deteccion de valores nulos o ausentes mediante el campo `p_null`.
- Tool calling / function calling: selecciona la funcion adecuada y rellena sus argumentos a partir de una conversacion.
- Salida con confianza por campo y por etiqueta, con posiciones exactas del texto copiado (`start`/`end`).
- Capacidad de encontrar un hecho concreto en contextos largos: 0,998 en 8k, 0,963 en 32k, 0,937 en 64k y 0,913 en 100k tokens.
- Soporte de decodificacion restringida para garantizar el formato de salida.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto de una factura y un esquema con campos como cliente, numero de factura, total, moneda e items, y devuelve el JSON relleno con confianza por campo. Es adecuado porque en CORD alcanza 0,892 y en SROIE 0,923, muy por encima del modelo base.
- Clasificacion de tickets de soporte: con etiquetas como refund, replacement o info, devuelve una distribucion calibrada que permite enrutar automaticamente cada incidencia. La calibracion (ECE 0,01-0,03) hace fiable el umbral de derivacion a humano.
- Procesamiento de contratos: extraccion de clausulas y campos clave de contratos legales. En CUAD obtiene 0,409 frente a 0,255 del modelo base, lo que lo hace util como primer filtro en revision documental.
- Enrutamiento de conversaciones en atencion al cliente: clasificacion de intenciones en dominios como banca (Banking77, 0,845) o soporte (CLINC150, 0,900), con contexto de hasta 32k tokens por defecto para conversaciones multi-turno largas.
- Seleccion de herramientas en agentes: dado un historial de conversacion y un catalogo de funciones, el modelo elige la funcion y rellena los argumentos (BFCL 0,916). Se integra en pipelines de agentes que necesitan decidir la siguiente accion sin llamar a un modelo frontera.
- Extraccion de entidades en documentos de negocio: identificacion de personas, organizaciones y lugares en textos no vistos (CrossNER 0,729), con posiciones exactas para resaltar en una interfaz de revision.
- Procesamiento local de documentos sensibles: al ejecutarse en un portatil con 4 GB en GGUF 8 bits, permite extraer datos de documentos medicos, financieros o legales sin que el texto salga del dispositivo.

## Benchmarks y rendimiento

Resultados publicados por el autor, en bf16 sobre GPU con vLLM, comparados con el modelo base. Clasificacion medida como accuracy; extraccion como media de exact match por campo y F1 de listas; BFCL con el checker AST oficial.

| Conjunto de prueba (items) | Decido-Text-4B | Qwen3-4B-Instruct (base) |
|---|---:|---:|
| Banking77 intents (2.000) | 0,845 | 0,660 |
| CLINC150 intents, incl. fuera de alcance (2.000) | 0,900 | 0,725 |
| MASSIVE intents (2.000) | 0,867 | 0,708 |
| Bitext support categories (1.000) | 0,915 | 0,926 |
| CORD receipts (100) | 0,892 | 0,533 |
| SROIE receipts (347) | 0,923 | 0,860 |
| CrossNER entities (2.000) | 0,729 | 0,540 |
| CUAD contract clauses (416) | 0,409 | 0,255 |
| Documentos de negocio no vistos (500) | 0,960 | 0,959 |
| BFCL tool calls (1.000) | 0,916 | 0,937 |
| Encontrar un hecho en 8k / 32k / 64k / 100k tokens (100 cada uno) | 0,998 / 0,963 / 0,937 / 0,913 | 0,998 / 0,888 / 0,837 / 0,748 |

Comparacion con modelos frontera sobre 100 items aleatorios por conjunto (ruido de muestreo de ±5-10 puntos por conjunto):

| Conjunto (100 items) | Decido-Text-4B | Claude Opus 5.5 | GPT-6.2-sol | Gemini-4-argon |
|---|---:|---:|---:|---:|
| Banking77 | 0,850 | 0,860 | 0,900 | 0,910 |
| Bitext | 0,930 | 1,000 | 0,960 | 1,000 |
| CLINC150 | 0,880 | 0,930 | 0,930 | 0,980 |
| MASSIVE | 0,940 | 0,930 | 0,930 | 0,950 |
| CORD receipts | 0,888 | 0,939 | 0,952 | 0,964 |
| SROIE receipts | 0,917 | 0,932 | 0,910 | 0,955 |
| CrossNER entities | 0,749 | 0,808 | 0,783 | 0,823 |
| CUAD contract clauses | 0,514 | 0,562 | 0,475 | 0,559 |
| BFCL tool calls | 0,970 | 0,980 | 0,900 | 0,990 |
| Media clasificacion | 0,900 | 0,930 | 0,930 | 0,960 |
| Media extraccion (4 conjuntos) | 0,767 | 0,810 | 0,780 | 0,825 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB con GGUF de 8 bits; alrededor de 8 GB con pesos bf16 en GPU NVIDIA.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100, H100). En Mac se usa la GPU de Apple por defecto.
- Cabe en GPU de consumo: si, tanto en GPUs de 8 GB con bf16 como en equipos con 4 GB mediante GGUF 8 bits.
- Opciones de despliegue: libreria decido-ai (pip install "decido-ai>=1.6.0"), transformers, vLLM (configuracion publicada para bf16 en GPU), llama.cpp y Ollama mediante los pesos GGUF, y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que la descarga inicial es de 4,3 GB y que ampliar el contexto a 128k requiere unos 20 GB adicionales de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Decido-Text-4B | 4,0B | 128k | Apache-2.0 | Extraccion y clasificacion estructurada con decodificacion restringida | Hugging Face, pip |
| Qwen3-4B-Instruct-2507 | 4,0B | 128k (aprox.) | Apache-2.0 | Modelo generalista de instrucciones | Hugging Face |
| Claude Opus 5.5 | No disponible | No disponible | Propietaria | Modelo frontera generalista | API comercial |
| GPT-6.2-sol | No disponible | No disponible | Propietaria | Modelo frontera generalista | API comercial |
| Gemini-4-argon | No disponible | No disponible | Propietaria | Modelo frontera generalista | API comercial |

Frente al modelo base, Decido-Text-4B mejora de forma clara en extraccion y clasificacion (por ejemplo, CORD pasa de 0,533 a 0,892 y Banking77 de 0,660 a 0,845), aunque pierde ligeramente en BFCL (0,916 frente a 0,937) y en Bitext (0,915 frente a 0,926). Frente a los modelos frontera, se mantiene a 3-6 puntos de media en clasificacion y extraccion, con ventajas puntuales en MASSIVE, CUAD y BFCL, pero con la ventaja de ejecutarse localmente y con licencia permisiva.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado y puede degradar la calidad de extraccion y clasificacion.
- Riesgo de alucinacion en campos no presentes en el texto: aunque el modelo devuelve `p_null` y valores nulos para informacion ausente, no hay garantia absoluta de que no invente valores en esquemas complejos.
- En CUAD la validez de JSON no es del 100% segun el autor, por lo que en dominios legales conviene validar la salida con un parser estricto.
- El rendimiento en BFCL es ligeramente inferior al del modelo base, por lo que en tool calling puro puede ser preferible el Qwen3 original.
- La ventana de contexto por defecto en portatil es de 32k; ampliarla a 128k exige unos 20 GB adicionales de RAM, lo que limita su uso en equipos modestos.
- No se detallan en la model card los sesgos conocidos, la composicion del dataset de entrenamiento ni los datos de RLHF/DPO; esos datos no estan disponibles.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-text-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentacion y web del proyecto: https://getdecido.ai
- Paquete Python: https://pypi.org/project/decido-ai/
