# cyttic/hmt-trocrscratchreg-geom3-s42

## Resumen

`cyttic/hmt-trocrscratchreg-geom3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic dentro de un estudio de aumentación de datos denominado `htr-metrics-transfer`. Se trata de un modelo TrOCR entrenado desde cero (*scratch*) con cabeza de clasificación CTC y sin regularización, evaluado bajo la configuración experimental `geom3` con semilla 42. Su dominio objetivo es el hebreo (`he`), y está pensado para transcribir líneas o regiones de texto manuscrito en hebreo.

Con 22,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto que puede ejecutarse en hardware muy modesto. Su relevancia es fundamentalmente experimental: forma parte de una comparativa sistemática sobre cómo distintas estrategias de aumento geométrico afectan a las métricas de HTR. Los resultados reportados (CER 0,1974 y WER 0,7280 sobre el conjunto de test HHD Option-B) indican que el modelo transcribe carácter a carácter con una tasa de error razonable, pero la tasa de error a nivel de palabra es alta, lo que sugiere que el modelo no usa modelo de lenguaje en la decodificación.

No hay pipeline declarado en el Hub ni resultados de benchmarks estándar (MMLU, HumanEval, etc.); las únicas métricas disponibles son las del propio dominio HTR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo TrOCR con cabeza CTC (entrenado desde cero) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una instancia de TrOCR (Transformer Optical Character Recognition) entrenada desde cero (*scratch*) y configurada con una cabeza CTC (*Connectionist Temporal Classification*). El nombre del modelo codifica además una variante sin regularización (`reg` ausente o desactivada en la configuración, según la nomenclatura `trocrscratchreg`) y el uso de un esquema de aumento geométrico denominado `geom3`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de etapas de RLHF o DPO (son técnicas habituales en modelos de lenguaje, no en HTR).

Según la model card, el entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo (*dev writers*). La evaluación se hizo sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje. Ello explica la asimetría entre el CER (0,1974) y el WER (0,7280): sin LM, la corrección de errores a nivel de palabra es limitada. La evaluación se enmarca en el estudio `htr-metrics-transfer`, cuyos resultados detallados se recogen en el archivo `results.json` del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea o región de imagen.
- Decodificación CTC greedía sin modelo de lenguaje (LOUT/CTC greedy), lo que permite transcribir sin dependencia de un LM externo.
- Entrenamiento específico para manejo de variaciones geométricas (`geom3`), lo que sugiere cierta robustez frente a rotaciones, escalados o distorsiones de la imagen.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general (VQA), tool calling, agentes ni soporte multilingüe más allá del hebreo.
- No se documenta modo *thinking* ni ninguna capacidad especial adicional.

## Casos de uso

- Investigación en HTR: el modelo sirve como punto de comparación en estudios sistemáticos sobre aumento geométrico y transferencia de métricas, ya que su configuración (`geom3`, semilla 42) es reproducible y está definida dentro de un protocolo común.
- Digitalización de archivos manuscritos en hebreo: puede transcribirse líneas de manuscritos escaneados para generar borradores de texto que luego se revisan manualmente, aprovechando su bajo coste de cómputo.
- Procesamiento de colecciones históricas: con 22 M de parámetros y 0,1 GB de pesos, se puede desplegar en servidores modestos para pasadas iniciales sobre grandes volúmenes de imágenes.
- Prototipado de pipelines de OCR manuscrito: al no requerir LM externo, permite integrarse en arquitecturas donde la etapa de rescorado se añade después.
- Análisis de sensibilidad a transformaciones de imagen: las variantes `geom3` permiten medir empíricamente el impacto de aumentaciones geométricas en la tasa de error de carácter.
- Generación de datos sintéticos de entrenamiento o validación cruzada entre escritores: el split documentado (excluyendo *dev writers*) permite diseñar experimentos de generalización a escritores no vistos.
- Evaluación comparativa con modelos TrOCR preentrenados: al ser un modelo entrenado desde cero, sirve como línea base para medir cuánto aporta el preentrenamiento en hebreo manuscrito.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la propia model card (dominio HTR, conjunto HHD Option-B test, decodificación greedy sin LM):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1974 |
| WER (Word Error Rate) | 0,7280 |
| Decodificacion | Greedy, sin modelo de lenguaje |
| Conjunto de evaluacion | HHD Option-B (test) |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,4 M de parámetros (~90 MB en FP32, ~45 MB en FP16/BF16). Cabe en cualquier GPU consumer incluso con margen amplio, y es viable en CPU.
- GPU recomendadas: no es necesario hardware de datacenter. Una RTX 3060 o superior ejecutaría inferencia con holgura; incluso GPUs integradas o CPU modernas son suficientes para lotes pequeños.
- GPU consumer: sí, cabe en cualquier GPU consumer (RTX 20/30/40, GTX 16xx, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un modelo safetensors de tipo TrOCR, es desplegable con Hugging Face `transformers` (clase de modelo TrOCR con cabeza CTC) y `optimum`; no hay versión GGUF publicada, aunque puede convertirse si se dispone del script correspondiente. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. A este tamaño y en GPU consumer, la latencia por línea debería ser del orden de milisegundos, pero no hay datos publicados.

## Comparativa con modelos similares

No hay información suficiente en la fuente para elaborar una comparativa con modelos TrOCR genéricos o HTR en hebreo, ya que no se han proporcionado parámetros de estos otros modelos. Se indica "no disponible" en cuanto a comparativa cuantitativa.

| Modelo | Parametros | Contexto | CER (HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-geom3-s42 | 22,4 M | no disponible | 0,1974 | CC-BY-NC-SA-4.0 | Hub, 0 descargas |
| TrOCR base (referencia general) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y requiere compartir igual. No apto para producción comercial sin permiso expreso del autor.
- WER elevado (0,7280): sin un modelo de lenguaje que rescorе, la salida a nivel de palabra será ruidosa en aplicaciones que requieran exactitud.
- Dominio estrecho: solo hebreo y solo texto manuscrito; no se documenta cobertura de impreso ni de otros idiomas.
- Sin modelos cuantizados publicados: aunque el tamaño es reducido, no hay versiones GGUF ni ONNX listadas, lo que limita el despliegue en ciertos entornos (Ollama, llama.cpp).
- Autor con nula tracción en el Hub (0 descargas, 0 likes): no se garantiza mantenimiento, soporte ni corrección de errores.
- Los datos de evaluación provienen de un único experimento (semilla 42, augmentación `geom3`): no se reporta varianza entre semillas, por lo que la generalización de estos números es incierta.
- No hay pipeline declarado en el Hub: el uso requiere conocer la arquitectura TrOCR con cabeza CTC y cargar el modelo manualmente.
- Riesgo de alucinación: aplicable en OCR como generación errónea de caracteres cuando la imagen es ilegible; sin LM ni umbral de confianza, no hay mecanismo de rechazo empírico documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-geom3-s42
- Dataset de entrenamiento (referenciado en la model card): `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Resultados detallados: `results.json` en el repositorio del modelo (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la búsqueda web.
