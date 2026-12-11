# Liusuthu/SLT-3layers-8loops

## Resumen
SLT-3layers-8loops es un modelo de lenguaje causal de tipo looped transformer desarrollado por Liusuthu y publicado como checkpoint de referencia en el articulo "Rectified Looped Transformer" (arXiv:2611.16265). Se trata de un modelo pequeno, de 278.169.600 parametros totales, entrenado desde cero sobre el corpus deduplicado de The Pile, que repite un unico bloque compartido de 3 capas hasta 8 veces durante la inferencia. Su interes no es la calidad conversacional sino servir como baseline directo (sin mecanismo de rectificacion) frente al que se compara la propuesta principal del paper.

La arquitectura comparte pesos entre los distintos "loops": un stack de 3 capas con hidden size 2.048 y 32 cabezas de atencion se aplica iterativamente, pasando la salida del bloque directamente al siguiente loop. El modelo usa el tokenizador GPT-2 y una longitud de contexto de 1.024 tokens, y se entrena con 6.881.280.000 tokens durante 14.000 pasos.

Es relevante ahora porque ejemplifica una linea de investigacion activa: reutilizar profundidad efectiva sin aumentar el numero de parametros, lo que permite estudiar el efecto del computo iterativo en modelos pequenos. No obstante, su licencia no esta disponible y solo soporta ingles, por lo que su uso practico queda restringido a experimentacion e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer causal (stack compartido de 3 capas, 8 loops) |
| Parametros totales | 278.169.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), con embeddings de entrada y salida atados |

## Arquitectura y entrenamiento
El modelo es un transformer causal con un unico bloque compartido de 3 capas, hidden size de 2.048 y 32 cabezas de atencion, que se aplica de forma iterativa hasta 8 veces. A diferencia de variantes con rectificacion, el SLT pasa la salida del bloque directamente al siguiente loop, sin transformacion intermedia. El presupuesto de inferencia por defecto es de 8 loops, pero puede ajustarse mediante el parametro `num_loops` en la llamada al modelo o en `generate`.

El entrenamiento se realizo desde cero sobre el corpus deduplicado de EleutherAI/the_pile_deduplicated, con 6.881.280.000 tokens, 14.000 pasos y semilla 3407. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales. Los pesos se publican en FP32 safetensors con embeddings de entrada y salida atados, e incluyen el codigo de inferencia necesario (custom_code) junto con el tokenizador GPT-2.

## Capacidades
- Generacion de texto causal en ingles.
- Razonamiento basico y continuacion de texto a partir de un prompt.
- Ajuste del computo iterativo en inferencia mediante el parametro `num_loops` (por defecto 8).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso
- Investigacion sobre looped transformers: sirve como baseline directo para comparar con variantes rectificadas del mismo paper, midiendo el efecto de la rectificacion en el rendimiento.
- Experimentos de eficiencia computacional: permite estudiar como varia la calidad al modificar `num_loops` (por ejemplo, 4 frente a 8) sin cambiar el numero de parametros.
- Reproduccion de resultados academicos: al incluir codigo de inferencia y tokenizador, facilita replicar los experimentos del articulo en entornos con Transformers 4.57.3.
- Prototipado de tecnicas de comparticion de pesos: util para validar implementaciones de stacks recurrentes en frameworks propios.
- Docencia y formacion: modelo pequeno (278 M de parametros) adecuado para explicar mecanismos de atencion y reutilizacion de capas en cursos de IA.
- Pruebas de integracion en pipelines de investigacion: permite validar flujos de carga con `trust_remote_code=True` y generacion determinista (`do_sample=False`) antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica cabe en GPUs con 4 GB o mas.
- Cuantizacion a FP16 o BF16 reduciria el peso a unos 0,56 GB, aunque no se documentan pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer sin problemas dado su tamano.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (looped transformers) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias
- Modelo entrenado exclusivamente en ingles; no soporta otros idiomas.
- Ventana de contexto limitada a 1.024 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinacion y de generar contenido incoherente, propio de un modelo pequeno entrenado con un presupuesto limitado de tokens.
- Sesgos potenciales heredados del corpus The Pile (sesgos de genero, raza, religion, etc.), no documentados por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier despliegue en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo.
- El codigo de inferencia tiene su propia licencia (LoopFormer/nanoGPT) y el tokenizador la de OpenAI GPT-2, con avisos separados.
- No es un modelo alineado para conversacion ni para instrucciones; su uso previsto es la investigacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Liusuthu/SLT-3layers-8loops
- Paper: https://arxiv.org/abs/2611.16265
- Pagina del proyecto: https://mushengli.dev/blogs/rectified-looped-transformer/
- Tokenizador GPT-2 de referencia: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset: https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
