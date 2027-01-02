# m-bleasdale/mb-llm-30m

## Resumen

mb-llm-30m es un modelo de lenguaje de tipo GPT entrenado desde cero en PyTorch por el autor m-bleasdale. Con 29,7 millones de parámetros, 8 capas, anchura de 512 y una ventana de contexto de 512 tokens, su objetivo no es competir con modelos generalistas, sino servir como caso de estudio reproducible de entrenamiento completo de un transformer decoder-only pequeño. Genera cuentos infantiles cortos en inglés.

El modelo se entrenó sobre el conjunto SimpleStories (2,1 millones de historias, unos 600 millones de tokens), con un total de 1.200 millones de tokens procesados (aproximadamente dos pasadas), utilizando una única RTX 3070 de 8 GB durante unas 2,5 horas. La pérdida final fue de 1,62 en entrenamiento y 1,63 en validación, sin señales claras de sobreajuste.

Su relevancia actual es metodológica: publica el código del modelo (`model.py`), el tokenizador BPE a nivel de bytes entrenado sobre el propio dataset, 20 checkpoints intermedios y curvas de pérdida y mapas de atención. Es un recurso útil para quien quiera entender el ciclo completo de entrenamiento, no una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, pre-LayerNorm |
| Parametros totales | 29.676.544 (29,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch); checkpoints intermedios en `snapshots/` |
| Capas | 8 |
| Anchura (d_model) | 512 |
| Cabezas de atencion | 8 |
| Vocabulario | 8.192 tokens (BPE a nivel de bytes, entrenado sobre el dataset) |
| Embeddings posicionales | Aprendidos |
| Capa de salida | Compartida con el embedding de tokens (weight tying) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con pre-LayerNorm, 8 capas, anchura de 512, 8 cabezas de atención y embeddings posicionales aprendidos. La capa de salida está atada al embedding de tokens, lo que reduce el número de parámetros. El vocabulario es un BPE a nivel de bytes de 8.192 tokens, entrenado específicamente sobre el dataset SimpleStories.

El entrenamiento usó el dataset SimpleStories (2,1 millones de historias, 600 millones de tokens) durante 1.200 millones de tokens vistos, unas dos pasadas completas. Se empleó AdamW con betas (0,9, 0,95), weight decay de 0,1, learning rate pico de 6e-4 con 92 pasos de warm-up y decaimiento coseno hasta 6e-5, batch de 262.144 tokens por paso durante 4.578 pasos y precisión mixta bf16. Todo el entrenamiento se realizó en una única RTX 3070 de 8 GB en unas 2,5 horas. No se aplicó RLHF ni DPO: es un modelo base puro. La pérdida final fue de 1,62 en entrenamiento y 1,63 en validación, y el autor verificó que ninguna frase de 12 palabras generada aparecía en los datos de entrenamiento.

## Capacidades

- Generacion de texto en ingles: continuacion de prompts con estilo de cuento infantil.
- Modelo base sin ajuste por instrucciones: no responde preguntas ni sigue ordenes; interpreta cualquier prompt como el inicio de una historia.
- Coherencia local en ventanas cortas: mantiene el hilo durante unas frases, aunque las historias largas se desvian.
- No dispone de tool calling ni de function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ingles.
- Token especial `<|endoftext|>` como delimitador: cada historia de entrenamiento comienza tras el, por lo que los prompts deben iniciarse con el para obtener resultados consistentes.

## Casos de uso

- Generacion de cuentos infantiles sinteticos a escala: el modelo esta entrenado exclusivamente en SimpleStories, por lo que puede producir miles de historias cortas coherentes en ingles para aumentar datasets de investigacion sobre modelos pequenos.
- Estudio de escalado y entrenamiento desde cero: al publicar `model.py`, configuracion y checkpoints intermedios, sirve como referencia reproducible para analizar como evoluciona el aprendizaje de gramatica y estructura narrativa paso a paso.
- Docencia y formacion: es un ejemplo manejable de transformer decoder-only completo (atencion, pre-LayerNorm, weight tying, BPE) que se puede ejecutar y modificar en una GPU consumer.
- Analisis de mecanismos de atencion: el autor documenta que ciertas cabezas de la capa 1 siguen el sujeto de la frase, el verbo o preposicion mas reciente y el ultimo signo de puntuacion; util para estudiar interpretabilidad en modelos pequenos.
- Pruebas de tokenizacion en dominios acotados: el tokenizador BPE de 8.192 tokens entrenado sobre SimpleStories permite experimentar con tokenizadores especificos de dominio en lugar de reutilizar los de modelos grandes.
- Evaluacion de tecnicas de decodificacion: con 512 tokens de contexto y un modelo ligero, se pueden comparar estrategias de muestreo (top-k, top-p, temperatura) con coste computacional minimo.
- Base para experimentos de ajuste fino con LoRA: al ser un modelo base de 29,7M de parametros con licencia MIT, se puede adaptar a tareas concretas de generacion textual en ingles con recursos muy reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (1,62) y validacion (1,63) sobre el split de test de SimpleStories.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 29,7M de parametros; en bf16 ocupa aproximadamente 60 MB de pesos. Con un contexto de 512 tokens la memoria total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; fue entrenado en una RTX 3070 de 8 GB. En una RTX 4090, A100 o H100 el modelo quedaria sobradamente holgado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni Ollama en su forma actual; requiere cargar `model.py` del repositorio junto con `safetensors` y `tokenizers` de Hugging Face. No hay versiones GGUF publicadas.
- Latencia y throughput: no disponible en la informacion proporcionada, aunque por el tamano del modelo cabe esperar una generacion muy rapida incluso en CPU.
- El repositorio ocupa 2,4 GB, en su mayor parte por los 20 checkpoints intermedios en `snapshots/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mb-llm-30m | 29,7M | 512 | Ingles | MIT | Hugging Face, con codigo propio |
| GPT-2 small | 124M | 1.024 | Ingles | MIT | Hugging Face, integrado en `transformers` |
| GPT-2 mini (distilado, como distilgpt2) | 82M | 1.024 | Ingles | Apache 2.0 | Hugging Face, integrado en `transformers` |
| Modelos tipo TinyLlama o SmolLM2-135M | 135M | 2.048 | Ingles/multilingue parcial | Apache 2.0 | Hugging Face, integrados en `transformers` |

Comparado con GPT-2 small o distilgpt2, mb-llm-30m tiene menos de una cuarta parte de los parametros, una ventana de contexto la mitad de pequena y un vocabulario mucho mas reducido (8.192 frente a 50.257), pero es completamente reproducible desde cero, esta especializado en cuentos infantiles y su entrenamiento completo cabe en una sola GPU consumer durante unas horas. No se dispone de benchmarks comparativos publicados para medir la brecha de rendimiento frente a esas alternativas.

## Limitaciones y advertencias

- Entrenado unicamente con historias infantiles simples: no posee conocimiento del mundo fuera de ese dominio.
- No esta ajustado por instrucciones; las preguntas y peticiones se tratan como el inicio de una historia.
- Coherencia limitada en textos largos: las historias extensas se desvian y se abandonan subtramas.
- Tendencia a sustituir el personaje del prompt por personajes frecuentes en el dataset, en particular una nina llamada Mia.
- Sesgos desconocidos especificos: el dataset SimpleStories esta sesgado hacia contenidos infantiles sencillos; no se han publicado analisis de sesgos.
- Riesgo de alucinacion: bajo dentro del genero de cuentos, pero el modelo inventara hechos si se usa como fuente factual.
- Ventana de contexto de 512 tokens: insuficiente para tareas que requieran contexto largo o documentos extensos.
- Solo ingles; no cubre otros idiomas.
- Licencia MIT: permite uso comercial sin restricciones adicionales significativas, pero al no haber sido validado para tareas de produccion se recomienda precaucion.
- No es compatible con `transformers` ni con servidores de inferencia estandar, lo que anade friccion a la hora de integrarlo en pipelines.
- El repositorio incluye 20 checkpoints intermedios; conviene descargar solo los ficheros necesarios para evitar los 2,4 GB completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-bleasdale/mb-llm-30m
- Dataset SimpleStories: https://huggingface.co/datasets/SimpleStories/SimpleStories
