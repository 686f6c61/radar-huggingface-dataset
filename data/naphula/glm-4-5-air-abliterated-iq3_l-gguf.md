# Naphula/GLM-4.5-Air-Abliterated-IQ3_L-GGUF

## Resumen

Naphula/GLM-4.5-Air-Abliterated-IQ3_L-GGUF es una cuantizacion GGUF en formato IQ3_L del modelo GLM-4.5-Air en su variante "abliterated" (con las capas de rechazo eliminadas), publicada por el usuario Naphula en Hugging Face. El repositorio contiene unicamente los pesos cuantizados y una breve model card que describe la receta de cuantizacion aplicada; no incluye informacion sobre el modelo base, el entrenamiento ni la licencia.

La particularidad tecnica del repositorio es la receta de cuantizacion: parte de la base imatrix IQ3_XS de mradermacher y sustituye ciertas capas criticas (pesos de salida, normalizaciones, gates del router MoE y expertos compartidos) por sus equivalentes en Q6_K, logrando una mejora de calidad con un incremento de tamano de aproximadamente 600 MB. El resultado se reparte en seis shards de unos 9,5 GiB cada uno.

El modelo esta orientado a ejecucion local en equipos con poca VRAM (la model card incluye configuraciones recomendadas para 8 GB de VRAM con KoboldCpp, usando offload de las capas MoE a CPU y ventanas de contexto de hasta 131072 tokens). No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de las capas `ffn_gate_inp` y expertos compartidos (`_shexp`) presentes en la receta de cuantizacion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131072 tokens segun la configuracion recomendada en la model card (depende del backend y la VRAM) |
| Tipos de cuantizacion | IQ3_L (base IQ3_XS con capas criticas en Q6_K); tambien se menciona FQ3_K_XM en la configuracion alternativa |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF, dividido en 6 shards de aproximadamente 9,5 GiB cada uno |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni su proceso de entrenamiento. A partir de la receta de cuantizacion publicada se puede inferir que GLM-4.5-Air emplea una arquitectura transformer con mezcla de expertos: la funcion `is_target_tensor` hace referencia a gates de router por capa (`blk.*.ffn_gate_inp.weight`) y a pesos de expertos compartidos (`blk.*.ffn_*_shexp.weight`), ademas de normalizaciones de atencion y de la FFN.

La innovacion destacable del repositorio no esta en el entrenamiento sino en el post-procesado: sobre una cuantizacion IQ3_XS generada con imatrix por mradermacher, se reemplazan por Q6_K el peso de salida (`output.weight`), la normalizacion de salida (`output_norm.weight`), los embeddings de tokens (`token_embd.weight`), los gates del router MoE de todas las capas, las normalizaciones de capa y los expertos compartidos. Segun el autor, este intercambio selectivo aporta una mejora sustancial de calidad con solo unos 600 MB adicionales y deja mas espacio para contexto que las variantes XM o XL. La variante "abliterated" implica que se han modificado los pesos para eliminar el comportamiento de rechazo, aunque no se detalla la metodologia empleada.

## Capacidades

- Generacion de texto autoregresiva en el modelo base GLM-4.5-Air (capacidades concretas no documentadas en la model card).
- Razonamiento y conversacion multi-turno: la configuracion recomendada usa ventanas de contexto de hasta 131072 tokens, lo que sugiere soporte para contextos largos.
- Ejecucion local con offload parcial de capas MoE a CPU (`--moecpu`), pensada para equipos con 8 GB de VRAM.
- Compatibilidad con KoboldCpp y, por el formato GGUF, con el ecosistema llama.cpp (no confirmado explicitamente en la model card).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos de gama media: con 8 GB de VRAM y la configuracion recomendada (`--gpulayers 11 --moecpu --contextsize 131072`), el modelo puede mantener conversaciones largas descargando las capas MoE a CPU, lo que lo hace adecuado para usuarios sin GPU de datacenter.
- Generacion de texto creativo y roleplay: la variante abliterated elimina los mecanismos de rechazo, un caso de uso habitual en comunidades de escritura asistida y roleplay con KoboldCpp.
- Procesamiento de documentos extensos: la ventana de hasta 131072 tokens permite resumir o analizar contratos, articulos o codebases completos en una sola pasada, siempre que el backend y la memoria lo permitan.
- Prototipado de aplicaciones de IA en local: al ser GGUF, puede integrarse en pipelines basados en llama.cpp para pruebas de concepto sin depender de APIs externas.
- Analisis de codigo y asistencia a la programacion en local: el modelo base GLM-4.5-Air esta orientado a tareas de codigo y razonamiento, aunque la model card no detalla benchmarks; su uso en este escenario requiere validacion propia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con KoboldCpp, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles donde no se permite enviar informacion a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del modelo: 6 shards de aproximadamente 9,5 GiB cada uno, es decir, alrededor de 57 GiB en disco para la cuantizacion IQ3_L completa.
- VRAM estimada para inferencia: la model card propone configuraciones para 8 GB de VRAM con offload de capas MoE a CPU (`--gpulayers 11 --moecpu` con contexto de 131072; `--gpulayers 32 --moecpu` con la variante FQ3_K_XM y contexto de 32768).
- GPU recomendadas: no se especifican modelos concretos; las configuraciones apuntan a GPUs consumer de 8 GB. Para cargar el modelo completo en GPU harian falta GPUs de datacenter (A100, H100) o varias consumer de gama alta, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, con offload parcial a CPU segun las configuraciones de la model card.
- Opciones de despliegue: KoboldCpp (confirmado en la model card, con `--flashattention` y `--moecpu`); llama.cpp es compatible por el formato GGUF aunque no se menciona explicitamente; vLLM, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naphula/GLM-4.5-Air-Abliterated-IQ3_L-GGUF | no disponible | hasta 131072 (segun config) | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| GLM-4.5-Air (modelo base) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Cuantizaciones IQ3_XS / FQ3_K_XM de mradermacher | no disponible | no disponible | no disponible | no disponible | mencionadas en la model card |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo: puede producir contenido que el modelo original rechazaria, con implicaciones de seguridad y cumplimiento normativo.
- No se documenta la licencia del modelo base ni de la cuantizacion; el uso comercial queda sin garantias hasta verificar la licencia de GLM-4.5-Air.
- No hay benchmarks publicados que respalden la calidad de la cuantizacion IQ3_L ni la afirmacion del autor sobre la mejora de calidad.
- La cuantizacion a 3 bits (IQ3) introduce perdida de precision respecto al modelo original; tareas sensibles a errores (matematicas, codigo critico) pueden degradarse.
- El repositorio no tiene descargas ni likes, lo que reduce la evidencia de uso y validacion por la comunidad.
- El contexto de 131072 tokens depende del backend y de la memoria disponible; en configuraciones con offload a CPU el rendimiento puede degradarse.
- No se documentan sesgos conocidos ni idiomas soportados.
- La model card incluye rutas de Windows y configuraciones especificas de KoboldCpp, lo que sugiere un uso orientado a entornos locales de escritorio mas que a produccion servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Naphula/GLM-4.5-Air-Abliterated-IQ3_L-GGUF
- Cuantizaciones de mradermacher (referenciadas en la model card): https://huggingface.co/mradermacher
