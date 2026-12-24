# cyttic/exp42-crnn-p3ft-k12p-seed44

## Resumen

`cyttic/exp42-crnn-p3ft-k12p-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una arquitectura CRNN con decodificacion CTC, desarrollado por el usuario `cyttic` dentro de una serie de experimentos denominada «Pinkas pilot» (exp42, run `crnn_p3ft_k12_s44`). El modelo parte de un ajuste fino sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`, con semilla 44, y se ha entrenado con 326 lineas reales procedentes de 12 paginas adaptadas del corpus Pinkas.

El problema que aborda es la transcripcion automatica de lineas manuscritas historicas del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). En el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) alcanza un CER de 0,1658 y un WER de 0,5276.

Es relevante como pieza reproducible de una linea de experimentos abierta: el repositorio incluye pesos en `safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar el ajuste fino. No obstante, su licencia CC-BY-NC-SA-4.0 restringe el uso comercial y los metadatos del Hub no declaran idiomas ni pipeline. El total de parametros registrado en los metadatos del Hub es de 5.329.926.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de secuencias largas conversacionales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre lineas manuscritas del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con salida CTC para lectura de lineas manuscritas. El nombre del run (`crnn_p3ft_k12_s44`) indica un ajuste fino («ft») de la fase «p3» sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`, con configuracion `k12p` y semilla 44. No se proporcionan en la informacion disponible detalles sobre el numero de capas convolucionales o recurrentes, el tipo de celda (LSTM/GRU), el vocabulario de salida ni la resolucion de entrada.

El entrenamiento emplea 326 lineas reales de Pinkas correspondientes a 12 paginas adaptadas. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) con estirado de contraste y decodificacion greedy, obteniendo CER 0,1658 y WER 0,5276. No se indica el numero de tokens, la composicion completa del dataset ni si se aplicaron tecnicas de aumento de datos, regularizacion o post-procesado linguistico. El corpus fuente es *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre paginas historicas del corpus Pinkas.
- Transcripcion con decodificacion CTC greedy.
- Evaluacion reproducible mediante `results.json` y `dev_predictions.tsv` incluidos en el repositorio.
- Ajuste fino a partir de un checkpoint previo de la misma serie experimental (`exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`).
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues ni modo «thinking»; la model card no menciona etiquetas think.
- No se declara capacidad de vision generativa ni de audio; la entrada es imagen de linea manuscrita.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas manuscritas de registros Pinkas para alimentar bases de datos de investigacion, aprovechando su ajuste especifico al dominio del corpus.
- Proyectos de humanidades digitales: sirve como componente de un pipeline de OCR/HTR para indexar documentos comunitarios historicos, con la ventaja de estar entrenado sobre el dataset Pinkas.
- Linea base de investigacion en HTR: al publicar pesos, log de entrenamiento y predicciones de desarrollo, permite reproducir y comparar experimentos de ajuste fino con semilla fija (44).
- Evaluacion de estrategias de preprocesado: el modelo se ha evaluado con estirado de contraste, por lo que es util para medir el impacto de tecnicas de mejora de imagen en el CER/WER.
- Prototipado de lectores CTC: su tamano reducido (5,33 M de parametros) facilita experimentos rapidos en entornos con recursos limitados.
- Analisis de errores en transcripcion: el archivo `dev_predictions.tsv` permite estudiar patrones de confusion entre caracteres y palabras en las 108 lineas de desarrollo.
- Integracion en herramientas de transcripcion asistida: puede usarse como primer paso automatico que un revisor humano corrige, dado el WER de 0,5276 en desarrollo.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de desarrollo del propio modelo:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,1658 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,5276 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros el peso en precision completa ocupa decenas de megabytes, por lo que la inferencia cabria en cualquier GPU consumer moderna.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con unos pocos GB de VRAM es suficiente, aunque no se especifica.
- Cabe en GPU consumer: si, previsiblemente en cualquier tarjeta consumer actual, dado el reducido numero de parametros.
- Opciones de despliegue: no disponible; el repositorio solo incluye `safetensors`, sin instrucciones de vLLM, llama.cpp, Ollama ni TGI (estas herramientas no estan orientadas a CRNN/CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3ft-k12p-seed44 | 5.329.926 | no disponible | CER 0,1658 / WER 0,5276 en dev | CC-BY-NC-SA-4.0 | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos HTR para manuscrito historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir derivados bajo la misma licencia.
- El WER en desarrollo (0,5276) es alto, lo que limita su uso sin revision humana en produccion.
- Evaluacion realizada unicamente sobre 3 paginas y 108 lineas, por lo que las metricas tienen alta incertidumbre.
- Entrenado con 326 lineas de 12 paginas, un volumen muy reducido que aumenta el riesgo de sobreajuste y de mala generalizacion a otras manos, formatos o idiomas.
- Los metadatos del Hub no declaran idiomas ni pipeline, lo que dificulta su descubrimiento y uso automatizado.
- No se documentan sesgos, riesgos de alucinacion (en HTR, errores de transcripcion) ni comportamientos fuera del dominio Pinkas.
- El corpus fuente (Zenodo 2019, CC-BY-4.0) debe citarse adecuadamente en cualquier uso derivado.
- No se proporcionan instrucciones de preprocesado completas mas alla del estirado de contraste usado en evaluacion, por lo que la reproducibilidad en produccion depende de replicar exactamente ese tratamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Zenodo, 2019, CC-BY-4.0): no disponible (enlace no incluido en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponible
