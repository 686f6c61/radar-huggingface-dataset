# cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, entrenada desde cero por el autor `cyttic`. No es un modelo de lenguaje generativo pese a su nombre: se trata de un lector de líneas de texto caligráfico orientado al dataset Pinkas (manuscritos hebreos históricos).

La ejecución concreta es `crnn_p3pre_k1`, con semilla 42, preentrenada desde cero sobre el conjunto sintético `cyttic/heb-pinkasglyph-k1p-llmgen-50k`. El modelo tiene 5.329.926 parámetros de pesos completos según los metadatos del Hub y se distribuye únicamente en formato `safetensors` con licencia CC-BY-NC-SA-4.0, lo que restringe su uso comercial.

Su relevancia para desarrolladores e investigadores es limitada y experimental: los resultados publicados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) son CER 0,7454 y WER 1,0000, lo que indica un rendimiento muy bajo y un modelo en fase piloto, no listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (pesos completos, metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors) |
| Idiomas soportados | No disponibles (el dataset de referencia contiene texto hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imagen: capas convolucionales para extraer características visuales de la línea de texto seguida de capas recurrentes y una cabeza de salida con decodificación CTC. El autor indica preentrenamiento desde cero y decodificación greedy en la evaluación de desarrollo.

El entrenamiento utiliza un conjunto sintético generado específicamente, `cyttic/heb-pinkasglyph-k1p-llmgen-50k`, y la evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste. Los datos de referencia proceden del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). No se detallan épocas, tamaño del conjunto de entrenamiento en líneas, composición del dataset ni técnicas de aumento de datos. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de líneas de texto manuscrito (OCR de línea completa) mediante CTC.
- Salida de texto a partir de una imagen de línea, con decodificación greedy.
- Entrenado sobre glifos sintéticos vinculados a escritura hebrea (según la composición del dataset `heb-pinkasglyph`).
- No dispone de generación de texto libre, tool calling, soporte de agentes, visión general ni capacidades multilingües documentadas.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en OCR histórico: punto de partida para reproducir experimentos de lectura de manuscritos hebreos del Pinkas Dataset y comparar variantes (semilla, preentrenamiento, conjunto sintético).
- Generación de datos sintéticos y validación de pipelines: el modelo y el conjunto sintético asociado permiten probar el flujo completo de entrenamiento y evaluación (results.json, dev_predictions.tsv) en entornos académicos.
- Estudio de métricas CTC: resulta útil como caso base para analizar por qué un CRNN con decodificación greedy alcanza WER 1,00 y mal CER alto, antes de introducir mejoras (beam search, más datos, etiquetas reales).
- Evaluación de robustez frente a preprocesado: permite medir el impacto del estirado de contraste u otras transformaciones en la tasa de error de carácter.
- Referencia para trabajo con datasets de licencia abierta: sirve para ilustrar el cumplimiento de licencias (CC-BY-NC-SA-4.0 en el modelo y CC-BY-4.0 en el dataset).
- Formación y demostraciones: uso didáctico para explicar arquitecturas CRNN + CTC sin riesgo de uso comercial, dado que la licencia lo restringe.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,7454 |
| WER | 1,0000 |
| Paginas de evaluacion | 3 |
| Lineas de evaluacion | 108 |

No se han publicado comparativas numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 5,33 millones de parámetros, la inferencia ocupa aproximadamente 21 MB en fp32, 11 MB en fp16 y alrededor de 5-6 MB en int8 (estimación a partir del número de parámetros; no publicada por el autor).
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA es suficiente, e incluso una CPU puede ejecutar la inferencia.
- Computación en consumer GPU: el modelo cabe con holgura en cualquier GPU de consumo actual (p. ej., RTX 3060 o superiores) y también en dispositivos integrados o CPUs.
- Opciones de despliegue: no se documentan. Al tratarse de un CRNN con pesos `safetensors`, requeriría exportación a ONNX, TorchScript u otro runtime para servirlo; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables, al no ser un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma serie `crnn_p3pre_k1` en la información proporcionada. Como referencia general de categoría, el modelo es un lector OCR de línea tipo CRNN (unos 5,3 M de parámetros) con licencia no comercial; no se han publicado tablas comparativas frente a otros lectores OCR.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k | 5.329.926 | No disponible | CER 0,7454 / WER 1,0000 en dev | CC-BY-NC-SA-4.0 | Hugging Face Hub |
| Otros lectores OCR CRNN | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo documentado por el autor: CER 0,7454 y WER 1,0000 en el conjunto de desarrollo, lo que lo desaconseja para uso productivo.
- Evaluación muy reducida: solo 3 páginas y 108 líneas de desarrollo, insuficiente para generalizar conclusiones.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir con la misma licencia las obras derivadas.
- El modelo es un OCR específico para glifos hebreos sintéticos; no se documentan idiomas soportados ni capacidad multilingüe.
- Riesgo de sobreajuste al conjunto sintético de entrenamiento y de mala traslación al dominio real de manuscritos.
- No se documentan sesgos, longitudes de contexto, cuantizaciones ni proceso de validación independiente.
- Sin descargas ni interacciones registradas en el Hub (0 descargas, 0 likes) y sin pipeline declarado, lo que indica un artefacto experimental de investigación.
- Las limitaciones de arquitectura CRNN tradicional (sensibilidad a la calidad de imagen, dependencia de la segmentación por línea) no se abordan en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Conjunto sintetico asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k1p-llmgen-50k (referenciado en la model card; disponibilidad no verificada)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/  (enlace exacto no disponible en la informacion proporcionada)
- Ningun paper, blog, demo ni repositorio adicional se ha encontrado en la busqueda web.
