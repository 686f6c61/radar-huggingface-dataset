# Gogo2015/nemotron-3.5-lightning-logtrace-lora

## Resumen

Nemotron-3.5-Lightning LogTrace LoRA es un adaptador PEFT de tipo LoRA desarrollado por el usuario Gogo2015 sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer hibrido de NVIDIA que combina capas de atencion con capas Mamba-2. El adaptador se ha entrenado especificamente para auditoria de logs distribuidos, una tarea de razonamiento con estado sobre trazas de sistemas, y se presenta como participante en la competicion White Circle Halo en la categoria de post-entrenamiento ft-nemotron.

El modelo base es un MoE de 30B parametros totales con aproximadamente 3B activos por token, lo que lo situa en la categoria de modelos eficientes para inferencia. El adaptador incrementa de forma sustancial el rendimiento en tareas de auditoria de logs: pasa de un 46,33% a un 95,92% en el conjunto de test global, con una mejora especialmente marcada en casos fuera de distribucion (de 27,33% a 87,33%), y reduce el numero de tokens generados por respuesta en un factor de 18.

La relevancia del adaptador radica en su enfoque de entrenamiento en dos etapas (SFT con LoRA y GRPO offline/DAPO) combinado con un "soup" de pesos en espacio de parametros, que logra mejoras fuertes en la tarea objetivo sin degradar capacidades generales como GSM8K o ARC-Challenge. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer hibrido (atencion + Mamba-2); modelo base Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Parametros totales | No disponible para el adaptador; modelo base 30B (A3B) |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max_length=8192 empaquetado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT LoRA, r=64, alpha=128) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 64 y alpha 128 que se aplica sobre las proyecciones de atencion q/k/v/o_proj y sobre las proyecciones in_proj de Mamba-2, en las 6 capas de atencion y las 23 capas Mamba-2 del modelo base. El modelo base Nemotron-3.5-Lightning-30B-A3B-BF16 es un transformer hibrido con mezcla de expertos: combina atencion clasica con capas de espacio de estados Mamba-2, lo que reduce el coste computacional en secuencias largas.

El entrenamiento se realizo en dos etapas con el framework Halo. La primera etapa consistio en SFT con LoRA durante 2 epocas (546 pasos, max_length=8192 empaquetado, lr=1.5e-4) sobre 4.000 elementos del dataset LogTrace mas 480 filas de replay de GSM8K y ARC-Challenge. La segunda etapa aplico GRPO offline con variante DAPO (normalizacion z_norm, lr=3e-5) durante 2 epocas, usando 1.150 x 6 rollouts estrictamente on-policy del checkpoint sft500 sobre LogTrace de horizonte largo, GSM8K y ARC-Challenge, con 285 grupos no degenerados. Finalmente se construyo un "soup" en espacio de pesos con 0,30 * sft500 + 0,70 * grpo534, seleccionado sobre eval_dev (96,5%) y con comprobaciones de no regresion en GSM8K (87,50%) y ARC-Challenge (90,62%).

## Capacidades

- Auditoria de logs distribuidos: razonamiento con estado sobre trazas de sistemas en cuatro familias (kv_tx, rbac_audit, incident_rca, flag_rollout).
- Generacion de texto y razonamiento general, heredados del modelo base.
- Razonamiento matematico (GSM8K) y de sentido comun (ARC-Challenge), con mejora respecto al base.
- Generacion de codigo y sintaxis estructurada (el entrenamiento usa exclusivamente sintaxis kv_structured).
- Capacidad de respuesta concisa: reduce el numero medio de tokens de finalizacion de 3.658 a 204.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Auditoria automatizada de logs de infraestructura: el adaptador puede analizar trazas de sistemas distribuidos y detectar transacciones clave-valor anomalas (familia kv_tx) con un 98,78% de acierto en el conjunto ID, sustituyendo revisiones manuales.
- Analisis de control de acceso y RBAC: interpreta registros de permisos y detecta elevaciones de privilegio o accesos indebidos (familia rbac_audit), adecuado para equipos de seguridad que necesitan triaje rapido.
- Analisis de causa raiz de incidentes: a partir de trazas de fallos en produccion, el modelo identifica el origen del incidente (familia incident_rca) con respuestas concisas, lo que reduce el coste de tokens y la latencia en pipelines de postmortem.
- Verificacion de despliegues por fases: evalua registros de rollouts de flags para confirmar que una feature se ha desplegado correctamente y detectar desviaciones (familia flag_rollout).
- Monitorizacion de logs fuera de distribucion: con un 87,33% en OOD (syslog y prosa 2,2 veces mas largos que en entrenamiento), es util para entornos reales donde los formatos de log varian y no coinciden con el dataset de entrenamiento.
- Generacion de informes de cumplimiento: el modelo produce resumenes estructurados y concisos de auditoria, aprovechando su bajo consumo de tokens de salida (18 veces menos que el base) para abaratar el procesamiento por lote.
- Base para fine-tuning adicional en dominios de observabilidad: al ser un adaptador PEFT ligero (0,1 GB), se puede combinar o reemplazar sobre el mismo modelo base para otras tareas de auditoria sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1x NVIDIA H200, vLLM 0.32.0, max_new_tokens=4096:

| Benchmark | Modelo base | LogTrace LoRA (soup30) | Delta |
|---|---:|---:|---:|
| eval_test global (400 x 3 = 1.200) | 46,33% +/- 2,02% | 95,92% +/- 0,63% | +49,59 pp |
| eval_test ID (300 x 3) | 52,67% +/- 2,08% | 98,78% +/- 0,19% | +46,11 pp |
| eval_test OOD (100 x 3, syslog/prosa 2,2x mas largos) | 27,33% +/- 2,08% | 87,33% +/- 2,08% | +60,00 pp |
| eval_test tokens de finalizacion medios | 3.658,3 | 203,6 | 18,0x menos |
| fresh_999 no visto (200, seed 0) | 50,00% (25,0% OOD) | 97,00% (87,5% OOD) | +47,00 pp |
| GSM8K (120 test) | 82,50% | 87,50% | +5,00 pp |
| ARC-Challenge (160 test) | 88,75% | 90,62% | +1,87 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base y de la cuantizacion elegida. El adaptador en si ocupa 0,1 GB.
- GPU recomendadas: el autor evalua en 1x NVIDIA H200; el modelo base de 30B puede ejecutarse en A100 80GB, H100 y H200 con precision BF16.
- GPU de consumo: no disponible; un modelo de 30B en BF16 no cabe en GPUs de consumo de 24 GB sin cuantizacion, y no se documentan cuantizaciones para este adaptador.
- Opciones de despliegue: vLLM 0.32.0 (usado por el autor); el adaptador es compatible con PEFT, por lo que puede cargarse sobre el base en frameworks que soporten LoRA (por ejemplo, transformers + PEFT). No se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el autor solo reporta el numero medio de tokens de finalizacion (203,6 frente a 3.658,3 del base), lo que reduce el coste por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogTrace LoRA (este) | Adaptador sobre base 30B (A3B) | No disponible | eval_test 95,92%; fresh_999 97,00% | other | Hugging Face (0 descargas) |
| Modelo base Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales, ~3B activos | No disponible | eval_test 46,33%; fresh_999 50,00% | No disponible | Hugging Face (NVIDIA) |
| Alternativas genericas de auditoria de logs | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en sintaxis kv_structured de LogTrace; el autor indica que se evito deliberadamente la fuga de syslog o prosa fuera de distribucion durante el entrenamiento, lo que puede limitar la generalizacion a formatos de log no vistos.
- Aunque el rendimiento OOD es alto (87,33%), el conjunto OOD se construyo con syslog y prosa 2,2 veces mas largos que los del entrenamiento; no se garantiza el comportamiento con formatos radicalmente distintos.
- Riesgo de alucinacion inherente al modelo base; el adaptador no documenta mecanismos de mitigacion especificos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; el entrenamiento se realizo presumiblemente en ingles (GSM8K, ARC-Challenge, logs tecnicos).
- Licencia "other": no se detallan los terminos de uso comercial; es necesario revisar la licencia del modelo base de NVIDIA y la del adaptador antes de un uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-09), por lo que no hay validacion independiente de los resultados.
- Los benchmarks reportados son del propio autor y no han sido replicados por terceros.
- El adaptador requiere cargar el modelo base de 30B, lo que implica un coste de infraestructura considerable a pesar del reducido tamano del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gogo2015/nemotron-3.5-lightning-logtrace-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/Gogo2015/logtrace-nemotron-data
- Codigo y reproducibilidad: https://github.com/Gogo2015/halo/tree/ft-nemotron
