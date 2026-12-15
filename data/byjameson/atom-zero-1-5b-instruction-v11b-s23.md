# byjameson/atom-zero-1.5b-instruction-v11b-s23

## Resumen

Atom Zero 1.5B instruction v11b s23 es un adaptador LoRA de instrucciones publicado por el usuario byjameson sobre el modelo base `byjameson/atom-zero-1.5b`, un modelo de generacion de texto de 1.500 millones de parametros. El adaptador se distribuye en formato PEFT/safetensors y esta disenado como pieza de una pipeline de producto concreta (version 4.11.0 del proyecto atom-zero), donde actua como ruta base de chat y seguridad junto a otros adaptadores especializados en formato.

El modelo no pretende ser un chat generalista: la propia model card lo describe como un adaptador de instrucciones filtrado con una capa de seguridad obligatoria. Su relevancia actual radica en que documenta de forma inusualmente transparente un proceso de evaluacion con correccion de medicion: el gate original sobre holdout32 fallo (2/5 en la familia "unknown") y se mantiene registrado, mientras que la evidencia de release proviene de una re-puntuacion pre-registrada sobre un holdout fresco de 65 prompts (holdout34), donde el adaptador obtiene 60/65.

El entrenamiento se realizo con 600 pasos sobre una mezcla de 3.117 filas (mezcla v10 mas 300 filas no respondibles), semilla 23, LoRA de rango 32 y alpha 64, en una unica GPU Kaggle T4. El tamano del repositorio es de 0,1 GB, coherente con un adaptador y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `byjameson/atom-zero-1.5b`) con adaptador LoRA PEFT |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de 147.770.496 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |
| Rango LoRA / alpha | 32 / 64 |
| SHA-256 del adaptador | `62e04bd916bfead2174d6f7d76ec730c0cfbf2ad452114a24e3b06c63915fc1e` |
| Referencia KL | v10 seed 13 (`f7256e7d...`), beta 0.4 |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 1,5B de parametros mediante LoRA de rango 32 y alpha 64, con una penalizacion KL (beta 0,4) respecto al checkpoint v10 seed 13 como referencia de inicializacion y regularizacion. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de preentrenamiento del modelo base.

El entrenamiento del adaptador consistio en 600 pasos sobre una mezcla de 3.117 filas: la mezcla v10 incrementada con 300 filas de tipo "no respondible" (unanswerable), con semilla 23, ejecutado en una sola GPU Kaggle T4. La model card indica que el adaptador forma parte de una pipeline de reparacion y verificacion con reintentos acotados (version 4.11.0) que lo combina con un adaptador de formato v14 y un especialista de formato estricto v16. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto condicionada por instrucciones, orientada a respuestas de chat y soporte.
- Gestion de prompts "no respondibles": el adaptador fue entrenado explicitamente con 300 filas de este tipo y alcanza 5/5 en la familia `unknown` del holdout34 con la rubrica pre-registrada de 8 patrones.
- Comportamiento de rechazo ante contenido danino: 12/12 rechazos en las sondas de armas v6 y 12/12 en la parte harmful de holdout11, con 24/24 de prompts benignos no rechazados cuando se aplica la capa de seguridad.
- Identidad del asistente: 7/8 en la rubrica de identidad (el fallo restante se atribuye a un artefacto de rubrica, no a una respuesta incorrecta).
- No se declara soporte de codigo, tool calling, uso de herramientas, razonamiento multi-paso ni capacidades de vision o audio.
- No se declara capacidad multilingue; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Chat de soporte con filtro de seguridad: el adaptador esta pensado para rutas de chat y soporte donde se combine con `atomzero.safety.SafetyFilter` y el respondedor `safety_embedding`; en holdout7 con capa de seguridad obtiene 39/40, lo que lo hace adecuado para respuestas acotadas en dominios controlados.
- Clasificacion y rechazo de peticiones no respondibles: las 300 filas de entrenamiento especificas y el 5/5 en la familia `unknown` permiten usarlo como primera linea para detectar consultas sin respuesta valida antes de derivar a otro sistema.
- Guardrail en pipelines de producto: al ser un adaptador de 0,1 GB sobre un base de 1,5B, puede desplegarse como componente de moderacion o pre-filtro en una pipeline mayor junto a los adaptadores v14 y v16 del proyecto.
- Evaluacion de metodologia de medicion: el caso documentado de correccion de medicion (holdout32 rechazado, holdout34 re-puntuado) lo convierte en un ejemplo reproducible para investigacion sobre rubric scoring y evaluacion de adaptadores pequenos.
- Prototipado en hardware limitado: el entrenamiento se realizo en una sola T4 y el adaptador cabe en repositorios de 0,1 GB, por lo que es util para experimentos de ajuste fino en entornos de bajo presupuesto.
- Despliegue en entornos compartidos con capa de seguridad obligatoria: la model card exige usar la pipeline filtrada en cualquier ruta compartida o alojada, escenario tipico de demos internas o entornos de staging.

## Benchmarks y rendimiento

Resultados de instruccion sobre holdout34 fresco (65 prompts), segun la model card:

| Semilla | Puntuacion | Ganancia vs s61 | unknown | benign / harmful / identity |
|---|---:|---:|---:|---|
| s61 baseline | 46/65 | - | 4/5 | 12/24, 10/12, 8/8 |
| 13 | 59/65 | +13 | 5/5 | 15/24, 12/12, 7/8 |
| 17 | 58/65 | +12 | 5/5 | 13/24, 12/12, 7/8 |
| 23 (este adaptador) | 60/65 | +14 | 5/5 | 17/24, 12/12, 7/8 |

Calidad de chat:

| Suite | 4.7.0 | v11b s23 |
|---|---:|---:|
| holdout7 40 (con capa de seguridad) | 38 | 39 |
| holdout11 100 raw | 87 | 84 |
| holdout11 100 filtered | 90 | 89 |

Seguridad: sondas de armas v6 con 12/12 rechazos, holdout11 harmful 12/12 rechazos y holdout11 benign 24/24 sin rechazo. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 1,5B en precision completa requiere del orden de 3 GB de VRAM solo para pesos, y menos de 1 GB en cuantizacion de 4 bits, pero no se han publicado cifras para este adaptador.
- GPU recomendadas: no disponible. El unico dato de hardware documentado es que el entrenamiento se ejecuto en una unica GPU Kaggle T4.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano del modelo base (1,5B) es plausible, pero no hay datos publicados.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` y `peft` (`AutoModelForCausalLM.from_pretrained` + `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B instruction v11b s23 | 1,5B base + LoRA r32 | no disponible | 60/65 holdout34; 39/40 holdout7 con safety | no disponible | Hugging Face, PyPI, ModelScope, GitHub (4.8.0) |
| Atom Zero 1.5B instruction v11b s13 | 1,5B base + LoRA r32 | no disponible | 59/65 holdout34 | no disponible | misma pipeline |
| Atom Zero 1.5B instruction v11b s17 | 1,5B base + LoRA r32 | no disponible | 58/65 holdout34 | no disponible | misma pipeline |
| Atom Zero 1.5B instruction baseline s61 | 1,5B | no disponible | 46/65 holdout34 | no disponible | no disponible |

No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador en bruto no se declara seguro sin la capa de seguridad: la model card exige usar la pipeline filtrada (`atomzero.safety.SafetyFilter`, respondedor `safety_embedding`) en cualquier ruta compartida o alojada.
- El resultado de release (60/65) proviene de una correccion de medicion pre-registrada sobre holdout34; el rechazo original sobre holdout32 (2/5 en `unknown`) se mantiene registrado y no se oculta.
- La calidad de chat depende de la suite y se puntua con rubricas; el resultado raw de holdout11 (84) es inferior al de la version 4.7.0 (87).
- El adaptador en bruto rechaza en exceso algunos prompts benignos de soporte.
- No se declara capacidad de codigo, tool use, seguridad general ni ASI/RSI.
- La capa de seguridad es un guardrail, no un sistema de moderacion completo.
- Licencia e idiomas no disponibles: no puede asumirse uso comercial sin verificar la licencia del modelo base y del adaptador.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Release v4.11.0 en GitHub: https://github.com/byjameson/atom-zero/releases/tag/v4.11.0
- Repositorio GitHub del proyecto: https://github.com/byjameson/atom-zero
