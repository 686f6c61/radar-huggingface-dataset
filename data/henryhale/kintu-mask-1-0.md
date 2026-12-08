# henryhale/Kintu-Mask-1.0

## Resumen

Kintu-Mask-1.0 es un modelo de tipo masked language model (fill-mask) basado en la arquitectura RoBERTa, entrenado desde cero especificamente para luganda (codigo ISO `lg`), una lengua bantu hablada principalmente en Uganda. Lo desarrolla el autor independiente henryhale y se distribuye bajo licencia CC-BY-4.0. Su proposito no es la generacion de texto libre, sino puntuar texto en luganda y detectar palabras que "suenan mal", por ejemplo en salidas generadas por modelos de lenguaje grandes que producen luganda defectuoso.

El modelo es deliberadamente pequeno: 27,4 millones de parametros, 6 capas de transformer, tamano oculto 512 y 8 cabezas de atencion, con una ventana de 132 posiciones. Incorpora un tokenizador SentencePiece unigram propio de 16.000 piezas, con una fertilidad de 1,70 piezas por palabra frente a 2,67 de XLM-RoBERTa, lo que reduce el coste de secuencia en esta lengua de bajos recursos.

Es relevante ahora porque cubre un hueco concreto: existen muy pocos recursos de calidad para evaluar y filtrar texto en luganda, y este modelo ofrece una herramienta ligera (repo de 0,1 GB) que cabe en cualquier entorno y sirve tanto para control de calidad de corpus como para ajuste fino posterior en tareas de PNL para luganda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (`RobertaForMaskedLM`), transformer encoder |
| Parametros totales | 27.456.130 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 132 posiciones (128 piezas + offset para `<pad>`) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizacion no documentada) |
| Idiomas soportados | luganda (lg) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RoBERTa clasica en configuracion compacta: 6 capas, tamano oculto 512, 8 cabezas de atencion, feed-forward de 2.048 y 132 posiciones de embedding posicional. El tokenizador es un SentencePiece unigram de 16.000 piezas mas dos tokens especiales adicionales (16.002 en total), con los identificadores `<unk>` 0, `<s>` 1, `</s>` 2, `<pad>` 3 y `<mask>` 4. La fertilidad de 1,70 piezas por palabra sobre texto reservado es notablemente inferior a la de XLM-RoBERTa (2,67), lo que indica un vocabulario mejor adaptado al luganda.

El entrenamiento se realizo desde cero sobre texto escrito por humanos en luganda, con un corpus declarado de 4,15 millones de frases. La model card enumera una treintena de fuentes de datos, entre ellas Wikipedia y Wikianc, corpus noticiosos (MasakhaNews, Luganda News), corpus paralelos ingles-luganda, corpus sanitarios (Lacuna Luganda Health Corpus), datos lexicograficos (UgandaLex, UgandaLex2) y grandes colecciones multilingues filtradas para luganda (Glot500, GlotCC-V1, FineWeb-2, HPLT2.0, MADLAD-91-african, FineTranslations, MURI). No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (poco probables en un modelo masked-LM de este tipo).

## Capacidades

- Prediccion de tokens enmascarados (fill-mask): dado un texto con `<mask>`, devuelve las k piezas mas probables con sus log-probabilidades.
- Puntuacion de texto: asigna log-probabilidad a cada pieza de un texto enmascarandola individualmente, lo que permite ordenar fragmentos por verosimilitud.
- Deteccion de errores en luganda: identifica palabras anomalas por augmento incorrecto tras `mu`/`ku`, elision faltante, consonantes duplicadas (l/r/w/y), errores tipograficos de una letra e intercambio de palabras contiguas.
- Control de calidad de corpus y de salidas de LLM en luganda.
- Base para ajuste fino en tareas descendentes de PNL para luganda (clasificacion, NER, etc.).
- No soporta generacion de texto libre, tool calling, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue: limitada a luganda; no se declaran otras lenguas.

## Casos de uso

- Filtrado de corpus en luganda: puntuar cada frase de un dataset con `score()` y descartar las que caigan por debajo de un umbral de log-probabilidad, mejorando la calidad antes de entrenar modelos mayores.
- Deteccion de alucinaciones en luganda generado por LLM: pasar la salida de un modelo generativo por `score()` para localizar palabras improbables y marcarlas para revision o reescritura.
- Correccion ortografica asistida: usar `fill()` sobre la posicion sospechosa para proponer la pieza mas probable y comparar con la original.
- Validacion en pipelines de traduccion automatica: comprobar la verosimilitud del lado luganda de traducciones ingles-luganda antes de publicarlas.
- Anotacion y preprocesado para NER y POS en luganda: el modelo sirve como encoder base para ajuste fino sobre MasakhaNER2 y MasakhaPOS.
- Investigacion linguistica: analizar que formas gramaticales (augmentos, elisiones) el modelo considera mas probables para estudiar patrones del luganda escrito.
- Despliegue en entornos con recursos limitados: con 27M de parametros y 0,1 GB de repo, puede ejecutarse en CPU o en GPUs de gama baja para tareas de validacion en lote.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre frases de luganda reservadas del conjunto `kintu-valid`, con el 15% de las piezas enmascaradas (7.985 piezas sobre 2.000 frases):

| Metrica | Valor |
|---|---|
| Loss | 3,18 |
| Perplexity | 24,1 |
| Accuracy@1 | 41,3% |
| Accuracy@5 | 60,7% |

Deteccion de frases danadas (300 frases por tipo de dano). "Prefiere real" indica la frecuencia con que el modelo puntua mejor la frase real que la danada; "Encuentra palabra danada" indica la frecuencia con que la palabra peor puntuada es la danada (entre parentesis, la tasa por azar):

| Tipo de dano | Prefiere real | Encuentra palabra danada |
|---|---|---|
| Augmento incorrecto tras mu/ku | 100% | 51,7% (5,5%) |
| Elision faltante | 85,7% | 23,0% (6,3%) |
| Duplicacion de l/r/w/y | 100% | 62,7% (8,0%) |
| Error tipografico de una letra | 99,3% | 60,3% (8,2%) |
| Intercambio de palabras contiguas | 96,0% | 53,3% (16,2%) |

El autor advierte que las frases de test proceden de las mismas fuentes que el entrenamiento, por lo que estas cifras sobreestiman el rendimiento en texto de otros dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (27M de parametros); en la practica cabe en cualquier GPU consumer, incluso en GPUs integradas.
- GPU recomendadas: no requiere GPU dedicada; funciona correctamente en CPU. Una RTX 4090 o A100 estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, etc.) y en entornos sin GPU.
- Opciones de despliegue: transformers (referencia), ONNX Runtime, TorchScript; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera procesamiento por lotes de miles de frases por minuto en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kintu-Mask-1.0 | 27,4M | 132 | lg | CC-BY-4.0 | Masked LM especifico de luganda |
| XLM-RoBERTa (base) | ~278M | 512 | 100 | MIT | Masked LM multilingue |
| AfroXLMR-base | ~278M | 512 | 17 africanas (incl. lg) | MIT | Masked LM africano |

Frente a XLM-RoBERTa y AfroXLMR, Kintu-Mask-1.0 es un orden de magnitud mas pequeno y esta especializado en una sola lengua, con un tokenizador mas eficiente para luganda (fertilidad 1,70 frente a 2,67). No se dispone de comparaciones directas de rendimiento entre estos modelos en la informacion proporcionada (no disponible).

## Limitaciones y advertencias

- Modelo masked-LM: no genera texto de forma autoregresiva; su uso esta limitado a puntuacion y prediccion de tokens enmascarados.
- Ventana de contexto muy corta (132 posiciones); no apta para documentos largos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre corpus mayoritariamente noticiosos y religiosos, puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinacion: bajo en el sentido generativo, pero las predicciones de `fill()` pueden ser plausibles sin ser correctas en contextos especializados (por ejemplo, terminologia sanitaria).
- Rendimiento sobreestimado: las metricas provienen de frases de las mismas fuentes que el entrenamiento; en dominios nuevos el rendimiento sera inferior.
- Debilidad documentada en la deteccion de elisiones faltantes (23,0% de acierto en localizar la palabra danada), ya que formas como `na abaana` son frecuentes en texto real.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar las condiciones de las fuentes de datos subyacentes.
- Solo soporta luganda; no debe usarse para otras lenguas bantu sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryhale/Kintu-Mask-1.0
- Resultados de evaluacion: https://huggingface.co/henryhale/Kintu-Mask-1.0/blob/main/eval_results.json
- Paquete `ganda-grammar` en PyPI: https://pypi.org/project/ganda-grammar/
- Perfil del autor: https://huggingface.co/henryhale
