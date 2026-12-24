# cyttic/exp42-ctc-b3-p0ft-k1p-seed43

## Resumen

`cyttic/exp42-ctc-b3-p0ft-k1p-seed43` es un checkpoint experimental publicado por el usuario `cyttic` en el Hub de Hugging Face. Se trata de un modelo de reconocimiento de texto manuscrito mediante CTC (*Connectionist Temporal Classification*), especializado en la lectura de páginas del conjunto de datos Pinkas (manuscritos históricos hebreos), según la model card. El identificador del experimento (`exp42`) y el run (`b3_k1_s43`) indican que forma parte de una serie de pruebas de ajuste fino sobre el modelo base `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`.

El modelo tiene 87.279.756 parámetros según los metadatos del Hub, un tamaño de repositorio de 0,3 GB y pesos en formato `safetensors`. El ajuste fino se realizó con solo 12 líneas reales de Pinkas (una página de adaptación) con semilla 43, y el autor reporta en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) un CER de 0,5920 y un WER de 1,0283.

Su relevancia es acotada: se trata de un resultado de investigación reproducible (incluye `results.json`, predicciones de desarrollo y log de entrenamiento) sobre adaptación de bajo coste a dominio, no de un modelo listo para producción. La licencia CC BY-NC-SA 4.0 impide el uso comercial y exige atribución y compartición con la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo CTC para reconocimiento de texto manuscrito; arquitectura concreta no especificada) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada orientada a líneas o páginas de imagen, sin contexto textual especificado) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el Hub) |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", es decir, un lector CTC con codificador de tipo Vision Transformer, aunque no detalla número de capas, dimensiones internas, tamaño de parche ni resolución de entrada. El entrenamiento consiste en un ajuste fino (*p0ft* en el nombre del run, posiblemente ajuste parcial) partiendo de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y usando 12 líneas reales del corpus Pinkas, correspondientes a una página de adaptación. No se especifican la tasa de aprendizaje, el número de épocas, el optimizador ni la función de pérdida, más allá de la formulación CTC implícita.

Los datos de Pinkas provienen del artículo de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo CC BY 4.0. No se indica si hubo aumento de datos, preprocesado de contraste (sí se menciona "contrast-stretched" en la evaluación) ni si se aplicó alguna técnica de regularización. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita reproducir la evaluación.

## Capacidades

- Reconocimiento óptico de escritura manuscrita histórica (transcripción de líneas a texto mediante CTC).
- Adaptación a dominio con muy pocos datos reales (12 líneas) mediante ajuste fino desde un checkpoint previo.
- Evaluación reproducible mediante métricas CER y WER y predicciones greedy exportadas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo "thinking".
- Capacidades multilingües: no disponibles; el dominio declarado es el corpus Pinkas, sin idiomas listados en los metadatos.

## Casos de uso

- Investigación en HTR (Handwritten Text Recognition) histórico: sirve como punto de partida para experimentos de adaptación con pocas líneas anotadas, dado que el autor documenta el procedimiento (finetune desde el checkpoint exp39 con 12 líneas y semilla 43) y publica resultados de desarrollo.
- Reproducción de experimentos de bajo coste: el repo contiene `results.json`, `dev_predictions.tsv` y el log, lo que permite verificar el CER/WER reportado (0,5920 / 1,0283) y comparar variantes de ajuste.
- Análisis de transferencia entre dominios: al partir de un modelo entrenado con datos sintéticos generados por LLM (`exp39-...-llmgen-50k`), permite estudiar cuánto se gana o se pierde al adaptar a manuscritos reales.
- Generación de líneas base para errores: las predicciones de desarrollo publicadas sirven para construir un análisis de errores (sustituciones, inserciones, borrados) antes de entrenar sistemas más grandes.
- Docencia y formación en OCR/HTR: el tamaño moderado (87,3 M de parámetros, 0,3 GB) y la licencia no comercial lo hacen adecuado para prácticas académicas de decodificación CTC y métricas CER/WER.
- Prototipado interno sin fines comerciales: integrar el checkpoint en un pipeline de transcripción para evaluar viabilidad antes de invertir en un modelo de producción con licencia permisiva.

## Benchmarks y rendimiento

El único resultado publicado en la model card es el siguiente, medido sobre 3 páginas de desarrollo (108 líneas) con imágenes con contraste estirado y decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (dev) | 0,5920 |
| WER (dev) | 1,0283 |
| Paginas evaluadas | 3 |
| Lineas evaluadas | 108 |
| Decodificacion | greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones cuantitativas con el checkpoint base u otros sistemas HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en safetensors (precisión no especificada), la inferencia en fp32 ocuparía aproximadamente 0,35 GB de pesos; en fp16 o bf16, unos 0,17 GB. A esto hay que sumar la memoria de las activaciones, que depende de la resolución de página no documentada.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente (por ejemplo, GTX 1050 Ti, RTX 3050 o superiores), siempre que la arquitectura de entrada lo permita.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 0,3 GB del repositorio, aunque no hay mediciones publicadas.
- Opciones de despliegue: no se documentan. Al ser un modelo CTC con codificador tipo ViT, los frameworks habituales de OCR/HTR (PyTorch, ONNX Runtime) serían candidatos, pero llama.cpp, vLLM u Ollama no están orientados a este tipo de tarea y no hay soporte confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b3-p0ft-k1p-seed43 | 87,3 M | no disponible | CER 0,5920 / WER 1,0283 (dev, 3 paginas) | cc-by-nc-sa-4.0 | Hub Hugging Face |
| cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hub Hugging Face (referenciado) |
| Alternativas HTR genericas (TrOCR, Kraken, Calamari) | no disponible | no disponible | no disponible | diferente segun proyecto | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos HTR de la misma categoría; los únicos dos modelos identificables son del mismo autor y no hay cifras públicas del checkpoint base en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en los datos de desarrollo: CER de 0,5920 y WER de 1,0283 sobre 108 líneas no permiten uso en producción sin ajuste adicional.
- La evaluación se realizó con solo 3 páginas: la varianza estadística es muy alta y los resultados pueden no generalizar.
- El ajuste fino se hizo con 12 líneas reales (una página): el modelo probablemente está sobreajustado a ese subconjunto y puede degradarse en otras páginas o escritores.
- Idiomas y soporte no documentados; no se puede asumir una cobertura lingüística concreta.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial, exige atribución y obliga a compartir derivados bajo la misma licencia; es un obstáculo importante para integrarlo en productos.
- El corpus Pinkas es de manuscritos históricos: el dominio de aplicación es muy estrecho y no se recomienda extrapolarlo a otro tipo de documento.
- No hay información sobre sesgos, alucinación o robustez ante cambios de resolución, contraste o calidad de escaneo.
- Riesgo de alucinación textual: los modelos CTC son vulnerables a errores de decodificación en regiones degradadas; el CER de ~59 % refleja este fenómeno en el conjunto de desarrollo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k1p-seed43
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC BY 4.0): no disponible en la información proporcionada (referencia bibliográfica citada en la model card, sin URL directa).
