# cyttic/exp42-ctc-b3-p0ft-k3p-seed44

## Resumen

`exp42-ctc-b3-p0ft-k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR/HTR) especializado en lectura de texto histórico, publicado por el usuario `cyttic` en Hugging Face. Se trata de un modelo con arquitectura de tipo Vision Transformer (ViT) con cabeza CTC (Connectionist Temporal Classification), afinado sobre el modelo base `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con la semilla 44.

El modelo se enmarca en el proyecto "Pinkas pilot" (experimento exp42, run `b3_k3_s44`), orientado a la transcripción de manuscritos del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El repo ocupa 0,3 GB y contiene 87.279.756 parámetros en formato safetensors, junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

Es relevante como ejemplo de pipeline de HTR (Handwritten Text Recognition) sobre documentos históricos con vocabulario y caligrafía específicos, aunque sus métricas actuales (CER 0,4492 y WER 0,9510 sobre 3 páginas de desarrollo) indican un modelo en fase experimental, no listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, procesa imágenes de página) |
| Tipos de cuantizacion | No disponible (solo safetensors en precisión original) |
| Idiomas soportados | No disponibles (texto histórico manuscrito, presumiblemente hebreo por el dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder ViT + cabeza CTC: las imágenes de página se procesan como parches visuales y la salida se decodifica de forma greedy mediante CTC, sin modelo de lenguaje externo. Según la model card, se trata de un *finetune* del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con semilla 44, entrenado sobre 83 líneas reales del Pinkas Dataset correspondientes a 3 páginas de adaptación.

El dataset de origen es el *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF/DPO (no procede en un modelo CTC de OCR). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de página a través de decodificación CTC greedy.
- Transcripción línea a línea de manuscritos históricos del dominio Pinkas.
- Procesamiento de imágenes con contraste estirado (*contrast-stretched*) en el conjunto de desarrollo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión general, audio): solo visión orientada a OCR/HTR; no se documentan otras.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir páginas escaneadas del Pinkas Dataset y generar texto plano alineado con la imagen, útil para proyectos de preservación documental.
- Investigación en HTR: sirve como punto de partida (checkpoint intermedio) para experimentos de ajuste fino con más datos etiquetados del mismo dominio.
- Evaluación comparativa de pipelines OCR: al incluir `results.json` y `dev_predictions.tsv`, permite reproducir métricas CER/WER y comparar contra otros modelos CTC.
- Extracción de texto para motores de búsqueda documental: una vez mejorado el CER, podría alimentar índices de búsqueda sobre corpus manuscritos.
- Anotación asistida: como generador de transcripciones preliminares que un paleógrafo revisa y corrige, reduciendo el coste de etiquetado manual.
- Línea base en benchmarks internos: útil como referencia experimental (`b3_k3_s44`) en comparativas de semillas y configuraciones del proyecto exp42.

## Benchmarks y rendimiento

| Conjunto | Paginas | Lineas | Metrica | Valor |
|---|---|---|---|---|
| Dev (contrast-stretched, greedy) | 3 | 108 | CER | 0,4492 |
| Dev (contrast-stretched, greedy) | 3 | 108 | WER | 0,9510 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en FP32 (87,3 M parámetros × 4 bytes) más overhead de activaciones; el repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en GTX 1060, RTX 2060, RTX 3060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con safetensors; no se documenta conversión a GGUF, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b3-p0ft-k3p-seed44` | 87,3 M | No disponible | CER 0,4492 / WER 0,9510 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos HTR ViT+CTC | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Calidad baja en el conjunto de desarrollo: CER 0,4492 y WER 0,9510 indican que casi la mitad de los caracteres se transcriben incorrectamente; no es apto para producción sin ajuste adicional.
- Evaluación sobre solo 3 páginas y 108 líneas: muestra muy pequeña, con alta varianza y sin validación cruzada documentada.
- Sesgos conocidos: no documentados, pero al entrenarse sobre el Pinkas Dataset hereda la distribución de caligrafías y vocabulario de ese corpus.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario, pero puede producirse inserción/sustitución de caracteres en zonas degradadas.
- Limitaciones de idioma: no se especifica el conjunto de idiomas; presumiblemente hebreo histórico, lo que restringe su uso fuera de ese dominio.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir igual bajo la misma licencia; cualquier producto derivado debe respetar estas condiciones.
- Caveat de producción: el nombre del run (`b3_k3_s44`) y la referencia a "83 real Pinkas lines of 3 adapt page(s)" sugieren un experimento exploratorio, no un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k3p-seed44
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019): https://zenodo.org/records/3474686
