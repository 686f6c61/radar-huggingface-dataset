# akash99a/gurukulam-panini-sft-v1

## Resumen

Gurukulam Pāṇini SFT v1 es un adaptador QLoRA de 71 MB publicado por el usuario akash99a sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito es asistir en la derivacion gramatical paniniana (Aṣṭādhyāyī) del sanscrito, generando trazas de razonamiento en SLP1 y explicaciones pedagogicas bilingues en hindi e ingles. No es un modelo completo, sino un adaptador PEFT que requiere cargar el modelo base para funcionar.

El enfoque es neuro-simbolico: el adaptador se entrena exclusivamente con datos sinteticos generados por un compilador determinista de reglas paninianas escrito en TypeScript (Gurukulam-Next), sin datos raspados de webs ni etiquetas alucinadas por LLM. La tesis del autor es que la verdad gramatical debe residir en el motor de reglas y no en los pesos neuronales, de modo que el adaptador se limita a la pedagogia y a la generacion de trazas verificables. El entrenamiento se realizo en una Tesla T4 de Google Colab con 5.378 trazas sinteticas (4.892 de entrenamiento y 486 de validacion) durante una epoca.

Es relevante como ejemplo de adaptador de dominio muy pequeno (71 MB) que mejora de forma medible una tarea especializada sobre un modelo de 1.5B, pasando de un 0% de derivaciones exactas en el modelo base a un 80% de sutras correctos y un 75% de forma Devanagari exacta en raices no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, 4-bit NF4) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador de 71 MB; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max_length=512 |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 con doble cuantizacion; el adaptador se distribuye en safetensors |
| Idiomas soportados | SLP1 (transliteracion), hindi (hi), ingles (en); sanscrito en Devanagari como salida |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. La configuracion LoRA es r=16, lora_alpha=32, lora_dropout=0.05, aplicada a todas las capas lineales (q/k/v/o/gate/up/down). El entrenamiento uso QLoRA en 4-bit NF4 con compute dtype fp16 y doble cuantizacion, en una Tesla T4 de 15.360 MiB de VRAM (Google Colab gratuito, CUDA 13.0).

El dataset de entrenamiento es completamente sintetico y generado de forma determinista por el compilador TypeScript de Aṣṭādhyāyī de Gurukulam-Next: 4.308 trazas de derivacion de dhatu (laṭ y lrut en los 10 ganas), 980 de subanta (70 raices nominales x 7 vibhaktis x ekavacana/bahuvacana), 57 de competicion de sandhi, 14 de sintesis de samasa, 13 de pratyahara y 6 de escaneo de chandas, para un total de 5.378 trazas (4.892 train / 486 val con split determinista por entidad). El entrenamiento fue de 1 epoca, 306 pasos, batch efectivo 16, LR coseno 2e-4 con 15 pasos de warmup, max_length=512 y una duracion de 35 minutos y 16 segundos. La perdida bajo de 1.6025 en el paso 20 a 0.0615 en el paso 300.

Un hallazgo tecnico destacable es la auditoria de fertilidad del tokenizador (M4): sobre 60 trazas, Devanagari NFC consume 2.068 tokens frente a 441 tokens en SLP1, una inflacion de 4,69x. Usar SLP1 como scratchpad reduce la longitud de secuencia y el coste de atencion en ese factor, lo que justifica el diseno de las trazas en SLP1.

## Capacidades

- Derivacion gramatical paniniana de dhatus en laṭ y lrut en los 10 ganas, con indicacion de sutras disparados y bloqueados.
- Derivacion nominal (subanta) con genero, vibhakti y numero.
- Generacion de trazas de razonamiento en SLP1 y explicaciones pedagogicas paso a paso en hindi e ingles.
- Sintesis de samasa (Tatpuruṣa, Karmadhāraya, Bahuvrīhi, Dvandva, Avyayībhava).
- Identificacion de intervalos de pratyahara a partir de los Maheśvara Sutras (1.1.71).
- Escaneo de metros clasicos (chandas) con patrones L/G.
- Competicion de sandhi con sutras en conflicto (apavāda, tripādī, padānta), aunque con cobertura debil.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y capacidades de agente: no disponible de forma especifica en la model card (heredadas del base, no documentadas para el adaptador).

## Casos de uso

- Asistente pedagogico de gramatica paniniana: el adaptador genera explicaciones paso a paso en hindi e ingles de como se deriva una forma verbal o nominal, indicando que sutras se disparan, lo que lo hace util en plataformas de ensenanza de sanscrito.
- Generacion de trazas de razonamiento verificables en SLP1: al emitir la derivacion en SLP1 (1 caracter = 1 fonema) se reduce la longitud de secuencia 4,69x respecto a Devanagari, lo que abarata el coste de atencion en pipelines de evaluacion automatica.
- Prototipado de tutores de sanscrito para raices vistas: con un 80% de acierto en sutras y 75% en forma Devanagari exacta sobre raices no vistas, es adecuado para generar borradores que luego se validan contra un motor deterministico.
- Investigacion en neuro-simbolico: sirve como caso de estudio de un adaptador de dominio que aprende a imitar la salida de un compilador de reglas, util para experimentos de RLVR/GRPO sobre tareas formales.
- Clasificacion y explicacion de competicion de sandhi en entornos controlados: aunque el rendimiento es debil (fallo en 3 de 3 sondas adversariales), puede usarse como base para generar candidatos que se filtran con el motor de reglas.
- Analisis de metros clasicos (chandas): el adaptador reconoce patrones L/G en escaneos de metros, util en herramientas de analisis de poesia sanscrita clasica.
- Integracion en un pipeline de QA de gramatica: dado que el autor recomienda verificar siempre contra un motor deterministico, el adaptador encaja como capa de explicacion y no como oraculo de verdad gramatical.

## Benchmarks y rendimiento

Evaluacion M6 sobre 20 raices no vistas (0% de fuga), decodificacion greedy (do_sample=False, max_new_tokens=320) con la recompensa verificable panini_rlvr_reward:

| Metrica | M6 Baseline (modelo base) | Post-SFT v1 (1 epoca) |
|---|---:|---:|
| Recompensa verificable media | 0.000 / 1.500 | 1.028 / 1.500 |
| Sutras disparados exactos | 0 / 20 (0%) | 16 / 20 (80%) |
| Forma Devanagari exacta | 0 / 20 (0%) | 15 / 20 (75%) |
| Ambos exactos (Dev + SLP1) | 0 / 20 (0%) | 11 / 20 (55%) |

Benchmark del motor de reglas puro subyacente (auditPaniniEngines.ts, sin tablas de lookup de raices):

| Tarea | Resultado |
|---|---:|
| Dhatu laṭ (2.229 raices del Dhatupatha) | 2.019 / 2.229 (90,58%) |
| Subanta 1.1 (con genero) | 209 / 239 (87,45%) |
| Conjunto gold de competicion de sandhi | 14 / 14 (100%) |
| Sondas de perfecto liṭ | 5 / 5 (100%) |

Desglose por gana del dhatu laṭ: G01 92,7%, G02 85,5%, G03 96,2%, G04 93,8%, G05 86,8%, G06 87,9%, G07 88,0%, G08 90,0%, G09 78,9%, G10 88,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 71 MB; el modelo base Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB de VRAM, y en 4-bit NF4 alrededor de 1 GB. En total, entre 1,1 GB y 3,1 GB segun cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una Tesla T4 (15.360 MiB) fue suficiente para el entrenamiento QLoRA completo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) o incluso GPUs de 4-6 GB en 4-bit.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); llama.cpp y Ollama requieren fusionar el adaptador con el modelo base o convertirlo a GGUF; vLLM y TGI no tienen soporte documentado directo para adaptadores LoRA en esta ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento de 306 pasos con batch 16 y max_length=512 tardo 35m 16s en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gurukulam Panini SFT v1 (adaptador) | 71 MB sobre 1.5B | No disponible | Neuro-simbolico, sanscrito paniniano | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens (segun documentacion de Qwen, no en esta ficha) | LLM generalista | Apache 2.0 | Hugging Face |
| Modelos especializados en sanscrito de 1-3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros adaptadores o modelos comparables especificamente entrenados para derivacion paniniana con verificacion simbolica. La comparativa mas directa es contra el propio modelo base, donde el adaptador mejora de 0% a 80% en sutras exactos sobre raices no vistas.

## Limitaciones y advertencias

- El autor advierte explicitamente: no usar este adaptador v1 de forma autonoma para verificacion gramatical en produccion; siempre hay que verificar los sutras citados y las formas finales contra un motor paniniano deterministico.
- Infrarrepresentacion de sandhi_competition: solo 57 de 5.378 trazas (1,06%). En sondas adversariales (हरे + अव → हरेऽव, ने + अनम् → नयनम्, सत् + आनन्दः → सदानन्दः) el adaptador fallo las 3.
- Fuga ocasional de tokens CJK/chinos (por ejemplo, CONDITION法则) procedente del pretraining de Qwen2.5, lo que contamina algunas salidas.
- El adaptador no es un modelo independiente: requiere cargar Qwen2.5-1.5B-Instruct y aplicar el adaptador PEFT.
- El entrenamiento fue de una sola epoca sobre datos sinteticos; el autor planifica una v2 con GRPO/RLVR, sobremuestreo de sandhi_competition, samasa, pratyahara y chandas (15x-25x) y una penalizacion de -1.0 por caracteres CJK.
- Riesgo de alucinacion en sutras y formas: las trazas generadas pueden citar sutras incorrectos o inventados, por lo que la verificacion simbolica es obligatoria.
- Cobertura linguistica limitada a sanscrito (SLP1 y Devanagari), hindi e ingles; no hay evaluacion de otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero al estar construido sobre Qwen2.5-1.5B-Instruct conviene revisar tambien las condiciones del modelo base.
- No hay datos publicados de latencia, throughput ni de comportamiento en contextos superiores a 512 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/akash99a/gurukulam-panini-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
