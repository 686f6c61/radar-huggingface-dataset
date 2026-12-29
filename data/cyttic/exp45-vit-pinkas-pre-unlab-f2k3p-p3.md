# cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3

## Resumen

`exp45-vit-pinkas-pre-unlab-f2k3p-p3` es un modelo de reconocimiento de escritura manuscrita historica desarrollado por el usuario `cyttic` dentro de una linea experimental denominada "Pinkas pilot" (exp42). Se trata de un lector basado en Vision Transformer (ViT) con decodificacion CTC, entrenado desde cero sobre un conjunto sintetico de glyphs de manuscritos hebreos Pinkas (`cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k`) y evaluado sobre paginas reales del Dataset Pinkas.

El modelo resuelve el problema de transcripcion automatica linea a linea de documentos manuscritos hebreos antiguos, un dominio de baja disponibilidad de datos etiquetados donde la generacion sintetica de muestras permite preentrenar el reconocimiento antes de la evaluacion sobre paginas reales. Con 88,5 millones de parametros y un peso de repositorio de 0,4 GB en safetensors, es un modelo compacto orientado a investigacion en HTR (Handwritten Text Recognition) historica.

Su relevancia es acotada: se trata de un checkpoint experimental con 0 descargas y 0 likes, publicado el 29 de diciembre de 2026, cuyo interes principal radica en documentar el efecto del preentrenamiento sintetico y la aumentacion de datos sobre el CER en paginas no vistas. Los resultados reportados en dev son CER 0,2890 y WER 0,8329 sobre 3 paginas (108 lineas), lo que indica un rendimiento aun lejos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 88.496.664 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible en metadatos; el dataset de entrenamiento es de glyphs hebreos (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer con decodificacion CTC, segun la model card ("vit CTC reader"). El entrenamiento se realizo desde cero ("pretrain from scratch") con semilla 42, sobre el conjunto sintetico `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k`, generado con un LLM segun indica el nombre del dataset. La aumentacion de datos estaba activa en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con una configuracion de "A1 rotation fold 2" citada en la model card.

La evaluacion se hizo sobre paginas retenidas del Dataset Pinkas: pinkas:Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1. El conjunto de desarrollo consta de 3 paginas y 108 lineas, con contraste estirado y decodificacion greedy, obteniendo CER 0,2890 y WER 0,8329. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset sintetico ni si hubo fases de ajuste fino o RL; estos datos no estan disponibles.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) linea a linea mediante CTC sobre imagenes.
- Especializacion en glyphs y paginas del dominio Pinkas (manuscritos hebreos historicos).
- Manejo de variabilidad por rotacion y aumentacion, segun la configuracion "A1 rotation fold 2".
- Evaluacion reproducible mediante `results.json` y `dev_predictions.tsv` incluidos en el repositorio.
- No dispone de capacidad de generacion de texto libre, tool calling, agentes, vision general ni multilingue fuera del dominio entrenado.

## Casos de uso

- Transcripcion asistida de manuscritos Pinkas en proyectos de humanidades digitales: el modelo produce transcripciones linea a linea que un investigador puede corregir, reduciendo el coste manual sobre paginas de archivo.
- Linea base experimental en HTR: sirve como referencia para medir el efecto del preentrenamiento sintetico frente a entrenamiento supervisado con datos reales.
- Investigacion en generacion sintetica de datos: el checkpoint documenta el uso de un dataset generado por LLM (`heb-pinkasglyph-unlab-f2k3p-llmgen-50k`) para preentrenar reconocedores en dominios con pocas etiquetas.
- Evaluacion de aumentacion de datos: permite replicar el pipeline (`pinkas_augment.py`) y comparar configuraciones de rotacion y transformacion sobre CER/WER.
- Prototipado de pipelines OCR para colecciones hebreas historicas: integrable como etapa de transcripcion previa a un revisor humano en flujos de digitalizacion.
- Analisis de curvas de aprendizaje en CTC: el log de entrenamiento y las predicciones de dev permiten estudiar la relacion entre tamano del conjunto sintetico y error de caracter.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2890 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,8329 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 para 88,5 millones de parametros, mas el coste de activaciones de imagenes; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales.
- Opciones de despliegue: inferencia directa con PyTorch o Transformers cargando `model.safetensors`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un ViT con CTC.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-pre-unlab-f2k3p-p3 | 88,5 M | no aplica | CER 0,2890 / WER 0,8329 en dev (3 paginas) | MIT | Hugging Face, 0 descargas |
| Otros modelos HTR sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0,2890 y WER 0,8329 sobre solo 3 paginas de desarrollo, insuficiente para uso en produccion sin revision humana.
- Evaluacion reducida: 108 lineas de dev no permiten estimar varianza ni generalizacion a otras colecciones.
- Dominio estrecho: entrenado con glyphs sinteticos del dataset Pinkas; no se garantiza funcionamiento en otras escrituras, idiomas o tipologias documentales.
- Preprocesado dependiente: los resultados se obtuvieron con contraste estirado y decodificacion greedy; otros preprocesados pueden degradar el CER.
- Riesgo de sobreajuste al conjunto sintetico: el preentrenamiento se hizo integramente sobre datos generados por LLM, sin validacion reportada en paginas reales fuera de las seis citadas.
- Sesgos: no disponibles; no se documenta analisis de sesgo por tipo de pagina, mano o calidad de escaneo.
- Licencia MIT permisiva para uso comercial, pero el dataset subyacente (Pinkas, Zenodo 2019) es CC-BY-4.0 y exige atribucion (Rabaev, Kurar Barakat, El-Sana).
- Estado experimental: 0 descargas y 0 likes; sin pipeline declarado en el Hub, por lo que la integracion requiere codigo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3
- Dataset sintetico citado: `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k` (referencia en la model card; no se proporciona URL directa)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
