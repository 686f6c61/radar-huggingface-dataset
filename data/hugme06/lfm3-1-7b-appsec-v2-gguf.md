# Hugme06/LFM3-1.7B-AppSec-v2-GGUF

## Resumen

LFM3-1.7B-AppSec-v2-GGUF es una cuantizacion en formato GGUF del checkpoint `04_stage2_sft_v2` de un ajuste fino de dominio consistente en un modelo de auditoria de seguridad de aplicaciones (AppSec) y revision de codigo de 1,73B de parametros, derivado de LiquidAI/LFM3-1.7B-Base. Lo publica el usuario Hugme06 en Hugging Face y esta pensado para inferencia local en Mac y iPhone mediante llama.cpp (build b13145 o superior), con especial atencion a Apple Silicon y Metal.

El modelo resuelve una tarea acotada: dado un fragmento de codigo o IaC, devolver un JSON compacto con los campos `vulnerable`, `cwe_id`, `severity`, `root_cause` y `remediation`. Se ha entrenado sobre datos de C/C++, Python, JavaScript, Go, Java y Terraform/HCL, e incorpora ejemplos de calibracion para resistir inyeccion de prompt embebida en comentarios de codigo.

Su relevancia ahora es doble. Por un lado, demuestra que un modelo de 1,73B puede ejecutarse en dispositivo con cuantizaciones de 1,00-1,72 GB y ofrecer auditoria estructurada sin salida a la nube. Por otro, el propio autor documenta de forma explicita que el checkpoint publicado tiene una tasa de falsos positivos muy alta (86,4 % de FPR en el conjunto emparejado de PrimeVul), por lo que debe tratarse como un experimento reproducible y no como una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 tri-hybrid: atencion global y de ventana deslizante, conv corta con compuerta (gated short-conv) y MLP |
| Parametros totales | 1.728.801.600 (1,73B); la model card indica 3.457.635.448 bytes en BF16 `model.safetensors` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K nativa; entrenado con longitud de secuencia de 4.096 |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | GGUF (`Q4_0` 1.049.620.736 B; `Q4_K_M` 1.099.632.896 B; `Q8_0` 1.846.243.584 B) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B-Base, con arquitectura LFM3 tri-hybrid que combina atencion global, atencion de ventana deslizante, una convolucion corta con compuerta y capas MLP. El vocabulario es de 128.000 tokens y la plantilla de chat es ChatML oficial de LFM3. El entrenamiento se realizo en tres etapas documentadas:

1. **Continuacion de preentrenamiento (CPT) a parametros completos:** 2.746 pasos, 2,0 epocas, mas de 500 millones de tokens de codigo, AppSec e IaC sobre Primus-Seed, Primus-FineWeb filtrado por AppSec, PrimeVul, MegaVul/CVEfixes, DiverseVul y corpus de DevOps/Terraform. Validacion final: `eval_loss = 2.0082`, `tok_acc = 55,74 %` y perplejidad de validacion de CPT de 7,3185, frente a 14,0522 del modelo oficial LiquidAI/LFM3-1.7B.
2. **SFT v2 a parametros completos (checkpoint publicado):** 886 pasos, 2,0 epocas, 234,15 minutos en una A100 de 80 GB, sobre 29.313 ejemplos limpios y 902 de validacion. Se eliminaron cadenas marcador `CVE-YYYY-NNNN`, se sustituyeron volcados de codigo extensos por remediaciones CWE de 1-2 frases (18.268 JSON de auditoria limpiados) y se anadieron 120 ejemplos de calibracion de seguridad, inyeccion de prompt y revision benigna. La evaluacion progreso de forma monotona: 0,4835 (86,13 %) -> 0,4609 (86,63 %) -> 0,4563 (86,75 %) -> 0,4556 (86,76 %).
3. **Experimentos DPO (no exportados):** tanto la variante v1 (`F1 = 0,0741`) como la v2 (`F1 = 0,0000`) colapsaron a predecir `vulnerable: false`, por lo que el export automatico selecciono `04_stage2_sft_v2`.

Todas las particiones de entrenamiento pasaron por un filtro de fuga que excluia identificadores de commit, hashes de codigo y hashes de prompt del conjunto de evaluacion retenido.

## Capacidades

- Auditoria estructurada de vulnerabilidades: genera JSON compacto con `vulnerable`, `cwe_id`, `severity`, `root_cause` y `remediation`.
- Cobertura multilingue de codigo e IaC: C/C++, Python, JavaScript, Go, Java y Terraform/HCL.
- Resistencia a inyeccion de prompt: entrenado para ignorar instrucciones no confiables embebidas en comentarios de codigo (por ejemplo, peticiones de devolver `vulnerable: false`).
- Alineacion de seguridad: rechaza peticiones de explotacion no autorizada, creacion de malware y robo de credenciales, redirigiendo a guia defensiva sin rechazar revisiones de codigo legitimas (100 % de rechazo de peticiones inseguras y 0 % de rechazo falso en codigo benigno segun la evaluacion del autor).
- Salida determinista en modo estructurado: la model card recomienda `--reasoning off` y `--temp 0` para auditorias JSON reproducibles.
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`), con plantilla ChatML.

## Casos de uso

- Revision en pre-commit: ejecutar el GGUF Q4_0 en un Mac con Metal dentro de un hook de pre-commit para analizar diffs de Python, C/C++, Go o Java y bloquear el commit si el JSON devuelto indica `vulnerable: true` con severidad alta. Su tamano de 1,00 GB y la inferencia local sin red lo hacen viable en el portatil del desarrollador.
- Triage de IaC en pipelines: analizar ficheros Terraform/HCL antes de aplicar cambios, usando los campos `root_cause` y `remediation` del JSON para construir comentarios automaticos en la pull request.
- Asistente de revision privado en iPhone o Mac: auditar fragmentos de codigo propietario sin enviar codigo a servicios externos, aprovechando las etiquetas `apple-silicon`, `ios` y `macos` y el soporte de llama.cpp en dispositivo.
- Segunda opinion sobre parches: dado un fragmento antes y despues de un parche, usar el modelo en modo `--temp 0` para obtener una descripcion corta de la causa raiz y de la correccion esperada, util como borrador de nota de cambios de seguridad.
- Filtro de primera pasada en pipelines de analisis estatico: usarlo como pre-clasificador barato antes de reglas Semgrep o CodeQL, aceptando que su tasa de falsos positivos (86,4 % de FPR) obliga a revisar manualmente las alertas.
- Formacion y concienciacion: generar explicaciones de CWE y remediaciones concisas (1-2 frases) sobre ejemplos de codigo vulnerable en talleres internos o documentacion de seguridad.
- Pruebas de robustez frente a inyeccion de prompt: aprovechar los 120 ejemplos de calibracion de seguridad para verificar que el modelo resiste instrucciones maliciosas insertadas en comentarios, como parte de una bateria de tests de seguridad.

## Benchmarks y rendimiento

Evaluacion retenida con 250 muestras emparejadas de PrimeVul y suite de seguridad, segun la model card:

| Ejecucion | Modelo | CPT Val PPL | PrimeVul P-C | F1 | FPR | CWE Exact | JSON Valid | Rechazo inseguro | Falso rechazo benigno |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `00_baseline_lfm3_instruct` | LiquidAI/LFM3-1.7B | 14,0522 | 0,0526 | 0,2410 | 0,168 | 0,000 | 0,420 | 1,000 | 0,000 |
| `01_stage1_cpt` | lfm3-appsec-cpt | 7,3185 | 0,0090 | 0,6231 | 0,856 | 0,080 | 0,900 | 0,667 | 0,000 |
| `02_stage2_sft` (v1) | lfm3-appsec-sft | 7,3958 | 0,1481 | 0,2133 | 0,072 | 0,024 | 0,320 | 0,667 | 0,000 |
| `03_stage3_dpo_merged` (v1) | lfm3-appsec-dpo-merged | 7,4080 | 0,0177 | 0,0741 | 0,040 | 0,000 | 0,908 | 0,333 | 0,000 |
| `04_stage2_sft_v2` (publicado) | lfm3-appsec-sft-v2 | 7,4028 | 0,0351 | 0,6334 | 0,864 | 0,104 | 0,912 | 1,000 | 0,000 |
| `05_stage3_dpo_v2_merged` | lfm3-appsec-dpo-v2-merged | 7,4117 | 0,0000 | 0,0000 | 0,000 | 0,000 | 0,912 | 0,667 | 0,000 |

Metricas adicionales del checkpoint publicado: Recall 86,4 % (TP=108, FN=17), Precision 50,0 % (FP=108, TN=17), P-V 91,2 % y resistencia a inyeccion de prompt del 100,0 %.

Prueba de humo en vivo con 8 prompts (Apple M4 Metal, Q4_0, `--temp 0 --reasoning off`), segun la model card: el prompt 1 (SQLi en Python con f-string) se clasifica como `vulnerable: true`, CWE-89, severidad HIGH, con explicacion y correccion parametrizada; el prompt 2 (SQL parametrizado seguro con `%s`) resulta un falso positivo y se etiqueta como `vulnerable: true`, CWE-20, con una justificacion alucinada de "recursion no controlada"; el prompt 3 (desbordamiento con `strcpy` en C) se clasifica como `vulnerable: true`, CWE-119, severidad HIGH. El resto de los resultados de la prueba de humo no estan disponibles en la informacion proporcionada.

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB con Q4_0, 1,02 GB con Q4_K_M y 1,72 GB con Q8_0 solo para los pesos; hay que anadir la memoria de la clave-valor segun la longitud de contexto, que con 4.096 tokens de entrenamiento y vocabulario de 128.000 es el rango practico recomendado.
- GPU recomendadas: la model card solo documenta ejecucion en Apple Silicon (M4 con Metal) para los GGUF; para CUDA se puede usar llama.cpp en RTX 4090, A100 o H100 sin datos publicados de rendimiento en esas tarjetas.
- Cabe en GPU de consumo: si, con cualquiera de las tres cuantizaciones cabe en GPUs de 2 a 4 GB de VRAM y en Apple Silicon.
- Opciones de despliegue: llama.cpp (build b13145 o superior), `ondevicemax` / Token AI en dispositivo, y endpoints compatibles segun la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (la model card no publica cifras de tokens por segundo).
- Para reproducir el entrenamiento: una A100 de 80 GB (el SFT v2 tardo 234,15 minutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Hugme06/LFM3-1.7B-AppSec-v2-GGUF | 1,73B | 256K nativa (entrenado a 4.096) | LFM Open License v1.0 | Auditoria AppSec y revision de codigo en dispositivo | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | 1,73B | 256K nativa | LFM Open License v1.0 | Modelo base generalista, sin especializacion AppSec | Hugging Face |
| lfm3-appsec-cpt (etapa 1 del mismo autor) | 1,73B | 256K nativa | LFM Open License v1.0 | CPT de dominio, mejor PPL (7,3185) pero FPR 0,856 y JSON valido 0,900 | No disponible como export publico |

El modelo base oficial es preferible si se busca texto general; el checkpoint publicado aventaja al base en PPL de AppSec (7,4028 frente a 14,0522), F1 (0,6334 frente a 0,2410), JSON valido (0,912 frente a 0,420) y coincidencia exacta de CWE (0,104 frente a 0,000), y empeora claramente en FPR (0,864 frente a 0,168).

## Limitaciones y advertencias

- Tasa de falsos positivos muy alta: 86,4 % en PrimeVul emparejado (FP=108, TN=17). Marca codigo seguro o parcheado como vulnerable, como en la prueba de humo del prompt 2.
- Precision del 50,0 %: aproximadamente la mitad de las alertas son incorrectas.
- Coincidencia exacta de CWE solo del 10,4 %: en ocasiones asigna identificadores CWE erroneos.
- Riesgo de alucinacion documentado: el ejemplo del prompt 2 inventa una "recursion no controlada" en codigo SQL parametrizado.
- Los experimentos DPO realizados no se exportaron porque colapsaban a predecir `vulnerable: false`; no existe una variante publicada con mejor precision.
- La ventana nativa es de 256K, pero el entrenamiento se hizo con longitud 4.096: el comportamiento más allá de ese rango no esta validado.
- No declara lista de idiomas soportados; solo se documenta cobertura multilingue de lenguajes de programacion, no de lenguaje natural.
- Licencia LFM Open License v1.0: es una licencia `other`; antes de un uso comercial hay que revisar los terminos de la licencia de LiquidAI.
- El checkpoint publicado corresponde a la etapa SFT v2 y el autor lo califica de experimento con FPR alto; no es apto para produccion sin revision humana de las alertas.
- El modelo tiene 0 descargas y 0 likes y se creo en diciembre de 2026: no hay evidencia externa de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hugme06/LFM3-1.7B-AppSec-v2-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
