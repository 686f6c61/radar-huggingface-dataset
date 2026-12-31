# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k-t4

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k-t4` es un lector de texto manuscrito basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto del denominado "Pinkas pilot (exp42)". No es un modelo de lenguaje generativo pese a la etiqueta "llmgen" en el identificador: se trata de un reconocedor de escritura manuscrita entrenado para leer páginas del corpus histórico Pinkas, un conjunto de manuscritos hebreos de registro comunitario.

El modelo se entrenó desde cero (pretrain from scratch) con semilla 42 sobre un conjunto sintético generado por el propio autor, `cyttic/heb-pinkasglyph-cleansim-f0k3p-llmgen-50k`, y con aumentación de datos activada en tiempo de entrenamiento. Cuenta con aproximadamente 5,3 millones de parámetros, lo que lo sitúa en la categoría de modelos muy ligeros, orientados a inferencia en CPU o GPU de gama baja.

Su interés radica en que aborda el reconocimiento de texto manuscrito histórico en hebreo con recursos computacionales mínimos, publicando métricas de desarrollo medibles (CER 0,2712 y WER 0,7871 sobre 108 líneas de 3 páginas) y liberando artefactos de reproducibilidad como predicciones de dev y registro de entrenamiento. La licencia MIT facilita su reutilización, aunque el estado del modelo (0 descargas, publicación reciente) indica que es un experimento de investigación más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, no de contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible en metadatos; la tarea apunta a hebreo manuscrito por el corpus Pinkas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clasico para reconocimiento de texto en imagen: extraccion de caracteristicas visuales mediante capas convolucionales, modelado de la secuencia con capas recurrentes y decodificacion a nivel de caracter o token mediante CTC sin segmentacion previa. El modelo se entrenó desde cero (no es un ajuste fino de un modelo preentrenado), con semilla 42 y aumentacion de datos activada durante el entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`), incluyendo una rotacion A1 con fold 0.

El conjunto de entrenamiento es sintético, identificado como `cyttic/heb-pinkasglyph-cleansim-f0k3p-llmgen-50k`, y el conjunto de evaluacion procede del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Las paginas reservadas para evaluacion fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de optimizacion por refuerzo o preferencias humanas (RLHF/DPO).

## Capacidades

- Reconocimiento de texto manuscrito en imagen (OCR de linea o pagina) mediante decodificacion CTC codiciosa (greedy).
- Lectura de manuscritos hebreos del corpus Pinkas, con normalizacion/estiramiento de contraste aplicado en las paginas de desarrollo.
- Generacion de transcripciones secuenciales a partir de imagenes, sin necesidad de segmentacion previa de lineas o caracteres.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni de capacidades multimodales generativas (vision a texto generativo con LLM).
- No se documentan capacidades multilingues; el entrenamiento y la evaluacion se centran en hebreo manuscrito.

## Casos de uso

- Digitalizacion de registros historicos hebreos: transcripcion asistida de paginas de Pinkas comunitarios, reduciendo el trabajo manual de paleografos que hasta ahora transcriben linea a linea.
- Construccion de corpus historico para investigacion: generacion de transcripciones preliminares que se revisan manualmente, aprovechando el bajo coste computacional del modelo (5,3 M de parametros) para procesar lotes grandes sin GPU dedicada.
- Indexacion y busqueda de archivos: transcripcion previa de paginas de archivo para permitir busqueda de texto completo sobre documentos manuscritos que no tienen capa de texto.
- Prototipado de pipelines OCR en entornos con recursos limitados: el modelo cabe en CPU y permite validar decisiones de preprocesado (contraste, rotacion, normalizacion) antes de invertir en modelos mayores.
- Generacion de datos de entrenamiento y evaluacion: el propio pipeline sintetico (`heb-pinkasglyph-cleansim-f0k3p-llmgen-50k`) puede reutilizarse para entrenar o comparar variantes de lectores manuscritos.
- Investigacion reproducible en OCR historico: los artefactos publicados (resultados.json, dev_predictions.tsv, registro de entrenamiento) permiten reproducir y comparar mejoras sobre la misma particion de dev.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,2712 |
| WER (word error rate) | 0,7871 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un LLM generativo sino un lector OCR, y no se proporcionan comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 5.329.926 parametros; en fp32 ocupa aproximadamente 21 MB y en fp16 unos 11 MB de pesos, a los que se suman los mapas de activacion de las capas convolucionales y recurrentes. La VRAM total depende del tamano de imagen de entrada y del batch, pero es del orden de decenas o pocos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1650) es sobrada; tambien modelos de datacenter (A100, H100) aunque no aportan ventaja para este tamano.
- Cabe en GPU consumer y en CPU: por su tamano, la inferencia en CPU es viable para lotes medios, lo que lo hace adecuado para entornos sin acelerador.
- Opciones de despliegue: no se documentan opciones oficiales; al estar los pesos en safetensors, se puede cargar con PyTorch/onnxruntime y, si se exporta a ONNX, servir con Triton u otros. No se indica soporte de llama.cpp, Ollama, vLLM ni TGI (no aplica a un OCR CRNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k-t4 | 5,3 M | no aplica | 0,2712 (WER 0,7871) | MIT | safetensors en Hugging Face |
| Modelos CRNN CTC de OCR general (p. ej. Kraken / Calamari) | no disponible en la informacion | no aplica | no disponible | dependiente del proyecto | disponible fuera de este documento |
| Modelos OCR comerciales o basados en LLM multimodales | no disponible en la informacion | no disponible | no disponible | propietaria o restringida | APIs o pesos cerrados |

No se dispone de una comparativa cuantitativa con modelos equivalentes de OCR hebreo historico en la informacion proporcionada; la comparativa solo puede hacerse a nivel cualitativo de licencia y formato.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de lectura: el WER de 0,7871 y el CER de 0,2712 sobre dev indican que aproximadamente uno de cada cuatro caracteres es incorrecto; las transcripciones no son aptas para uso documental sin revision humana.
- El conjunto de desarrollo tiene solo 3 paginas (108 lineas), por lo que las metricas tienen alta varianza y no son extrapolables a manuscritos de otras manos, epocas o calidades.
- Dependencia del preprocesado: las metricas se obtuvieron con contraste estirado y decodificacion greedy; cambios en el preprocesado o la decodificacion pueden alterar sustancialmente los resultados.
- Cobertura de idioma y dominio: entrenado con un conjunto sintetico muy especifico (Pinkas, hebreo manuscrito), no hay evidencia de generalizacion a otros alfabetos, idiomas o tipos de documento.
- Licencia: MIT para los pesos del modelo; sin embargo, el corpus Pinkas subyacente tiene licencia CC-BY-4.0, por lo que su uso debe respetar la atribucion a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- Estado del modelo: 0 descargas y 0 likes, publicado y actualizado el 2026-12-31; no hay evidencia de validacion por terceros ni de mantenimiento continuo.
- No dispone de tool calling ni de integracion en agentes; no debe emplearse como LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k-t4
- Dataset sintetico referenciado: cyttic/heb-pinkasglyph-cleansim-f0k3p-llmgen-50k (no se ha proporcionado URL directa)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se ha proporcionado URL directa en la informacion disponible
- Paper o blog del autor: no disponible
