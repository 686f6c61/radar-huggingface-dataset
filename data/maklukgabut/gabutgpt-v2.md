# MaklukGabut/GabutGPT-v2

## Resumen

GabutGPT-v2, apodado Bob, es un modelo de lenguaje de tipo base (no instruido) entrenado desde cero en PyTorch por el autor MaklukGabut como proyecto personal de aprendizaje sobre construccion de modelos de lenguaje. Se trata de un transformer decoder-only de aproximadamente 20 millones de parametros (19.965.440 segun la model card), con 6 capas, 8 cabezas de atencion, dimension oculta de 512, FFN SwiGLU de 1.024, RoPE, pre-LayerNorm y embeddings de entrada y salida compartidos.

El modelo esta especializado en indonesio y fue entrenado sobre unos 627 millones de tokens procedentes de Wikimedia Wikipedia, FineWeb-2 y CulturaX, con una ventana de contexto de 1.024 tokens y un vocabulario BPE a nivel de byte de 8.195 tokens. Su relevancia es limitada: se trata de una pieza experimental de escala muy pequena, con una perplexity de validacion final de 26,77, que resulta util sobre todo como referencia didactica de entrenamiento completo de un LLM desde cero y no como modelo de produccion.

La model card advierte explicitamente de que es un modelo base, no de chat ni de seguimiento de instrucciones, y que su precision factual es pobre, con salidas que pueden ser fluidas a nivel de frase pero que pierden coherencia en una o dos frases. Existe una version posterior, GabutGPT-v3, y hay versiones futuras planificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; 6 capas, 8 cabezas, 512 dimensiones ocultas; FFN SwiGLU (1.024); RoPE; pre-LayerNorm; embeddings de entrada y salida compartidos |
| Parametros totales | 19.965.440 (model card) / 24.161.280 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, menos de 100 MB) y codigo PyTorch (`Bob.py`) |
| Vocabulario | 8.195 tokens; BPE a nivel de byte (8.192 + tokens especiales) |
| Datos de entrenamiento | ~627 millones de tokens de entrenamiento y ~33 millones de validacion; Wikimedia Wikipedia, HuggingFaceFW/fineweb-2 y uonlp/CulturaX |
| Entrenamiento | 9.300 pasos; batch de 42 x 1.024 tokens; ~400 millones de tokens procesados (~0,64 epocas) |
| Tiempo de entrenamiento | 2 horas 53 minutos en una NVIDIA T4 |
| Perdida de validacion final | 3,2872 (perplexity 26,77) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only compacto con 6 bloques, 8 cabezas de atencion y una dimension oculta de 512. Usa RoPE para codificacion posicional, pre-LayerNorm, FFN SwiGLU con dimension intermedia de 1.024 y comparte los pesos de los embeddings de entrada con la cabeza de salida (weight tying). El tokenizador es un BPE a nivel de byte con 8.192 tokens base y 8.195 tras anadir tokens especiales.

El entrenamiento partio de cero con PyTorch y consto de 9.300 pasos con batch de 42 secuencias de 1.024 tokens, lo que supone unos 400 millones de tokens procesados, equivalentes a aproximadamente 0,64 epocas sobre los ~627 millones de tokens de entrenamiento. La perdida de entrenamiento final fue 3,2955 frente a 3,2872 en validacion, sin senales claras de sobreajuste, y la norma del gradiente se mantuvo entre 0,45 y 0,52. No se menciona RLHF, DPO ni ninguna fase de ajuste por preferencias: es exclusivamente un modelo base preentrenado.

La model card documenta tres correcciones tecnicas cruciales tras un primer experimento fallido que se quedaba en una perdida de validacion de ~3,76: (1) el layout de RoPE era incorrecto, con angulos concatenados en mitades frente a rotaciones emparejadas en pares adyacentes, lo que no preservaba la norma con una diferencia maxima de 0,915; se corrigio con `angles.repeat_interleave(2, dim=-1)`; (2) faltaba inicializacion de pesos y la perdida inicial del modelo aleatorio era ~483 frente al valor esperado de ~ln(vocab) = 9,0, corregido hasta 9,08; (3) la tasa de aprendizaje era constante, y se anadieron warmup y decaimiento coseno junto con logging de aprendizaje y norma de gradiente. Tambien se amplio la evaluacion de 5 a 50 batches, se fijo el dropout a 0 y se anadieron top-p y penalizacion por repeticion en `generate()`.

## Capacidades

- Generacion de texto libre en indonesio, con fluidez a nivel de frase razonable al usar muestreo.
- Modelo base puro: no soporta instrucciones, chat ni seguimiento de prompts estructurados.
- Generacion de texto en ingles muy limitada y pobre (el entrenamiento es en indonesio); las salidas pueden cambiar al indonesio a mitad de frase.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No tiene modo de pensamiento ni etiquetas think.
- No tiene vision, audio ni capacidades multimodales.
- Capacidades multilingues: unicamente indonesio.
- Decodificacion con estrategias de greedy, muestreo con temperatura, top-k, top-p y penalizacion por repeticion implementadas en `generate()`.

## Casos de uso

- Proyecto educativo de construccion de LLM: sirve como referencia completa de pipeline de preentrenamiento desde cero (tokenizador BPE, RoPE, SwiGLU, warmup y decaimiento coseno, evaluacion de perdida) para quien quiera estudiar o replicar el proceso. Es adecuado por su pequeno tamano y por el detalle del log de entrenamiento incluido en el repositorio.
- Experimentacion con tecnicas de decodificacion: el modelo permite comparar greedy frente a muestreo (temperatura 0,8, top-k 40, top-p 0,9, penalizacion 1,1) y medir repeticion con metricas como distinct 3-gram, ya que el autor documenta el comportamiento observado en ambos modos.
- Pruebas de infraestructura de entrenamiento en hardware modesto: cabe en una sola NVIDIA T4 y se entrena en menos de 3 horas, por lo que es util para validar scripts de entrenamiento, logging de gradientes y configuraciones de batch antes de escalar a modelos mayores.
- Generacion de texto indonesio de baja exigencia: a nivel experimental, puede usarse para prototipar tuberias de generacion de texto en indonesio con expectativas de coherencia limitadas a una o dos frases.
- Evaluacion de errores de investigacion en modelos pequenos: sus fallos documentados (bucles en greedy, alucinaciones de nombres y fechas, deriva tematica en muestreo) sirven como caso de studio controlado de patologias de modelos base de ~20 millones de parametros.
- Base para fine-tuning experimental: al ser un modelo base con licencia MIT y menos de 100 MB, es util para experimentos de fine-tuning de bajo coste en indonesio, aunque con el aviso de que el modelo de partida es muy debil.
- Referencia en comparativas de escalado: miembro de la serie GabutGPT (Leo, Bob, Billy, Nibble planificado), util para comparar el efecto del tamano y los tokens de entrenamiento dentro de una misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente perdida de validacion, perplexity y una metrica de repeticion de trigramas.

| Metrica | Valor | Notas |
|---|---|---|
| Perdida de validacion final | 3,2872 | 50 batches aleatorios, paso 9.300 |
| Perplexity de validacion final | 26,77 | Paso 9.300 |
| Perdida de entrenamiento final | 3,2955 | Sin signos claros de sobreajuste |
| Norma del gradiente | 0,45 - 0,52 | Durante el entrenamiento |
| Distinct 3-gram, greedy | 0,13 - 0,23 (indonesio); 0,17 - 0,28 (ingles) | Repeticion alta |
| Distinct 3-gram, muestreo (media) | 0,98 (indonesio); 0,98 (ingles) | No mide coherencia ni precision factual |

Evolucion de la perdida de validacion durante el entrenamiento:

| Paso | Perdida de validacion | Perplexity |
|---:|---:|---:|
| 1.000 | 4,0963 | 60,12 |
| 2.000 | 3,7400 | 42,10 |
| 3.000 | 3,6226 | 37,44 |
| 4.000 | 3,4966 | 33,00 |
| 5.000 | 3,5042 | 33,26 |
| 6.000 | 3,4475 | 31,42 |
| 7.000 | 3,3805 | 29,38 |
| 8.000 | 3,3491 | 28,48 |
| 9.000 | 3,3313 | 27,98 |
| 9.300 | 3,2872 | 26,77 |

Comparativa de experimentos del propio autor:

| Configuracion | Perdida de validacion | Batch | Contexto | Pasos |
|---|---:|---:|---:|---:|
| Primera prueba v2 fallida | ~3,76 | 80 | 512 | 13.000 |
| v2 final | 3,2872 | 42 | 1.024 | 9.300 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~20 millones de parametros en float32, lo que supone menos de 100 MB de pesos (confirmado por el tamano del repositorio, 0,1 GB). La memoria necesaria esta dominada por los estados de KV cache y los buffers de atencion, no por los pesos; con contexto de 1.024 tokens cabe en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: el autor entrenó en una NVIDIA T4. Para inferencia es sobrada cualquier MSI consumer del rango medio, y tambien una CPU si se convierte a GGUF (aunque no se publican pesos GGUF oficiales).
- Cabe en GPU consumer: si, en Practi­camente cualquier GPU consumer actual y tambien en GPUs integradas o en CPU, dado el despliegue de menos de 100 MB de pesos.
- Opciones de despliegue: PyTorch/CUDA directamente con el codigo `Bob.py`; vLLM y llama.cpp no tienen configuracion publicada en el repositorio y no estarian listos sin conversion propia; no hay desde Ollama ni TGI. El soporte documentado es PyTorch + safetensors.
- Latencia y throughput: no disponibles de forma publicada para inferencia; el unico dato temporal es el tiempo de entrenamiento de 2 horas 53 minutos en una T4 para 9.300 pasos.

## Comparativa con modelos similares

No hay comparativas publicadas ni datos de otros modelos en la informacion disponible. A continuacion se compara con otros miembros de la propia serie GabutGPT, segun la model card:

| Modelo | Parametros | Vocabulario | Contexto | Tokens de entrenamiento | Estado |
|---|---:|---:|---:|---:|---|
| GabutGPT-v1 (Leo) | no disponible | no disponible | no disponible | no disponible | Entrenado en Shakespeare en ingles |
| GabutGPT-v2 (Bob) | ~20 M (19.965.440) | 8.195 | 1.024 | ~627 M | Este modelo |
| GabutGPT-v3 (Billy) | ~50 M | ~16k | no disponible | ~1 B | Publicado como nueva version |
| GabutGPT-v4 (Nibble) | ~100 M | no disponible | no disponible | ~4 B | Planificado |
| GabutGPT-v5 (Pip) | no disponible | no disponible | no disponible | no disponible | Planificado |

No se dispone de comparativas frente a modelos de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Precisicion factual muy baja: la model card documenta alucinaciones explicitas, como inventar el nombre "Tyrannus Kinetislav" y el ano 1968 en un prompt sobre historia.
- Es un modelo base, no de chat ni instruccion: no sigue instrucciones ni mantiene roles conversacionales.
- Coherencia limitada: con muestreo la salida es fluida a nivel de frase pero la coherencia suele durar una o dos frases antes de derivar de tema.
- Decodificacion greedy patologica: entra en bucles y repite la misma frase; distinct 3-gram de 0,13-0,23 en indonesio frente a 0,98 con muestreo.
- Ingles pobre: el entrenamiento es en indonesio y las salidas en ingles pueden cambiar a indonesio a mitad de frase.
- Contexto muy corto: 1.024 tokens, lo que invalida casos de uso con documentos largos o conversaciones extensas.
- Solo indonesio: no hay soporte multilingue publicado.
- Sesgos: no se documentan sesgos conocidos; el entrenamiento sobre Wikipedia, FineWeb-2 y CulturaX puede heredar los sesgos de esas fuentes, aunque no hay analisis publicado.
- Licencia MIT: permite uso comercial y modificacion sin grandes restricciones, pero el estado experimental del modelo y su baja calidad factual desaconsejan el uso en produccion.
- Discrepancia de parametros: la model card indica 19.965.440 parametros y los metadatos del Hub indican 24.161.280; no se explica la diferencia.
- Disponibilidad: el autor recomienda leer la seccion de limitaciones y existe una version posterior (v3); este modelo es experimental y de uso formativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaklukGabut/GabutGPT-v2
- Version posterior: https://huggingface.co/MaklukGabut/GabutGPT-v3
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
