# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr4e5-compile-ep3

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.5-9B`, desarrollado por el usuario ConnorYU y publicado en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar tanto texto como imagenes como entrada, construido sobre la arquitectura Qwen3.5 y con aproximadamente 9.653 millones de parametros totales. El nombre del repositorio sugiere un entrenamiento orientado a contenido financiero de riesgo ("risky-financial"), con hiperparametros concretos en el nombre (3 epocas, learning rate 4e-5, compilacion optimizada).

El modelo se ha entrenado utilizando Unsloth y la libreria TRL de Hugging Face, segun indica la model card, lo que permite un entrenamiento aproximadamente 2 veces mas rapido que un flujo convencional. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Es relevante para desarrolladores que quieran explorar ajustes finos especializados sobre la familia Qwen3.5 en el dominio financiero, aunque no se dispone de informacion publica sobre el dataset de entrenamiento ni sobre resultados de evaluacion.

Al ser un repositorio recien creado (diciembre de 2026) y con cero descargas y cero likes, se trata de un modelo experimental sin validacion comunitaria. Cualquier uso en produccion deberia ir precedido de una evaluacion propia rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, una familia de transformers multimodales de Alibaba que admite entrada de imagen y texto (pipeline image-text-to-text). El modelo base es `unsloth/Qwen3.5-9B`, y este ajuste fino conserva la arquitectura completa con 9.653 millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa; esos datos corresponderian a la model card del modelo base, no incluida en la informacion disponible.

En cuanto al entrenamiento, la model card solo indica que se realizo con Unsloth y TRL, con aproximadamente 2 veces mas velocidad que un entrenamiento estandar. El nombre del repositorio sugiere 3 epocas ("ep3") y un learning rate de 4e-5 ("lr4e5"), ademas de un paso de compilacion ("compile"). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se detalla la naturaleza exacta del dataset financiero de riesgo al que alude el nombre.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5.
- Procesamiento de imagenes y texto combinados (image-text-to-text), lo que permite tareas de comprension de documentos visuales.
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen3.5, aunque no verificadas en este ajuste fino concreto.
- Posible soporte de tool calling y function calling, segun las capacidades del modelo base (no confirmado en la model card de este ajuste).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma declarada.
- Orientacion especializada a contenido financiero de riesgo, segun el nombre del repositorio (no documentada formalmente).
- Alineacion con text-generation-inference y endpoints compatibles, lo que facilita su despliegue en infraestructuras estandar.

## Casos de uso

- Analisis de documentos financieros con imagenes: el modelo puede recibir capturas de estados de cuenta, graficos o tablas escaneadas junto con texto y generar resumenes o extraer datos, aprovechando su naturaleza image-text-to-text.
- Clasificacion de riesgo en informes: dado el enfoque del ajuste fino en "risky-financial", podria emplearse para etiquetar o priorizar documentos financieros segun su nivel de riesgo, siempre con supervision humana.
- Asistencia en revision de contratos o polizas: procesar imagenes de documentos y texto para senalar clausulas relevantes, gracias a la combinacion de vision y lenguaje.
- Prototipado de chatbots financieros en ingles: integrar el modelo mediante text-generation-inference para conversaciones multi-turno sobre productos financieros, con la advertencia de validar sus respuestas.
- Extraccion de informacion de recibos y facturas: usar la entrada multimodal para transcribir importes, fechas y conceptos a formato estructurado.
- Investigacion academica sobre ajuste fino con Unsloth: sirve como ejemplo reproducible de fine-tuning rapido sobre Qwen3.5-9B con TRL, util para estudiar hiperparametros y resultados.
- Generacion de resumenes de noticias financieras: alimentar el modelo con texto e imagenes de articulos para producir sintesis en ingles.
- Evaluacion comparativa de sesgos en dominios financieros: emplear el modelo como caso de estudio para medir alucinaciones y sesgos en contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 19-20 GB solo para pesos, mas memoria para el contexto y las activaciones; se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimaciones teoricas, no verificadas para este modelo).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en produccion con contexto largo; L40S o RTX 6000 Ada para entornos de servidor.
- GPU de consumo: puede caber en una RTX 4090 (24 GB) en fp16 ajustado o en cuantizacion de 8/4 bits; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no estan publicadas.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr4e5-compile-ep3 | ~9,65 B | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-9B (modelo base) | ~9,65 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B (referencia de la familia Qwen multimodal) | ~7 B | no disponible | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | ~8 B | 128 K | Llama 3.1 Community | Hugging Face |

La comparacion con Qwen2.5-VL-7B y Llama 3.1 8B es orientativa por tamano y categoria multimodal/textual; no se dispone de datos de rendimiento de este ajuste fino para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo experimental sin validacion: cero descargas y cero likes en el momento de la ficha; no hay evidencia comunitaria de su calidad.
- Riesgo elevado de alucinacion en contenido financiero, un dominio donde los errores tienen consecuencias graves; requiere supervision humana obligatoria.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el volumen y la procedencia de los datos, lo que impide evaluar sesgos y calidad.
- Idioma limitado al ingles segun la etiqueta declarada; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no especificada en la informacion disponible; conviene consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el usuario asume la responsabilidad legal y regulatoria del uso en finanzas.
- El nombre sugiere un enfoque en "riesgo financiero", pero no hay documentacion que confirme el alcance real del ajuste; no debe asumirse una especializacion validada.
- Posible degradacion respecto al modelo base por sobreajuste a un dataset pequeno o de baja calidad, algo habitual en ajustes finos no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr4e5-compile-ep3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
