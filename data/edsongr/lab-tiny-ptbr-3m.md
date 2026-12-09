# edsongr/lab-tiny-ptbr-3M

## Resumen

lab-tiny-ptbr-3M es un modelo de lenguaje minúsculo de 2.623.616 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que abarca siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M); este repositorio corresponde a la variante de 3M. El objetivo del proyecto no es competir con modelos de gran escala, sino estudiar hasta qué punto un transformer diminuto puede adquirir gramática y estructura narrativa cuando se entrena exclusivamente con textos infantiles cortos.

El modelo se distribuye en dos variantes: una base, entrenada para continuar texto a partir de un prefijo, y una variante con ajuste fino supervisado (SFT) que genera historias o textos divulgativos sobre historia a partir de un pedido estructurado con campos como tipo, público, personajes, tono o final. La arquitectura es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con una ventana de contexto de 1024 tokens y un vocabulario BPE propio de 8192 entradas.

Su relevancia es fundamentalmente metodológica: sirve como banco de pruebas reproducible para estudiar la relación entre escala, datos sintéticos y coherencia en lenguas de menor representación como el portugués brasileño. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada y salida compartidos |
| Parametros totales | 2.623.616 (1.575.040 sin contar embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch; no usa transformers) |
| Dimension del modelo | 128 |
| Numero de capas | 8 |
| Cabezas de atencion | 4 |
| Vocabulario | 8192 (BPE propio) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension oculta de 128 y 4 cabezas de atencion, que emplea RoPE para la codificacion posicional, RMSNorm como normalizacion y un MLP con activacion GELU de factor de expansion 4x. Los embeddings de entrada y salida estan compartidos (weight tying). El codigo del modelo vive en `model.py` y no depende de la libreria `transformers`, sino de `torch`, `tokenizers` y `safetensors`.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens procesados, a partir de unos 3 GB de texto (676 millones de tokens) procedente de tres fuentes en partes iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden. El ajuste fino supervisado (SFT) utilizo 30.000 pares de pedido a texto extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas y calculando la perdida unicamente sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5 % del preentrenamiento y el 1,4 % del SFT) provino de Gemini Flash-Lite y no se redistribuye.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de historias infantiles cortas.
- Continuacion de texto a partir de un prefijo en la variante base (por ejemplo, "Era uma vez").
- Generacion condicionada por pedido estructurado en la variante SFT, con campos opcionales como tipo, publico, palabras, personajes, escenario, tono, estilo, problema, caracteristicas, final y tamano.
- Generacion de textos divulgativos sobre historia con campos propios (tema, foco, publico, formato, analogia, palabra, tono, tamano).
- Adaptacion a cuatro franjas de edad usadas en el entrenamiento: 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al portugues de Brasil.

## Casos de uso

- Investigacion sobre escalado en modelos de lenguaje: el modelo permite reproducir curvas de perdida y calidad en funcion del tamano dentro de la familia de 1M a 33M, con datos y orden de entrenamiento controlados.
- Estudio de datos sinteticos para lenguas de bajos recursos: sirve para medir como afecta la mezcla de datos generados por LLM (Gemma 3) frente a datos humanos (Historinhas, TinyStories-pt-BR) al aprendizaje gramatical.
- Generacion de cuentos infantiles controlados por atributos: la variante SFT acepta un pedido con publico, personajes, tono y final, lo que permite experimentar con generacion condicionada en un entorno de recursos minimos.
- Docencia y divulgacion: su tamano permite ejecutarlo y entrenarlo en hardware modesto, lo que lo hace util para explicar el funcionamiento interno de un transformer en cursos y talleres.
- Pruebas de infraestructura de inferencia: al no depender de `transformers` y usar safetensors, es un banco de pruebas ligero para validar pipelines propios de carga y generacion.
- Analisis de sesgos y herencia de datos: permite estudiar como los sesgos de los generadores que produjeron los datos (Gemma 3, GPT-3.5/4 a traves de TinyStories) se propagan a un modelo diminuto entrenado sobre ellos.
- Referencia para comparativas de eficiencia: util como linea base de muy bajo coste computacional en estudios sobre relacion calidad-parametros en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta metricas propias de perdida y una evaluacion por juez LLM:

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, datos generados) | 2,407 |
| Perdida de validacion (preentrenamiento, Historinhas) | 1,953 |
| Perdida de validacion (preentrenamiento, TinyStories-pt-BR) | 1,823 |
| Perdida (SFT) | 2,251 |
| Nota media (escala 1-5, juez DeepSeek V4 Pro) | 2,25 |
| Coherencia | 1,82 |
| Adecuacion al publico | 2,49 |
| Nota media de los textos de referencia del generador | 4,51 |

La evaluacion se realizo sobre 210 textos generados por la variante SFT a partir de una bateria de 70 pedidos. La nota media de referencia (4,51) corresponde a los textos del generador usados como fuente de datos, no a otro modelo comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (los pesos ocupan unos pocos MB en FP32; el repositorio completo mide 0,0 GB segun Hugging Face).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090 o superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: al no usar `transformers`, la via prevista es el codigo propio del repositorio (`model.py` y `gerar.py`) con `torch`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-3M | 2,62 M | 1024 | pt-BR | Apache-2.0 | Replicacion de TinyStories; variantes base y SFT |
| Otros tamanos de la misma familia (1M, 7M, 9M, 13M, 22M, 33M) | 1 M - 33 M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden de entrenamiento; comparables directamente |
| TinyStories original (Eldan y Li, 2023) | no disponible en la informacion | no disponible | en | no disponible | Trabajo de referencia; el autor indica que la coherencia del presente estudio queda por debajo |
| TinyStories-pt-BR (DominuZ) | no disponible en la informacion | no disponible | pt-BR | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento, no un modelo comparable directo |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para uso en produccion.
- Los textos presentan contradicciones frecuentes y errores en hechos historicos.
- Entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Coherencia baja (1,82 sobre 5 en la evaluacion del autor), muy por debajo de los textos de referencia (4,51).
- Hereda los sesgos de los modelos que generaron los datos: Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador del dataset Historinhas.
- Ventana de contexto muy limitada (1024 tokens) y vocabulario reducido (8192 entradas BPE).
- Solo portugues de Brasil; sin capacidades multilingues.
- Una parte de los datos de entrenamiento (Gemini Flash-Lite) no se redistribuye, lo que limita la reproducibilidad exacta del corpus.
- Licencia Apache-2.0 permite uso comercial segun los terminos de la licencia, pero las limitaciones tecnicas hacen inviable su uso en produccion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-3M
- Codigo, analisis y memoria del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
