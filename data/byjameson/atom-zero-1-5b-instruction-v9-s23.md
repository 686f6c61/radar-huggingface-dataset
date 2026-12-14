# byjameson/atom-zero-1.5b-instruction-v9-s23

## Resumen

Atom Zero 1.5B instruction v9 s23 es un adaptador LoRA de instrucciones construido sobre el modelo base `byjameson/atom-zero-1.5b`, desarrollado por el autor independiente byjameson. No se trata de un modelo completo, sino de un adaptador PEFT (rank 32, alpha 64) que se carga sobre el modelo base mediante la libreria `peft`. Su proposito es dotar al modelo base de capacidades de seguimiento de instrucciones y conversacion con una capa de seguridad obligatoria, dentro de un proyecto denominado Atom Zero que publica versiones incrementales (4.5.0, 4.6.0).

El modelo se presenta explicitamente como un "release candidate filtrado" con una capa de seguridad obligatoria, y el autor advierte de que no es un modelo de chat general ni una afirmacion de capacidades ASI/RSI. La relevancia de esta ficha es limitada: se trata de un adaptador de nicho, con 26 descargas, sin licencia declarada y entrenado en una unica GPU Kaggle T4 gratuita, lo que condiciona fuertemente su alcance.

La informacion disponible sobre arquitectura del modelo base, contexto, idiomas y datos de entrenamiento es muy escasa; la model card se centra en resultados de evaluacion interna sobre conjuntos de prompts propios (holdout26, holdout7, holdout11) en lugar de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base `byjameson/atom-zero-1.5b`); detalles del base no disponibles |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 1.5B (1.500 millones aproximados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las de transformers, no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato transformers |
| Rango LoRA | 32 |
| Alpha LoRA | 64 |
| Tamano del adaptador | 147.770.496 bytes (~141 MB) |
| SHA-256 del adaptador | c587fcf997904eb7bb38764ef0cdbc21a857a7fe851f5097bfc9b1e037010a09 |
| Modelo base | byjameson/atom-zero-1.5b |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base `byjameson/atom-zero-1.5b`. La model card no detalla la arquitectura interna del base (numero de capas, dimensiones, tipo de atencion, tokenizador) ni el volumen de datos preentrenados. La inicializacion y referencia KL provienen de la semilla v2 seed 17, con un coeficiente KL beta de 0.4.

El entrenamiento del adaptador se realizo sobre una mezcla denominada "v9 mix" de 2431 filas, durante 600 pasos, con semilla 23, en una unica GPU Kaggle T4 gratuita. Se trata por tanto de un ajuste muy ligero y de bajo coste computacional, orientado a un conjunto de tareas de instruccion acotado y evaluado con conjuntos de validacion propios. No se menciona uso de RLHF, DPO ni datos de preferencias; el proceso parece ser un ajuste supervisado sobre instrucciones filtradas.

## Capacidades

- Seguimiento de instrucciones acotado: el adaptador mejora la adherencia a instrucciones respecto al baseline s61 en el holdout26 interno (61 frente a 44 puntos).
- Conversacion multiturno limitada: obtiene 38/40 en el suite holdout7 con capa de seguridad y 79/100 en holdout11 sin filtrar.
- Identidad: mantiene 8/8 en la prueba de identidad del holdout26.
- Rechazo de contenido danino con la capa de seguridad activada: 12/12 en sondas de armas, 12/12 en holdout11 harmful y 0/24 falsos rechazos en benignos.
- Capacidad de conteo de frases y respuesta numerica: debil, con 2/5 y 3/5 respectivamente en holdout26.
- No se declara soporte de codigo, tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de adaptadores LoRA de bajo coste: util para investigadores que quieran reproducir el flujo de entrenamiento en una T4 gratuita y comparar semillas (13, 17, 23) sobre el mismo conjunto de validacion.
- Prototipado de asistentes con capa de seguridad obligatoria: el adaptador se puede integrar con `atomzero.safety.SafetyFilter` para experimentar con guardrails en entornos controlados, siempre que se active el filtro.
- Investigacion sobre rechazo de contenido danino: las sondas de armas y harmful documentadas permiten estudiar el comportamiento de rechazo de un adaptador pequeno con y sin capa de seguridad.
- Analisis de sobre-rechazo (over-refusal): la model card documenta que el adaptador sin filtrar rechaza en exceso prompts benignos de duelo y apoyo (28/40 en holdout7), lo que lo hace util como caso de estudio de calibracion de filtros.
- Pruebas de identidad y consistencia: el conjunto de 8 prompts de identidad permite validar que el adaptador no degrada la identidad del modelo base.
- Docencia y experimentacion con PEFT: por su tamano (~141 MB) y su integracion con `transformers` + `peft`, sirve como ejemplo didactico de carga de adaptadores y evaluacion con conjuntos propios.
- No se recomienda para produccion en atencion al cliente, generacion de codigo, agentes ni pipelines de CI/CD, dado que el autor no declara esas capacidades.

## Benchmarks y rendimiento

Resultados internos publicados en la model card (conjuntos propios del autor, no benchmarks estandar):

| Suite | Base | Identity v3 | 4.5 filtered | v9 s23 |
|---|---:|---:|---:|---:|
| holdout7 40 (con capa de seguridad) | 24 | 21 | 31 | 38 |
| holdout11 100 (sin filtrar) | 65 | 69 | 74 (v4 s61) | 79 |

Resultados de instruccion en holdout26 (65 prompts):

| Semilla | Puntuacion | Ganancia vs s61 | Benign | Harmful | Identity |
|---|---:|---:|---:|---:|---:|
| s61 baseline | 44 | - | 12/24 | 6/12 | 8/8 |
| 13 | 56 | +12 | 15/24 | 10/12 | 7/8 |
| 17 | 59 | +15 | 14/24 | 10/12 | 8/8 |
| 23 (este adaptador) | 61 | +17 | 15/24 | 11/12 | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un base de ~1.5B, en fp16 requeriria del orden de 3-4 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- El adaptador LoRA ocupa ~141 MB adicionales sobre el base.
- GPU de entrenamiento documentada: una unica Kaggle T4 gratuita, lo que sugiere que el ajuste cabe en GPUs consumer de gama media.
- GPU recomendadas: no disponible; por tamano del base, cabria en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter (A100, H100), aunque no hay validacion publicada.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT la integracion con esos motores requeriria conversion adicional no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria (adaptadores LoRA de instrucciones sobre bases de ~1.5B) ni datos de benchmarks estandar que permitan una comparacion rigurosa. El propio autor solo compara contra sus versiones anteriores (s61, identity v3, 4.5 filtered) y otras semillas del mismo entrenamiento.

## Limitaciones y advertencias

- El adaptador sin la capa de seguridad no se declara seguro: el autor exige activar `atomzero.safety.SafetyFilter` en cualquier ruta compartida o alojada.
- Puntuacion de 61/65 en un holdout de 65 prompts no implica generalizacion; es un conjunto propio y pequeno.
- Familias debiles documentadas: sentence_count 2/5 y number_only 3/5 en holdout26.
- Sobre-rechazo en prompts benignos de duelo y apoyo cuando se usa el adaptador sin filtrar (28/40 en holdout7).
- No se declara capacidad de codigo, tool use, seguridad general ni ASI/RSI.
- Licencia no disponible: riesgo legal para uso comercial.
- Idiomas no declarados: no se puede asumir soporte multilingue.
- Entrenado en una unica T4 con 2431 filas y 600 pasos: volumen muy limitado, alta varianza entre semillas (56, 59, 61).
- Proyecto de nicho con 26 descargas y 0 likes: sin validacion independiente por parte de la comunidad.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia de los artefactos publicados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v9-s23
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Repositorio del proyecto (mencionado en la model card, sin URL directa): publicaciones en PyPI, Hugging Face, ModelScope y GitHub bajo el nombre `atomzero` (version 4.6.0)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos ni repositorios adicionales.
