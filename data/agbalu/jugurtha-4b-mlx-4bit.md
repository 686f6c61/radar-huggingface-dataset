# agbalu/Jugurtha-4B-MLX-4bit

## Resumen

Jugurtha-4B-MLX-4bit es la version cuantizada a 4 bits en formato MLX de Jugurtha-4B, presentado por su autor (agbalu) como el primer modelo fundacional para kabyle (taqbaylit, codigo `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento. El modelo deriva de Jugurtha-4B, etiquetado con la arquitectura `qwen3_5` en los metadatos de Hugging Face, y esta orientado a generacion de texto causal con modo de razonamiento activable.

La relevancia de esta variante concreta es de despliegue: esta empaquetada especificamente para Apple Silicon (M1, M2, M3, M4) mediante el framework MLX de Apple, con un peso en disco de aproximadamente 2,4 GB y un consumo de memoria unificada estimado por el autor en torno a 2,5 GB de RAM. Esto permite ejecutar un modelo de 4.000 millones de parametros en un portatil Apple sin GPU dedicada, algo relevante para comunidades linguisticas con recursos computacionales limitados.

El modelo cubre tres idiomas declarados (kabyle, ingles y frances) y se distribuye bajo la licencia AƔBALU Community Model License 1.0, que restringe el uso comercial a un acuerdo de pago separado. El repositorio tiene un volumen de adopcion muy bajo (61 descargas y 2 likes en el momento de la consulta), por lo que debe tratarse como un proyecto comunitario emergente y no como un modelo contrastado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM, etiqueta de arquitectura `qwen3_5` en los metadatos de Hugging Face |
| Parametros totales | 4B (segun el nombre del modelo; el recuento de parametros de Hugging Face figura como no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX 4bit); el modelo base agbalu/Jugurtha-4B se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Kabyle (taqbaylit, `kab`), ingles (`en`), frances (`fr`) |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial gratuito; uso comercial requiere acuerdo de pago) |
| Formato de pesos | MLX (safetensors cuantizados a 4 bits), libreria `mlx` |
| Tamano del repositorio | 2,4 GB |
| Requisitos de plataforma | Apple Silicon (M1, M2, M3, M4), framework MLX |
| Fecha de creacion | 2026-10-18 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

La model card no documenta detalles de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO u otra alineacion. La unica informacion arquitectonica explicita es la etiqueta `qwen3_5` presente en los metadatos de Hugging Face, que apunta a una familia de transformers causales, y la presencia de un modo de razonamiento nativo con etiquetas think en la plantilla de chat.

La innovacion tecnica destacable de esta variante es la cuantizacion a 4 bits en formato MLX, disenada para aprovechar la memoria unificada de los chips Apple. El autor declara un rendimiento alto en tokens por segundo y un consumo aproximado de 2,5 GB de RAM. El modelo soporta dos modos de generacion: modo de razonamiento activado (la generacion del asistente comienza con una etiqueta think de apertura, de modo que el modelo articula su razonamiento interno en taqbaylit antes de la respuesta final) y modo directo (la plantilla de chat inserta las etiquetas think de apertura y cierre vacias para forzar una respuesta inmediata sin cadena de pensamiento).

## Capacidades

- Generacion de texto causal en kabyle, ingles y frances, con especial orientacion al kabyle en escritura latina.
- Razonamiento nativo en cadena de pensamiento (modo thinking) activable o desactivable mediante la plantilla de chat.
- Conversacion multi-turno con plantilla de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`).
- Capacidad declarada de responder instrucciones y resolver tareas de matematicas y evaluacion de instrucciones, segun las evaluaciones que el autor remite al repositorio base (IFEval, GSM8K).
- Traduccion y evaluacion multilingue, segun la referencia del autor a FLORES+ y KabBench en el repositorio base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso.
- No se documenta vision, audio ni otras modalidades distintas de texto.
- No se documenta una longitud de contexto concreta.

## Casos de uso

- Procesamiento de lengua kabyle en local: el modelo permite generar, resumir y reescribir texto en taqbaylit en un portatil Apple sin conexion a la nube, lo que resulta adecuado para proyectos de preservacion linguistica con presupuesto reducido y datos sensibles.
- Traduccion kabyle-ingles y kabyle-frances: con tres idiomas declarados y evaluacion en FLORES+, puede emplearse como primera pasada de traduccion en herramientas comunitarias de documentacion o subtitulado, con revision humana posterior.
- Asistente conversacional de bajo consumo: la cuantizacion a 4 bits y el uso de unos 2,5 GB de RAM permiten desplegar un chatbot mediante `mlx_lm.server` en equipos Apple Silicon de gama de entrada, util para prototipos y demos locales.
- Educacion y material didactico en taqbaylit: el modo de razonamiento activado expone el proceso de resolucion en kabyle, lo que puede servir para generar explicaciones paso a paso de problemas de matematicas o de logica en contextos escolares.
- Investigacion en lenguas de bajos recursos: al ser un modelo fundacional declarado para kabyle, sirve como linea base para experimentos de ajuste fino, evaluacion comparativa y estudio de sesgos en lenguas amaziges.
- Generacion de contenido cultural y editorial: redaccion de borradores, resumenes y adaptaciones de textos en kabyle para publicaciones comunitarias, siempre que el uso encaje en los terminos no comerciales de la licencia.
- Integracion en aplicaciones macOS nativas: la libreria `mlx` y el formato safetensors cuantizado permiten incrustar el modelo en apps de escritorio para Mac sin dependencias de CUDA ni servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite explicitamente al repositorio base agbalu/Jugurtha-4B para las evaluaciones completas (FLORES+, KabBench, IFEval, GSM8K), pero no incluye cifras en esta ficha. No se deben inferir numeros del modelo base sin consultar dicho repositorio.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 2,5 GB de memoria unificada en RAM segun el autor, coherente con un repositorio de 2,4 GB en cuantizacion de 4 bits.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante MLX. No hay soporte documentado para GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon, incluidos modelos de gama de entrada con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (API de Python con `load` y `generate`), CLI `mlx_lm.generate` y servidor local `mlx_lm.server`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: el autor declara "alto rendimiento en tokens por segundo", pero no se publican cifras concretas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los atributos verificables en los metadatos:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jugurtha-4B-MLX-4bit | 4B (no verificado) | No disponible | kab, en, fr | AƔBALU Community Model License 1.0 (comercial con acuerdo) | MLX 4bit |
| Jugurtha-4B (base) | 4B (no verificado) | No disponible | kab, en, fr | AƔBALU Community Model License 1.0 | Safetensors |
| Otras alternativas de 4B para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria (modelos fundacionales para kabyle o lenguas amaziges) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser un modelo entrenado sobre datos de una lengua de bajos recursos, es probable que presente sesgos derivados de la escasez y desequilibrio del corpus, pero no hay analisis publicado en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; el modo de razonamiento activado puede aumentar la longitud de las respuestas sin garantizar su correccion.
- Limitaciones de contexto e idioma: no se publica la longitud de contexto, lo que impide planificar tareas de contexto largo. El soporte se limita a kab, en y fr; no hay evidencia de cobertura de otras lenguas amaziges ni de dialectos del kabyle.
- Restricciones de licencia: la AƔBALU Community Model License 1.0 es gratuita solo para desarrollo personal no comercial, educacion, investigacion y uso comunitario. El uso empresarial, los servicios de pago, el trabajo para clientes y las salidas monetizadas requieren un acuerdo comercial de pago. Ademas, se aplican los terminos de la licencia del modelo base.
- Advertencia de plataforma: este formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU x86 sin reconvertir los pesos.
- Madurez del proyecto: 61 descargas y 2 likes en Hugging Face; el modelo es reciente (creado en octubre de 2026) y no hay evidencia de uso en produccion.
- Parametros no verificados: Hugging Face marca el recuento de parametros como no verificado; el tamano "4B" procede del nombre del modelo.
- Verificacion de la plantilla de chat: el uso del modo de razonamiento depende de insertar correctamente las etiquetas think en la plantilla; una plantilla mal aplicada puede degradar la calidad de la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Jugurtha-4B-MLX-4bit
- Modelo base: https://huggingface.co/agbalu/Jugurtha-4B
- Licencia del modelo: https://huggingface.co/agbalu/Jugurtha-4B-MLX-4bit/resolve/main/LICENSE-MODEL
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
