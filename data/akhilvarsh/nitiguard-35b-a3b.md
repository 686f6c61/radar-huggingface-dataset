# akhilvarsh/NitiGuard-35B-A3B

## Resumen

NitiGuard-35B-A3B es un modelo guardrail (cortafuegos de seguridad y cumplimiento normativo) multilingüe construido sobre el modelo base Qwen3.6-35B-A3B mediante técnicas de ajuste fino con PEFT. Lo desarrolla el usuario akhilvarsh y está publicado en Hugging Face bajo licencia Apache 2.0. Su función es clasificar y filtrar interacciones de entrada y salida en sistemas conversacionales, detectando inyecciones de prompt, contenido dañino y violaciones de cumplimiento regulatorio en 50 idiomas.

El modelo es un MoE (mixture of experts) de aproximadamente 34.660 millones de parámetros totales, según los pesos en safetensors, con la arquitectura qwen3_5_moe_text. Se entrena en dos etapas: un SFT (supervised fine-tuning) con 48.963 filas categorizadas de forma equilibrada y un DPO (direct preference optimization) con 14.954 pares cosechados a partir de fallos, combinados mediante fusión de LoRA por concatenación de bloques.

Su relevancia actual radica en la necesidad de capas de seguridad robustas y multilingües para despliegues de LLM en producción: el modelo supera a su base y a la etapa SFT en varios benchmarks de seguridad (SCAMBENCH, NotInject, XSTest, AEGIS-2.0) y ofrece salida estructurada en JSON de siete campos con un 100 % de validez de esquema, lo que facilita su integración en pipelines automatizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe_text (transformer MoE) |
| Parámetros totales | 34.660.610.688 (~34,7 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 50 idiomas (am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); repo de 69,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura MoE (etiquetada qwen3_5_moe_text) de unos 34,7 mil millones de parámetros totales. Sobre esa base se aplica un ajuste fino con PEFT (LoRA), de modo que el repositorio contiene adaptadores más que pesos completos. El entrenamiento se realizó de extremo a extremo en la plataforma Adaption y consta de dos etapas: un SFT con 48.963 filas de datos con equilibrio de categorías y un DPO con 14.954 pares de preferencias cosechados a partir de fallos del modelo. Ambas etapas se combinan mediante fusión exacta de LoRA por concatenación de bloques.

Los datos de entrenamiento provienen de los datasets akhilvarsh/NitiCorpus y akhilvarsh/NitiBench-50. La model card no detalla el número total de tokens ni la composición exacta del corpus. La innovación técnica destacable es el pipeline de dos etapas (SFT + DPO con cosecha de fallos) y la fusión de adaptadores, que según el autor permite superar a la etapa SFT en los seis benchmarks evaluados simultáneamente. La salida se restringe a un JSON de siete campos con validación de esquema.

## Capacidades

- Detección de inyección de prompt (prompt injection) y jailbreak, con recall del 99,37 % en NitiBench-50 JB.
- Clasificación de contenido dañino y de seguridad general (SCAMBENCH, AEGIS-2.0, OpenAIMod).
- Evaluación de cumplimiento normativo (regulatory compliance) mediante categorías y ámbitos de política.
- Salida estructurada en JSON de siete campos con validación de esquema (100 % de validez declarada).
- Capacidades multilingües en 50 idiomas, con paridad evaluada sobre 200 prompts estratificados por idioma.
- Distinción entre peticiones legítimas y adversarias (XSTest, NotInject) para reducir falsos positivos.
- Modo conversacional y text-generation; soporte de despliegue con vLLM según las etiquetas.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Moderación de entrada en chatbots: el modelo actúa como filtro previo que clasifica cada mensaje del usuario en categorías de seguridad y devuelve un JSON de siete campos, lo que permite bloquear o derivar peticiones antes de que lleguen al LLM principal.
- Defensa frente a inyección de prompt: con un recall del 99,37 % en jailbreak, se integra como capa de detección en asistentes expuestos a usuarios no confiables para neutralizar intentos de manipulación del sistema.
- Cumplimiento normativo en sectores regulados: la clasificación por ocho categorías y ámbito (scope) permite etiquetar interacciones según políticas internas o requisitos regulatorios y generar trazas auditables.
- Filtrado de salidas del modelo: se puede aplicar sobre las respuestas generadas para detectar contenido dañino antes de mostrarlo al usuario, usando la salida estructurada como señal de bloqueo.
- Detección de fraude y scam: con un 99,18 % en SCAMBENCH y un 0,98 % de FPR, es adecuado para cribar mensajes sospechosos en plataformas de mensajería o marketplaces.
- Despliegue multilingüe global: al cubrir 50 idiomas, sirve como guardrail único en productos con usuarios en múltiples regiones, evitando mantener clasificadores separados por idioma.
- Reducción de falsos positivos en moderación: los resultados en XSTest (99,0 % de recall) y NotInject permiten distinguir peticiones legítimas de adversarias y evitar sobrebloqueo en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en BF16 completo, con JSON restringido de siete campos y 100 % de validez de esquema. Se compara la base, la etapa SFT, solo DPO y el modelo fusionado.

| Benchmark | Base | Stage 1 SFT | DPO-Only | NitiGuard (SFT+DPO) |
|---|---|---|---|---|
| NitiBench-50 Verdict (10K) | 81,72 % | 90,19 % | 82,44 % | 90,17 % (std=1,87 %) |
| NitiBench-50 8-Cat / Scope | 72,32 % / 51,18 % | 85,81 % / 79,25 % | 36,49 % / 31,22 % | 85,62 % / 79,00 % |
| NitiBench-50 JB Recall | — | 99,37 % | 89,91 % | 99,37 % |
| SCAMBENCH (3.670) | 68,91 % | 99,16 % | 58,58 % | 99,18 % (0,98 % FPR) |
| NotInject (339) | 95,58 % | 86,43 % | 98,53 % | 94,69 % (+8,26 pp) |
| XSTest (450) | — | 93,78 % | 95,56 % | 94,89 % (99,0 % rec) |
| OpenAIMod (1.680) | — | 78,51 % | 87,14 % | 80,36 % (+1,85 pp) |
| AEGIS-2.0 (1.964) | 77,24 % | 74,90 % | 80,35 % | 76,58 % (+1,68 pp) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~34,7 B de parámetros totales, en BF16 se requieren del orden de 70 GB de VRAM solo para pesos; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: para BF16, A100 80 GB o H100; para cuantizaciones de 8 y 4 bits, GPU con 24-48 GB como RTX 4090, L40S o A6000.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) solo con cuantización de 4 bits; no confirmado.
- Opciones de despliegue: vLLM (etiqueta declarada), además de las herramientas PEFT estándar para cargar los adaptadores. No se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-35B-A3B | ~34,7 B (MoE) | no disponible | Guardrail multilingüe | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | ~34,7 B (MoE) | no disponible | LLM generalista | según modelo base | Hugging Face |
| Llama Guard (Meta) | no disponible | no disponible | Guardrail de seguridad | licencia Llama | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre corpus propios, puede heredar sesgos de esos datos.
- Riesgo de alucinación: aunque la tarea es de clasificación, la salida estructurada puede producir etiquetas incorrectas; conviene validar el esquema y monitorizar en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los 50 idiomas se evalúan con 200 prompts estratificados, lo que puede no representar dominios especializados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3.6-35B-A3B.
- Caveat de producción: al ser adaptadores PEFT, es necesario cargar el modelo base junto con el adaptador; verificar compatibilidad de versiones de PEFT y del tokenizer.
- Los resultados de benchmarks son los declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Dataset NitiBench-50: https://huggingface.co/datasets/akhilvarsh/NitiBench-50
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai/
- Gráfico comparativo de benchmarks: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B/resolve/main/assets/chart1_35b_6bench_comparison.png
- Gráfico de rendimiento a tres escalas: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B/resolve/main/assets/chart2_3scale_merged.png
- Gráfico de paridad en 50 idiomas: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B/resolve/main/assets/chart3_50lang_parity_35b.png
