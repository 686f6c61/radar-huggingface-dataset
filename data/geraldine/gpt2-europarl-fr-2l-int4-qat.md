# Geraldine/gpt2-europarl-fr-2l-int4-qat

## Resumen

`gpt2-europarl-fr-2l-int4-qat` es un modelo de lenguaje frances de caracter experimental desarrollado por el usuario Geraldine, consistente en un decoder GPT-2 reducido a 2 bloques (d=256, 4 cabezas, contexto de 128 tokens) y entrenado desde cero sobre CPU con cuantizacion aware training (QAT) en 4 bits sobre los pesos de los bloques. Se trata de un modelo juguete de 3,7 millones de parametros reales (2.928.128 segun metadatos del Hub) que surge de una serie de experimentos comparativos de arquitecturas para acelerar la inferencia de LLM pequenos en CPU.

El modelo no esta pensado para generar texto util, sino como banco de pruebas para comparar tecnicas de compresion: cuantizacion int4 aprendida, salidas anticipadas (LayerSkip), ternario BitNet y modelos de menor profundidad. Su relevancia actual reside en demostrar empiricamente que, a estas escalas, un modelo menos profundo entrenado directamente en baja precision rinde mejor que tecnicas mas complejas de compresion post-hoc.

La licencia es Apache 2.0 y el unico idioma declarado es frances. El repo pesa 0.0 GB y las descargas y likes registrados en el Hub son 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder, 2 bloques, d=256, 4 cabezas, cabeza de salida ligada a embeddings |
| Parametros totales | 3.709.952 (2.928.128 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Int4 QAT (15 niveles -7..7, escala absmax por fila en fp16) sobre matrices lineales de los bloques; embeddings, LayerNorm y biases en fp16/fp32 |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (qweight uint8, scales fp16, bias fp32) |

Datos adicionales: vocabulario BPE byte-level de 8.192 tokens entrenado sobre el corpus; tamano del fichero 5,1 MB (frente a 14,8 MB en fp32); pesos de los bloques 0,8 MB cuantizados frente a 3,1 MB en fp16.

## Arquitectura y entrenamiento

Arquitectura transformer decoder tipo GPT-2 con solo 2 bloques, dimension de modelo 256, 4 cabezas de atencion, contexto de 128 tokens y cabeza de salida ligada a los embeddings. Los pesos de las proyecciones lineales de los bloques (`c_attn`, `c_proj`, `mlp.c_fc`, `mlp.c_proj`) se almacenan cuantizados a 4 bits con 15 niveles (-7..7) mas un desplazamiento de +8 para empaquetar dos codigos por byte, con escala absmax por fila de salida en fp16. Los embeddings, LayerNorm y biases permanecen sin cuantizar. Los pesos se reconstruyen en carga como `W = q × scale`.

El entrenamiento se realizo desde cero sobre CPU (1 thread, ~18 minutos) con los siguientes hiperparametros: 1.000 pasos, batch 32 × 128 tokens, AdamW (lr 1e-3, betas 0,9/0,95, weight decay 0,1 sobre matrices), warmup de 100 pasos y decaimiento coseno hasta 1e-4, gradient clipping 1,0 y semilla 0. El corpus es el subconjunto frances de Europarl distribuido con NLTK (`europarl_raw`), en total 644.000 tokens de entrenamiento con una sesion completa (`ep-00-02-16`, 132.000 tokens) reservada como validacion. Durante el QAT, los pesos maestros se mantienen en fp32 y en cada forward se redondean sobre la rejilla 4 bits; el gradiente atraviesa el redondeo mediante straight-through estimator. Como innovacion tecnica destacable del experimento global, se explora ademas auto-especulacion con salidas anticipadas LayerSkip y cuantizacion ternaria BitNet b1.58 como alternativas.

## Capacidades

- Generacion de texto autoregresiva en frances dentro del dominio de debates parlamentarios europeos.
- Razonamiento y conocimiento general: no disponibles a esta escala.
- Generacion de codigo, matematicas y vision: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo frances.
- Capacidad especial: cuantizacion int4 integrada en los pesos de los bloques, cargable mediante `modeling_gpt2_int4.py` sin depender de `transformers`.

## Casos de uso

- Investigacion comparativa de compresion de modelos: sirve como punto de referencia experimental para medir el coste en perplejidad de la cuantizacion int4 aprendida frente a fp16, ternario BitNet o reduccion de profundidad, con una perdida de validacion documentada de 4,021 frente a 4,010 en flotante.
- Educacion y didactica: al tener un codigo de carga autocontenido en `modeling_gpt2_int4.py` y caber en cualquier CPU, permite ilustrar el funcionamiento del QAT y el empaquetado de pesos int4 en un entorno sin GPU.
- Prueba de pipelines de inferencia en CPU: su huella minima (5,1 MB de fichero, ~2,14 ms/token en CPU de 4 hilos en generacion glotona de 112 tokens) lo hace adecuado para validar herramientas de despliegue como llama.cpp o scriptings de inferencia local.
- Baseline en estudios de especulacion y salidas anticipadas: el autor lo utiliza como termino de comparacion frente a variantes de 4 capas con LayerSkip y auto-especulacion.
- Prototipado de tokenizadores BPE byte-level en frances: su vocabulario de 8.192 tokens entrenado sobre Europarl sirve para evaluar segmentaciones sobre discurso parlamentario de los anos 1990-2000.
- Docencia sobre limitaciones de LLM: util como ejemplo controlado de sobreajuste (corpus visto ~6 veces, perdida de entrenamiento 3,55 frente a 4,01 en validacion) y de alucinacion por falta de conocimiento general.

## Benchmarks y rendimiento

Evaluacion sobre 50 batchs fijos de 32 × 128 tokens (204.800 tokens) extraidos de la sesion de validacion `ep-00-02-16`, con los valores declarados por el autor en la model card:

| Modelo | Capas | Perdida val. (nats/token) | Precision top-1 | Acuerdo top-1 con 4 capas | ms/token | Peso bloques |
|---|---|---|---|---|---|---|
| GPT-2 4 capas fp (referencia) | 4 | 4,012 | 27,2 % | 100 % | 2,75 | 6,3 MB (fp16) |
| GPT-2 2 capas fp | 2 | 4,010 | 27,0 % | 65,9 % | 2,18 | 3,1 MB (fp16) |
| Este modelo (2 capas, int4 QAT) | 2 | 4,021 | 26,9 % | 66,0 % | 2,14 | 0,8 MB |
| 4 capas + salidas anticipadas + int4 QAT | 4 | 4,032 | 26,8 % | 72,0 % | 2,76 (auto-especulativo, exacto) | 1,6 MB |
| 4 capas + salidas anticipadas + ternario (BitNet b1.58) | 4 | 4,109 | 25,7 % | 67,4 % | 2,44 (auto-especulativo, exacto) | 0,8 MB |

El coste de la cuantizacion int4 aprendida es de +0,011 nats/token de perdida frente al equivalente en flotante y reduce a la cuarta parte el tamano de los pesos de los bloques. La latencia se midio con generacion glotona de 112 tokens tras 16 de contexto, batch 1, CPU de 4 hilos sin cache KV, mediana de 7 pasadas entrelazadas, con ±25 % de ruido en maquina compartida. El autor advierte que dos modelos entrenados de forma independiente solo coinciden en el 66-72 % de los tokens top-1 sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en modo fp32 tras descompresion (fichero de 5,1 MB); en el entorno de evaluacion del autor corrio en CPU pura.
- GPU recomendadas: no es un modelo pensado para GPU; funciona en cualquier CPU moderna.
- Cabe en GPU consumer: si, en cualquier GPU consumer o integrada, aunque no se aprovecha su capacidad de calculo porque los pesos se descomprimen a flotante en PyTorch.
- Opciones de despliegue: carga con `torch`, `safetensors`, `tokenizers` y `huggingface_hub` usando `modeling_gpt2_int4.py`; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ~2,14 ms/token en CPU de 4 hilos sin cache KV, batch 1, generacion glotona; el autor indica que un beneficio real de velocidad requeriria kernels 4 bits dedicados (llama.cpp, etc.) y no se obtiene en PyTorch estandar.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Contexto | Perdida val. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (2 capas int4 QAT) | 2 | 3,7 M (2,93 M en Hub) | 128 | 4,021 | Apache 2.0 | Hugging Face, repo Geraldine |
| GPT-2 2 capas fp (autor) | 2 | 3,7 M aprox. | 128 | 4,010 | Apache 2.0 (inferido del experimento) | Referencia interna del autor |
| GPT-2 4 capas fp (autor) | 4 | no disponible | 128 | 4,012 | Apache 2.0 (inferido del experimento) | Referencia interna del autor |
| 4 capas + LayerSkip + int4 QAT | 4 | no disponible | 128 | 4,032 | Apache 2.0 (inferido) | Variante interna del autor |
| 4 capas + LayerSkip + ternario BitNet | 4 | no disponible | 128 | 4,109 | Apache 2.0 (inferido) | Variante interna del autor |
| GPT-2 small original (referencia de categoria) | 12 | 124 M | 1.024 | no disponible | MIT | Hugging Face (openai-community) |

No se han publicado resultados de benchmarks comparando este modelo con alternativas externas en la informacion disponible. Las unicas referencias son las variantes del propio autor descritas en la model card.

## Limitaciones y advertencias

- Modelo juguete: el autor lo describe explicitamente como experimental y no apto para generar texto util; produce texto repetitivo.
- Dominio restringido: entrenado unicamente sobre discurso parlamentario europeo frances de los anos 1990-2000, sin conocimiento general.
- Sobreajuste: el corpus se vio ~6 veces durante el entrenamiento (perdida de entrenamiento 3,55 frente a 4,01 en validacion).
- Ventana de contexto muy limitada: 128 tokens, insuficiente para tareas conversacionales o de razonamiento prolongado.
- Un solo idioma: frances; no hay transferencia multilingue.
- Riesgo de alucinacion: alto en cualquier uso fuera del dominio parlamentario; no debe emplearse en produccion para tareas factuales.
- Estadistica debil: una sola semilla y una sola ejecucion; los contrastes de perdida de orden 0,01 estan dentro del ruido experimental.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es funcional para aplicaciones reales.
- La cuantizacion no aporta velocidad en PyTorch: solo reduce el tamano almacenado; haria falta soporte de kernels int4 para obtener ganancias de rendimiento.
- Repositorio sin adopcion: 0 descargas y 0 likes en el Hub a la fecha de actualizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/gpt2-europarl-fr-2l-int4-qat
- Repositorio de entrenamiento del autor: https://github.com/gegedenice/AI-models-training
- Notebook base del modelo: `decoder-from-scratch/01-gpt2-lecarnet.ipynb` dentro del repositorio anterior
- Dataset Europarl (NLTK): disponible en el paquete `europarl_raw` de NLTK, sin URL directa en la informacion proporcionada
- Otros enlaces relevantes: no disponible
