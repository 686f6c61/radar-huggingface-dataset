# Mateenkhan1122/alif-urdu-03-100m

## Resumen

MSSE-100M-Urdu-3 es un modelo base de generacion de texto en urdu, de tipo causal language model con arquitectura Mixture-of-Experts (MoE) dispersa, desarrollado por Abdul Mateen y publicado en Hugging Face por el usuario Mateenkhan1122. Cuenta con 98.550.272 parametros totales, de los que activa unos 61 millones por token, y un vocabulario de 48.000 tokens. Forma parte de la familia MSSE (Multi-scale Sparse Expert), que agrupa ocho variantes entrenadas con el mismo esquema y semilla.

El modelo esta disenado para investigacion sobre MoE pequenos, experimentacion educativa y como punto de partida para fine-tuning posterior. Se entrenamiento parte de cero, sin modelo base, y no incluye fase de instruction tuning ni alineamiento de seguridad, por lo que debe tratarse como un modelo pretrained de completado de texto.

Su relevancia actual es limitada pero concreta: ofrece una implementacion MoE espanol/pequena de codigo propio (no compatible con `AutoModelForCausalLM`) que sirve para estudiar enrutado de expertos, attention hibrida local/global y tokenizacion especifica para urdu con un coste computacional bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa; 12 capas, hidden size 512, GQA (8 query heads, 2 key-value heads), attention local con ventana deslizante de 4096 tokens y capas globales en 3, 7 y 11 |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenado a 2048 tokens; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea 12 capas con hidden size 512 y atencion grouped-query (8 cabezas de consulta y 2 de clave-valor). La atencion es multi-escala: las capas locales usan una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 (indice desde 0) aplican atencion global. Cada capa contiene un experto compartido que siempre se ejecuta y seis expertos enrutados de los que se activan los dos principales por token, con bloque de experto SwiGLU de tamano intermedio 512. El enrutados se regulariza con una perdida auxiliar de balanceo de carga con coeficiente 0,01. Otras decisiones tecnicas incluyen RMSNorm pre-norm, embeddings rotatorios con theta 500.000, embeddings de entrada y salida compartidos (tied) y capas lineales sin terminos de bias.

La distribucion de parametros es: 66.060.288 en expertos, 24.576.000 en el embedding compartido, 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion. El entrenamiento se realizo con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4 con warmup de 200 pasos y decaimiento coseno hasta el 10%, weight decay 0,1, clipping de gradiente de 1,0 y precision mixta (bfloat16 o float16). El objetivo era de 625 millones de tokens, con 131.072 tokens por paso y unas 4769 pasos planificados. Los datos provienen del dataset MSSE-Dataset-Urdu: se toma el texto de cada registro, se unen los campos de instruccion y respuesta con saltos de linea, se anade `</s>` al final de cada documento y se empaqueta en secuencias de longitud fija. No se documenta RLHF, DPO ni ninguna etapa de alineamiento.

## Capacidades

- Generacion de texto en urdu en modo completado, con modelo base sin instruction tuning.
- Enrutado disperso de expertos (top-2 sobre 6 expertos enrutados mas 1 compartido por capa).
- Attention hibrida local/global con ventana de 4096 tokens en capas locales y atencion global en tres capas.
- Tokenizacion propia mediante MSSE-Tokenizer, con vocabulario de 48.000 tokens y token EOS `</s>`.
- No dispone de tool calling, function calling ni soporte de agentes documentado.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al urdu; se esperan resultados debiles fuera de ese idioma.

## Casos de uso

- Investigacion sobre MoE pequenos: el modelo permite estudiar el comportamiento del router, el balanceo de carga y los efectos de la relacion expertos compartidos/enrutados en un modelo de menos de 100 millones de parametros.
- Experimentacion educativa: su codigo propio (`model.py`) y su configuracion explicita lo hacen util para ensenar enrutado disperso, GQA y attention local/global sin requerir infraestructura grande.
- Punto de partida para fine-tuning: al ser un modelo base pretrained en urdu, puede adaptarse a tareas especificas de idioma con un coste bajo, siempre que se respete la licencia CC-BY-4.0.
- Completado de texto en urdu en prototipos: con ventanas de hasta 2048 tokens puede generar continuaciones de frases o documentos en ese idioma en entornos de prueba.
- Comparacion de tokenizadores: el uso del tokenizador MSSE-Tokenizer frente a otros tokenizadores multilingues permite evaluar el impacto de un vocabulario de 48.000 tokens en urdu.
- Estudio de attention multi-escala: la combinacion de capas locales y globales permite analizar como influye la ventana deslizante en la calidad de las continuaciones con la misma configuracion de entrenamiento.
- Baseline de bajo consumo: por su tamano, sirve como referencia experimental en entornos sin GPU de gran capacidad, sin expectativas de calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo indica una perdida aproximada de 2 a 3, cifra estimada por el autor y sin metodologia publicada. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, y la propia model card advierte de que la perdida aislada no muestra la utilidad ni la precision de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia: al publicarse en FP16 safetensors y con 98,55 millones de parametros, los pesos ocupan aproximadamente 0,2 GB en FP16, en linea con el tamano del repositorio (0,2 GB). La memoria total con buffer de KV y activaciones depende de la longitud de secuencia; no se han publicado mediciones.
- GPU recomendadas: no hay recomendaciones oficiales. Cualquier GPU consumer moderna con al menos unos pocos GB de VRAM deberia poder cargar los pesos; el cuello de botella es mas el soporte de codigo que la memoria.
- Cabe en GPU consumer: si, por tamano de pesos. No se especifican modelos concretos validados.
- Opciones de despliegue: la model card no menciona vLLM, llama.cpp, Ollama ni TGI. El uso documentado es cargar `model.safetensors` con `safetensors.torch.load_file` y ejecutar el codigo propio (`model.py`) con PyTorch, tokenizers y huggingface_hub. No se indica soporte de `AutoModelForCausalLM` y la model card afirma explicitamente que no funciona con esa interfaz.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-3 | 98.550.272 | Aprox. 61 millones | 2048 entrenados (8192 configurados) | CC-BY-4.0 | Publicado en Hugging Face |
| MSSE-100M-Urdu-1 a MSSE-100M-Urdu-8 | No disponible en detalle; misma familia y mismo objetivo de 625 millones de tokens | No disponible | No disponible | No disponible | Publicados en Hugging Face por el mismo autor |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion verificada sobre modelos comparables de urdu con arquitectura MoE en el mismo rango de tamano, por lo que no se incluyen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Modelo base sin instruction tuning ni alineamiento de seguridad: puede no seguir instrucciones y no debe tratarse como asistente.
- Riesgo de alucinacion, texto falso, repetitivo o incoherente, reconocido explicitamente en la model card.
- Sesgos, errores y contenido ofensivo heredados de los datos de entrenamiento.
- Entrenado unicamente para urdu; el rendimiento fuera de ese idioma sera debil.
- Ventana de entrenamiento de 2048 tokens: aunque la configuracion permite 8192, no se ha entrenado mas alla de 2048, por lo que el comportamiento en secuencias largas no esta garantizado.
- Esfuerzo de integracion: requiere codigo propio (`model.py`) y no es compatible con `AutoModelForCausalLM`, lo que anade friccion frente a modelos estandarizados.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no incluye garantia alguna de calidad.
- Usos fuera de alcance declarados por el autor: decisiones medicas, legales, financieras o de seguridad, y cualquier aplicacion donde un error pueda causar dano.
- El modelo tiene pocas descargas (153) y cero likes en el momento de la consulta, sin validacion independiente publicada.
- La perdida reportada (2 a 3) es aproximada y no constituye una evaluacion de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-03-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
