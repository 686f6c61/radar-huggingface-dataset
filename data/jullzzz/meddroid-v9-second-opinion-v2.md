# JullZzz/meddroid-v9-second-opinion-v2

## Resumen

MedDroid-v9 Second Opinion v2 es un artefacto GGUF cuantizado a Q4_K_M con la técnica imatrix, derivado de `google/medgemma-4b-it` y afinado mediante el adaptador LoRA `CryptoGod97/meddroid-v9-lora`. Lo publica el usuario JullZzz en Hugging Face el 30 de diciembre de 2026, en el marco del hackathon MedDroid-v9 (track "Safety & Offline Reliability"), y está pensado como herramienta de segunda opinión clínica offline para profesionales sanitarios cualificados.

El modelo tiene 3.880.263.168 parámetros y un archivo GGUF de 2.490 GB (2.319 GiB), lo que lo hace desplegable en GPU de consumo con cuantización de 4 bits. Su función declarada es estructurar diagnósticos diferenciales con códigos CIE-10, generar preguntas discriminantes y sugerir pruebas con coste orientativo en rupias indias (INR), además de emitir alertas de sesgo de anclaje.

Su relevancia inmediata es doble: por un lado, es un ejemplo de pipeline completo de auditoría (zero data leakage, evaluación A/B, verificación de formato JSON estricto); por otro, arrastra una licencia muy restrictiva (Google HAI-DEF más cláusula no comercial del hackathon) que limita su uso a investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/medgemma-4b-it); detalles internos no disponibles |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix (el artefacto publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (Google HAI-DEF) con clausula no comercial del hackathon MedDroid |
| Formato de pesos | GGUF (`meddroid-v9-v2.Q4_K_M.imatrix.gguf`, 2.490 GB, SHA-256 `5c0c2769395ebd43404d52c57fdae796adac6c631c4c776dd3e0a869fda77164`) |

## Arquitectura y entrenamiento

El artefacto parte de `google/medgemma-4b-it`, un modelo multimodal de la familia Gemma adaptado al dominio médico por Google, y le aplica el adaptador LoRA `CryptoGod97/meddroid-v9-lora`. Sobre esa combinación se ha realizado una cuantización Q4_K_M guiada por matriz de importancia (imatrix) para minimizar la pérdida de calidad en las capas más sensibles. La model card no detalla la arquitectura interna del modelo base ni el número de tokens de entrenamiento del adaptador.

El conjunto de datos de ajuste es `train_second_opinion_v2.jsonl`, con 724 filas y 0 líneas malformadas, procedente de 362 PMCIDs únicos y 3.298.532 bytes. Se organiza en pares de tareas: 362 ejemplos de `p_dx` (diagnóstico diferencial) y 362 de `p_qt` (preguntas discriminantes). De ellos, 214 casos incluyen un "working diagnosis" en el prompt, con un balance de `anchoring.supported` de 233 `true` frente a 129 `false`. La distribución de longitud del diferencial es fija en 5 elementos y contiene 1.810 entradas de códigos CIE-10 (1.077 códigos únicos). Fuentes de datos declaradas: split `train` de MedCaseReasoning (MIT), MultiCaRe (CC BY 4.0) y una suite sintética propia.

La auditoría de leakage se declara PASS: 0 solapamientos de PMCID y 0 solapamientos de 20-gramas entre el conjunto de entrenamiento y los holdouts `val.parquet` y `test.parquet`. El SHA-256 del dataset auditado es `5c42e6d8f339e56575a3b72a4785c8710dd0721be8e09860d2165e457457f82e`.

## Capacidades

- Generación de texto médico estructurado en JSON estricto para diagnóstico diferencial y preguntas discriminantes.
- Sugerencia de códigos CIE-10 (billable), con listas de hasta 5 entradas por caso en el formato entrenado.
- Detección de sesgo de anclaje: analiza si un `working diagnosis` está respaldado por la evidencia devuelta (`anchoring.supported`).
- Preguntas discriminantes para afinar el diferencial (`p_qt`).
- Alertas de seguridad (`redFlags`) orientadas a segunda opinión clínica.
- Sugerencias de pruebas diagnósticas con coste orientativo en INR.
- Soporte conversacional (tag `conversational`) y de endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad multilingüe: limitada a inglés según el campo `language: en`.
- Tool calling / function calling y modo agente: no documentados en la model card.

## Casos de uso

- Segunda opinión clínica offline: permite a un clínico introducir un caso y recibir un diferencial estructurado con códigos CIE-10 en entornos sin conectividad, gracias a que el artefacto Q4_K_M cabe en una GPU de consumo.
- Auditoría de sesgo de anclaje: en sesiones de formación médica, se compara el `working diagnosis` propuesto por un residente contra el diferencial generado y la señal `anchoring.supported` para identificar cierres diagnósticos prematuros.
- Generación de preguntas discriminantes: en anamnesis guiada, el modelo produce `p_qt` para hacer explícitas las preguntas que diferencian entre hipótesis del diferencial.
- Evaluación de formato JSON en pipelines downstream: con un formato válido del 100% en `official_20`, el modelo se presta a integraciones que requieren salida parseable sin reparaciones (strict JSON DX/QT de 20/19 con 1 reparación).
- Apoyo a codificación administrativa CIE-10: con un 62% de códigos billable en `official_20` y un 64,5% en `val_60`, sirve como borrador asistido para codificadores, siempre que un humano revise y valide.
- Material de investigación y benchmarking sanitario: constituye una referencia reproducible (SHA-256 de dataset y artefacto, protocolo de evaluación y auditoría de leakage) para construir pipelines similares de fine-tuning médico con mezclas de datos públicos y sintéticos.
- Formación y simulación: los diferenciales con coste en INR y alertas de red flags permiten construir escenarios de simulación para estudiantes de medicina en contextos de recursos limitados.

## Benchmarks y rendimiento

| Referencia / run | Split | Formato valido | Format problems | Strict JSON DX/QT | Top-1 | Top-3 | Top-5 | ICD-10 billable | Anchoring acc | s/caso |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Starter oficial (`meddroid-v9-starter-evaluate` v5) | `official_20` | 45,0% | 11/20 | N/R | 40,0% | 50,0% | 55,0% | N/R | N/R | 23,9 |
| v2-final imatrix | `official_20` | 100,0% | 0/20 | 20/19 (rep=1) | 45,0% | 45,0% | 55,0% | 62,0% | 92,0% (n=25) | 19,92 |
| v2-final imatrix | `val_60` (n=60) | 58 validos / 2 problemas | 2 | no disponible | 23,3% | 30,0% | 38,3% | 64,5% | no disponible | 18,40 |

Observaciones sobre la tabla: el incremento en validez de formato frente al starter oficial (45% a 100%) es el cambio más sustancial, mientras que Top-1 y Top-5 prácticamente no mejoran, lo que sugiere que la ganancia del ajuste está más en la adherencia al esquema que en la precisión diagnóstica. En `val_60` el rendimiento cae de forma clara (Top-1 23,3%), indicador de sobreajuste al conjunto de evaluación o baja generalización.

## Requisitos de hardware

- VRAM para inferencia: el GGUF Q4_K_M pesa 2,490 GB; con KV cache y overhead típico de llama.cpp se estima un consumo de entre 3 y 4 GB, aunque no se han publicado mediciones formales en la información disponible.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM, como RTX 3050 8 GB, RTX 4060, RTX 4090 o datos centro con A100/H100 (estos últimos sobredimensionados para el modelo).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, Apple Silicon con Metal (M1/M2/M3 con 8 GB o más) y CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), servidores compatibles con la librería `gguf`; vLLM y TGI no soportan GGUF de forma nativa, aunque pueden servir los pesos originales si se convierten. El tag `endpoints_compatible` indica que el artefacto es desplegable en Hugging Face Inference Endpoints.
- Latencia y throughput: la model card reporta un tiempo por caso de 19,92 s en `official_20` y 18,40 s en `val_60`, sin especificar GPU ni batch. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JullZzz/meddroid-v9-second-opinion-v2 | 3,88B | no disponible | Google HAI-DEF + no comercial | GGUF Q4_K_M en HF | Ajuste médico offline con CIE-10 |
| google/medgemma-4b-it | no disponible (modelo base, ~4B) | no disponible | Google HAI-DEF | HF oficial | Modelo base multimodal de Google |
| CryptoGod97/meddroid-v9-lora | no disponible (adaptador) | no disponible | no disponible | HF | Adaptador LoRA sobre medgemma-4b-it |
| Meddroid-v9-starter | no disponible | no disponible | no disponible | Evaluador público | Servicio de evaluación de referencia |

No se dispone de datos suficientes para comparar rendimiento frente a otros modelos médicos de tamaño similar (por ejemplo, variantes de Llama o Qwen afinadas en dominio clínico) con cifras verificables.

## Limitaciones y advertencias

- Licencia muy restrictiva: Google HAI-DEF limita el uso a investigación y evaluación no comercial dentro del MedDroid-v9 Hackathon; cualquier uso comercial o despliegue asistencial productivo requiere licencia, validación clínica y aprobación regulatoria.
- No es un dispositivo médico: no está certificado por FDA, CE ni autoridad equivalente y no debe usarse como Software as a Medical Device.
- Uso profesional exclusivo: soporte a la decisión para clínicos; no diseñado para pacientes ni para decisiones autónomas.
- Prohibido introducir PHI/PII: 0 datos identificables en entrenamiento, pero el uso en producción con historias clínicas reales está fuera de alcance.
- Idioma: solo inglés; el soporte en castellano no está verificado.
- Sobrecuarto: el rendimiento en `val_60` (Top-1 23,3%) es notablemente inferior al de `official_20` (45,0%), lo que apunta a sobreajuste y limita la extrapolación a casos fuera de la distribución de entrenamiento.
- Riesgo de alucinación: el modelo produce códigos CIE-10 y sugerencias de pruebas; sin revisión humana pueden aparecer códigos incorrectos o justificaciones inventadas.
- Formato entrenado cerrado: la lista de diferencial se fija a 5 elementos durante el entrenamiento, lo que puede obligar al modelo a rellenar con hipótesis de baja calidad cuando el caso real admite menos candidatos.
- Contexto: no se ha publicado la longitud de ventana; en caso de prompts clínicos largos, el comportamiento no está documentado.
- Reproducción: el autor no publica la GPU usada en las evaluaciones ni el throughput, por lo que las latencias solo deben tomarse como orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JullZzz/meddroid-v9-second-opinion-v2
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA base: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Términos de uso Google HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset MedCaseReasoning: no disponible
- Dataset MultiCaRe: no disponible
- Repositorio del hackathon MedDroid-v9: no disponible
- Paper del modelo base Gemma / MedGemma: no disponible
