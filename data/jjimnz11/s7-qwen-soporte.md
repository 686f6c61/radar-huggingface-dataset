# jjimnz11/s7-qwen-soporte

## Resumen

`s7-qwen-soporte` es un adaptador LoRA publicado por el usuario jjimnz11 sobre el modelo base `Qwen/Qwen3-0.6B` (revisión `c1899de289a04d12100db370d81485cdf75e47ca`), orientado a una tarea muy concreta: clasificar consultas de soporte en espanol y devolver un JSON con categoria, prioridad y respuesta sugerida. No es un modelo completo, sino un adaptador PEFT que se carga junto al modelo base.

El proyecto tiene un caracter claramente educativo y de validacion metodologica: corpus sintetico de 240 ejemplos de entrenamiento, 30 de validacion y 30 de test, con 40 situaciones base y seis prefijos por situacion. La model card documenta de forma inusualmente detallada el proceso de seleccion de prompt (comparativa base vs few-shot) y el uso de una reserva de test congelada antes de evaluar.

Su relevancia es limitada fuera del ambito de la practica: no es un modelo de proposito general ni compite en benchmarks abiertos, pero sirve como ejemplo reproducible de fine-tuning con LoRA sobre un modelo de 0.6B y de evaluacion disciplinada con separacion de conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | No disponible (adaptador LoRA con r=8; el modelo base tiene 0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 768) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache-2.0 (modelo base y adaptador); codigo MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-0.6B`, un transformer decoder-only pequeno. La configuracion LoRA es r=8, alpha=16, dropout=0.05, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Entrenamiento de 2 epocas, learning rate 2e-4, batch size 2 con 4 pasos de acumulacion (batch efectivo 8), semilla 42 y longitud maxima 768. La perdida se calcula solo sobre la respuesta. Se uso `enable_thinking=False` de forma consistente en entrenamiento e inferencia, y generacion greedy con maximo de 180 tokens.

Los datos son sinteticos: 240 ejemplos de train, 30 de validacion y 30 de test, con familias separadas y sin duplicados de texto normalizado entre grupos. El conjunto de train se construye a partir de 40 situaciones combinadas con seis prefijos. Las categorias son acceso, facturacion, tecnico y consulta; las prioridades alta, media y baja. La perdida media de entrenamiento fue 0.149967, la perdida final de validacion 0.010551, y la duracion registrada 422.4 segundos en dispositivo mps.

## Capacidades

- Generacion de texto en espanol con salida estructurada en JSON (categoria, prioridad y respuesta).
- Clasificacion de consultas de soporte en cuatro categorias y tres niveles de prioridad.
- Generacion de respuestas sugeridas al usuario dentro del mismo JSON.
- No soporta tool calling ni function calling de forma documentada.
- No hay soporte de agentes, razonamiento multi-paso ni modo thinking activado (se fuerza `enable_thinking=False`).
- Capacidad multilingue limitada al espanol segun la model card.
- No incluye vision, audio ni otras modalidades.

## Casos de uso

- Clasificacion de tickets de soporte en espanol: el adaptador devuelve categoria y prioridad en JSON, lo que permite enrutar automaticamente incidencias a los equipos correspondientes en un flujo de mesa de ayuda.
- Prototipado de pipelines de soporte: sirve como base para experimentar con salida estructurada en un modelo de 0.6B antes de escalar a modelos mayores o a datos reales.
- Generacion de borradores de respuesta: la respuesta incluida en el JSON puede usarse como sugerencia para agentes humanos, no como accion ejecutada.
- Docencia y formacion en fine-tuning: el repositorio documenta configuracion LoRA, seleccion de prompt y evaluacion con reserva congelada, lo que lo convierte en material didactico reproducible.
- Evaluacion de tecnicas de prompting vs adaptacion: la model card compara base, few-shot y LoRA sobre el mismo conjunto, util para estudiar el impacto del ajuste fino en tareas de clasificacion.
- Validacion de esquemas JSON en produccion: al garantizar JSON valido y esquema valido en el 100 % de los casos de test, puede integrarse como paso previo a un validador de esquema en pipelines internos.
- Analisis de sesgos y robustez en corpus sinteticos: util para estudiar como un adaptador pequeno generaliza (o no) cuando la diversidad de datos es limitada.

## Benchmarks y rendimiento

Resultados propios publicados por el autor sobre 30 casos de test:

| Condicion | JSON valido | Esquema valido | Categoria | Prioridad | Ambas |
|---|---:|---:|---:|---:|---:|
| qwen_base | 30/30 (100.0 %) | 30/30 (100.0 %) | 13/30 (43.3 %) | 7/30 (23.3 %) | 3/30 (10.0 %) |
| qwen_fewshot | 30/30 (100.0 %) | 30/30 (100.0 %) | 20/30 (66.7 %) | 22/30 (73.3 %) | 15/30 (50.0 %) |
| qwen_lora | 30/30 (100.0 %) | 30/30 (100.0 %) | 28/30 (93.3 %) | 29/30 (96.7 %) | 27/30 (90.0 %) |

Seleccion de prompt sobre validacion (30 casos):

| Prompt | Casos | Categoria | Prioridad | Ambas |
|---|---:|---:|---:|---:|
| base_validacion | 30 | 14/30 | 5/30 | 3/30 |
| cuatro_ejemplos | 30 | 20/30 | 17/30 | 13/30 |
| seis_ejemplos | 30 | 20/30 | 18/30 | 13/30 |

Configuracion elegida: `cuatro_ejemplos` con 4 ejemplos (TR-001, TR-061, TR-121, TR-181), fijada el 2026-12-12T12:06:03.960273+00:00 antes de evaluar test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 0.6B, cabe en GPU consumer con margen amplio (estimacion orientativa: menos de 2 GB en fp16, menos de 1 GB en cuantizacion 4 bits).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; el autor uso dispositivo mps (Apple Silicon).
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: Transformers + PEFT (`PeftModel.from_pretrained`); no se documentan despliegues con vLLM, Ollama, llama.cpp ni TGI. El autor incluye `probar_adaptador.py` para reproduccion local.
- Latencia y throughput: no disponibles; la model card solo indica una duracion de entrenamiento de 422.4 segundos en mps.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El propio autor compara el adaptador contra el modelo base (`qwen_base`) y contra la variante few-shot (`qwen_fewshot`) sobre el mismo conjunto de test, pero no frente a otros modelos o adaptadores de terceros.

## Limitaciones y advertencias

- Corpus pequeno y sintetico: 40 situaciones de train con seis prefijos; la diversidad es limitada y no representa consultas reales de soporte.
- 30 casos de test no demuestran calidad en produccion; los resultados deben interpretarse como evidencia preliminar.
- Riesgo de alucinacion y de etiquetas o JSON incorrectos, aunque en test la tasa de JSON y esquema valido fue del 100 %.
- Las respuestas generadas son sugerencias, no acciones ejecutadas; no deben tratarse como decisiones automaticas sin supervision.
- El sistema no se reajusto despues de test, lo cual es metodologicamente correcto pero implica que no hay garantia de generalizacion mas alla del conjunto evaluado.
- Licencia Apache-2.0 en modelo base y adaptador; codigo bajo MIT. Uso comercial permitido por licencia, pero la calidad no esta validada para entornos productivos.
- El modelo fuerza `enable_thinking=False`; no se documenta comportamiento con modo thinking activado.
- Idioma limitado al espanol; no hay evidencia de rendimiento en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/jjimnz11/s7-qwen-soporte
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Revision del modelo base: c1899de289a04d12100db370d81485cdf75e47ca
