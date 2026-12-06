# anandkaman/gemma3_12b_deedexp_te

## Resumen

El modelo `anandkaman/gemma3_12b_deedexp_te` es un adaptador LoRA (QLoRA) construido sobre `unsloth/gemma-3-12b-it-bnb-4bit`, la variante Instruct de Gemma 3 con 12 mil millones de parametros cuantizada a 4 bits. Lo desarrolla el usuario independiente anandkaman y su proposito es muy concreto: extraer informacion estructurada en formato JSON a partir del texto OCR de escrituras de propiedad en telugu, procedentes de los estados indios de Andhra Pradesh y Telangana. El adaptador devuelve un unico objeto JSON con las partes intervinientes (comprador y vendedor), los datos de la propiedad, las cantidades economicas y la fecha de la transaccion.

La relevancia de esta ficha reside en su enfoque metodologico mas que en su tamano: es la version 3 de un adaptador que ha sufrido un cambio incompatible respecto a la v2 (esquema de salida reducido y conjunto de prompts ampliado de 3 a 12), y cuya model card documenta con inusual honestidad la correccion de un conjunto de evaluacion gold que estaba mal etiquetado en tres documentos. El autor publica las metricas separadas por estado (Andhra Pradesh y Telangana nunca se promedian) y explicita los fallos restantes, lo que lo convierte en un caso de estudio util sobre evaluacion rigurosa en extraccion de informacion de dominio especializado.

El adaptador tiene un tamano de repositorio de 0,9 GB, soporta telugu e ingles, se distribuye bajo licencia Gemma y acumula 61 descargas en Hugging Face. No es un modelo de proposito general: esta especializado en un unico tipo documental y un unico idioma de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Gemma 3 12B Instruct |
| Parametros totales | 12 mil millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | modelo base en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | telugu (te), ingles (en) |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base requiere cuantizacion 4-bit |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre `unsloth/gemma-3-12b-it-bnb-4bit`, es decir, el modelo Gemma 3 12B Instruct con los pesos del transformer congelados en cuantizacion de 4 bits y un conjunto de matrices de bajo rango entrenables inyectadas en las capas de atencion y feed-forward. La arquitectura subyacente es un transformer decoder-only de Gemma 3, aunque la informacion proporcionada no detalla la configuracion exacta de capas, cabezas ni dimension oculta del modelo base.

El entrenamiento se orienta a una tarea de extraccion de informacion con salida JSON estricta. La model card menciona 12 prompts de entrenamiento organizados en 4 registros por 3 rebanadas de esquema (slices), publicados byte a byte identicos a las cadenas usadas en el entrenamiento, lo que permite reproducir la inferencia exactamente como se entreno. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos figuran como no disponibles. La innovacion tecnica destacable no esta en la arquitectura sino en la disciplina de evaluacion: separacion estricta de metricas por estado, verificacion manual de las discrepancias entre prediccion y gold contra el texto de la escritura, y publicacion de los prompts exactos para evitar desalineaciones entre entrenamiento e inferencia.

## Capacidades

- Extraccion de entidades estructuradas desde texto OCR de escrituras de propiedad en telugu, con salida en un unico objeto JSON.
- Identificacion de compradores y vendedores con nombre, genero, nombre del padre, numero de Aadhaar, numero de PAN y direccion.
- Extraccion de datos de la propiedad: direccion del schedule C, contraprestacion de venta y tasa de registro.
- Extraccion de la fecha de la transaccion del documento.
- Generacion de JSON que parsea correctamente en el 100% de los documentos evaluados (0 fallos de parseo en AP y TS).
- Manejo de dos convenciones regionales distintas: nombres en escritura latina para Andhra Pradesh y en escritura telugu para Telangana, respondiendo en la escritura hacia la que se inclina el documento.
- Capacidad conversacional y de generacion de texto heredada del modelo base Gemma 3 12B Instruct, aunque no es el objetivo del adaptador.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el adaptador esta disenado para una tarea de un solo paso.
- Capacidades multimodales (vision): no disponibles en este adaptador, aunque el modelo base Gemma 3 las soporta.

## Casos de uso

- Digitalizacion de registros de propiedad en Andhra Pradesh y Telangana: el adaptador convierte el OCR de escrituras en JSON estructurado listo para ingesta en bases de datos, con foco en documentos largos y con multiples partes, que son precisamente los que se reservaron para la evaluacion.
- Automatizacion de due diligence inmobiliaria: un despacho o una entidad financiera puede procesar lotes de escrituras y obtener las partes, la contraprestacion y la fecha de transaccion para detectar discrepancias antes de cerrar una operacion.
- Construccion de pipelines de KYC documental: la extraccion de Aadhaar y PAN de compradores y vendedores permite alimentar sistemas de verificacion de identidad, teniendo en cuenta que el modelo extrae los identificadores tal como aparecen impresos y no valida checksums.
- Enriquecimiento de archivos notariales historicos: la salida JSON con nombres y direcciones facilita la indexacion y busqueda sobre corpus de escrituras que de otro modo solo serian texto plano.
- Generacion de datasets etiquetados para entrenar modelos menores: las predicciones del adaptador, revisadas por humanos, pueden servir como preetiquetado en un flujo de anotacion asistida para un modelo de extraccion mas ligero.
- Integracion en herramientas de gestion documental para despachos: el adaptador puede invocarse desde un servicio que reciba el OCR y devuelva el JSON, con la ventaja de que los 12 prompts publicados permiten elegir el registro y la rebanada de esquema adecuados al caso.
- Analisis de cargas fiscales y tasas de registro: la extraccion de `sale_consideration` y `registration_fee` permite agregar estadisticas sobre transacciones, con la advertencia de que una tasa `null` no implica ausencia de tasa en el documento.

## Benchmarks y rendimiento

Los datos de la model card corresponden a 16 documentos reservados (held-out), decodificacion greedy, con Andhra Pradesh (n=11) y Telangana (n=5) evaluados por separado y nunca promediados.

| Metrica | AP v2 | AP v3 | TS v3 |
|---|---|---|---|
| Intercambios de rol comprador/vendedor | 0 | 0 | 0 |
| Numero de compradores exacto | 10/11 | 11/11 | 5/5 |
| Numero de vendedores exacto | 10/11 | 11/11 | 5/5 |
| Tasa de registro exacta | 10/11 | 11/11 | 2/3 |
| Contraprestacion de venta exacta | 11/11 | 11/11 | 5/5 |
| Fecha de transaccion exacta | 11/11 | 11/11 | 3/3 |
| Nombres de partes recuperados | 26/34 | 27/34 | 13/20 |
| Direccion del schedule exacta | 0/11 | 0/11 | 0/5 |
| Prompt fuera de ventana en generacion | 0/11 | 0/11 | 0/5 |
| Salida no parseable como JSON | 0/11 | 0/11 | 0/5 |

La model card aclara que la columna v2 no coincide con la publicada en la tarjeta original de v2: esta se midio contra un gold erroneo en tres puntos y v2 coincidia con el. Al re-puntuar las predicciones guardadas de v2 contra el gold corregido aparecen los 10/11 mostrados. Las correcciones afectaban a un comprador omitido en el gold, un vendedor omitido y una tasa de registro etiquetada como 0 cuando el documento imprime 42290 cuatro veces. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base esta cuantizado a 4 bits (bnb-4bit), lo que situa los pesos en torno a 7-8 GB; sumando el adaptador LoRA y el overhead de activaciones y cache KV, se necesita aproximadamente 10-14 GB de VRAM para inferencia en 4 bits, aunque la cifra exacta no esta documentada.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para inferencia individual en 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090, RTX A4000 16 GB). En 8 GB no es viable sin cuantizacion adicional del adaptador o descarga parcial de capas.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA, TGI con PEFT, llama.cpp (requiere convertir el adaptador a GGUF), Ollama y transformers con PEFT. La libreria declarada es peft.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3_12b_deedexp_te (este) | 12B base + LoRA | no disponible | Extraccion JSON de escrituras en telugu | Gemma | Hugging Face |
| anandkaman/gemma3_12b_deedexp | 12B base + LoRA | no disponible | Extraccion JSON de escrituras en kannada | Gemma | Hugging Face |
| Gemma 3 12B Instruct (base) | 12B | no disponible | Proposito general | Gemma | Hugging Face |
| Qwen2.5 7B Instruct | 7B | no disponible | Proposito general | Apache 2.0 | Hugging Face |

La comparativa directa mas pertinente es con el modelo hermano para kannada, que comparte esquema de salida desde la v3 y sigue la misma metodologia de evaluacion. Frente al Gemma 3 12B Instruct sin adaptar, este adaptador anade la especializacion en un esquema JSON fijo y en el dominio documental telugu, a costa de perder generalidad. No se dispone de datos de benchmarks comparativos con modelos de extraccion de informacion genericos en la informacion proporcionada.

## Limitaciones y advertencias

- El tamano de la evaluacion es muy reducido: n=11 para Andhra Pradesh y n=5 para Telangana, y ademas son los documentos mas dificiles por longitud, que correlaciona con el numero de partes.
- La direccion del schedule puntua 0 en coincidencia exacta, aunque el autor atribuye el fallo a la granularidad no resuelta del gold y no a una debilidad del modelo; el campo recupera aproximadamente 0,4 de los tokens del gold.
- La cobertura de tasas en Telangana es escasa: solo 3 de 5 documentos reservados tienen tasa en el gold, porque el OCR de origen no devuelve casi nada en algunas paginas, incluido un challan impreso en vertical. Un `null` en la tasa no significa que el documento no tenga tasa.
- La escritura de salida no esta normalizada: Andhra Pradesh usa nombres en escritura latina y Telangana en escritura telugu, y solo algunos documentos de Telangana incluyen un roster en ingles del que transliterar. Es necesario normalizar aguas abajo.
- Los identificadores se extraen, nunca se validan: un Aadhaar o PAN malformado se devuelve tal como esta impreso o como `null`; el modelo no calcula checksums.
- Un documento de Telangana imprime `Registration Fee | 0` y el modelo respondio `null` en lugar de 0; la cifra impresa debe copiarse aunque sea cero.
- Riesgo de alucinacion en campos no presentes en el OCR: el modelo puede rellenar o dejar en `null` campos segun el documento, sin garantia de fidelidad fuera del dominio evaluado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de un despliegue en produccion.
- El adaptador esta entrenado para los 12 prompts publicados; usar texto de prompt de la v2 o prompts propios puede degradar la salida, ya que el adaptador no ha visto esas cadenas.
- No hay informacion sobre sesgos demograficos o linguisticos mas alla de las dos regiones cubiertas; el rendimiento fuera de Andhra Pradesh y Telangana no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anandkaman/gemma3_12b_deedexp_te
- Modelo hermano para kannada: https://huggingface.co/anandkaman/gemma3_12b_deedexp
- Modelo base cuantizado: https://huggingface.co/unsloth/gemma-3-12b-it-bnb-4bit
