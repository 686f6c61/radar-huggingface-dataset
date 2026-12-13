# d4ydy/sixthphysics-qwen3.5-9b-lora

## Resumen

SixthPhysics-Qwen3.5-9B-LoRA (v3 CEFR) es un adaptador LoRA de tipo PEFT desarrollado por el usuario independiente d4ydy sobre el modelo base Qwen/Qwen3.5-9B. Su propósito no es la generación de texto generalista, sino la autoría de preguntas de examen de física preuniversitaria dentro de un harness neuro-simbólico determinista de dos turnos. El adaptador propone escenarios físicos en un primer turno, un solver determinista en TypeScript valida las magnitudes, y un segundo turno redacta el enunciado final, el esquema de corrección y el diagrama SVG.

El modelo cubre simultáneamente tres especificaciones: IB Physics (primera evaluación 2025, SL y HL, temas A-E), UK A-Level Physics (DfE Core, AQA 7407/7408, OCR y Edexcel, incluyendo prácticas obligatorias RP1-RP12) y NCUK International Foundation Year (IFYPH005, módulos AC1-AC8). El adaptador tiene 58.195.968 parámetros entrenables, un 0,6147 % del modelo base de 9,47B, con rango LoRA 32 y alpha 64.

Es relevante porque ejemplifica un patrón de despliegue muy concreto: un modelo pequeño-medio ajustado con LoRA para una tarea estrecha y verificable, donde la calidad no depende solo del LLM sino de un verificador simbólico externo. El proyecto es independiente y declara no haber usado materiales con copyright de las organizaciones examinadoras. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForConditionalGeneration) con adaptador LoRA; torre de visión congelada; modo thinking desactivado |
| Parametros totales | 9,47B en el modelo base; 58.195.968 parámetros entrenables en el adaptador (0,6147 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en bf16; cuantizaciones GGUF publicadas en repo separado (d4ydy/sixthphysics-qwen3.5-9b-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en repo aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer decoder-only de 9,47B parámetros con torre de visión que permanece congelada durante el ajuste y con el modo de razonamiento extendido desactivado. La innovación principal no está en el LLM sino en el harness de dos turnos: el primer turno genera una propuesta de escenario físico, un solver determinista en TypeScript con 253 tipos de solver sobre 11 dominios calcula y verifica las magnitudes, y el segundo turno redacta el paquete final (enunciado, esquema de corrección y SVG) a partir de los recibos verificados.

El entrenamiento usó el split v3 CEFR B1/B2 consolidado de 8.531 trazas, agrupadas en 349 familias, durante 1,0 época (533 pasos). La configuración LoRA es r=32, alpha=64, dropout=0,10. El checkpoint promocionado (ckpt-1.0ep) se seleccionó exclusivamente sobre el conjunto de validación retenido (N = 645), comparándolo con ckpt-best-val-nll (paso 100) y ckpt-0.5ep (paso 267), sin consultar el conjunto de test. El adaptador tiene SHA-256 e01677e3b702e884bdbd57c887ff9397ca3477c355f0b65aafa579b42a50c2b1. No se detalla en la información disponible la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de preguntas de física preuniversitaria verificadas por solver, en formato MCQ y multiparte.
- Razonamiento físico estructurado en dos turnos con propuesta de escenario y autoría final.
- Uso de herramientas (tool-use) a través del harness determinista de solvers.
- Generación de diagramas SVG asociados al enunciado, con guardas de validación.
- Producción de esquemas de corrección y formateo a 3 cifras significativas con aritmética en línea.
- Alineación curricular con tres especificaciones simultáneas (IB 2025, A-Level UK, NCUK IFY).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión: la torre existe en el modelo base pero está congelada; no se declara uso de visión en esta tarea.

## Casos de uso

- Generación de bancos de preguntas para academias y editoriales: el modelo produce enunciados con solución verificada por solver, lo que reduce la revisión manual a la alineación curricular y el estilo.
- Plataformas de práctica adaptativa: integrado en el harness de dos turnos, permite crear preguntas nuevas por tema y dificultad bajo demanda, con esquema de corrección incluido.
- Evaluación formativa en centros de bachillerato: genera ejercicios alineados a IB, A-Level o NCUK para deberes y simulacros, con diagramas SVG listos para renderizar.
- Preparación de exámenes con feedback automático: el esquema de corrección y el formateo a 3 cifras significativas facilitan la corrección automática de respuestas numéricas.
- Investigación en neuro-simbólico aplicado a educación: sirve como caso de estudio de acoplamiento entre un LLM ajustado con LoRA y un verificador simbólico determinista.
- Prototipado de asistentes docentes: el modelo puede redactar borradores de problemas que el profesorado revisa y ajusta, reduciendo el tiempo de autoría.
- Generación de contenido para apps móviles de estudio: las cuantizaciones GGUF permiten desplegar el modelo en infraestructura modesta para servir preguntas en línea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) para el checkpoint v3 ckpt-1.0ep:

| Conjunto | Metrica | Valor |
|---|---|---|
| Locked Val (family-disjoint) | End-to-End Verified (0 reintentos) | 75,81 |
| Locked Val (family-disjoint) | End-to-End Verified (1 reintento, bucle cerrado) | 82,02 |
| Locked Val (family-disjoint) | Teacher-Forced Step 2 Verified | 88,99 |
| Locked Test (family-disjoint) | End-to-End Verified (0 reintentos) | 55,12 |
| Locked Test (family-disjoint) | End-to-End Verified (1 reintento, bucle cerrado) | 68,09 |
| Locked Test (family-disjoint) | Syllabus Alignment (1 reintento) | 86,35 |
| Locked Test (family-disjoint) | Teacher-Forced Step 2 Verified | 85,32 |
| Novel-1500 (IB / A-Level / NCUK) | End-to-End Verified (0 reintentos) | 72,47 |
| Novel-1500 (IB / A-Level / NCUK) | End-to-End Verified (1 reintento, bucle cerrado) | 78,00 |
| Novel-1500 (IB / A-Level / NCUK) | Syllabus Alignment (1 reintento) | 89,40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 9,47B en bf16 se requiere aproximadamente 19-20 GB, y en cuantización de 4 bits alrededor de 6-7 GB, aunque estas cifras son estimaciones generales y no datos del autor.
- GPU recomendadas: A100 o H100 para bf16 con holgura; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB usando las cuantizaciones GGUF publicadas.
- Opciones de despliegue: llama.cpp y Ollama mediante el repo GGUF; vLLM o TGI para servir el adaptador PEFT sobre el modelo base; la librería PEFT es la vía nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SixthPhysics-Qwen3.5-9B-LoRA | 9,47B base + adaptador LoRA | no disponible | Generación de preguntas de física verificadas por solver | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3.5-9B (base) | 9,47B | no disponible | Modelo generalista multilingüe | según modelo base | Hugging Face |
| Alternativas especializadas en educación física | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se declara soporte de otros idiomas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La caída entre validación (75,81) y test (55,12) en modo sin reintentos sugiere sensibilidad a la distribución y posible sobreajuste al split de validación.
- El modelo depende del harness determinista de dos turnos; usarlo fuera de ese pipeline puede degradar mucho la calidad de las preguntas generadas.
- Riesgo de alucinación en magnitudes físicas si se usa sin el verificador simbólico.
- El proyecto es independiente y no está afiliado a IBO, AQA, OCR, Edexcel, WJEC ni NCUK; las marcas mencionadas pertenecen a sus titulares.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3.5-9B.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar despliegues con prompts largos.
- El adaptador tiene un tamaño de repo de 0,5 GB, coherente con un LoRA, pero requiere descargar el modelo base completo para su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones GGUF: https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF
- Dataset: https://huggingface.co/datasets/d4ydy/sixthphysics-bench-and-bank
- Aplicación de práctica: https://sixthphysics.co.uk
- Código fuente: https://github.com/sixthphysics/sixthphysics
