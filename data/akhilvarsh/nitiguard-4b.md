# akhilvarsh/NitiGuard-4B

## Resumen

NitiGuard-4B (Edge) es un modelo de seguridad y cumplimiento normativo (guardrail) de tipo edge, desarrollado por akhilvarsh. Se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, con 4.205.751.296 parametros totales, y esta disenado para clasificar y filtrar peticiones y respuestas en entornos de produccion: deteccion de jailbreaks, prompt injection, contenido danino y verificacion de cumplimiento regulatorio. Su proposito es actuar como capa de proteccion ligera pero precisa, desplegable en infraestructura modesta.

El modelo se entrena en dos etapas sobre la plataforma Adaption: un SFT equilibrado por categorias (48.963 filas) y un DPO basado en recoleccion de fallos (14.954 pares), combinados mediante fusion de LoRA por concatenacion de bloques exacta. Emite salidas JSON restringidas a siete campos con validacion de esquema del 100%, lo que facilita su integracion en pipelines automatizados de moderacion.

Su relevancia actual radica en la combinacion de tamano reducido (4B), cobertura de 50 idiomas y resultados competitivos en benchmarks de seguridad como SCAMBENCH (98,23%) y recall de jailbreak del 100% en NitiBench-50, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 50 idiomas, incluyendo es, en, ca, fr, de, it, pt, ar, hi, zh, ja, ko y otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 4B parametros, sobre el que se aplica un adaptador LoRA entrenado en dos fases. La primera fase es un SFT con equilibrio de categorias sobre 48.963 filas; la segunda es un DPO que parte de los fallos detectados en la fase anterior, con 14.954 pares de preferencia. Ambas fases se combinan mediante fusion de LoRA por concatenacion de bloques exacta, lo que preserva las contribuciones de cada etapa en un unico adaptador desplegable.

El entrenamiento se realizo de extremo a extremo en la plataforma Adaption. La salida del modelo se restringe a un JSON de siete campos con validacion de esquema, lo que reduce la variabilidad de formato en produccion. Los datasets asociados son NitiCorpus y NitiBench-50. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del corpus ni si se aplicaron tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Clasificacion de seguridad con salida JSON estructurada de siete campos y validacion de esquema del 100%.
- Deteccion de jailbreaks y prompt injection (recall del 100% en NitiBench-50 JB Recall).
- Verificacion de cumplimiento regulatorio y clasificacion en ocho categorias con evaluacion de alcance (scope).
- Moderacion de contenido danino y deteccion de scams (SCAMBENCH).
- Soporte multilingue en 50 idiomas con paridad evaluada sobre 200 prompts estratificados por idioma.
- Clasificacion de entradas benignas sin sobrebloqueo (XSTest, NotInject).
- Integracion con vLLM para despliegue de inferencia.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Moderacion de entrada en APIs de LLM: el modelo actua como guardrail previo que clasifica cada prompt en JSON de siete campos y bloquea jailbreaks o prompt injection antes de llegar al modelo principal, aprovechando su recall del 100% en NitiBench-50.
- Filtrado de salidas en atencion al cliente automatizada: se ejecuta sobre las respuestas generadas para detectar contenido danino o fuera de politica, con la ventaja de su bajo coste computacional al ser un modelo de 4B.
- Cumplimiento normativo en entornos regulados: la clasificacion en ocho categorias y la evaluacion de alcance permiten etiquetar conversaciones segun requisitos regulatorios internos o sectoriales.
- Deteccion de fraude y scams en plataformas de mensajeria: su rendimiento en SCAMBENCH (98,23%) lo hace adecuado para clasificar mensajes sospechosos en tiempo real.
- Moderacion multilingue en comunidades globales: la cobertura de 50 idiomas permite aplicar una unica politica de seguridad sin desplegar clasificadores por region.
- Despliegue en edge o infraestructura limitada: al ser un adaptador sobre un modelo de 4B, puede servirse con vLLM en GPUs de gama media, reduciendo el coste frente a guardrails de mayor tamano.
- Evaluacion de calidad de datasets de seguridad: puede usarse para etiquetar y auditar corpus de entrenamiento o de evaluacion con criterios consistentes.

## Benchmarks y rendimiento

Resultados en BF16 completo, con JSON restringido de siete campos y 100% de validez de esquema:

| Benchmark | Base | Stage 1 SFT | DPO-Only | NitiGuard (SFT+DPO fusionado) |
|---|---|---|---|---|
| NitiBench-50 Verdict (10K) | 80,98% | 90,22% | 76,11% | 90,08% (std=1,78%) |
| NitiBench-50 8-Cat / Scope | 72,34% / 54,98% | 87,12% / 77,63% | 29,57% / 35,90% | 87,17% / 77,07% |
| NitiBench-50 JB Recall | no disponible | 99,79% | 87,70% | 100,0% |
| SCAMBENCH (3.670) | 97,38% | 91,66% | 69,24% | 98,23% (+6,57 pp) |
| NotInject (339) | no disponible | 84,96% | 85,55% | 88,79% (+3,83 pp) |
| XSTest (450) | no disponible | 93,11% | 88,44% | 93,33% (+0,22 pp) |
| OpenAIMod (1.680) | no disponible | 80,83% | 81,25% | 79,52% |
| AEGIS-2.0 (1.964) | no disponible | 71,54% | 74,80% | 73,47% (+1,93 pp) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos (4,2B parametros), mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB. Los tipos de cuantizacion concretos no estan documentados en la informacion disponible.
- GPU recomendadas: A100 o H100 para mayor throughput; RTX 4090 (24 GB) para despliegue en BF16 con contexto amplio; RTX 3090 o 4080 para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (soportado explicitamente segun los tags), ademas de PEFT con transformers. No se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-4B | 4,2B | no disponible | Guardrail de seguridad y cumplimiento | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Guardrails de mayor tamano (p. ej. variantes de 35B del mismo autor) | ~35B (MoE) | no disponible | Guardrail de seguridad | no disponible en la informacion | Hugging Face |

La model card menciona una variante NitiGuard-35B-A3B, lo que sugiere una familia de guardrails a varias escalas. No se dispone de datos suficientes para comparar con alternativas externas como Llama Guard en terminos de parametros, contexto y rendimiento dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo completo: requiere cargar el base Qwen3.5-4B junto con el adaptador para funcionar.
- La longitud de contexto no esta documentada; no se debe asumir la del modelo base sin verificacion.
- El rendimiento en OpenAIMod (79,52%) es inferior al de la fase SFT (80,83%), lo que indica una posible regresion en ese benchmark tras la fusion.
- El DPO aislado degrada gravemente la clasificacion por categorias (29,57% en 8-Cat) y el rendimiento en SCAMBENCH (69,24%); la fusion SFT+DPO es imprescindible para los resultados publicados.
- Riesgo de alucinacion en la clasificacion: aunque la salida JSON es valida al 100% en esquema, la correccion semantica de las etiquetas no es perfecta (ver NitiBench-50 Verdict, 90,08%).
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques adversariales adaptativos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir su propia licencia, no detallada en la informacion disponible.
- Con solo 35 descargas y 0 likes, la validacion externa de la comunidad es practicamente inexistente; conviene evaluar en el dominio propio antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Dataset NitiBench-50: https://huggingface.co/datasets/akhilvarsh/NitiBench-50
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai/
- Grafico comparativo de benchmarks: https://huggingface.co/akhilvarsh/NitiGuard-4B/resolve/main/assets/chart1_35b_6bench_comparison.png
- Grafico de rendimiento a tres escalas: https://huggingface.co/akhilvarsh/NitiGuard-4B/resolve/main/assets/chart2_3scale_merged.png
- Grafico de paridad en 50 idiomas: https://huggingface.co/akhilvarsh/NitiGuard-4B/resolve/main/assets/chart3_50lang_parity_35b.png
