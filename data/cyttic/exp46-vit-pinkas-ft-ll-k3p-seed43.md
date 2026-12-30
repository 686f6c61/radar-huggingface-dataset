# cyttic/exp46-vit-pinkas-ft-ll-k3p-seed43

## Resumen

`cyttic/exp46-vit-pinkas-ft-ll-k3p-seed43` es un modelo de visión por computador especializado en reconocimiento de texto manuscrito histórico (HWR/OCR) mediante un lector CTC con arquitectura Vision Transformer (ViT). Lo desarrolla el usuario `cyttic` como experimento (exp46) dentro de una línea de trabajo centrada en el corpus Pinkas, un conjunto de manuscritos hebreos históricos.

Se trata de un fine-tuning del checkpoint `cyttic/exp46-vit-pre-k3p-k3p`, entrenado con 83 líneas reales de 3 páginas del corpus Pinkas y aumentación de datos activada durante el entrenamiento. Aunque su relevancia fuera del nicho es limitada, es un caso ilustrativo de aplicación de ViT + CTC a transcripción de documentos históricos con pocos datos supervisados.

No es un modelo de lenguaje: no genera texto libre, no soporta tool calling y no tiene capacidades de razonamiento. Es un modelo de reconocimiento de líneas de texto orientado a un dominio muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC, tipo lector de líneas de texto |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors en FP32/FP16 sin GGUF publicado) |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del dataset Pinkas) |
| Licencia | MIT para el modelo; datos Pinkas bajo CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT con cabecera de decodificación CTC, configurado como lector de líneas (line-level reader). Toma como entrada una imagen de línea de texto manuscrito y produce una secuencia de caracteres mediante alineamiento CTC, sin componente de lenguaje ni decodificador autorregresivo. Parte de los pesos del checkpoint `cyttic/exp46-vit-pre-k3p-k3p`, sobre el que se aplica un fine-tuning específico.

El entrenamiento usó 83 líneas reales procedentes de 3 páginas adaptadas del corpus Pinkas, con aumentación activada (`exp42_pinkas/pinkas_augment.py`). La seed del experimento es 43. Los datos subyacentes provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). El repositorio incluye, además de `model.safetensors`, los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento. No se indica en la documentación disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico mediante CTC.
- Salida directa a secuencia de caracteres sin modelo de lenguaje acoplado.
- Decodificación greedy (indicada en la ficha del autor) sobre páginas de evaluación con contraste realzado.
- No soporta tool calling ni function calling.
- No soporta capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible explícitamente; el sesgo de entrenamiento es hacia manuscritos hebreos del corpus Pinkas.
- Capacidad especial: aumentación de datos durante el entrenamiento (script `pinkas_augment.py`).

## Casos de uso

- Digitalización de fondos manuscritos históricos: transcripción línea a línea de documentos de archivo, aprovechando la especialización del modelo sobre el corpus Pinkas y el formato de línea de CTC.
- Investigación académica en Paleografía y Humanidades Digitales: uso como baseline reproducible de un experimento ViT-CTC sobre Pinkas con seed fija (43) y métricas publicadas en `results.json`.
- Pipeline de OCR histórico en bibliotecas y archivos: integración como etapa de reconocimiento de línea tras un segmentador de líneas, con salida CTC directa y sin dependencia de un modelo lingüístico externo.
- Análisis cuantitativo de errores de OCR: el fichero `dev_predictions.tsv` permite comparar hipótesis y referencia para depurar sistemas de reconocimiento en producción.
- Reentrenamiento y ablaciones controladas: el checkpoint sirve como punto de partida para experimentos con más páginas del corpus Pinkas, cambiando seeds o estrategias de aumentación.
- Validación de métodos de aumentación: el uso de `pinkas_augment.py` en un experimento concreto facilita reproducir y contrastar el impacto de la aumentación en CER y WER.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, imágenes con contraste realzado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.2084 |
| WER (Word Error Rate) | 0.6313 |
| Numero de lineas de entrenamiento | 83 (reales) |
| Numero de paginas de entrenamiento | 3 |
| Numero de lineas de evaluacion | 108 (3 paginas) |
| Longitud de contexto | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 88,5 M de parámetros, una estimación razonable es del orden de 0,4 GB en FP32 y por debajo de 0,2 GB en FP16, aunque el dato no está confirmado en el repositorio.
- Tamaño del repositorio: 0,4 GB.
- GPU recomendadas: no indicadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3090, RTX 4090, RTX 4060 Ti) debería poder ejecutar inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido de parámetros, aunque el repositorio no lo confirma.
- Opciones de despliegue: no se publican exportaciones a GGUF ni a formatos de llama.cpp u Ollama. El único formato disponible es safetensors; el despliegue requiere cargar el checkpoint con un runner compatible con ViT + CTC (por ejemplo, un script Python propio o un framework con soporte de cabecera CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp46-vit-pinkas-ft-ll-k3p-seed43` | 88,5 M | no disponible | CER 0,2084 / WER 0,6313 (dev, 108 líneas) | MIT | Hugging Face, safetensors |
| `cyttic/exp46-vit-pre-k3p-k3p` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR manuscrito (p. ej. TrOCR, Kraken, HTR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. La referencia más directa disponible es el checkpoint base `cyttic/exp46-vit-pre-k3p-k3p`, del que este modelo es un fine-tuning, cuyas métricas no aparecen en la ficha.

## Limitaciones y advertencias

- Sesgo hacia el corpus Pinkas: entrenado con 83 líneas reales de 3 páginas, por lo que la generalización fuera de ese dominio es muy limitada.
- Riesgo alto de sobreajuste en un conjunto tan pequeño de datos (83 líneas reales) y con aumentación activada; el CER de 0,2084 y el WER de 0,6313 en dev indican un rendimiento moderado en la propia distribución del experimento.
- Evaluación restringida a 3 páginas y 108 líneas de desarrollo; no hay métricas en un conjunto de test independiente.
- Decodificación greedy exclusivamente; no se reporta búsqueda en haz ni corrección con modelo de lenguaje.
- Capacidades multilingües no documentadas; no debe asumirse soporte para idiomas distintos al del corpus de entrenamiento.
- Licencia MIT para el modelo: uso comercial permitido en principio, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, por lo que hay que respetar la atribución correspondiente.
- El modelo no es un LLM: no debe integrarse en flujos de agentes, tool calling ni generación de texto libre.
- No hay pipeline explícito en el Hub ni exportaciones estándar (GGUF, ONNX, etc.), lo que dificulta el despliegue con herramientas habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-ll-k3p-seed43
- Checkpoint base de pre-entrenamiento/fine-tuning: https://huggingface.co/cyttic/exp46-vit-pre-k3p-k3p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3408618 (referencia indicada en la ficha; URL específica no confirmada en el repositorio)
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
