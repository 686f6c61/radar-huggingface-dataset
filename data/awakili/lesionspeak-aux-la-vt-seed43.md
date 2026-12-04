# awakili/LesionSpeak-Aux-LA-VT-seed43

## Resumen

LesionSpeak Aux-LA-VT-seed43 es un adaptador PEFT (LoRA) publicado por el autor awakili sobre el modelo multimodal LLaVA-v1.5-7B, especializado en la generación de hallazgos radiológicos a partir de imágenes de resonancia magnética cerebral. No es un modelo independiente: requiere la arquitectura original de LLaVA-v1.5-7B y su torre de visión CLIP ViT-L/14-336, e incluye adaptadores LoRA tanto en el decodificador como en el codificador visual, además del proyector multimodal entrenado.

El adaptador forma parte del trabajo LesionSpeak, publicado en la revista *Smart Health* 42 (2026), y se distribuye como uno de los checkpoints seleccionados de un entrenamiento con tres semillas (42, 43 y 44). El modelo resuelve una tarea muy concreta: dado un montaje 2×2 de cuatro planos axiales de una MRI 3D y la identidad de la secuencia de adquisición, genera un informe de hallazgos en inglés mediante inferencia por etapas (primero hemisferio, luego compartimentos y finalmente el hallazgo).

Su relevancia es acotada y de investigación: el propio autor advierte que no se realizó evaluación clínica con lectores, que las métricas publicadas son de similitud textual y que los datos de entrenamiento están enriquecidos en lesiones. Se trata de un artefacto de investigación reproducible (semilla 43, decodificación greedy determinista) más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-v1.5-7B (transformer multimodal) con adaptadores LoRA en decodificador y codificador visual; torre de visión CLIP ViT-L/14-336 |
| Parametros totales | No disponible (el adaptador suma 115.089.408 parametros entrenables: 79.953.920 en decodificador, 14.155.776 en visión y 20.979.712 en proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite de contexto durante la inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 2 Community License (el código del repositorio es Apache-2.0, que no sustituye los términos del modelo ni de los datos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 (alpha 64, dropout 0.05) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo base es LLaVA-v1.5-7B, un transformer multimodal que combina un decodificador de lenguaje (Vicuna/Llama 2) con una torre de visión CLIP ViT-L/14-336 conectada mediante un proyector multimodal. Este adaptador añade LoRA en el decodificador (79.953.920 parámetros entrenables), LoRA en el codificador visual (14.155.776) y el proyector entrenado (20.979.712). La inicialización de la torre de visión debe realizarse antes de cargar el adaptador, y el checkpoint requiere la arquitectura original del repositorio de código vinculado.

El entrenamiento utilizó 1.938 registros imagen-informe a nivel de secuencia, derivados de cohortes AutoRG-Brain con enriquecimiento en lesiones. El checkpoint seleccionado es el paso 484, elegido por mínima pérdida teacher-forced en validación simple con el desempate más temprano. La semilla de entrenamiento es la 43 y la inferencia usa decodificación greedy determinista con 256 tokens nuevos por turno. El protocolo de inferencia es por etapas: se predice primero el hemisferio, después los compartimentos representados y finalmente el hallazgo, usando las propias respuestas previas; no se proporciona máscara ni respuesta de lesión en la inferencia. El renderizado de la MRI muestrea cuatro planos axiales en las fracciones 0,2, 0,4, 0,6 y 0,8 de la extensión no nula y construye un montaje de 336 píxeles en 2×2, con la identidad de secuencia como metadato.

## Capacidades

- Generación de texto descriptivo en inglés a partir de imágenes médicas (MRI cerebral) y metadatos de secuencia.
- Descripción estructurada por etapas: hemisferio, compartimentos y hallazgo final.
- Procesamiento de montajes de cuatro planos axiales extraídos de volúmenes 3D en formato `.nii` o `.nii.gz`.
- Generación determinista con decodificación greedy, lo que facilita la reproducibilidad.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso más allá de la inferencia por etapas descrita.
- Multilingüismo limitado al inglés.
- Sin modo de razonamiento explícito, visión general, audio ni otras capacidades especiales documentadas.

## Casos de uso

- Investigación en generación de informes radiológicos: el adaptador permite reproducir el protocolo del paper sobre cohortes AutoRG-Brain y comparar variantes de semilla (42/43/44) con decodificación determinista.
- Evaluación de métricas de similitud textual en imagen médica: sirve para estudiar BLEU, ROUGE-L y BERTScore en tareas de captioning radiológico con montajes 2×2.
- Estudio de sesgos y alucinación en modelos multimédicos médicos: la advertencia del autor sobre hallazgos no soportados lo convierte en un caso de análisis de errores controlado.
- Demostración local con frontend React: el repositorio incluye una interfaz web para subir MRI desidentificadas y generar hallazgos, útil para validación interna en entornos de investigación.
- Análisis de la influencia de la secuencia de adquisición como metadato: el modelo recibe la identidad de secuencia, lo que permite estudiar cómo condiciona la generación.
- Reproducibilidad de experimentos: el archivo `provenance.json` registra el checksum de los pesos y los detalles de selección, lo que facilita la auditoría de resultados.
- Formación y docencia en IA médica: como ejemplo de adaptación PEFT sobre un modelo multimodal con limitaciones explícitas documentadas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la media y desviación estándar muestral entre las tres semillas (42/43/44) sobre 580 registros de test, no a este checkpoint concreto ni a un intervalo de confianza.

| Metrica | Media ± desviacion estandar (3 semillas) |
|---|---|
| BLEU-1 | 30,89 ± 1,16 |
| BLEU-4 | 10,46 ± 0,74 |
| ROUGE-L | 34,00 ± 0,95 |
| BERTScore-F1 | 57,27 ± 0,59 |
| Acuerdo de lateralidad con texto de referencia | 70,48 ± 2,59 % (402 registros elegibles) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: se recomienda una GPU CUDA con 24 GB de VRAM para ejecutar el modelo base más el adaptador.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 24 GB encajan A100 40/80 GB, H100, RTX 3090, RTX 4090 o L40S.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090), aunque el autor solo indica el umbral de 24 GB.
- Opciones de despliegue: el repositorio proporciona un servidor local (`python frontend/server.py --seed 43`) y un frontend React; no hay endpoint de inferencia alojado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- La primera ejecución descarga los pesos del modelo base y del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionSpeak Aux-LA-VT-seed43 | Adaptador sobre LLaVA-v1.5-7B (115 M entrenables) | 2.048 tokens | Adaptador PEFT multimodal médico | Llama 2 | Hugging Face + repo de código |
| LLaVA-v1.5-7B (base) | 7 B | 4.096 tokens (configuración habitual del modelo base) | Modelo multimodal general | Llama 2 | Hugging Face |
| Otros adaptadores médicos sobre LLaVA | No disponible | No disponible | Adaptador PEFT | Variable | No disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no se realizó evaluación clínica con lectores; la similitud textual y el acuerdo de lateralidad no equivalen a precisión clínica.
- Los montajes dispersos de cuatro planos pueden omitir hallazgos presentes en el volumen completo.
- Los hallazgos generados pueden contener afirmaciones no respaldadas por la imagen (alucinación).
- Los datos proceden de cohortes AutoRG-Brain enriquecidas en lesiones; el rendimiento en casos normales y en instituciones externas no está establecido.
- La partición de test ya había sido examinada previamente, por lo que no constituye una evaluación confirmatoria intacta.
- Idioma limitado al inglés.
- Licencia Llama 2 Community License con sus requisitos de uso aceptable; el código Apache-2.0 del repositorio no sustituye los términos del modelo ni de los datos.
- El acceso a los datos sigue sujeto a los términos de AutoRG-Brain y de sus conjuntos de datos de origen.
- No es un modelo autónomo: requiere la arquitectura LLaVA-v1.5-7B y la inicialización de la torre de visión antes de cargar el adaptador.
- No hay endpoint de inferencia alojado; el despliegue es local.

## Enlaces

- Hugging Face: https://huggingface.co/awakili/LesionSpeak-Aux-LA-VT-seed43
- Paper (Smart Health 42, 2026, 100734): https://doi.org/10.1016/j.smhl.2026.100734
- Código y frontend local: https://github.com/Binwakil/LesionSpeak
- Modelo base LLaVA-v1.5-7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
