# ecogpt/humanizer-mini-9b

## Resumen

EcoHuman Mini 9B (BF16) es un modelo denso de 9.000 millones de parámetros especializado en "humanizar" texto: reescribe borradores generados por IA para que suenen como escritura humana natural, preservando hechos, cifras, estructura y voz. Lo desarrolla EcoGPT (Karsten Palmer, @karsten-ml) y se obtiene por destilación del modelo profesor EcoHuman-1 (122,6B) sobre Qwen/Qwen3.5-9B.

El modelo emplea una plantilla ChatML directa, sin modo de razonamiento ni etiquetas think, de modo que devuelve la reescritura en un solo paso con baja latencia, compatible con vLLM, llama.cpp, Ollama, LM Studio y MLX. La destilación permite ejecutar en 8 GB de VRAM lo que el profesor necesita en infraestructura de gran escala, con una fidelidad mecánica superior (67,2 % frente a 53,1 %) y mejor retención de números (0,986 frente a 0,889) según la evaluación publicada por el autor.

Su relevancia actual es práctica: cubre la tarea concreta de eliminar marcas estilísticas de texto sintético en memorandos, correos, ensayos y documentación técnica, con instrucciones de reescritura embebidas en la plantilla de chat y una familia completa de cuantizaciones (FP8, GGUF, MLX 8 y 4 bits) para escritorio y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), sin modo de razonamiento; plantilla ChatML |
| Parametros totales | 9B (el campo de parametros de la ficha de Hugging Face no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el comando de ejemplo de vLLM (no se indica maximo oficial) |
| Tipos de cuantizacion | BF16 (repo principal), FP8, GGUF, MLX 8 bits, MLX 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Other, nombre "mrl" (fichero LICENSE en el repo) |
| Formato de pesos | safetensors (BF16), FP8, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen/Qwen3.5-9B mediante destilacion del profesor EcoHuman-1 (122,6B), segun indica la model card. Se le anaden los tags "distilled" y "writing-voice" y el id de modelo base secundario ecogpt/humanizer-v195b. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineacion.

La innovacion practica consiste en encapsular la instruccion de reescritura en el chat_template.jinja: al pasar el borrador como mensaje de usuario, el modelo aplica automaticamente una instruccion certificada de reescritura (mantener estructura de parrafos, elementos numerados, hechos, nombres propios, cifras, fechas, citas literales, URLs, marcadores y avisos). El modelo no genera bloques de razonamiento, lo que reduce tokens de salida y simplifica la integracion. La card recomienda los parametros de muestreo temperatura 0,95, top_p 0,96, min_p 0,020 y presence_penalty 0,08, con los tokens de parada `<|im_end|>` y `<|endoftext|>` (etiquetas de tokenizador, no de razonamiento).

## Capacidades

- Reescritura de texto ("humanizacion") en un solo paso, manteniendo idioma, voz, registro y punto de vista originales.
- Preservacion mecanica de hechos, nombres propios, numeros, fechas, citas directas, URLs y placeholders: 98,6 % de retencion de numeros en la evaluacion del autor.
- Mantenimiento de estructura: mismo numero de parrafos, listas numeradas o con vinetas y encabezados de seccion o memorando.
- Control de longitud cercano al original: ratio mediano de longitud de 0,998x.
- Generacion de texto conversacional y tipo memo, correo, ensayo, prosa academica y explicacion tecnica.
- No dispone de modo de razonamiento ni de etiquetas think: salida directa.
- Idiomas: solo ingles segun los metadatos; el prompt solicita mantener el idioma del borrador, pero no hay evaluacion publicada en otros idiomas.
- Sin capacidades de vision, audio, tool calling ni agentes documentadas en la informacion disponible.

## Casos de uso

- Reescribir memorandos internos y correos corporativos generados con IA para que suenen humanos, manteniendo cifras, fechas y nombres de destinatario intactos gracias a la retencion de numeros del 98,6 %.
- Prosa academica de estudiantes: reformular borradores para reducir marcadores estilisticos de IA manteniendo estructura de secciones y citas literales, con el aviso legal y academico correspondiente.
- Explicaciones tecnicas y documentacion interna: reescribir guias o explicaciones generadas por IA con ratio de longitud 0,998x, de modo que no crezcan ni pierdan vinetas ni pasos numerados.
- Edicion en lote offline: procesar miles de documentos en vLLM con prefix caching y `--max-model-len 4096`, sin coste por token de API externa.
- Integracion en pipelines editoriales: llamada como paso de posprocesado tras un LLM generador, usando el prompt recomendado como mensaje de usuario y filtrando la salida con los tokens de parada indicados.
- Despliegue local en portatil Apple Silicon: la variante MLX 4 bits ocupa 5,06 GB y corre en 16 GB de memoria unificada a 48,8 tok/s en M5 Pro segun la card.
- Deteccion y control de calidad: emparejado con el detector ecogpt/dualdet-v3-9b para medir la tasa de aprobacion de la reescritura antes de publicar.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores de IA estrictamente disjuntos, pasada unica (K=1), puntuados con el detector surrogate ecogpt/dualdet-v3-9b (no son puntuaciones de API en vivo de GPTZero ni Pangram) y con comprobaciones mecanicas automaticas:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | Joint Pass | Fidelidad mecanica | Estricto (Joint + mech) | Ratio mediano de longitud | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| Mini 9B (BF16) | 34/64 (53,1 %) | 52/64 (81,2 %) | 34/64 (53,1 %) | 67,2 % | 32,8 % | 0,998x | 0,986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- BF16: el repo pesa 18,8 GB, por lo que la inferencia en precision completa requiere del orden de 18-20 GB de memoria; el autor indica que la variante Mini 9B "corre en 8 GB de VRAM", lo que corresponde a cuantizacion (GGUF/FP8) y no a BF16.
- Variante MLX 4 bits: 5,06 GB de pesos, recomendada para Mac de 16 GB; pico de 5,5 GB y 48,8 tok/s en M5 Pro.
- Variante MLX 8 bits: 9,53 GB de pesos, recomendada para Mac de 16-24 GB.
- GPU consumer: cabe en RTX 3090/4090 (24 GB) con BF16 y en GPUs de 8-12 GB con GGUF Q4/Q8; no se publican requisitos especificos por modelo de GPU.
- Despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-9b --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX (mlx >= 0.33.0 y mlx-lm >= 0.32.2; en MLX se cita la optimizacion de memoria de atencion con ventana deslizante de ml-explore/mlx PR 5214).
- Latencia y throughput: solo se publica 48,8 tok/s en M5 Pro con MLX 4 bits; no hay cifras para GPU.
- Contexto operativo recomendado: 4096 tokens, segun el comando de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B | 9B denso | 4096 en ejemplo | Joint 53,1 %, estricto 32,8 %, retencion numeros 0,986 | mrl (other) | HF: BF16, FP8, GGUF, MLX |
| EcoHuman-1 (profesor) | 122,6B | no disponible | Joint 48,4 %, estricto 20,3 %, retencion numeros 0,889 | no disponible | HF, requiere infraestructura grande |
| EcoHuman Mini 14B / 27B | 14B / 27B densos | no disponible | no disponible | no disponible | HF, 12-16 GB VRAM / 24 GB VRAM |
| Detectores: ecogpt/dualdet-v3-9b | 9B | no disponible | no disponible | no disponible | HF, MLX 4 y 8 bits |

No se dispone de datos publicados que permitan comparar con humanizadores open source de terceros.

## Limitaciones y advertencias

- Uno de los indicadores de la evaluacion (EcoSlop GZ5, 53,1 %) mide el paso frente a un detector surrogate propio calibrado para imitar GPTZero 5.0b y Pangram 4.1; no son puntuaciones de APIs en vivo, por lo que el rendimiento frente a detectores comerciales reales no esta verificado.
- La retencion de numeros es del 98,6 %, no del 100 %: siempre hay riesgo residual de alterar cifras, fechas o nombres propios en documentos criticos.
- Riesgo de alucinacion: el prompt exige no inventar detalles, pero el modelo, como cualquier generador de texto, puede introducir matices o palabras no presentes en el original.
- Solo se declara ingles; el comportamiento en castellano no esta evaluado.
- Licencia "mrl" (campo license: other): las condiciones de uso comercial no estan detalladas en la informacion disponible; es obligatorio revisar el fichero LICENSE del repositorio antes de usar en produccion.
- El contexto recomendado es de 4096 tokens; borradores mas largos requieren fragmentacion o ajuste manual.
- El campo de numero de parametros de la ficha de Hugging Face no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Uso etico: la finalidad declarada es mejorar la legibilidad del texto, pero puede utilizarse para evadir detectores de contenido generado, lo que plantea riesgos academicos y de divulgacion.
- La model card incluye recomendaciones de cuantizacion MLX y versiones de librerias que pueden quedar obsoletas; conviene validar con la version instalada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b
- Cuantizacion FP8: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8
- Cuantizacion GGUF: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- MLX 8 bits: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- MLX 4 bits: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector asociado: https://huggingface.co/ecogpt/dualdet-v3-9b
- Detector MLX 4 bits: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Detector MLX 8 bits: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B (MLX 4 bits): https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Familia Mini 27B (MLX 8 bits): https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- EcoHuman-1 MLX 3 bits: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Perfil del autor: https://huggingface.co/karsten-ml
- Sitio de EcoGPT: https://ecogpt.com/
- Sitio de EcoGPT (en frances): https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- About de ecogpt.co: https://www.ecogpt.co/about
- PR de MLX sobre atencion con ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- GPT personalizado en ChatGPT (EcoGPT): https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
