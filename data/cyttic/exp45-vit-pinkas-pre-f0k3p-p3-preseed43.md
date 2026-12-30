# cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43

## Resumen

`exp45-vit-pinkas-pre-f0k3p-p3-preseed43` es un modelo de vision transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito (OCR de línea), desarrollado por el usuario `cyttic` en el marco de los experimentos "Pinkas" (piloto exp42, run `pre_f0k3p_P3_ps43`). Se entrena desde cero sobre un conjunto sintetico de 50.000 muestras (`cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`) y se evalua sobre paginas reales del conjunto de datos Pinkas, un corpus de documentos manuscritos historicos en hebreo.

El modelo es un lector CTC puro: dado un recorte de linea de texto manuscrito, predice la secuencia de caracteres disponible en el vocabulario del corpus sin usar un modulo de lenguaje externo. Con 88,5 millones de parametros, ocupa 0,4 GB en `safetensors` y se licencia bajo MIT, lo que lo hace apto para experimentacion academica y prototipos en digitalizacion de archivos.

Su relevancia actual es metodologica: forma parte de una serie de experimentos reproducibles (distintas semillas, pliegues de aumento de datos y conjuntos sinteticos) orientados a medir el impacto del preentrenamiento sintetico en OCR historico. El rendimiento actual en `dev` es deliberadamente bajo (CER 0,3655; WER 0,8951), lo que lo convierte en una linea base mas que en un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con cabecera CTC de reconocimiento de lineas |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea de texto; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el conjunto de evaluacion Pinkas es manuscrito historico en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema ViT + CTC: una red troncal de vision de tipo transformer procesa la imagen de la linea manuscrita y una cabecera lineal con perdida CTC decodifica la secuencia de glifos. El entrenamiento se realiza desde cero ("pretrain from scratch"), sin inicializacion desde pesos preentrenados de imagen, en el run `pre_f0k3p_P3_ps43` con semilla 43.

El conjunto de entrenamiento es sintetico: `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, generado a partir de glifos y cadenas producidas por un modelo de lenguaje. Se aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con rotacion en el pliegue de aumento A1 (fold 0). Las paginas de retencion ("held-out") son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. Los datos reales provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de lineas de texto manuscrito mediante decodificacion CTC (greedy en evaluacion).
- Adaptado a datos historicos del corpus Pinkas (documentos manuscritos en hebreo).
- Inferencia sobre imagenes de pagina con contraste extendido ("contrast-stretched") como preprocesado en la evaluacion.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta thinking mode, vision generalista, audio ni capacidades multilingues distintas de las del vocabulario del experimento.
- Salidas auxiliares del run: `results.json`, `dev_predictions.tsv` y log de entrenamiento.

## Casos de uso

- Linea base para experimentos de OCR sintetico: comparar distintas semillas, pliegues de aumento y conjuntos sinteticos manteniendo fija la arquitectura ViT+CTC.
- Investigacion en digitalizacion de manuscritos historicos: evaluar en paginas de retencion del Pinkas Dataset la brecha entre entrenamiento sintetico y datos reales.
- Reproducibilidad de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento, utiles para replicar metricas CER/WER en el split `dev` (3 paginas, 108 lineas).
- Generacion de candidatos de transcripcion: pese al WER alto (0,8951), las predicciones por linea pueden usarse como entrada para un paso humano de correccion en flujos de transcripcion asistida.
- Estudio de preprocesado: comparar el efecto del estirado de contraste sobre el CER/WER sin modificar el modelo.
- Prototipado con licencia permisiva: al estar bajo MIT, el modelo puede integrarse en demos y pruebas de concepto internas sin restricciones de uso comercial, siempre que se respete la atribucion del Pinkas Dataset (CC-BY-4.0).
- Analisis de errores por glifo: `dev_predictions.tsv` permite estudiar confusiones entre caracteres y orientar la generacion de datos sinteticos hacia los glifos problematicos.

## Benchmarks y rendimiento

Resultados reportados en la model card (split `dev`: 3 paginas, 108 lineas, contraste extendido, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3655 |
| WER (dev) | 0,8951 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K o benchmarks de OCR estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35-0,5 GB en precision completa (fp32) para 88,5 M de parametros, mas el coste de activaciones y del lote de imagenes; por debajo de 1 GB en fp16 o bf16. No hay datos oficiales de latencia ni throughput.
- GPU recomendadas: incluye cualquier GPU con al menos 4 GB de VRAM; se ejecuta sin problemas en RTX 3060, RTX 4070 o superiores. En GPUs de datacenter (A100, H100) el cuello de botella es el preprocesado de imagenes, no la memoria.
- Cabe en GPU de consumo: si; tambien en CPU para lotes pequenos, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con `safetensors` es la via natural; no hay GGUF publicado ni configuracion de vLLM/TGI/Ollama documentada. Para CPU puede convertirse a ONNX, aunque no se proporciona receta oficial.
- Latencia y throughput: no disponibles en la model card ni en los metadatos.

## Comparativa con modelos similares

No se dispone de resultados de modelos comparables en la informacion proporcionada. Comparaciones estructurales con otros lectores CTC de manuscritos (por ejemplo, arquitecturas CRNN o TrOCR) no pueden realizarse con datos numericos y, por tanto, se indican como no disponibles.

| Aspecto | Este modelo | Alternativas comparables |
|---|---|---|
| Parametros | 88,5 M | no disponible |
| Contexto / entrada | linea de imagen (resolucion no disponible) | no disponible |
| CER / WER | 0,3655 / 0,8951 en `dev` | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad de pesos | safetensors en Hugging Face | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: WER 0,8951 y CER 0,3655 en `dev`; no es apto para produccion sin postprocesado humano o un modelo de lenguaje corrector.
- Entrenado solo con datos sinteticos (`heb-pinkasglyph-f0k3p-llmgen-50k`); la brecha frente a manuscritos reales puede ser grande y no se documenta su comportamiento fuera del corpus Pinkas.
- Sesgos y dominio: el vocabulario y los glifos estan limitados al corpus y al generador sintetico; no hay evidencia de generalizacion a otros idiomas, caligrafias o epocas.
- Riesgo de alucinacion de secuencias: en OCR CTC esto se traduce en sustituciones e inserciones de caracteres; el WER alto indica que las predicciones no deben tratarse como transcripciones fiables sin revision.
- Restricciones de licencia: el modelo es MIT, pero el Pinkas Dataset es CC-BY-4.0 y exige atribucion en derivados; revisar si el uso comercial del corpus de evaluacion esta permitido bajo las condiciones de la licencia.
- No hay informacion sobre cuantizacion, despliegue optimizado ni soporte en `transformers` mas alla del formato `safetensors`; conviene verificar la configuracion (`config.json`) del repositorio antes de usarlo.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto de experimentacion reciente (creado el 2026-12-29), sin validacion externa.
- No se documentan longitudes de contexto ni resoluciones de imagen; las imagenes fuera del preprocesado usado en evaluacion (contraste extendido) pueden degradar el resultado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43
- Conjunto sintetico de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k3p-llmgen-50k
- Repositorio de datos Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — URL no disponible en la informacion proporcionada.
