# dlwj/inkmorph-ocr-qwen25vl-3b-lora

## Resumen

InkMorph v4 es un adaptador LoRA de rango 32 sobre Qwen2.5-VL-3B-Instruct, desarrollado por el usuario dlwj para reconocimiento óptico de caracteres (OCR) de escritura manual libre y desordenada en inglés y chino, además de generar descripciones estructuradas en JSON tipo "sketch-prompt". El adaptador se entrena sobre 6.400 muestras reales de escritura humana procedentes de los conjuntos GNHK (inglés) y CASIA-OLHWDB (chino), y constituye la primera etapa del pipeline InkMorph v4.

La relevancia de esta ficha reside en su eficiencia: con solo 86,61 MiB de pesos LoRA (r=32, alpha=64) aplicados sobre un modelo base de 3B parámetros, alcanza un 81,0% de exact match en un benchmark sellado de 200 muestras disjuntas por escritor, superando al adaptador equivalente de 7B del mismo autor (78,0%) con la mitad de VRAM. En cuantización 4-bit NF4 ocupa 2,26 GiB en una NVIDIA L4, lo que lo hace viable en GPUs de consumo y en entornos de inferencia con recursos limitados.

El modelo base Qwen2.5-VL-3B-Instruct aporta la arquitectura vision-language y la ventana de contexto; el adaptador añade la especialización en caligrafía. La licencia del adaptador es Apache-2.0, pero el uso combinado con el modelo base queda sujeto a la Qwen Research License, un caveat importante para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen2.5-VL-3B-Instruct; rango 32, alpha 64, dropout 0.05, target en proyecciones LLM (q_proj, k_proj, v_proj, o_proj) y visión (qkv, proj) |
| Parametros totales | Modelo base: 3B (aproximado, no confirmado en la información); adaptador LoRA: 86,61 MiB de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (referencia) y 4-bit NF4 (validado en evaluación EXP-102) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Adaptador: Apache-2.0; modelo combinado: Qwen Research License |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json (PEFT) |

## Arquitectura y entrenamiento

El adaptador se inyecta en Qwen2.5-VL-3B-Instruct, un transformer vision-language que procesa pares imagen-texto. La LoRA de rango 32 con alpha 64 y dropout 0.05 se aplica tanto a las proyecciones de atención del bloque de lenguaje (q_proj, k_proj, v_proj, o_proj) como a las del codificador visual (qkv, proj), de modo que el ajuste afecta simultáneamente a la representación visual y a la generación textual. El entrenamiento usa pérdida solo en tokens del asistente (labels = -100 en tokens de usuario e imagen), lo que concentra el aprendizaje en la salida OCR y JSON.

Los datos de entrenamiento son 6.400 muestras reales de escritura humana: 3.200 de GNHK en inglés y 3.200 de CASIA-OLHWDB en chino. El schedule es AdamW con cosine en dos etapas: 120 pasos a lr=2e-4 seguidos de un pulido a lr=1e-4, con grad_accum=16; el mejor checkpoint se sitúa en el paso acumulado 180. La evaluación se realiza estrictamente disjunta por escritor sobre 100 palabras GNHK y 100 caracteres/palabras CASIA-OLHWDB no vistos. El autor recomienda llamar a merge_and_unload() antes de servir para eliminar la sobrecarga de PEFT, que cuantifica en -0,72 s por llamada en una L4.

## Capacidades

- OCR de escritura manual libre en inglés y chino, incluyendo caligrafía desordenada o poco legible.
- Generación de JSON estructurado con descripciones tipo sketch-prompt a partir de la imagen.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Salida consistente en formato JSON: 100% de JSON válido en el benchmark del autor.
- Manejo bilingüe en y zh con supresión de fugas de idioma (0 fugas zh→en en la evaluación reportada).
- Cuantización 4-bit NF4 sin degradación de precisión respecto a BF16 según la comprobación EXP-102 (93,8% exact match en 32 muestras).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de archivos manuscritos: el adaptador transcribe palabras y caracteres de documentos escaneados en inglés y chino, con un CER de 0,072 en inglés y 0,155 en chino en el benchmark del autor, adecuado para pipelines de archivística y preservación documental.
- Procesamiento de formularios y notas manuscritas: integrado en un pipeline de visión, extrae texto de campos rellenados a mano y lo serializa en JSON, lo que facilita su consumo por sistemas posteriores.
- Reconocimiento en dispositivos con recursos limitados: con 2,26 GiB en NF4 sobre una L4, puede desplegarse en GPUs de consumo o en el borde para aplicaciones de digitalización en tiempo real.
- Anotación automática de datasets de caligrafía: el modelo genera transcripciones y descripciones estructuradas que pueden servir como preetiquetado para revisión humana en proyectos de OCR.
- Aplicaciones educativas de lectura de caligrafía: permite evaluar o transcribir ejercicios manuscritos de estudiantes en contextos bilingües inglés-chino.
- Generación de descripciones estructuradas para búsqueda: el JSON de sketch-prompt producido puede indexarse para búsqueda semántica de bocetos o documentos manuscritos.
- Etapa 1 de un pipeline generativo: según el autor, este adaptador es la primera fase de InkMorph v4, cuyo par Morph LoRA (etapa 3) se enlaza por separado; útil en flujos que combinan OCR con generación o transformación de imagen.

## Benchmarks y rendimiento

Evaluación sellada de 200 muestras disjuntas por escritor (100 GNHK EN + 100 CASIA-OLHWDB ZH), según la model card:

| Modelo | VRAM pesos (BF16) | Exact All (200) | Exact EN (100) | Exact ZH (100) | CER EN | CER ZH | JSON válido | Fugas ZH→EN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-VL-3B-Instruct congelado | 8,01 GB | 56,0% | 66,0% | 46,0% | 0,148 | 0,541 | 100,0% | 2 |
| inkmorph-ocr-qwen25vl-7b-lora (v3) | 16,60 GB | 78,0% | 72,0% | 84,0% | — | — | 100,0% | 1 |
| inkmorph-ocr-qwen25vl-3b-lora (v4) | 8,01 GB (2,26 GiB NF4) | 81,0% | 78,0% | 84,0% | 0,072 | 0,155 | 100,0% | 0 |

Comprobación adicional en 4-bit NF4 (EXP-102, 32 muestras no vistas, NVIDIA L4): 93,8% exact match (15/16 EN, 15/16 ZH), 2,26 GiB de VRAM y sin degradación frente a BF16 según el autor.

## Requisitos de hardware

- VRAM de pesos en BF16: 8,01 GB para el modelo base de 3B (según la tabla del autor).
- VRAM en 4-bit NF4: 2,26 GiB, medido en una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (validada por el autor); por tamaño, cabe en GPUs de consumo con al menos 8 GB en BF16 y en torno a 3-4 GB en NF4.
- Despliegue: transformers + peft (merge_and_unload() recomendado antes de servir); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: el autor cuantifica una sobrecarga de PEFT de -0,72 s por llamada en L4 al aplicar merge_and_unload(); no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact All (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkmorph-ocr-qwen25vl-3b-lora (v4) | 3B (base) + LoRA 86,61 MiB | No disponible | 81,0% | Apache-2.0 (adaptador) / Qwen Research (combinado) | Hugging Face, 36 descargas |
| inkmorph-ocr-qwen25vl-7b-lora (v3) | 7B (base) + LoRA | No disponible | 78,0% | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct congelado | 3B | No disponible | 56,0% | Qwen Research License | Hugging Face |

No se dispone de comparación con otros sistemas OCR de escritura manual (por ejemplo, TrOCR o PaddleOCR) en la información proporcionada.

## Limitaciones y advertencias

- El benchmark del autor es propio (200 muestras, 100 por idioma) y no procede de una evaluación independiente; los resultados deben tomarse con cautela.
- Solo cubre inglés y chino; no se documenta soporte para otros idiomas ni para escritura mixta más allá de esos dos.
- Riesgo de alucinación inherente a los modelos generativos: la salida es texto libre condicionado por la imagen, aunque el autor reporta 100% de JSON válido en su evaluación.
- La licencia del adaptador es Apache-2.0, pero el uso combinado con Qwen2.5-VL-3B-Instruct queda sujeto a la Qwen Research License, que puede restringir el uso comercial; para una pila totalmente Apache-2.0 el autor remite al adaptador de 7B.
- No se documentan sesgos específicos ni evaluación de robustez ante caligrafías fuera de la distribución de GNHK y CASIA-OLHWDB.
- El adaptador requiere cargar el modelo base de 3B; no es un modelo autónomo.
- No hay información sobre longitud de contexto, throughput ni latencia absoluta, lo que limita la planificación de capacidad en producción.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy temprana y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/inkmorph-ocr-qwen25vl-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Evaluaciones y contact sheet: https://huggingface.co/datasets/dlwj/inkmorph-v3-evals
- Adaptador de 7B (v3, Apache-2.0): https://huggingface.co/dlwj/inkmorph-ocr-qwen25vl-7b-lora
- Par Morph LoRA (etapa 3): https://huggingface.co/dlwj/inkmorph-ltx2b-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/inkmorph-freehand-dataset-v3
