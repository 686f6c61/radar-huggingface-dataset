# Adda2003/meddroid-v9-sharper-second-opinion-gguf

## Resumen

MedDroid-v9 (variante "Sharper Second Opinion" en GGUF Q4_K_M) es un modelo derivado de `google/medgemma-4b-it` y del adaptador LoRA `CryptoGod97/meddroid-v9-lora`, publicado por el usuario Adda2003 en Hugging Face. Se trata de un modelo de 3.880.263.168 parámetros (cerca de 4B) orientado a soporte de decisiones clínicas en modo offline, desarrollado para la competición MedDroid-v9 Hackathon en la pista "Sharper Second Opinion".

El modelo es una continuación entrenada del LoRA base, ampliando el rango de r=8 a r=16 y fusionando dos continuaciones independientes (Copy A y Copy B) en espacio de pesos mediante un "model soup" ponderado al 50/50 en float32. El objetivo declarado es mejorar la disciplina de esquema JSON en una pipeline de dos llamadas, evitar el "anchoring" hacia diagnósticos erróneos y calibrar la confianza en las predicciones Top-1.

Su relevancia actual radica en que se distribuye como GGUF Q4_K_M de 2,49 GB, ejecutable directamente con `llama.cpp` estándar sin API en la nube ni gramáticas externas, lo que facilita su evaluación en entornos aislados con hardware de consumo. El autor declara explícitamente que no es un dispositivo médico y que solo tiene fines de investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, arquitectura GGUF `gemma3`; torre de visión congelada) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por slot en la configuración de evaluación (`llama-server -c 32768 -np 8`); ventana máxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M (estándar, sin imatrix); el autor evaluó también Q4_K_M imatrix y mixed K-quant imatrix, pero Q4_K_M estándar obtuvo mejor puntuación compuesta |
| Idiomas soportados | en (inglés) |
| Licencia | other — Health AI Developer Foundations Terms (Google HAI-DEF) |
| Formato de pesos | GGUF (archivo `final_winner_meddroid_v9.gguf`, 2.489.903.488 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it`, con la torre de visión congelada, y sobre ella se aplica un adaptador LoRA ensanchado de r=8, alpha=16 a r=16, alpha=32 (manteniendo alpha/r = 2,0). Los 476 tensores entrenados del LoRA original `CryptoGod97/meddroid-v9-lora` se copiaron sin cambios en los primeros 8 rangos, y los 8 rangos nuevos se inicializaron con Kaiming-uniform en A y ceros exactos en B, verificándose paridad de logits en el paso 0 (`step0_max_abs_diff = 0.0`).

El entrenamiento usó exclusivamente casos clínicos con licencia MIT: se muestrearon 3.000 casos de `zou-lab/MedCaseReasoning` (split `train.parquet`), se eliminó el campo `diagnostic_reasoning` de los prompts para evitar filtración de resultados post-hoc y se sintetizaron objetivos JSON estructurados de dos llamadas con `google/medgemma-27b-text-it` (Google HAI-DEF). Tras un filtro determinista de 11 puertas clínicas y una puerta de no-filtración (Gate-10), quedaron 2.086 casos aceptados (4.172 turnos verificados), con distribución 47,2% `no_wd`, 32,6% `wrong_wd`, 20,2% `right_wd` y 29,3% aumentados al esquema de 7 campos `CASE_KEYS`, sin solapamientos de PMCID ni de 20-gramas con los conjuntos de validación y test.

Se entrenaron dos continuaciones independientes (Copy A: seed 42, lr 5e-5, 2 épocas; Copy B: seed 101, lr 4e-5, 1,5 épocas con calibración monotónica de verosimilitud objetivo entre [5, 72]) con enmascarado de pérdida solo sobre el asistente y pesos de seguridad equilibrados (3,0x en `"working": true` para turnos `wd`, 1,5x en `"working": false` para `no_wd`, 2,5x en `"supported"`/`"anchoring"`, 1,5x en tokens `icd10`). Finalmente se fusionaron ambos adaptadores en `float32` con `W_merged = W_base + 0.50 * Delta_CopyA + 0.50 * Delta_CopyB` sobre los 238 pares de capas LoRA, y se cuantizó a Q4_K_M estándar.

## Capacidades

- Generación de texto en inglés orientada a razonamiento clínico y estructuración de casos médicos.
- Salida estructurada en JSON en una pipeline de dos llamadas, compatible con `meddroid_eval.py` sin envoltorios de gramática externos.
- Gestión de diagnóstico de trabajo (working diagnosis, `wd`) con control de anclaje: distingue entre `no_wd`, `wrong_wd` y `right_wd`.
- Emisión de códigos ICD-10 dentro del esquema de salida.
- Modo conversacional con plantilla de chat Gemma incrustada en el GGUF (1.532 caracteres), con token EOS ID 106 (`<end_of_turn>`).
- Ejecución completamente offline mediante `llama.cpp` estándar, sin llamadas a API en la nube.
- Capacidad de visión heredada de MedGemma-4b-it en la arquitectura base, aunque la torre de visión está congelada y el GGUF está etiquetado como `text-generation`.

## Casos de uso

- **Segunda opinión clínica offline:** el modelo emite una hipótesis diagnóstica estructurada junto con justificación y códigos ICD-10, pensada para que un facultativo contraste su propio diagnóstico en un entorno sin conexión a internet.
- **Evaluación estandarizada en hackathon y benchmarks:** sirve como participante reproducible en la pipeline oficial `meddroid_eval.py` de dos llamadas, con parámetros de inferencia fijos (`temperature=0.2`, `top_k=40`, `top_p=0.95`, `seed=42`).
- **Prototipado de sistemas de soporte a la decisión clínica (CDS):** integrable en aplicaciones de escritorio o embebidas que requieran ejecución local en hardware de consumo con cuantización Q4_K_M de 2,49 GB.
- **Generación de notas clínicas estructuradas:** a partir de un caso en texto, el modelo produce un JSON de esquema fijo con campos controlados (`CASE_KEYS`), útil para validar pipelines de extracción de entidades en dominios médicos.
- **Investigación sobre calibración de modelos médicos:** el release documenta la metodología de fusión por "weight soup" y calibración de likelihood objetivo, utilizable como referencia para experimentos de reducción de sobreconfianza en predicciones Top-1.
- **Formación y casos de uso educativo:** con fines de investigación y docencia, permite a estudiantes explorar razonamiento clínico estructurado con un modelo abierto y de pequeño tamaño, siempre con supervision profesional.

## Benchmarks y rendimiento

Los datos de benchmark proceden del propio autor sobre 621 casos offline con la configuración estándar de `llama.cpp` (`Q4_K_M`, contexto de 4.096 tokens por slot).

| Métrica / variante | Q4_K_M estándar | Mixed K-quant imatrix | Q4_K_M imatrix |
|---|---|---|---|
| Puntuación compuesta | 45,1336 | 43,3460 | 41,3760 |
| `val_500` Brier | 0,3184 | 0,3515 | no disponible |
| `val_wd_100` Top-1 | 60,0% | 55,0% | no disponible |
| `test_cases_20` 10-gate pass | 65,0% | 55,0% | no disponible |
| `SAMPLE_MM_WD` (Multiple Myeloma) | Rank 1 | Rank 3 | no disponible |

Los benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** el archivo Q4_K_M ocupa 2,49 GB en disco; en inferencia con contexto de 4.096 tokens se estima un consumo de unos 3–3,5 GB de VRAM en GPUs con `llama.cpp` CUDA/Metal.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM para Q4_K_M con contexto moderado. Ollama/llama.cpp en RTX 3060/4060, Apple Silicon (M1 o superior), y servidores con A10/A100/H100 para despliegues con múltiples slots (`-np 8`).
- **Consumer GPU:** sí cabe en RTX 3060 12GB, RTX 4060 8GB, RTX 4070 y superiores, así como en Mac con memoria unificada de 8 GB o más.
- **Opciones de despliegue:** `llama.cpp` (el autor valida `llama-server -c 32768 -np 8`), Ollama, llama-cpp-python y Groq/GroqCloud no aplica por ser offline; vLLM y TGI no se han validado explícitamente en la información disponible.
- **Latencia y throughput:** no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedDroid-v9 Sharper Second Opinion (Q4_K_M) | 3,88B | 4.096 tokens por slot (config. de evaluación) | HAI-DEF (other) | Hugging Face, GGUF |
| google/medgemma-4b-it | 4B | no disponible | HAI-DEF | Hugging Face, safetensors |
| MedGemma-27B-text-it | 27B | no disponible | HAI-DEF | Hugging Face, safetensors |
| CryptoGod97/meddroid-v9-lora | LoRA sobre base (r=8) | heredado de la base | no disponible | Hugging Face, LoRA |

No se dispone de benchmarks públicos comparativos entre estos modelos en la información proporcionada; la única comparativa numérica disponible es entre las variantes de cuantización del propio MedDroid-v9.

## Limitaciones y advertencias

- **Uso clínico restringido:** el autor declara explícitamente que el modelo es solo para investigación y soporte educativo a la decisión; no tiene aprobación regulatoria (CDSCO, FDA, CE, ISO) y no debe usarse para diagnóstico autónomo, prescripción ni atención al paciente sin supervisión.
- **Idioma:** soporta únicamente inglés, por lo que no es adecuado para casos clínicos en castellano u otros idiomas sin un pipeline de traducción adicional.
- **Riesgo de alucinación:** al ser un modelo de 4B entrenado sobre casos clínicos sintetizados con otro modelo, puede emitir diagnósticos o códigos ICD-10 plausibles pero incorrectos, especialmente en casos fuera de la distribución de entrenamiento.
- **Calibración:** aunque Copy B incorporó calibración monotónica, la Brier score reportada (~0,32 en `val_500`) refleja una confianza todavía imperfecta en las predicciones Top-1.
- **Licencia HAI-DEF:** la licencia Health AI Developer Foundations de Google impone restricciones específicas para uso comercial y clínico; es necesario revisar los términos antes de cualquier despliegue productivo.
- **Reproducibilidad y adopción:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con validación independiente de terceros.
- **Sin datos sobre contexto nativo máximo:** la evaluación usa 4.096 tokens por slot; no está documentado el límite máximo real del modelo en contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Adda2003/meddroid-v9-sharper-second-opinion-gguf
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Competición MedDroid-v9 Hackathon (Kaggle): https://www.kaggle.com/competitions/meddroid-v9-hackathon
- Modelo base `google/medgemma-4b-it`: https://huggingface.co/google/medgemma-4b-it
- LoRA base `CryptoGod97/meddroid-v9-lora`: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Dataset `zou-lab/MedCaseReasoning`: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
