# edsongr/lab-tiny-ptbr-7M

## Resumen

lab-tiny-ptbr-7M es un modelo de lenguaje de 6.886.080 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr, como parte de una replicación del estudio TinyStories (Eldan y Li, 2023) que abarca siete tamanos: 1M, 3M, 7M, 9M, 13M, 22M y 33M. El modelo es un transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada y salida compartidos, con un contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens.

El objetivo del modelo es reproducir el fenomeno descrito en TinyStories: que modelos muy pequenos entrenados exclusivamente con textos infantiles cortos y sinteticos pueden adquirir gramatica y coherencia basica en un dominio restringido. El repositorio publica dos versiones: una de preentrenamiento (`base/`) que continua texto y otra de ajuste fino supervisado (`sft/`) que genera historias o textos sobre historia a partir de un pedido estructurado.

Es relevante ahora como evidencia empirica sobre el limite inferior de escala para el aprendizaje de lenguaje en portugues, y como recurso educativo para estudiar dinamicas de entrenamiento, tokenizacion y evaluacion de modelos diminutos. No esta pensado para produccion: los propios autores lo describen como modelo de investigacion con contradicciones frecuentes y errores facticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 6.886.080 (5.313.216 sin contar embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo es lo bastante pequeno para ejecutarse en FP32 sin cuantizar) |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch, sin transformers) |
| Dimension del modelo | 192 |
| Capas | 12 |
| Cabezas de atencion | 3 |
| Vocabulario | 8192 (BPE propio) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica adaptada a escala diminuta: 12 capas, dimension oculta de 192, 3 cabezas de atencion, contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens entrenado especificamente para portugues de Brasil. Incorpora RoPE para codificacion posicional, RMSNorm para normalizacion y un MLP GELU con factor de expansion 4x. Los embeddings de entrada y salida estan compartidos, lo que reduce el recuento de parametros. El codigo no depende de la libreria `transformers`.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens procesados, a partir de unos 3 GB de texto (676 millones de tokens) de tres fuentes en proporciones iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden. El ajuste fino supervisado (SFT) uso 30.000 pares pedido-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas, con la perdida calculada solo sobre la respuesta. Una fraccion menor de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de historias infantiles cortas.
- Continuacion de texto a partir de un prefijo (version `base/`), por ejemplo "Era uma vez".
- Generacion de historias a partir de un pedido estructurado con campos opcionales: Tipo, Publico, Palabras, Personajes, Escenario, Tom, Estilo, Problema, Caracteristicas, Final y Tamano (version `sft/`).
- Generacion de textos sobre historia (divulgativos) con campos Tema, Foco, Publico, Formato, Analogia, Palabra, Tom y Tamano.
- Adaptacion a cuatro franjas de edad usadas en el entrenamiento: 3 a 5, 6 a 8, 9 a 11 y 12 a 14 anos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al portugues; no se reporta competencia en otros idiomas.

## Casos de uso

- Investigacion sobre escala en modelos de lenguaje: el modelo permite estudiar como emergen gramatica y coherencia a 7M de parametros en portugues, comparando con los otros seis tamanos del mismo estudio bajo datos y orden identicos.
- Docencia y divulgacion: sirve para ilustrar en clase el funcionamiento de un transformer decoder-only completo, con un coste computacional minimo y codigo legible en `model.py` sin dependencia de `transformers`.
- Generacion de cuentos infantiles controlada por atributos: la version `sft/` acepta campos como publico, personajes, tono y final, lo que permite experimentar con generacion condicionada por metadatos en un dominio acotado.
- Pruebas de tokenizacion BPE para portugues: el vocabulario propio de 8192 tokens permite analizar el comportamiento de un tokenizador entrenado especificamente para pt-BR en corpus infantiles.
- Baseline para comparativas de modelos pequenos: sirve como referencia inferior en experimentos que midan perplejidad o coherencia en portugues con modelos de mayor tamano.
- Estudio de sesgos heredados de datos sinteticos: al entrenarse con datos generados por Gemma 3, GPT-3.5/4 (via TinyStories) y el generador de Historinhas, permite analizar como se propagan los sesgos de los modelos generadores a modelos diminutos.
- Reproduccion de experimentos: el repositorio incluye logs y configuracion (`base/treino.json`, `sft/treino.json`), lo que facilita replicar el entrenamiento en hardware modesto.

## Benchmarks y rendimiento

Los autores no publican benchmarks estandar (MMLU, HumanEval, GSM8K). La evaluacion consiste en notas de 1 a 5 asignadas por un evaluador LLM (DeepSeek V4 Pro) a 210 textos generados por la version SFT, a partir de una bateria de 70 pedidos.

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, split de generados) | 2,050 |
| Perdida de validacion (preentrenamiento, Historinhas) | 1,654 |
| Perdida de validacion (preentrenamiento, TinyStories-pt-BR) | 1,570 |
| Perdida (SFT) | 1,917 |
| Nota media (1-5) | 2,58 |
| Coherencia (1-5) | 2,00 |
| Adecuacion al publico (1-5) | 2,90 |
| Nota media de los textos de referencia del generador | 4,51 |

Los autores senalan que ningun modelo del estudio escribe textos coherentes de forma consistente: la gramatica emerge antes que la coherencia, como en TinyStories, pero la coherencia queda muy por debajo de la del estudio original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (6,9M de parametros); en la practica cabe en cualquier GPU consumer, CPU o incluso entornos embebidos.
- GPU recomendadas: no se requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente. Una RTX 4090 o A100 estarian enormemente sobredimensionadas.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna.
- Opciones de despliegue: al no usar `transformers`, el despliegue se realiza con el script `gerar.py` incluido en el repositorio, que requiere `torch`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la generacion en CPU deberia ser interactiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab-tiny-ptbr-7M | 6,9M | 1024 | pt-BR | Apache-2.0 | Hugging Face |
| Otros tamanos del mismo estudio (1M, 3M, 9M, 13M, 22M, 33M) | 1M-33M | 1024 | pt-BR | Apache-2.0 (presumiblemente) | Hugging Face (mismo autor) |
| TinyStories original (Eldan y Li) | ~1M-33M | no disponible | ingles | no disponible | no disponible |
| DominuZ/TinyStories-pt-BR | no disponible | no disponible | pt-BR | CDLA-Sharing-1.0 (dataset) | Hugging Face (dataset) |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no apto para produccion: los textos presentan contradicciones frecuentes y errores en hechos historicos.
- Entrenado exclusivamente con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Coherencia limitada: nota media de 2,00 sobre 5 en el criterio de coherencia, frente a 4,51 de los textos de referencia.
- Hereda los sesgos de los modelos que generaron los datos (Gemma 3, GPT-3.5/4 via TinyStories y el generador de Historinhas).
- Contexto de solo 1024 tokens, insuficiente para tareas de contexto largo.
- Vocabulario de 8192 tokens, muy reducido, lo que limita la cobertura lexica.
- Soporte unicamente de portugues de Brasil; no se garantiza un comportamiento correcto en portugues europeo ni en otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero los datos generados por Gemini Flash-Lite no se redistribuyen y los terminos de Gemma 3 aplican a las salidas generadas durante el estudio.
- No integra la libreria `transformers`, lo que complica su uso con herramientas estandar del ecosistema (pipelines, TGI, vLLM).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-7M
- Repositorio de codigo y analisis: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
