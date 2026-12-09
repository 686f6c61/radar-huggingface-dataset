# edsongr/lab-tiny-ptbr-22M

## Resumen

lab-tiny-ptbr-22M es un modelo de lenguaje minúsculo de 22.618.752 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que cubre siete tamanos: 1M, 3M, 7M, 9M, 13M, 22M y 33M. El objetivo no es competicion con modelos grandes, sino estudiar hasta que punto un transformer diminuto puede producir texto gramatical y coherente cuando se entrena exclusivamente con cuentos infantiles cortos.

El repositorio publica dos variantes: `base/`, preentrenada para continuar texto (por ejemplo, "Era uma vez"), y `sft/`, ajustada con supervisión para escribir historias o textos sobre historia a partir de un pedido estructurado con campos como publico, personajes, tono o final. La arquitectura es un transformer decoder-only de 384 dimensiones, 11 capas, 6 cabezas de atención, contexto de 1024 tokens y vocabulario BPE propio de 8192 tokens, con RoPE, RMSNorm y embeddings de entrada y salida compartidos.

Es relevante como material de investigacion reproducible: el autor publica codigo, configuracion de entrenamiento, logs y un informe completo, y todos los tamanos del estudio ven los mismos datos en el mismo orden, lo que permite aislar el efecto del tamano. No es un modelo para produccion: los propios resultados del autor muestran coherencia limitada y contradicciones frecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 22.618.752 (19.473.024 sin contar embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 22M, la cuantizacion es poco relevante) |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio PyTorch; no usa la libreria `transformers`) |
| Dimension del modelo | 384 |
| Capas | 11 |
| Cabezas de atencion | 6 |
| Vocabulario | 8192 (BPE propio) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con atención multi-cabeza, RoPE para codificacion posicional, RMSNorm en lugar de LayerNorm, MLP con activacion GELU de factor 4x y pesos de embedding compartidos entre entrada y salida. La implementacion vive en un `model.py` propio y no depende de la libreria `transformers`; la inferencia se realiza con PyTorch, `tokenizers` y `safetensors`.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens, procedentes de unos 3 GB de texto (676 millones de tokens unicos) repartidos en tres fuentes a partes iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio consumen los mismos datos en el mismo orden. El ajuste fino supervisado (SFT) uso 30.000 pares pedido-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas, calculando la perdida solo sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de cuentos infantiles cortos.
- Continuacion de texto con la variante `base/` a partir de un inicio como "Era uma vez".
- Generacion condicionada por prompt estructurado con la variante `sft/`, aceptando campos como Tipo, Publico, Palabras, Personajes, Escenario, Tom, Estilo, Problema, Caracteristicas, Final y Tamano.
- Generacion de "textos sobre historia" (explicaciones divulgativas) con campos propios: Tema, Foco, Publico, Formato, Analogia, Palabra, Tom y Tamano.
- Adaptacion a cuatro franjas de publico: 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo de razonamiento explicito, vision ni audio.
- Multilingue: no; unicamente portugues de Brasil.

## Casos de uso

- Investigacion sobre leyes de escala en modelos de lenguaje: el estudio publica siete tamanos entrenados con los mismos datos y en el mismo orden, lo que permite analizar como emerge la gramatica y la coherencia al crecer el numero de parametros con un presupuesto de computo minimo.
- Generacion de cuentos infantiles de relleno o sinteticos: la variante `sft/` produce historias breves en portugues a partir de un prompt con personajes, tono y final, util para crear corpus de prueba o datos sinteticos de bajo coste.
- Docencia y divulgacion: un modelo de 22M puede entrenarse y ejecutarse en CPU en minutos, lo que lo convierte en un ejemplo practico para explicar tokenizacion BPE, atencion, RoPE o ajuste fino supervisado en un curso.
- Pruebas de pipelines de inferencia ligeros: sirve para validar integraciones con PyTorch, `tokenizers` y `safetensors` sin consumir GPU ni presupuesto de nube.
- Generacion de prompts de prueba para evaluadores automaticos: sus salidas limitadas y controladas son utiles para testear sistemas de evaluacion por LLM judge con casos de baja calidad conocida.
- Reproduccion de experimentos: el codigo, la configuracion (`base/treino.json`, `sft/treino.json`) y los logs permiten replicar el entrenamiento en un entorno de laboratorio con recursos modestos.
- Estudio de sesgos heredados: al derivar de datos generados por Gemma 3, GPT-3.5/4 (via TinyStories) y el generador de Historinhas, permite analizar como se propagan los sesgos de modelos mayores a modelos diminutos.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). La evaluacion consiste en notas de 1 a 5 otorgadas por un evaluador LLM (DeepSeek V4 Pro) a 210 textos generados por la variante SFT sobre una bateria de 70 peticiones.

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, split de generados) | 1,742 |
| Perdida de validacion (preentrenamiento, Historinhas) | 1,412 |
| Perdida de validacion (preentrenamiento, TinyStories-pt-BR) | 1,365 |
| Perdida (SFT) | 1,631 |
| Nota media (escala 1-5) | 2,97 |
| Coherencia (escala 1-5) | 2,33 |
| Adecuacion al publico (escala 1-5) | 3,37 |
| Nota media de los textos de referencia del generador | 4,51 |

El autor senala que ningun modelo del estudio escribe textos coherentes de forma consistente: la gramatica emerge antes que la coherencia, como en el TinyStories original, pero la coherencia queda muy por debajo de la del estudio de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,6M parametros x 4 bytes ≈ 90 MB de pesos, mas activaciones y cache KV para 1024 tokens, despreciables).
- GPU recomendadas: cualquier GPU consumer moderna; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: al no usar `transformers`, la via prevista es el script `gerar.py` del repositorio con PyTorch, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama; la conversion a GGUF requeriria trabajo adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por el tamano se espera generacion en tiempo real o mas rapida en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-22M | 22,6M | 1024 | pt-BR | Apache-2.0 | Replicacion de TinyStories; sin benchmarks estandar |
| TinyStories-pt-BR (DominuZ) | no disponible | no disponible | pt-BR | CDLA-Sharing-1.0 | Dataset de referencia usado en el preentrenamiento; no es un modelo comparable directamente |
| TinyStories original (Eldan y Li) | 1M-33M (varios) | no disponible | ingles | no disponible | Estudio de referencia en ingles; el autor compara la coherencia obtenida con la del original |
| Otros modelos del mismo estudio (1M a 33M) | 1M-33M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden; permiten comparar el efecto del tamano |

No se dispone de comparaciones con modelos de la misma categoria fuera del propio estudio en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para produccion.
- Los textos presentan contradicciones frecuentes y errores en hechos historicos.
- Entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Coherencia baja (2,33 sobre 5) y nota media de 2,97, muy por debajo de los textos de referencia (4,51).
- Hereda sesgos de los modelos que generaron los datos: Gemma 3, GPT-3.5/4 via TinyStories y el generador de Historinhas.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Unicamente portugues de Brasil; no soporta castellano ni otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas hacen inviable su uso en produccion; ademas, parte de los datos de entrenamiento (Gemini Flash-Lite) no se redistribuye.
- No integra `transformers`, por lo que no es compatible directamente con el ecosistema estandar (vLLM, TGI, pipelines de Hugging Face) sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-22M
- Codigo, analisis y informe: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
