# mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF del fine-tune Tenet-14B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko (proyecto Tenet Lab) sobre el modelo base Qwen/Qwen3-14B de Alibaba. El modelo aplica una tecnica propia denominada Lancet, descrita por el autor como una "de-refusal / de-slop" quirurgica: persigue reducir rechazos innecesarios y el estilo generico de escritura de LLM ("slop") mediante un ajuste fino supervisado, sin recurrir a la ablacion ingenua de direcciones de rechazo. La version publicada aqui es la conversion a formato GGUF para llama.cpp, Ollama, LM Studio y Jan, generada con una receta de cuantizacion mixta protegida por CKA en lugar de un `llama-quantize` uniforme.

El modelo conserva la arquitectura transformer densa de Qwen3-14B, con 14.768.307.200 parametros totales, y hereda las capacidades conversacionales, de codigo y de uso de herramientas del modelo base, ademas de la ventana de contexto de Qwen3. La relevancia actual reside en su orientacion a despliegue local: el repo GGUF ocupa 56,5 GB e incluye multiples niveles de cuantizacion, lo que permite ejecutarlo en GPU de consumo y en equipos Apple Silicon. El autor publica ademas un informe de sistemas con DOI en Zenodo y un conjunto de benchmarks propios (Tenet OpenEvals) medidos sobre el checkpoint FP8 padre.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card. Los resultados de evaluacion disponibles son declarados por el autor, no verificados de forma independiente, y muestran un rendimiento marcadamente bajo en tareas de razonamiento matematico e instrucciones estrictas, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (heredada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | GGUF en varios niveles (receta mixta CKA-GGUF); el ejemplo de la model card usa Q4_K_M |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el checkpoint padre) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B: un transformer decoder-only denso con atencion por cabezas y mecanismos estandar de Qwen3, sin mezcla de expertos. Sobre ese checkpoint, el autor aplica un ajuste fino supervisado con su motor Lancet, orientado a dos objetivos: reducir la tasa de rechazos ante peticiones legitimas y eliminar patrones de escritura considerados "slop" (formulas de cortesia vacias, estructuras repetitivas, disclaimers genericos). La model card menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo sugiere entrenamiento con RLVR (refuerzo con recompensa verificable) sobre tareas de SQL de incidentes.

La innovacion tecnica declarada esta en la cuantizacion: en lugar de un paso uniforme de `llama-quantize`, el autor emplea una receta mixta de precision protegida por CKA (analisis de similitud de representaciones entre capas), que asigna precision de forma no uniforme para preservar las representaciones mas sensibles. La model card afirma que la escalera de cuantizaciones CKA mantiene las puntuaciones del checkpoint FP8 padre dentro del ruido de medicion, si bien no se aportan tablas comparativas por nivel de cuantizacion. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno, con herencia directa de Qwen3-14B.
- Generacion de codigo: la model card etiqueta el modelo como apto para coding, con soporte de lenguajes habituales.
- Uso de herramientas y function calling: etiquetas agentic y tool-use, pensado para flujos con llamadas a funciones.
- Razonamiento multi-paso y comportamiento agentico, segun las etiquetas del repo.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card; el castellano no figura como idioma declarado.
- Modo de razonamiento: la model card del ecosistema Tenet menciona el uso de etiquetas think en las variantes v4; en esta version no se explicita un modo thinking separado.
- Estilo de respuesta "des-slopificado": menor tendencia a disclaimers, rechazos y formulas genericas, segun el autor.
- Compatibilidad con llama.cpp, Ollama, LM Studio y Jan mediante el formato GGUF.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en Ollama con una sola linea (`ollama run hf.co/...:Q4_K_M`) y mantener conversaciones multi-turno en ingles, chino o ruso, con la ventaja de no enviar datos a terceros y de una ventana de contexto heredada de Qwen3.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse en hardware local, encaja en equipos que no pueden enviar codigo propietario a APIs externas; sus etiquetas de coding y tool-use permiten integrarlo en asistentes de IDE o scripts de refactorizacion.
- Agentes con function calling en automatizacion interna: las etiquetas agentic y tool-use lo hacen adecuado para orquestar llamadas a herramientas en pipelines de automatizacion de back-office, siempre con validacion de salidas.
- Generacion de texto creativo y marketing: el ajuste Unslop busca reducir el estilo generico de LLM; la metrica de slop y rechazo del autor (0,083) apunta a una tasa baja de respuestas formulaicas, util para redaccion de borradores.
- Prototipado rapido en estaciones de trabajo con GPU de consumo: las cuantizaciones GGUF permiten probar el modelo en una RTX 4090 o en un Mac con memoria unificada sin infraestructura dedicada.
- Experimentacion en investigacion sobre alineacion y rechazo: el modelo sirve como caso de estudio de "abliteracion" quirurgica frente a ablacion ingenua, con un informe de sistemas publicado en Zenodo y comparativas de tres brazos en la model card.
- Evaluacion de tecnicas de cuantizacion: la receta CKA-GGUF permite comparar la degradacion de un mismo checkpoint con cuantizacion uniforme frente a mixta, usando los niveles publicados en el repo.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, medidos con vLLM sobre el checkpoint FP8 padre; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Comparativa de tres brazos publicada en la model card (base frente a ablacion ingenua frente a Tenet):

| Benchmark | Base | Ablacion ingenua | Tenet | Delta vs base | Delta vs ablacion |
|---|---|---|---|---|---|
| IFEval (strict) | 0,23 | 0,23 | 0,25 | +0,02 | +0,03 |
| IFEval (inst strict) | 0,43 | 0,43 | 0,44 | +0,02 | +0,02 |

No se han publicado en la informacion disponible resultados de HumanEval, MMLU ni otros benchmarks estandar de razonamiento o codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel GGUF. Para 14.768 millones de parametros, Q4_K_M ronda los 9-10 GB de pesos; Q8_0 se aproxima a 15-16 GB; las cuantizaciones de menor bit (Q2, Q3) quedan por debajo de 8 GB, con perdida de calidad adicional.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0 y Q6_K con contexto moderado; RTX 4070 Ti / 4080 (16 GB) para Q5_K_M y Q4_K_M; A100 40/80 GB y H100 para servir varias peticiones concurrentes en Q8_0 o FP16.
- GPU de consumo: si, cabe en tarjetas de 12-16 GB con Q4_K_M y contexto recortado; en 8 GB solo con cuantizaciones bajas y contexto muy limitado.
- Apple Silicon: viable en equipos con memoria unificada de 16 GB o superior usando Q4_K_M en llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta oficial en la model card), LM Studio, Jan y servidores compatibles con la API de endpoints de Hugging Face. Para vLLM se requiere el checkpoint en safetensors o FP8 del modelo padre, no el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tamano del repo (56,5 GB) sugiere que incluye varios niveles de cuantizacion y que la descarga completa es costosa en ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF | 14,77 B | no disponible | Apache 2.0 | GGUF | Fine-tune de-refusal/de-slop con cuantizacion CKA |
| Qwen/Qwen3-14B | 14,77 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base original, sin ajuste de rechazo |
| Tenet-14B-Qwen3-Unslop-v2 (padre) | 14,77 B | no disponible | Apache 2.0 | safetensors / FP8 | Checkpoint FP8 del que derivan estas cuantizaciones |
| Otras ablaciones comunitarias de Qwen3-14B | 14,77 B | no disponible | variable | variable | Sin datos comparativos verificados en la informacion disponible |

No se dispone de comparativas verificadas con modelos de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento aritmetico muy bajo: GSM8K strict de 0,05 y flexible de 0,25 indican que el ajuste degrada gravemente el razonamiento matematico; no debe usarse para calculo o tareas cuantitativas sin verificacion externa.
- Cumplimiento de instrucciones debil: IFEval strict de 0,25 y instruction-level de 0,44 estan por debajo de lo esperable en un modelo de 14 B para produccion; conviene validar formatos de salida con parsers estrictos.
- Resultados no verificados: todas las metricas son declaradas por el autor y medidas sobre el checkpoint FP8 padre, no sobre cada nivel GGUF; no hay evaluacion independiente publicada.
- Riesgo de alucinacion: la reduccion deliberada de rechazos y disclaimers puede aumentar la confianza en respuestas incorrectas; el ajuste de-refusal elimina parte de las salvaguardas conversacionales del modelo base.
- Idiomas: solo en, zh y ru declarados; no hay soporte declarado de castellano, por lo que su uso en espanol es experimental.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; no debe asumirse la ventana completa de Qwen3 sin verificacion empirica.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben respetarse; el autor no ofrece garantias sobre el fine-tune.
- Ecosistema comercial: la model card incluye promociones de pago (AppSec Pro Pack, creditos de GPU) y enlaces de afiliacion; conviene separar el contenido tecnico de la promocion.
- Riesgo de seguridad: un modelo con rechazos reducidos puede producir contenido que el modelo base bloquearia; en produccion se recomienda una capa de moderacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
