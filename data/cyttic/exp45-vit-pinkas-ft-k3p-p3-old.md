# cyttic/exp45-vit-pinkas-ft-k3p-p3-old

## Resumen

exp45-vit-pinkas-ft-k3p-p3-old es un modelo de reconocimiento de texto manuscrito (HTR) basado en Vision Transformer con cabecera CTC, desarrollado por el usuario cyttic. Se trata de un ajuste fino del modelo `cyttic/exp45-vit-pinkas-pre-k3p-p3` (semilla 42) sobre 83 líneas reales del corpus Pinkas, un conjunto de manuscritos históricos hebreos publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana.

El modelo resuelve la lectura automática línea a línea de manuscritos del corpus Pinkas, aplicando aumentación de datos en tiempo de entrenamiento (`pinkas_augment.py`) y evaluación sobre tres páginas de desarrollo con contraste estirado y decodificación greedy. El autor reporta un CER de 0,2056 y un WER de 0,6300 sobre esas 108 líneas de desarrollo.

Es relevante como experimento reproducible de ajuste fino de un lector ViT-CTC sobre un dominio histórico muy específico y con pocos datos (83 líneas), y se distribuye con licencia MIT en formato safetensors con 88.496.664 parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con cabecera CTC (lector de líneas) |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponibles (datos en hebreo histórico del corpus Pinkas, no declarado en metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB con `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC para reconocimiento óptico de escritura manuscrita: la imagen de la línea se codifica con un Vision Transformer y la secuencia de caracteres se decodifica mediante Connectionist Temporal Classification, sin necesidad de segmentación por caracteres. Es un ajuste fino del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p3` con semilla 42, entrenado sobre 83 líneas reales procedentes de 3 páginas de adaptación del corpus Pinkas.

Durante el entrenamiento se aplicó aumentación de datos (`exp42_pinkas/pinkas_augment.py`). La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación greedy, obteniendo CER 0,2056 y WER 0,6300. No se documentan detalles sobre el número total de tokens, composición completa del dataset ni uso de RLHF/DPO, que no aplican a una tarea de reconocimiento supervisado.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea sobre imágenes del corpus Pinkas.
- Salida secuencial mediante CTC, sin segmentación explícita de caracteres.
- Aumentación de datos integrada en el pipeline de entrenamiento para mejorar la robustez con pocos datos.
- Evaluación reproducible con métricas CER y WER y predicciones de desarrollo incluidas en el repo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de páginas manuscritas para construir transcripciones buscables en archivos y bibliotecas.
- Investigación en HTR (Handwritten Text Recognition): sirve como línea base reproducible para comparar estrategias de ajuste fino ViT-CTC sobre datos escasos del dominio.
- Aplicaciones de preservación documental: permite indexar y recuperar contenido de registros históricos hebreos para proyectos de patrimonio cultural.
- Pipeline de anotación asistida: las predicciones del modelo pueden precargarse en una herramienta de transcripción donde un paleógrafo revise y corrija errores.
- Estudio de transferencia desde un pre-entrenamiento específico (`pre-k3p-p3`) a un conjunto pequeño real (`k3p-p3-old`), útil para evaluar el efecto del ajuste fino con 83 líneas.
- Validación experimental de aumentación de datos: el impacto de `pinkas_augment.py` puede medirse comparando este run con otros del mismo autor.
- Prototipado de sistemas de lectura de documentos históricos en entornos de investigación con presupuesto limitado, dado el tamaño de 88,5 millones de parámetros.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 3 páginas de desarrollo (108 líneas), con estirado de contraste y decodificación greedy:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2056 | 3 páginas de desarrollo, 108 líneas, greedy |
| WER | 0,6300 | 3 páginas de desarrollo, 108 líneas, greedy |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 millones de parámetros, en precisión FP32 son aproximadamente 0,35 GB de pesos; en FP16/BF16 unos 0,18 GB. La VRAM real depende del tamaño de la imagen de entrada y del batch, pero previsiblemente cabe en cualquier GPU moderna con varios GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de centro de datos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer reciente (RTX 30/40 series, incluso iGPU con suficiente memoria).
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp u Ollama; al ser un ViT-CTC, el despliegue típico es mediante PyTorch/transformers o un servidor propio de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-ft-k3p-p3-old (este modelo) | 88,5 M | no aplica (imagen) | CER 0,2056 / WER 0,6300 en dev | MIT | Hugging Face |
| cyttic/exp45-vit-pinkas-pre-k3p-p3 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Modelos HTR genéricos (p. ej. Kraken, Calamari) | no disponible | no aplica | no disponible | no disponible en esta ficha | no disponible |

No hay datos sufientes para una comparativa cuantitativa con alternativas; las referencias disponibles del autor corresponden al checkpoint base del que deriva.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en líneas del corpus Pinkas; su rendimiento fuera de ese dominio no está validado.
- Entrenado con solo 83 líneas reales de 3 páginas de adaptación, por lo que el riesgo de sobreajuste es alto y el CER de 0,2056 en desarrollo no garantiza generalización a otras páginas o manuscritos.
- El WER de 0,6300 señala un error elevado a nivel de palabra, adecuado para asistencia humana pero no para transcripción automática sin revisión.
- La evaluación se realizó con estirado de contraste y decodificación greedy; el rendimiento puede variar con otras condiciones de imagen o decodificación (p. ej. beam search).
- No se documentan sesgos, composición del dataset ni idiomas más allá del corpus Pinkas.
- No se especifican requisitos de versión de librerías ni configuración de inferencia, lo que dificulta la reproducibilidad inmediata.
- Licencia MIT: permite uso comercial, pero el dataset de origen (Pinkas, CC-BY-4.0) impone atribución si se redistribuyen datos derivados.
- No dispone de capacidades de generación, tool calling ni agentes; debe integrarse en un pipeline específico de HTR.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p3-old
- Modelo base del que deriva: `cyttic/exp45-vit-pinkas-pre-k3p-p3` (referenciado en la model card)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Script de aumentación: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card)
- Repositorio de resultados: `results.json`, `dev_predictions.tsv` y log de entrenamiento incluidos en el repositorio de Hugging Face
