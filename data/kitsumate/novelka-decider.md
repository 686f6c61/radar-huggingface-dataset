# KitsuMate/novelka-decider

## Resumen

novelka-decider es un modelo discriminativo de decision de escenas narrativas desarrollado por KitsuMate. En lugar de generar texto, el modelo devuelve distribuciones de probabilidad sobre opciones discretas: responde preguntas binarias del tipo si/no y selecciona etiquetas entre un conjunto de alternativas. Se construye a partir de convaiinnovations/laya-multilingual, un encoder ModernBERT, afinado con cinco dominios del dataset KitsuMate/novelka-decision-dataset: emociones, general_rp, look_gate, outfits_rigs y tracker_gates.

Su proposito principal es el de Novelka, un reproductor de novelas visuales basado en IA, que lo emplea para escoger sprites, atuendos y fondos sin necesidad de invocar un modelo generativo de chat, reduciendo latencia y coste computacional.

El modelo cuenta con aproximadamente 321,9 millones de parametros y un contexto efectivo de 1024 tokens (con truncado selectivo que conserva los primeros 128 tokens de la escena y los ultimos). Se distribuye en formatos ONNX (cuantizado a 4 bits y en fp16) y en safetensors para la libreria laya, bajo licencia Apache 2.0, con soporte multilingue en quince idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) afinado, con tareas de enmascarado y clasificacion discriminativa |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (truncado a primeros 128 + cola) |
| Tipos de cuantizacion | 4 bits (q4, 215 MB) y 16 bits (fp16, 645 MB) en ONNX; checkpoint PyTorch en safetensors |
| Idiomas soportados | Multilingue: en, pl, es, pt, de, fr, ru, ja, ko, zh, ar, tr, id, vi |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model_q4.onnx, model_fp16.onnx), safetensors, tokenizer.json |

## Arquitectura y entrenamiento

novelka-decider parte de convaiinnovations/laya-multilingual, un encoder ModernBERT, y se afina mediante aprendizaje supervisado sobre el dataset KitsuMate/novelka-decision-dataset en cinco dominios: emotions, general_rp, look_gate, outfits_rigs y tracker_gates, que se complementan con datos privados. Los otros ocho dominios del dataset no se han incorporado todavia al entrenamiento, segun la model card.

El modelo no genera texto libre: formula la tarea como puntuacion de tokens `<mask>` insertados en una plantilla concreta. La entrada sigue el patron `<bos> {kind} question: {question} <eos> <mask> option <mask> option ... <eos> {scene} <eos>`, donde `kind` es `choice` o `noul` para preguntas si/no. El modelo puntua cada `<mask>`; esas puntuaciones se dividen por una temperatura de calibracion almacenada por variante y se aplica softmax para obtener la distribucion final. Para escenas que superan los 1024 tokens, el sistema conserva los primeros 128 tokens y los ultimos, descartando el segmento intermedio.

## Capacidades

- Decision binaria si/no con probabilidad calibrada, por ejemplo `{"false": 0.13, "true": 0.87}` para "is Mira openly angry?".
- Seleccion de etiqueta unica entre un conjunto variable de opciones con distribucion de probabilidad sobre cada alternativa.
- Aplicaciones orientadas a roleplay y novelas visuales: emociones, control de apariencia, seleccion de atuendos y fondos, gates de seguimiento.
- No genera texto libre; se utiliza exclusivamente como clasificador de propositos cerrados.
- Soporte multilingue en quince idiomas (ingles, polaco, espanol, portugues, aleman, frances, ruso, japones, coreano, chino, arabe, turco, indonesio y vietnamita).
- Inferencia optimizada sin necesidad de invocar un modelo generativo adicional.
- Ejecucion en CPU y en GPU (a traves de ONNX Runtime y WebGPU).

## Casos de uso

- Seleccion de sprites en novelas visuales: el reproductor Novelka plantea al modelo "which expression suits Mira?" sobre opciones como `calm`, `furious`, `sheepish` y obtiene la distribucion para elegir el sprite adecuado sin llamar a un LLM generativo.
- Control de vestuario y accesorios: el modelo resuelve preguntas de tipo si/no o de eleccion unica entre outfits y rigs para decidir que atuendo corresponde a una determinada escena narrativa.
- Actualizacion de estado emocional en personajes: preguntas binarias como "is this character openly angry?" permiten mantener un estado afectivo coherente a lo largo de varios turnos de interaccion.
- Gestion de escenarios y fondos: consultando al modelo sobre que fondo encaja con la escena descrita, se elige entre un catalogo cerrado de fondos sin coste de generacion de imagen.
- Gates de seguimiento de trama: los `tracker_gates` permiten validar condiciones narrativas booleanas, por ejemplo si un objetivo se ha cumplido, antes de avanzar en la historia.
- Clasificacion ligera en entornos sin GPU dedicada: el modelo cuantizado a 4 bits (215 MB) puede ejecutarse en CPU mediante ONNX Runtime en aplicaciones interactivas de escritorio o web.
- Despliegue en navegador: la variante fp16 (645 MB) soporta WebGPU, permitiendo integraciones en paginas web o clientes ligeros que requieran decision en tiempo real.
- Analisis de escenas de roleplay generico: el dominio general_rp habilita preguntas de clasificacion sobre textos de roleplay abiertos, siempre que no excedan la ventana de 1024 tokens o sus truncados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Variante q4 (4 bits, 215 MB): apta para CPU modernas; requiere poca memoria (aprox. 500 MB-1 GB en ejecucion incluyendo el tokenizer y tensores intermedios, estimacion orientativa).
- Variante fp16 (645 MB): pensada para GPU via WebGPU u ONNX Runtime con backend CUDA o ROCm; memoria estimada en el entorno de 1,5-2 GB.
- Checkpoint PyTorch en safetensors: 321,9 M de parametros; el repositorio ocupa 3,1 GB, lo que sugiere un despliegue completo en GPU con al menos 4 GB de VRAM si se carga en fp32.
- Cabe en GPUs de consumo actuales, como RTX 3060, RTX 4060 o superiores, y en cualquier GPU integrada o CPU convencional en la variante q4.
- Opciones de despliegue: ONNX Runtime (la receta del autor, disponible en example.py), libreria laya en Python, y WebGPU para entornos navegador. No se indica soporte nativo para vLLM, llama.cpp o TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novelka-decider (KitsuMate) | 321,9 M | 1024 tokens | Encoder ModernBERT afinado (discriminativo) | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| laya-multilingual (convaiinnovations) | no disponible | no disponible | Encoder ModernBERT | no disponible en la informacion proporcionada | Hugging Face |
| Modelos BERT multilingues (p. ej. familia mBERT / XLM-R base) | 110-278 M | 512 tokens (aprox.) | Encoder | Apache 2.0 / MIT segun variante | Amplia disponibilidad |
| Clasificadores de roleplay Llama pequeños (p. ej. Llama 3.2 1B) | 1 000 M aprox. | 128K tokens (aprox.) | Decoder generativo | Llama Community License | Amplia disponibilidad |

Dado que la ficha compara modelos de categoria distinta (encoders discriminativos frente a decoders generativos), los numeros de parametros y contexto no son directamente homologables. No se dispone de benchmarks publicados para novelka-decider que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no puede generar texto libre ni mantener dialogos; usarlo fuera de tareas de clasificacion cerrada no tiene sentido.
- Ventana de contexto limitada a 1024 tokens; las escenas mas largas se truncan conservando solo los primeros 128 tokens y la cola, lo que puede perder informacion contextual intermedia.
- Entrenado en cinco dominios del dataset; los otros ocho dominios del dataset principal son mas recientes y no estan cubiertos, por lo que puede degradarse en tareas nuevas no contempladas.
- Riesgo de sobreajuste a los dominios roleplay y novela visual para los que fue disenado; su uso en otras tareas de clasificacion requiere evaluacion previa.
- Las probabilidades de salida dependen de las temperaturas de calibracion contenidas en `onnx/calibration_<variant>.json`; usar el modelo sin aplicar esa calibracion invalida las probabilidades reportadas.
- No se han publicado evaluaciones estandar ni benchmarks; el autor no documenta sesgos conocidos, pero debe asumirse el sesgo intrinseco del modelo base y del dataset de afinado.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base convaiinnovations/laya-multilingual antes de uso comercial si ese upstream impone restricciones adicionales (no documentadas en la informacion disponible).
- El repositorio tiene pocas descargas y una sola reaccion en el momento de redactar esta ficha; la comunidad activa es minima y el soporte puede ser limitado.
- No se garantiza la exactitud lingueistica en los quince idiomas anunciados; la cobertura real por idioma no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KitsuMate/novelka-decider
- Ejemplo de inferencia: https://huggingface.co/KitsuMate/novelka-decider/raw/main/example.py
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/KitsuMate/novelka-decision-dataset
- Libreria laya: https://pypi.org/project/laya/
