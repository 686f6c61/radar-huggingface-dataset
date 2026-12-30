# cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43

## Resumen

`exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43` es un modelo de vision Transformer (ViT) con cabeza de reconocimiento de texto CTC, desarrollado por el usuario de Hugging Face `cyttic`. Forma parte de la familia de experimentos "Pinkas pilot (exp42)" orientados al reconocimiento automatico de escritura manuscrita historica (HTR) sobre el dataset Pinkas. El modelo se obtiene mediante fine-tuning a partir de `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43`, con semilla 42 y 108 lineas reales de Pinkas procedentes de 3 paginas de adaptacion.

Con 88.496.664 parametros, el checkpoint ocupa aproximadamente 0,4 GB en formato `safetensors` y se publica bajo licencia MIT. Su relevancia practica es acotada: se trata de un experimento de investigacion reciente (creado el 29 de diciembre de 2026) con cero descargas y cero likes en el Hub, sin pipeline declarado y sin resultados de benchmarks publicados. Resulta interesante para investigadores que trabajen en transcripcion de manuscritos hebreos historicos (Pinkas) y quieran reproducir o comparar variantes de fine-tuning de un lector ViT-CTC.

No hay informacion sobre arquitectura exacta del backbone, tamano de contexto o idiomas soportados mas alla de lo que se deduce del dataset Pinkas (texto manuscrito en hebreo historico). El unico rendimiento reportado por el autor es sobre el conjunto de desarrollo: CER 0,2015 y WER 0,6281.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de reconocimiento de texto CTC (lector de lineas manuscritas) |
| Parametros totales | 88.496.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (solo se distribuyen pesos en `safetensors`; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponibles en la model card; por el dataset de origen (Pinkas), orientado a texto manuscrito historico en hebreo |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo es un lector ViT-CTC: un backbone de Vision Transformer que procesa imagenes de lineas manuscritas y emite secuencias de caracteres mediante una cabeza CTC (Connectionist Temporal Classification). Segun la model card, se entrena como fine-tuning del checkpoint `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43` bajo la configuracion `ft_f0k3p_P3_old_ps43_s42`, con semilla 42, empleando 108 lineas reales de Pinkas extraidas de 3 paginas de adaptacion.

El entrenamiento incluye aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`) con rotacion de pliegue A1 (fold 0). Las paginas reservadas para evaluacion (held-out) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni el uso de tecnicas como RLHF o DPO (poco habituales en HTR). Tampoco hay detalles sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea: el modelo transcribe imagenes de lineas manuscritas a secuencias de caracteres mediante decodificacion CTC.
- Orientado especificamente a manuscritos historicos del dataset Pinkas, con condiciones de contraste estirado en evaluacion.
- Decodificacion greedy utilizada en la evaluacion del conjunto de desarrollo.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, funcion calling, agentes, ni capacidades multilingues.
- No se documenta un modo "thinking" ni etiquetas think.
- No se documentan capacidades de audio.

## Casos de uso

- Transcripcion automatica de manuscritos historicos: el modelo convierte imagenes de lineas de manuscritos tipo Pinkas en texto, lo que permite digitalizar colecciones historicas y hacerlas buscables sin transcripcion manual linea a linea.
- Investigacion en HTR (Handwritten Text Recognition): sirve como punto de partida o linea base para experimentos de fine-tuning sobre manuscritos hebreos historicos, comparando variantes de adaptacion con pocas paginas.
- Digitalizacion de archivos comunitarios: aplicable a archivos que contengan libros de actas o registros manuscritos similares al dominio Pinkas, siempre que se valide el dominio antes de produccion.
- Pipeline de extraccion de texto para recuperacion documental: integrado como paso de OCR/HTR previo a la indexacion de documentos historicos.
- Evaluacion y replicacion cientifica: al publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir las metricas reportadas (CER 0,2015 y WER 0,6281) sobre las paginas de desarrollo indicadas.
- Generacion de datos etiquetados asistida: las predicciones del modelo pueden servir como preetiquetado para revision humana en proyectos de transcripcion, reduciendo el coste de anotacion.
- Estudio de robustez frente a aumentos de datos: la configuracion incluye rotacion (fold A1) y contraste estirado, lo que permite analizar el impacto de estas transformaciones en la precision de transcripcion.

## Benchmarks y rendimiento

Unico resultado reportado en la model card (conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2015 |
| WER (Word Error Rate) | 0,6281 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes de HTR) ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 M de parametros, en precision FP32 los pesos ocupan aproximadamente 0,35 GB; en FP16/BF16, alrededor de 0,18 GB, mas memoria para activaciones y lotes. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, RTX 3060, RTX 4090, T4, A100 o H100); no hay requisitos documentados que exijan GPU de datacenter.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas, incluso en CPU para inferencia puntual (latencia mayor).
- Opciones de despliegue: no se documentan en la informacion disponible. Al distribuirse solo en `safetensors`, seria necesario cargarlo con PyTorch o un framework compatible con ViT-CTC; no hay conversiones publicadas a GGUF, Ollama ni despliegues con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada; la ficha solo cubre un checkpoint experimental de la familia `exp45-vit-pinkas` de `cyttic`. Podria compararse con otros experimentos del mismo autor como `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43` (checkpoint base del fine-tuning), pero no hay datos de rendimiento publicados para esa comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43` | 88,5 M | No disponible | CER 0,2015 / WER 0,6281 (dev) | MIT | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El modelo depende del dominio Pinkas y puede degradarse fuera de el.
- Riesgo de alucinacion: en HTR no hay "alucinacion" en sentido generativo, pero la decodificacion CTC puede sustituir o insertar caracteres erroneos; el CER de 0,2015 indica un error de aproximadamente el 20 % de caracteres en desarrollo.
- Limitaciones de contexto e idioma: no hay contexto declarado y no se documentan los idiomas soportados; el dominio es manuscrito historico hebreo del Pinkas Dataset.
- Restricciones de licencia para uso comercial: el modelo se publica bajo MIT, pero el dataset de entrenamiento (Pinkas Dataset, Zenodo 2019) tiene licencia CC-BY-4.0, por lo que conviene revisar obligaciones de atribucion al distribuir derivados.
- Caveat de produccion: es un checkpoint experimental de investigacion con cero descargas, cero likes y sin pipeline declarado; antes de usarlo en produccion conviene validar robustez sobre el dominio objetivo.
- El conjunto de evaluacion es pequeno (3 paginas, 108 lineas) y evaluado con contraste estirado y decodificacion greedy, por lo que las metricas pueden no generalizar a otras condiciones de imagen.
- No se ofrecen cuantizaciones ni integraciones listas para despliegue ligero; habria que construir el pipeline de inferencia manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43
- Perfil del autor: https://huggingface.co/cyttic
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana; CC-BY-4.0): enlace no disponible en la informacion proporcionada.
