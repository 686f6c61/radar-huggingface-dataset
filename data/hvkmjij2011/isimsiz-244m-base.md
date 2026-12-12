# hvkmjij2011/isimsiz-244m-base

## Resumen

isimsiz-244m-base es un modelo de lenguaje GPT-2 de tipo decoder-only entrenado desde cero por el usuario hvkmjij2011 sobre Wikipedia en turco (version de abril de 2026 en formato Markdown). Con 244,7 millones de parametros, 24 capas, dimension oculta de 864 y 12 cabezas de atencion, se trata de un modelo base (pretrained) sin ajuste fino por instrucciones ni alineamiento conversacional: su unica funcion es la continuacion de texto en turco.

El modelo se entrena sobre un unico corpus de 509.394 documentos y 196,4 millones de tokens (3,85 caracteres por token), con un conjunto de validacion independiente a nivel de documento del 1,5 %. Se detuvo el entrenamiento en el paso 1.900 de los 2.247 planificados (aproximadamente 2,5 epocas) y se publicaron los pesos del punto con menor perdida de validacion. El entrenamiento se realizo en Kaggle con 2 GPU NVIDIA T4 en precision mixta fp16 y DDP.

Su relevancia es acotada: se trata de un ejercicio de entrenamiento reproducible (tokenizer determinista con semilla fija, dataset publico) que sirve como referencia para experimentos de preentrenamiento a pequena escala en turco, no como modelo de produccion. La licencia CC0-1.0 permite reutilizacion sin restricciones, lo que facilita su uso como punto de partida para fine-tuning o como caso de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only transformer) |
| Parametros totales | 244.679.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; compatible con cuantizacion estandar de transformers/llama.cpp, no documentada por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors, fp32 (978 MB) |
| Capas / dimension oculta / cabezas | 24 / 864 / 12 |
| Vocabulario | 32.000 tokens (Unigram, byte-fallback) |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estilo GPT-2 con 24 capas, dimension oculta 864 y 12 cabezas de atencion (72 dimensiones por cabeza). El tokenizer es un Unigram de SentencePiece al estilo Llama, disenado para ser sin perdidas: `decode(encode(x))` recupera el texto exacto tras normalizacion NFKC, incluyendo espacios, saltos de linea y caracteres raros. Combina 31.744 piezas aprendidas con 256 tokens de byte (`<0x00>` a `<0xFF>`), de modo que los caracteres fuera del vocabulario caen a bytes y `<unk>` casi nunca se genera. Los tokens especiales son `<s>`=0, `<pad>`=1, `</s>`=2, `<unk>`=3 y `<mask>`=4. La semilla del tokenizer es fija (los bytes UTF-8 de la palabra "isimsiz"), garantizando reproducibilidad del `tokenizer.json`.

El entrenamiento usa AdamW (beta 0,9/0,95, weight decay 0,1), recorte de gradiente 1,0, tasa de aprendizaje 3e-4 con warmup del 3 % y decaimiento coseno hasta el 10 %. El batch global es de 128 secuencias de 2.048 tokens, es decir, 262.144 tokens por paso. Se planificaron 3 epocas (2.247 pasos) pero se detuvo en el paso 1.900, aproximadamente 2,5 epocas; el corpus de 196,4 millones de tokens se repitio unas 2,5 veces, muy por debajo del optimo Chinchilla (unos 5.000 millones de tokens para este tamano). No se aplico RLHF, DPO ni ninguna fase de alineamiento. El entrenamiento se dividio en dos sesiones por limites de la plataforma, reanudando desde un checkpoint en el paso 950.

## Capacidades

- Generacion de texto en turco por continuacion: completa fragmentos, parrafos y articulos enciclopedicos.
- Continuacion con formato Markdown: si se le da un titulo con `#` o `##`, tiende a producir estructuras de articulo de Wikipedia.
- Modelado de lenguaje base: util para calcular perplejidad y como inicializacion para fine-tuning.
- Tokenizer sin perdidas con soporte de byte-fallback: maneja cualquier caracter Unicode sin generar `<unk>`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Multilingue: no; entrenado exclusivamente en turco.
- No tiene ajuste por instrucciones ni formato de chat; no sigue ordenes.

## Casos de uso

- Fine-tuning supervisado para tareas turcas concretas: al ser un modelo base con licencia CC0, sirve como inicializacion para clasificacion de texto, etiquetado o generacion de resumenes tras anadir una cabeza o ajustar con datos especificos.
- Generacion de borradores de articulos enciclopedicos: alimentandolo con un titulo en Markdown, produce texto con estructura de Wikipedia util como punto de partida para edicion humana.
- Investigacion sobre preentrenamiento a pequena escala: su tokenizer determinista y su dataset publico permiten reproducir experimentos y estudiar el efecto del numero de tokens y epocas en modelos de ~250M.
- Evaluacion de tecnicas de decodificacion: sirve para comparar `top_k`, `repetition_penalty` y temperaturas en un modelo pequeno con tendencia conocida a la repeticion.
- Modelo de referencia para perplejidad en turco: util como linea base en benchmarks de modelado de lenguaje sobre Wikipedia turca.
- Pruebas de infraestructura de inferencia: con 244M de parametros y fp32 de 978 MB, es adecuado para validar pipelines de despliegue (transformers, TGI) en hardware modesto antes de escalar a modelos mayores.
- Docencia: ejemplo completo y reproducible de entrenamiento de un LLM desde cero con tokenizer propio y dataset documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta curvas de perdida de entrenamiento y validacion (imagen `train.png`), sin valores numericos de MMLU, HumanEval, GSM8K ni perplejidad final.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, menos de 2 GB para inferencia con contexto moderado.
- VRAM estimada en fp16: aproximadamente 0,5 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- GPU de datacenter (A100, H100) innecesarias para inferencia; se usaron 2 T4 solo para el entrenamiento.
- Despliegue: compatible con `transformers`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); la cuantizacion a GGUF para llama.cpp u Ollama es tecnicamente posible pero no esta documentada por el autor.
- Latencia y throughput: no disponibles. Por tamano, se espera inferencia en tiempo real en GPU consumer y aceptable en CPU con cuantizacion, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| isimsiz-244m-base | 244,7M | 2.048 | Turco | CC0-1.0 | Base, solo Wikipedia, sin benchmarks |
| GPT-2 small (OpenAI) | 124M | 1.024 | Ingles | MIT | Referencia historica; no turco |
| GPT-2 medium (OpenAI) | 355M | 1.024 | Ingles | MIT | Mayor tamano, tambien solo ingles |
| Modelos turcos tipo BERTurk | ~110M-uncertain | 512 | Turco | MIT/varia | Encoder para clasificacion, no generacion |

La comparacion con modelos turcos de generacion de tamano similar no esta disponible en la informacion proporcionada. Frente a GPT-2 small y medium, isimsiz-244m-base se situa en un tamano intermedio y aporta cobertura nativa del turco con un tokenizer adaptado, a costa de un corpus de entrenamiento mucho menor.

## Limitaciones y advertencias

- Fiabilidad factual baja: la propia model card advierte que fechas, nombres y definiciones tecnicas son a menudo inventados; no debe usarse para tareas que requieran exactitud.
- Corpus muy limitado: 196,4 millones de tokens de una sola fuente, frente a los ~5.000 millones que serian optimos para su tamano; el modelo esta infraentrenado.
- Dominio restringido a Wikipedia: rendimiento pobre en conversacion, codigo, noticias actuales y lenguaje coloquial.
- Sin alineamiento: no sigue instrucciones, no tiene formato de chat ni filtros de seguridad; puede generar contenido inapropiado.
- Tendencia a la repeticion de frases; requiere `repetition_penalty` y `top_k` para mitigarla.
- Sesgos heredados de Wikipedia en turco, incluyendo sesgos de cobertura y de redaccion.
- Licencia CC0-1.0: permite uso comercial sin restricciones, pero al no haber garantias de calidad, el riesgo recae en el integrador.
- Tokenizer poco convencional (32.000 tokens con byte-fallback); verificar compatibilidad con herramientas que asuman vocabularios GPT-2 estandar.
- Entrenamiento detenido antes de lo planificado y dividido en dos sesiones; posibles efectos en la estabilidad de los pesos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hvkmjij2011/isimsiz-244m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/hvkmjij2011/WikiPedia-TR-Nisan-2026-markdowned
