# kongclaves/aerocause-qwen3-4b-v2-lora

## Resumen

AeroCause-4B-v2 es un adaptador LoRA de 4B parámetros, con versión GGUF lista para `llama.cpp`, construido sobre el modelo base Qwen/Qwen3-4B-Base por el usuario kongclaves. Está especializado en el análisis de causas raíz de incidentes de seguridad aérea, triaje de peligros críticos y debriefing operativo no punitivo, todo ello anclado en la taxonomía oficial del NASA Aviation Safety Reporting System (ASRS).

El modelo se entrenó de extremo a extremo con la plataforma Adaption (Adaptive Data Blueprint, mitigación de alucinaciones, deduplicación, Expand/Localize, Preference Pairs, Visualize y AutoScientist) para el HackCulture × Adaption Adaptive Intelligence Challenge. Su interés radica en que demuestra que un modelo de 4B parámetros con aumento de datos específico de dominio (15k de dominio + 5k generales) puede pasar de un 33,5% a un 81,3% de Domain Win Rate en la categoría Transportation, superando a alternativas de mayor tamaño en esa tarea concreta.

La ficha se centra en la versión inglesa v2, que según el autor alcanzó el primer puesto en Transportation con un 81,3% de Domain WR y un 86,8% de Task WR, verificado sobre un holdout congelado de 2021-2022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA sobre Qwen/Qwen3-4B-Base |
| Parametros totales | 4B (modelo base); el adaptador LoRA se configura con r=64, alpha=128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador GGUF para llama.cpp); cuantizaciones concretas no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 entrenado durante 3 épocas sobre Qwen/Qwen3-4B-Base. El entrenamiento empleó un dataset híbrido de 2.400 filas verificadas más 15.000 filas de dominio de transporte y 5.000 filas de instrucciones generales, según la ablación documentada en la model card. El proceso completo se ejecutó con AutoScientist de Adaption (run ID 025830aa-eaec-4a8a-a5e9-85b496ac78e2).

La innovación técnica destacable es el pipeline de "Verified-Label Hybrid": tras pasar 2.400 informes ASRS por Adaptive Data (que elevó la calidad de grado B a A pero introdujo 40,2% de deriva en Primary Problem y 95,4% en Contributing Factors), se aplicó un paso determinista de re-grounding (`eval/reground_adapted.py`) que preserva el 100% de las cabeceras de taxonomía ASRS textuales mientras mantiene la prosa de grado A. No se documenta uso de RLHF ni DPO en esta versión, aunque el ecosistema Adaption menciona Preference Pairs en el pipeline general.

## Capacidades

- Generación de texto especializada en análisis de causas raíz de incidentes de aviación.
- Codificación de causas según la taxonomía oficial NASA ASRS (Primary Problem, Contributing Factors).
- Triaje de peligros críticos y debriefing operativo no punitivo.
- Razonamiento multi-paso orientado a evidencia (evidence-grounded).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes: no disponible en la información.
- Capacidades multilingües: solo inglés en esta versión (existe una variante multilingual separada).
- Modo thinking: no disponible en la información.
- Visión y audio: no disponibles.

## Casos de uso

- Análisis de informes ASRS: el modelo toma un informe de incidente en texto libre y devuelve la codificación de causa raíz según la taxonomía oficial, reduciendo el tiempo de revisión manual de analistas de seguridad.
- Triaje de peligros críticos: clasifica incidentes por severidad y prioridad operativa, adecuado por su entrenamiento específico en el dominio de transporte.
- Debriefing operativo no punitivo: genera resúmenes estructurados y no acusatorios de incidentes para programas de seguridad just culture.
- Asistencia a investigadores de seguridad aérea: sugiere factores contribuyentes y problemas primarios basados en evidencia del informe, con etiquetas verificadas contra la taxonomía NASA.
- Generación de datasets etiquetados: puede usarse para pre-anotar grandes volúmenes de informes antes de revisión humana, dado su entrenamiento en etiquetas verificadas.
- Integración en pipelines de análisis de flotas: al ser un adaptador LoRA de 4B con GGUF, puede desplegarse en infraestructura modesta para procesar lotes de informes.
- Formación y simulación: generación de casos de estudio y escenarios de incidentes con codificación ASRS consistente.

## Benchmarks y rendimiento

Datos de la ablación AutoScientist reportados por el autor (evaluados por Gemini 3.1 Pro):

| Run | Modelo base | Task WR | Domain WR | Normalised Score |
|---|---|---:|---:|---:|
| AeroCause-4B-v1 | Qwen3-4B-Base | 87,8% | 33,5% | -0,12 |
| AeroCause-4B-v2 (este repo) | Qwen3-4B-Base | 86,8% | 81,3% | +1,39 |
| AeroCause-4B-Multilingual | Qwen3-4B-Base | 85,4% | 85,0% | +1,21 |
| AeroCause-Llama4Scout-17B-16E | Llama-4-Scout-17B-16E-Instruct | 72,0% | 90,5% | +1,01 |
| AeroCause-Mixtral-8x7B | Mixtral-8x7B-Instruct-v0.1 | 86,2% | no disponible | no disponible |
| AeroCause-Llama3.3-70B | Llama-3.3-70B-Instruct-Reference | 80,6% | no disponible | no disponible |

Métricas de fidelidad de etiquetas (n = 1.680 filas Task-1): el paso Verified-Label Hybrid preserva el 100% de las cabeceras de taxonomía ASRS textuales, frente a la deriva del 40,2% en Primary Problem y 95,4% en Contributing Factors del pipeline Adaptive Data ingenuo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. El tamaño del repo es de 0,8 GB, correspondiente al adaptador, no al modelo base completo.
- GPU recomendadas: no disponible. Al ser un adaptador sobre Qwen3-4B-Base, la VRAM vendrá determinada por el modelo base y la cuantización elegida.
- Cabe en GPU consumer: previsiblemente sí con cuantización GGUF del modelo base, pero no se especifica en la información.
- Opciones de despliegue: llama.cpp mediante el adaptador GGUF incluido; PEFT/safetensors con la librería peft; otras opciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Domain WR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AeroCause-4B-v2 (este repo) | 4B (LoRA) | no disponible | 81,3% | Apache-2.0 | Hugging Face |
| AeroCause-4B-Multilingual | 4B (LoRA) | no disponible | 85,0% | Apache-2.0 | Hugging Face |
| AeroCause-Llama4Scout-17B-16E | 17B (MoE, LoRA) | no disponible | 90,5% | no disponible | Hugging Face |
| AeroCause-Llama3.3-70B | 70B (LoRA) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia AeroCause; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; la variante multilingual es un repositorio separado.
- Riesgo de alucinación en la generación de etiquetas taxonómicas: el propio autor documenta deriva del 40,2% en Primary Problem con pipelines ingenuos, lo que exige validación humana en producción.
- Sesgos conocidos: no disponibles en la información.
- Limitaciones de contexto: longitud máxima no documentada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base tiene sus propios términos que deben verificarse.
- Los benchmarks reportados provienen de evaluaciones del propio autor con un juez externo (Gemini 3.1 Pro) sobre un holdout propio; no hay validación independiente publicada.
- El adaptador está entrenado sobre un dominio muy específico (aviación/transporte); su uso fuera de ese dominio no está evaluado.
- Recuento de parámetros sin verificar según la información de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kongclaves/aerocause-qwen3-4b-v2-lora
- Variante multilingual: https://huggingface.co/kongclaves/aerocause-qwen3-4b-multilingual-lora
- Variante Llama4 Scout 17B: https://huggingface.co/kongclaves/aerocause-llama4-scout-17b-lora
- Dataset: https://huggingface.co/datasets/kongclaves/aerocause-asrs
- Kaggle Models: https://www.kaggle.com/models/kelechukwuagbo/aerocause-asrs
- Kaggle Dataset: https://www.kaggle.com/datasets/kelechukwuagbo/aerocause-asrs-aviation-root-cause-dataset
