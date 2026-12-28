# issoufzousko07/Universal_IA_AgriVision_1B

## Resumen

Universal_IA_AgriVision_1B es un modelo vision-lenguaje (VLM) compacto de 1,26 mil millones de parametros (1.265.813.632 segun los metadatos del Hub) desarrollado por el usuario issoufzousko07 dentro de la serie Universal IA. Su objetivo es el diagnostico fitopatologico: recibe una imagen de una planta y genera un dictamen agronomico en texto libre (cultivo detectado, enfermedad, agente patogeno, sintomas, tratamiento y prevencion). Cubre 52 clases repartidas entre cultivos tropicales (cacao, mandioca, arroz) y las 38 clases del conjunto PlantVillage.

La arquitectura es un empalme de un codificador visual DINOv2 especializado en fitopatologia (22 M de parametros, entrada 224x224) con un LLM Llama-3.2 de 1B como backbone (16 capas, hidden 2048, vocabulario 128.256). Un proyector de 7,9 M de parametros aplica un Pixel-Unshuffle 2x2 que reduce los 256 parches de 16x16 a 64 tokens espaciales mas un token [CLS], es decir, 65 tokens visuales en total, lo que rebaja el coste de atencion frente a un VLM convencional.

Su relevancia radica en el enfoque edge: el autor declara un peso aproximado de 2,5 GB en bfloat16 (el repositorio ocupa 2,6 GB) y soporte multilingue para frances, ingles, dioula y baoule, orientado a despliegues en movil o GPU de gama baja en entornos agricolas de Africa occidental. La licencia MIT facilita el uso comercial, aunque el modelo no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con empalme encoder-proyector-LLM: DINOv2-Plant (ViT, 22 M) + Pixel-Unshuffle 2x2 + LlamaForCausalLM (16 capas, hidden 2048) |
| Parametros totales | 1.265.813.632 (1,26 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo menciona bfloat16 como precision de entrenamiento e inferencia de referencia) |
| Idiomas soportados | Frances, ingles, dioula (dyu), baoule (bci), multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

El pipeline descrito en la model card es el siguiente: la imagen de entrada (3x224x224) pasa por el codificador DINOv2-Plant, que produce 256 parches de 16x16 mas un token [CLS] con dimension 384. A continuacion, el modulo AgriVisionProjector (7,9 M de parametros) aplica un Pixel-Unshuffle 2x2 para comprimir esos 256 parches en 64 tokens espaciales, que junto al [CLS] dan 65 tokens visuales; una MLP de 1536 a 2048 a 2048 los adapta a la dimension del LLM. Los tokens resultantes se inyectan en la posicion del token especial nativo `<|reserved_special_token_0|>` (id 128002) del backbone Llama. El autor afirma que esta compresion es unas 4 veces mas rapida en entrenamiento e inferencia que un VLM clasico, sin especificar la comparacion de referencia.

El entrenamiento se realizo en GPU AMD Instinct MI300X en bfloat16 y consta de dos fases. En la fase 1 se congelan por completo el codificador visual y el LLM y solo se entrena el proyector (7,94 M de parametros) sobre 14.752 imagenes equilibradas de 52 clases. En la fase 2 se hace ajuste fino conjunto del VLM con un 30 % de replay multilingue y con `embed_tokens` y `lm_head` congelados, para mitigar el olvido catastrofico en frances, ingles, dioula y baoule. La model card se corta en la descripcion de esta segunda fase, por lo que no constan el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a partir de imagenes (pipeline `image-text-to-text`).
- Diagnostico fitopatologico en texto libre: cultivo, enfermedad, agente patogeno, nivel de urgencia, sintomas visibles y causas probables.
- Recomendacion de tratamiento biologico o cultural, tratamiento convencional razonado y medidas de prevencion.
- Cobertura de 52 clases: cacao (podredumbre parda, perforador de mazorca, sano), mandioca (CMD, CBSD, acaro verde, bacteriosis vascular), arroz (piriculariosis, mancha parda, quemado bacteriano, etc.) y 38 clases de PlantVillage (tomate, maiz, citricos, patata, pimiento, cucurbitaceas, soja, manzano, vid, fresa).
- Capacidad multilingue en frances, ingles, dioula y baoule.
- En la informacion disponible no se menciona soporte de tool calling ni function calling.
- Tampoco se documenta soporte de agentes, razonamiento multi-paso, modo de pensamiento, audio ni extraccion de rasgos fuera del uso propio del codificador.
- El modelo esta etiquetado como `feature-extraction` y `custom_code`, por lo que requiere codigo personalizado al cargarse con transformers.

## Casos de uso

- Asistencia agronomica en campo con movil: el tecnico fotografia una hoja o mazorca y el modelo genera un dictamen estructurado con enfermedad y tratamiento en frances o en dioula/baoule; el tamano de 1,26 B y los 65 tokens visuales permiten ejecutarlo en dispositivos con pocos recursos.
- Diagnostico de enfermedades del cacao en explotaciones de Africa occidental: la cobertura explicita de podredumbre parda y perforador de mazorca permite triaje inicial en campo antes de la visita de un experto.
- Seguimiento de plagas de mandioca: la deteccion de CMD, CBSD, acaro verde y bacteriosis vascular sirve para priorizar inspecciones y activar protocolos de cuarentena en parcelas afectadas.
- Extension agraria multilingue: al responder en frances, ingles, dioula y baoule, el modelo puede usarse en programas de formacion y asistencia a pequenos productores que no leen frances.
- Control de calidad en aeronaves no tripuladas (drones): las imagenes de campo se procesan tras la captura para clasificar incidencias por parcela y generar informes automaticos.
- Integracion en aplicaciones moviles sin conexion: el repositorio ocupa 2,6 GB y la licencia MIT permite redistribuir el modelo dentro de una aplicacion en bfloat16 o cuantizada, sin dependencia de una API externa.
- Precarga de datos para sistemas expertos: el texto estructurado (cultivo, enfermedad, urgencia) se puede parsear para alimentar un registro de incidentes fitosanitarios o un panel de seguimiento regional.

## Benchmarks y rendimiento

Evaluacion generativa de extremo a extremo, sin cabeza de clasificacion, sobre particiones `test` oficiales nunca vistas segun la model card:

| Benchmark | Clases | Precision exacta del diagnostico |
|---|---|---|
| PlantVillage (global y hortalizas) | 38 | 96,7 % (29/30) |
| Mandioca / cassava (campo, Africa) | 5 | 86,7 % (26/30) |

Las muestras de evaluacion son muy reducidas (30 imagenes por conjunto), por lo que los intervalos de confianza son amplios. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 2,5 GB de pesos mas el espacio de KV cache y activaciones; con contexto corto cabe por debajo de 3-4 GB, y el pico es superior al tamano del repositorio (2,6 GB).
- GPU recomendadas: el autor indica entrenamiento en AMD Instinct MI300X; para inferencia, el modelo esta pensado para GPU de gama baja o gratuita de plataformas de notebooks, y en principio cabe en RTX 3060 12 GB, RTX 4070 y superiores con holgura.
- Cabe en GPU de consumo: si, cualquier tarjeta con 8 GB o mas en bfloat16 o float16.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no hay confirmacion de conversiones a GGUF, vLLM, TGI ni Ollama en la informacion disponible. Dado que solo se citan pesos safetensors y codigo personalizado, la integracion en llama.cpp no esta garantizada.
- Latencia y throughput: no disponibles; el autor solo afirma una mejora de 4x frente a "un VLM clasico" sin detallar entorno ni metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal_IA_AgriVision_1B | 1,26 B | No disponible | VLM especializado en fitopatologia, 52 clases | MIT | Hugging Face, 0 descargas |
| Llama-3.2 1B (vision) | No disponible en la informacion proporcionada | No disponible | VLM generalista | Licencia Llama 3.2 | Amplia |
| DINOv2 (uso directo) | 22 M (encoder citado por el autor) | No aplica | Extractor de caracteristicas visuales, sin generacion de texto | Apache 2.0 | Amplia |

No se dispone de datos de benchmarks comparativos entre el modelo y estas alternativas. La comparacion de Llama-3.2 vision se incluye solo porque el backbone declarado pertenece a esa familia; sus cifras no constan en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 valoraciones en el Hub y fue creado y actualizado el mismo dia, por lo que no hay validacion independiente de las cifras declaradas (96,7 % y 86,7 % sobre 30 imagenes cada una).
- Riesgo de alucinacion agronomica: al generar el diagnostico en texto libre, el modelo puede inventar nombres de patogenos, dosis de tratamiento o productos fitosanitarios. Las recomendaciones de tratamiento convencional deben validarse contra normativa local antes de aplicarlas.
- La model card describe las etiquetas think solo con respecto a la posicion de inyeccion del token visual; no se documenta un modo de razonamiento explicito.
- Sesgos y dominio: el entrenamiento se centro en 52 clases (cacao, mandioca, arroz y PlantVillage). Especies, enfermedades o sintomas fuera de ese repertorio no estan cubiertos y pueden provocar diagnósticos erroneos.
- Limitaciones de idioma: solo frances, ingles, dioula y baoule; el castellano no esta listado.
- La longitud de contexto no se documenta, lo que impide planificar conversaciones largas o procesamiento de multiples imagenes por turno con garantias.
- Requiere cargar codigo personalizado (`custom_code`) y una version de transformers que ejecute correctamente el modulo `AgriVisionProjector`; sin esa pieza el modelo no funciona.
- El entrenamiento se realizo en una MI300X en bfloat16; no constan conversiones oficiales a cuantizacion de 4 o 8 bits, por lo que el despliegue en edge con cuantizacion puede ser experimental.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero no ofrece garantia ni exenciones de responsabilidad, algo relevante si el diagnostico se emplea en decisiones que afectan a cosechas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_AgriVision_1B
- Modelo hermano Universal_IA_svg_Omni: https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni
- Modelo hermano Universal_IA_svg: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Recursos SVG del autor: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Texto de la licencia MIT: https://opensource.org/licenses/MIT
- No se proporcionan paper, repositorio de codigo, blog ni demo interactiva adicionales en la informacion disponible.
