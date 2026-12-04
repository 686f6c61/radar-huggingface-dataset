# awakili/LesionSpeak-Aux-LA-VT-seed42

## Resumen

LesionSpeak Aux-LA-VT (seed 42) es un adaptador PEFT, no un modelo autónomo, construido sobre LLaVA-v1.5-7B y especializado en la generación de hallazgos radiológicos a partir de imágenes de resonancia magnética cerebral. Lo desarrolla el autor awakili en el contexto del trabajo LesionSpeak, publicado en Smart Health 42 (2026), y su objetivo es transformar un VLM generalista en un asistente que describa lateralidad, compartimentos afectados y hallazgos de lesión en estudios de RM.

El adaptador combina LoRA en el decodificador, LoRA en el codificador visual y un proyector multimodal entrenado, siempre requiriendo la arquitectura original de LLaVA-v1.5-7B y su torre CLIP ViT-L/14-336. El pipeline es de tipo image-text-to-text y el modelo base aporta los aproximadamente 7.000 millones de parámetros del conjunto; el adaptador añade unos 115 millones de parámetros entrenables.

Su relevancia es doble: por un lado demuestra un flujo de trabajo de ajuste fino multimodal sobre datos médicos con selección de checkpoint por pérdida de validación; por otro, expone de forma explícita limitaciones de evaluación clínica. La licencia Llama 2 y el carácter de solo investigación condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-v1.5-7B (Vicuna/Llama 2) con torre CLIP ViT-L/14-336 y proyector multimodal; adaptador PEFT con LoRA en decodificador y codificador visual |
| Parametros totales | Aproximadamente 7.000 millones en el modelo base; adaptador con 115.089.408 parametros entrenables (79.953.920 decodificador, 14.155.776 vision, 20.979.712 proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-v1.5-7B: un codificador visual CLIP ViT-L/14-336 conectado mediante un proyector multimodal a un decodificador basado en Vicuna/Llama 2. Sobre esta base se aplican adaptadores LoRA de rango 32 y alpha 64 con dropout 0,05, tanto en el decodificador como en el codificador visual, además de un proyector multimodal entrenado. El adaptador no incluye los pesos del modelo base ni la torre visual, que deben inicializarse por separado antes de cargarlo.

El entrenamiento utilizó 1.938 registros secuencia-informe derivados de cohortes enriquecidas en lesiones procedentes de AutoRG-Brain. El checkpoint seleccionado es el paso 484, elegido por mínima pérdida de validación con teacher forcing y desempate por el más temprano. El protocolo de inferencia es por etapas: predice hemisferio, luego compartimentos representados y finalmente el hallazgo, usando sus propias respuestas previas. La decodificación es greedy, con 256 tokens nuevos por turno y un límite de contexto de 2.048 tokens. No se aporta máscara ni respuesta de lesión en inferencia.

## Capacidades

- Generación de texto descriptivo de hallazgos radiológicos a partir de montajes 2x2 de cuatro planos axiales de RM cerebral.
- Razonamiento por etapas: lateralidad, compartimentos afectados y hallazgo final de forma secuencial.
- Procesamiento de imagen médica 3D convertida a montaje 2D de 336 píxeles.
- Uso de metadatos de secuencia de adquisición como entrada auxiliar.
- Decodificación determinista con greedy decoding, reproducible para una semilla dada.
- Capacidades multilingües: solo inglés.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigación en generación de informes de RM cerebral: el adaptador permite reproducir el pipeline de LesionSpeak para estudiar la calidad de hallazgos generados frente a informes de referencia en cohortes de investigación.
- Evaluación de ajuste fino multimodal médico: sirve como caso de estudio de LoRA en decodificador y codificador visual con selección de checkpoint por pérdida de validación.
- Demostración local con frontend React: el repositorio incluye un servidor local que permite subir un volumen `.nii` o `.nii.gz` desidentificado y generar un hallazgo, útil para validación cualitativa interna.
- Análisis de concordancia de lateralidad: el modelo predice hemisferio de forma explícita, lo que permite medir concordancia con la referencia en estudios metodológicos.
- Estudio de robustez de montajes 2D: al convertir volúmenes 3D en cuatro planos axiales, es adecuado para investigar cómo afecta el muestreo espacial a la detección de hallazgos.
- Reproducibilidad de resultados: con semilla fija y decodificación greedy, permite replicar experimentos y comparar configuraciones de adaptadores.
- Formación y docencia en IA médica: sirve para ilustrar las limitaciones de métricas de similitud de texto frente a evaluación clínica real.

## Benchmarks y rendimiento

Resultados publicados como media y desviación estándar de muestra entre las tres semillas liberadas (42/43/44) sobre 580 registros de test; no corresponden a este checkpoint individual ni constituyen un intervalo de confianza.

| Metrica | Resultado |
|---|---|
| BLEU-1 | 30,89 ± 1,16 |
| BLEU-4 | 10,46 ± 0,74 |
| ROUGE-L | 34,00 ± 0,95 |
| BERTScore-F1 | 57,27 ± 0,59 |
| Concordancia de lateralidad con el texto de referencia | 70,48 ± 2,59 % (402 registros elegibles) |

## Requisitos de hardware

- VRAM recomendada: 24 GB en GPU CUDA para el pipeline completo con el modelo base de 7B y el adaptador.
- GPU recomendadas: tarjetas de 24 GB o más, como RTX 3090, RTX 4090, A10G, A100 o H100; el autor no detalla configuraciones adicionales.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM; no se documenta para tarjetas de 8-16 GB.
- Opciones de despliegue: servidor local incluido en el repositorio (`python frontend/server.py --seed 42`) con frontend React; no hay endpoint de inferencia alojado en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio del adaptador ocupa 0,4 GB; los pesos del modelo base se descargan aparte en la primera ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionSpeak Aux-LA-VT (este) | ~7B base + 115M adaptador | 2.048 | Generación de hallazgos de RM cerebral sobre LLaVA-v1.5 | Llama 2 | Adaptador PEFT en Hugging Face |
| LLaVA-v1.5-7B | ~7B | 4.096 (según model card del base) | VLM generalista imagen-texto | Llama 2 | Pesos completos en Hugging Face |
| Otros adaptadores médicos sobre LLaVA | no disponible | no disponible | Ajuste fino multimodal médico | variable | variable |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo para investigación: no se realizó evaluación con lectores clínicos; las métricas de similitud de texto y concordancia de lateralidad no equivalen a precisión clínica.
- Riesgo de alucinación: los hallazgos generados pueden contener afirmaciones no respaldadas por la imagen.
- Los montajes dispersos de cuatro planos axiales pueden omitir hallazgos presentes en el volumen completo.
- Cohorte enriquecida en lesiones derivada de AutoRG-Brain; no se ha establecido el rendimiento en casos normales ni en instituciones externas.
- La partición de test ya había sido examinada previamente, por lo que no constituye una evaluación confirmatoria independiente.
- Idioma limitado a inglés.
- Licencia Llama 2 con requisitos de uso aceptable; la licencia Apache-2.0 del repositorio de código no sustituye los términos del modelo ni de los datos.
- El acceso a los datos sigue sujeto a los términos de AutoRG-Brain y de sus conjuntos de origen.
- No incluye pesos del modelo base, imágenes de entrenamiento, máscaras, hallazgos ni identificadores de pacientes.
- No dispone de endpoint de inferencia alojado; requiere despliegue local.

## Enlaces

- Hugging Face: https://huggingface.co/awakili/LesionSpeak-Aux-LA-VT-seed42
- Modelo base: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Paper (DOI): https://doi.org/10.1016/j.smhl.2026.100734
- Código y frontend local: https://github.com/Binwakil/LesionSpeak
- Instrucciones del frontend: https://github.com/Binwakil/LesionSpeak#try-the-model-in-your-browser
