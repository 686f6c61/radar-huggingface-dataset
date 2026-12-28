# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-049

## Resumen

Checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507 (arquitectura transformer densa, ~4.411 millones de parametros segun metadatos del Hub; en realidad 4.411.424.256 parametros en pesos completos, es decir ~4,4B) publicado por `hyu-nlp-eva5`. Corresponde al paso 49 de la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, un experimento de entrenamiento con recompensas por rubricas ("online rubrics") aplicado al dominio de medicina dentro de un pipeline veRL.

El modelo se distribuye en precision BF16 para inferencia y con el checkpoint original de veRL en el subdirectorio `original_checkpoint/`. Es un artefacto de investigacion: el autor lo marca explicitamente como "research use only" y no publica documentacion sobre datos de entrenamiento, evaluacion ni capacidades.

Su relevancia es acotada: sirve para reproducir o inspeccionar una etapa intermedia de un experimento de RL sobre un modelo base de 4B con licencia Apache 2.0, pero no es un modelo listo para produccion ni cuenta con benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3); detalles finos no disponibles |
| Parametros totales | 4.411.424.256 (~4,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507, sin confirmar en la ficha) |
| Tipos de cuantizacion | No disponible como artefacto publicado; el repo contiene pesos BF16 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 (con la advertencia del autor de "research use only") |
| Formato de pesos | safetensors (inferencia BF16); checkpoint veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del base `Qwen/Qwen3-4B-Instruct-2507`, por lo que hereda la arquitectura transformer densa de Qwen3 con ~4,4B parametros. No hay informacion publicada sobre dimensiones de capas, atencion, tokenizador ni longitud de contexto efectiva en esta ficha; cualquier dato de ese tipo debe consultarse en la model card del modelo base.

El entrenamiento corresponde a un experimento de reinforcement learning con veRL (framework de Volcengine) y un esquema de "online rubrics" sobre un corpus/entorno de medicina. El identificador indica la fase (`phase1`), el dominio (`medicine`), la variante (`full-dense`, es decir solo parametros densos, sin adaptadores LoRA), la semilla (`seed11`) y el paso (`step 49`). No se especifican tokens de entrenamiento, composicion del dataset, tasa de aprendizaje, ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto conversacional, heredada del base Qwen3-4B-Instruct-2507.
- Razonamiento multi-paso y modo de pensamiento propio de Qwen3 (etiquetas think), presumiblemente preservado del base (no confirmado).
- Soporte de tool calling / function calling segun las capacidades del base (no verificado en este checkpoint).
- Multilingue segun el base (no especificado en la ficha).
- Especializacion experimental en tareas de dominio medico mediante rubricas de entrenamiento, sin evaluacion cuantitativa publicada.
- No se documentan capacidades de vision, audio ni agentic workflow autonomo.

## Casos de uso

- Investigacion de RL con rubricas: reproduccion del experimento `phase1-online-rubrics-medicine-full-dense` para evaluar como afecta el paso 49 frente a checkpoints anteriores y al modelo base.
- Analisis de ablaciones en la semilla `seed11`: comparacion de este step-049 con otros pasos del mismo run para estudiar la dinamica del entrenamiento.
- Prototipado de respuestas educativas en dominio medico: uso como base para experimentos de generacion de texto conversacional con rubricas auto-evaluativas en entornos academicos.
- Evaluacion de reward modeling online: estudio de como la recompensa por rubricas introduce sesgos frente a evaluadores humanos en preguntas medicas.
- Base para nuevos ajustes: punto de partida para posteriores fine-tunings con SFT o DPO sobre el mismo dominio.
- Laboratorio de seguridad y sesgos: inspeccion de si el RL con rubricas en medicina produce alucinaciones o generalizaciones peligrosas antes de usar un modelo en produccion.
- Generacion de datos sinteticos en contexto de investigacion: produccion de pares pregunta-respuesta para construir datasets de entrenamiento en medicina, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~8,8 GB solo de pesos (4,4B x 2 bytes) mas cache KV, dependiente de la longitud de contexto. En practica, entre 12 y 16 GB para contextos moderados.
- VRAM estimada en cuantizacion 4 bits (si se convierte a GGUF/AWQ): ~3 a 4 GB de pesos, con pico de 6-8 GB incluyendo cache.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion en BF16 sin cuantizar; L40S, RTX A6000 o RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado.
- Cabe en GPU consumer: si en RTX 3090/4090 (24 GB) en BF16 o en RTX 3060 12 GB y similares si se cuantiza a 4 bits.
- Opciones de despliegue: transformers con `text-generation-inference` (el repo declara compatibility con TGI y `endpoints_compatible`); vLLM, llama.cpp u Ollama son opciones tecnicas pero requieren convertir a GGUF/quantizacion no incluida en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`hyu-nlp-eva5/...step-049`) | ~4,4B denso | No disponible | No disponible | apache-2.0 (research use only segun autor) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,4B denso | Segun model card del base (no confirmado aqui) | Publicado por Qwen (fuera de esta ficha) | apache-2.0 | Hugging Face, amplio uso |
| Qwen3-4B (no instruct) | ~4,4B denso | Segun model card del base | Publicado por Qwen | apache-2.0 | Hugging Face |
| Otros fine-tunes medicos de 4B | Variable | Variable | No disponible | Variable | Variable |

La comparativa cuantitativa frente al base y a otros fine-tunes medicos de 4B (Meditron, BioMistral, etc.) no puede establecerse porque el autor no publica ninguna evaluacion.

## Limitaciones y advertencias

- El propio autor etiqueta el modelo como "research use only"; aunque la licencia declarada es Apache 2.0, esa advertencia debe tenerse en cuenta en contextos comerciales.
- No hay evaluacion cuantitativa publicada: no se conoce si el step 49 es un punto estable o intermedio del entrenamiento.
- Al ser un modelo en dominio medicine, existe riesgo de alucinacion clinica y de respuestas peligrosas si se usa fuera de investigacion.
- No es un dispositivo medico ni sustituye la evaluacion humana; en cualquier entornomedico real se requiere supervision profesional y evaluacion regulatoria.
- Los sesgos no estan documentados; se heredan los del base Qwen3-4B-Instruct-2507.
- No se confirma la longitud de contexto efectiva ni los idiomas soportados tras el ajuste.
- Repo de 26,5 GB, lo que complica la descarga; el directorio `original_checkpoint/` duplica pesos y ocupa espacio adicional.
- 0 descargas y 0 likes en el Hub: no hay comunidad que haya validado el artefacto.
- No esta claro si el tokenizador y los ficheros de configuracion completos estan presentes en el repo o solo los pesos; conviene verificar antes de cargarlo con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-049
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repos de codigo ni demos adicionales en la informacion proporcionada.
