# cyttic/exp42-crnn-real-k1p-seed43

## Resumen

`cyttic/exp42-crnn-real-k1p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector CTC basado en una red neuronal convolucional recurrente (CRNN) entrenado desde cero sobre un subconjunto muy reducido del *Pinkas Dataset*, un corpus de manuscritos históricos hebreos. Con 5.329.926 parámetros, es un modelo de escala muy pequena orientado a una tarea de vision concreta, no a generacion de lenguaje general.

El modelo forma parte de una familia de experimentos etiquetados como "exp42" y con la variante `crnn_real_k1_s43`, que indica un entrenamiento con 12 lineas reales de texto del Pinkas, una pagina de adaptacion y semilla 43. Su relevancia es limitada fuera del contexto de investigacion en HTR historico: no es un modelo conversacional, no soporta tool calling ni generacion de texto libre, y sus metricas publicadas (CER 0.7448, WER 1.0352 sobre 3 paginas de desarrollo) reflejan un rendimiento aun muy preliminar.

La ficha se elabora exclusivamente a partir de la informacion disponible en la model card y los metadatos de Hugging Face. Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa lineas de imagen) |
| Tipos de cuantizacion | no disponible (solo safetensors publicado) |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, disenada para transcribir lineas de imagen a secuencias de caracteres. El nombre del run (`crnn_real_k1_s43`) indica un ajuste fino desde cero (*finetune from scratch*) con semilla 43, sobre 12 lineas reales del Pinkas y una pagina de adaptacion. No se especifica en la informacion disponible el numero de capas convolucionales, el tipo de capa recurrente (LSTM/GRU), la dimension oculta ni el vocabulario de salida.

Los datos de entrenamiento provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos historicos. El modelo se evalua sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy, obteniendo CER 0.7448 y WER 1.0352. No se documentan tecnicas de aumento de datos, esquemas de RLHF/DPO ni innovaciones de decodificacion especulativa; el entrenamiento es supervisado clasico con perdida CTC.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (HTR) mediante decodificacion CTC greedy.
- Transcripcion de manuscritos historicos hebreos del dominio Pinkas.
- Salida de secuencias de caracteres alineadas con la imagen de entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto libre ni conversacional.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla de la imagen de linea.
- Capacidades multilingues: no disponible; el dominio declarado es el hebreo historico del Pinkas.

## Casos de uso

- Investigacion en HTR historico: servir como linea base reproducible (semilla 43, 12 lineas) para comparar arquitecturas CRNN frente a modelos transformer en transcripcion de manuscritos hebreos.
- Experimentos de adaptacion con pocos datos: el run parte de un ajuste con solo 12 lineas reales y una pagina de adaptacion, por lo que es util para estudiar regimenes de bajo recurso.
- Reproducibilidad de experimentos: al publicarse junto a `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite auditar y replicar el pipeline de evaluacion (CER/WER sobre 108 lineas).
- Prototipado de pipelines de transcripcion de lineas: integrar el modelo como etapa de reconocimiento en un flujo que segmente paginas en lineas y aplique el CRNN por linea.
- Analisis de errores en HTR: usar `dev_predictions.tsv` para estudiar patrones de confusion caracter a caracter en manuscritos historicos.
- Docencia y formacion: ejemplo didactico de arquitectura CRNN+CTC con metricas CER/WER en un corpus publico con licencia CC-BY-4.0.
- No se recomienda su uso en produccion de transcripcion real dada la calidad reportada (CER 0.7448).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3 paginas de desarrollo (108 lineas, contraste estirado, greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.7448 |
| WER (Word Error Rate) | 1.0352 |
| Conjunto de evaluacion | 3 paginas, 108 lineas |
| Decodificacion | Greedy |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parametros, el modelo en fp32 ocupa aproximadamente 21 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier RTX, GTX o incluso en CPU.
- Opciones de despliegue: al publicarse solo en safetensors, requiere cargar los pesos con PyTorch y ejecutar el grafo del modelo; no se proporcionan artefactos GGUF ni plantillas para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se situaria en la categoria de HTR ligero para manuscritos historicos, pero no se han publicado comparaciones con alternativas como TrOCR, CRNN clasicos o modelos transformer de HTR en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/exp42-crnn-real-k1p-seed43 | 5,3 M | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: CER 0.7448 y WER 1.0352 indican que mas del 70 % de caracteres se transcriben incorrectamente en el conjunto de desarrollo; no es apto para produccion.
- Entrenamiento con solo 12 lineas reales y una pagina de adaptacion: riesgo alto de sobreajuste y escasa generalizacion a otras paginas o manuscritos.
- Dominio restringido a manuscritos hebreos historicos del Pinkas; no se declaran otros idiomas ni dominios.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres inherentes a la decodificacion CTC con alta tasa de error.
- Sesgos: no documentados, pero el corpus Pinkas puede reflejar sesgos historicos y paleograficos del material de origen.
- Licencia MIT para el modelo, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion en usos derivados.
- No se proporcionan artefactos de cuantizacion, tokenizador ni pipeline declarado en Hugging Face, lo que complica su uso directo sin reconstruir el codigo de inferencia.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k1p-seed43
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se dispone de URL directa en la informacion proporcionada; referencia citada en la model card como Zenodo 2019, CC-BY-4.0.
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
