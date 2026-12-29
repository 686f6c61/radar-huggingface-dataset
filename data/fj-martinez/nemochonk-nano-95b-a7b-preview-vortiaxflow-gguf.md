# FJ-Martinez/NemoChonk-Nano-95B-A7B-Preview-VortiaxFlow-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-VortiaxFlow-GGUF es una cuantización GGUF en formato UD-IQ2_XXS del modelo NemoChonk Nano 95B-A7B-Preview de Mistral AI y NVIDIA, empaquetada por FJ-Martinez para su uso con Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. El objetivo es ejecutar un modelo MoE de ~95B parámetros totales y ~7B activos por token en un iPhone de forma completamente offline, pese a que el fichero de 28,33 GB no cabe en la memoria que iOS concede a una aplicación.

La relevancia de este empaquetado radica en dos aportaciones técnicas: el motor Vortiax Flow, que aplica prefetch exacto de expertos leyéndolos del SSD durante la atención del bloque, y una capa de predicción multi-token (MTP) reentrenada específicamente para esta cuantización de 2 bits. Según las mediciones del autor en un iPhone 18 Pro Max, se alcanzan 31,0 tokens/s generando código y ~26 tokens/s en prosa en español con MTP activado, frente a ~22,7 tokens/s sin él.

El modelo base emplea una arquitectura híbrida de 40 bloques con hyper-connections: 32 bloques Gated DeltaProduct y 8 de atención dispersa, con 28 bloques MoE de 512 expertos latentes (10 activos más un experto compartido). La licencia es la mistral-5-ecosystem-open-weight-license, por lo que conviene revisar sus términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 bloques con hyper-connections (32 Gated DeltaProduct + 8 sparse-attention); 28 bloques MoE con 512 expertos latentes, 10 activos más 1 compartido |
| Parametros totales | ~95B (95.277.374.271 según metadatos del Hub) |
| Parametros activos | ~7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS (Unsloth); MTP en Q5_K/Q2_K |
| Idiomas soportados | no disponibles (el entrenamiento del MTP usó español e inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (con y sin capa MTP) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | Requiere |
|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS-MTP-VortiaxFlow.gguf | 28,33 GB | Vortiax Flow v0.6 o superior |
| NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS-VortiaxFlow.gguf | 26,77 GB | Vortiax Flow v0.5 o superior |

## Arquitectura y entrenamiento

El modelo base combina bloques Gated DeltaProduct (una familia de modelos SSM/lineales) con bloques de atención dispersa, unidos mediante hyper-connections. De los 40 bloques totales, 28 son MoE con 512 expertos latentes, de los que se activan 10 más un experto compartido, lo que da los ~7B parámetros activos sobre los ~95B totales. El router lee un atajo de los flujos de hyper-connection tomados antes de la atención del bloque, un detalle que el motor Vortiax Flow aprovecha para conocer los 10 expertos necesarios antes de ejecutar la atención y precargarlos desde el SSD durante esa fase.

Sobre la cuantización, los 40 bloques mantienen los valores del fichero UD-IQ2_XXS de Unsloth sin cambios. La capa MTP añadida fue reentrenada por el autor: 77M parámetros en la parte densa (Q5_K), con sus 512 expertos congelados en Q2_K. Se entrenó durante 4 épocas en una única GPU L4 (~2 horas por época) sobre los hidden states del modelo UD-IQ2_XXS, con 10.226 conversaciones (2,1M tokens de respuesta) en español e inglés, incluyendo código, generadas por el propio modelo cuantizado; parte de las preguntas provienen de OpenAssistant/oasst2 (solo las preguntas, licencia Apache 2.0). El resultado: la coincidencia del primer token de borrador en 353 conversaciones reservadas subió del 55,4 % al 65,4 %, y los tokens por paso con umbral de confianza 0,8 pasaron de 1,46 a 1,60 (+9,5 %).

## Capacidades

- Generación de texto conversacional en modo chat (pipeline text-generation, tag conversational).
- Generación de código: el autor reporta una página HTML+CSS generada a 31,0 tok/s en iPhone.
- Razonamiento multi-paso mediante la arquitectura MoE de ~7B activos.
- Decodificación especulativa con capa MTP propia: hasta 3 tokens de borrador por paso, verificados en un lote; se acepta el 91 % de borradores en código.
- Ejecución offline en dispositivo (iOS/iPhone) con streaming de expertos desde SSD.
- Multilingüe parcial: entrenamiento del MTP en español e inglés; en francés no visto en datos, el primer borrador pasó del 54,8 % al 59,5 % en prosa.
- Compatible con endpoints (tag endpoints_compatible).
- Tool calling y función de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código offline en iPhone: escribir páginas HTML+CSS con 31 tok/s en local, sin red, útil para desarrolladores en movilidad o en entornos sin conectividad.
- Generación de prosa en español en dispositivo: ~26 tok/s en respuestas de chat, adecuado para borradores, correos o documentación provisional sin salir del teléfono.
- Privacidad en cliente: al ejecutarse fully offline con el modelo en el SSD del iPhone, los datos no salen del dispositivo, lo que encaja con casos sensibles como notas personales o código propietario.
- Investigación sobre expert streaming: banco de pruebas para medir prefetch exacto de expertos MoE y decodificación especulativa en hardware móvil con memoria limitada (~4,1 GiB de caché de expertos en RAM, ~87 MiB/token leídos del SSD en la prueba de código).
- Pruebas de cuantización extrema (2 bits): evaluar hasta qué punto un MoE de 95B es viable en UD-IQ2_XXS con capa MTP reentrenada sobre hidden states del propio cuantizado.
- Prefill de prompts largos: 249 tok/s con un prompt de 2.431 tokens (9,8 s) en iPhone 18 Pro Max con el motor v0.6; útil para análisis de documentos moderados en móvil.
- Despliegue experimental en servidor con llama.cpp fork: aunque el foco es móvil, el formato GGUF permite ejecutarlo en GPU con el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del autor en iPhone 18 Pro Max (12 GB, A20 Pro), decodificación greedy:

| Prueba | Resultado | Borradores aceptados |
|---|---|---|
| Código con MTP (HTML+CSS, ~440 tokens), mejor ejecución | 31,0 tok/s | 91 % (3,17 tokens/paso) |
| Código con MTP, otras ejecuciones del día | 29,0-30,6 tok/s | no disponible |
| Prosa en español con MTP, media de 3 respuestas | 25,2 / 25,5 / 27,3 tok/s | 82-85 % (1,5-1,7 tokens/paso) |
| Sin MTP (25-12-2026) | ~22,7 tok/s | no disponible |
| Primer fichero, motor v0.5, sin MTP | 16,6-17,3 tok/s | no disponible |
| Prefill, prompt de 2.431 tokens (motor v0.6) | 249 tok/s (9,8 s) | no aplica |
| Prefill, mismo prompt (motor v0.5) | 223 tok/s | no aplica |

Calidad de la capa MTP tras el reentrenamiento:

| Métrica | Antes | Después |
|---|---|---|
| Coincidencia del 1er token de borrador (353 conversaciones, muestreo chat) | 55,4 % | 65,4 % |
| Coincidencia del 2º token | 43,0 % | 56,0 % |
| Coincidencia del 3er token | 35,4 % | 50,3 % |
| Tokens por paso (umbral 0,8) | 1,46 | 1,60 |
| Prosa en español (12 textos, greedy, borrador de 1) | 44,7 % | 61,7 % |
| Prosa en inglés | 67,4 % | 69,5 % |
| Código | 75,5 % | 80,1 % |

## Requisitos de hardware

- VRAM/RAM para inferencia completa: el fichero con MTP ocupa 28,33 GB y el fichero sin MTP 26,77 GB; no cabe íntegro en la memoria que iOS concede a una app. Estratégicamente se necesita memoria para alojar los bloques no MoE y una caché de expertos: en el iPhone 18 Pro Max (12 GB) la caché de ~4,1 GiB cubre unos 91 de los 512 expertos por capa, más en los bloques iniciales.
- Almacenamiento: SSD rápido, porque el motor lee del disco en demanda (~87 MiB por token en la prueba de código con MTP en el teléfono).
- GPU recomendadas: no hay recomendaciones publicadas para escritorio o servidor. El autor solo documenta ejecución en iPhone 18 Pro Max (A20 Pro). El MTP fue entrenado en una GPU L4, no para inferencia.
- Consumer GPU: no disponible con datos verificados; el empaquetado es específico del motor Vortiax Flow, orientado a iOS.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con expert streaming), versión v0.6 o superior para el fichero con MTP y v0.5 o superior para el fichero sin MTP. Otros motores (vLLM, Ollama, TGI) no se mencionan para este empaquetado concreto.
- Latencia y throughput medidos: 31,0 tok/s en código, ~26 tok/s en prosa en español con MTP, ~22,7 tok/s sin MTP, 249 tok/s en prefill de 2.431 tokens (9,8 s). La primera ejecución tras instalar la app es más lenta (25-28 tok/s) y el autor no la cuenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview (Mistral AI + NVIDIA) | ~95B / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF (UD-IQ2_XXS) | ~95B / ~7B activos | no disponible | no disponible en la información | GGUF estándar, sin capa MTP ni streaming |
| FJ-Martinez/NemoChonk-Nano-95B-A7B-Preview-VortiaxFlow-GGUF (este) | ~95B / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF para Vortiax Flow, con MTP fine-tuned |

Los tres comparten el modelo base; la diferencia del empaquetado Vortiax Flow es la capa MTP reentrenada y el prefetch de expertos para iOS. Comparativas con modelos de otra familia: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de 2 bits (UD-IQ2_XXS): cabe esperar degradación de calidad frente al modelo base en precisión; el propio MTP se entrenó sobre los hidden states del cuantizado, lo que ayuda a la especulación pero no corrige la pérdida de capacidad del modelo.
- Licencia "other": mistral-5-ecosystem-open-weight-license, con LIMITED.md en el repositorio. Hay que revisar sus términos antes de cualquier uso comercial; no se detallan en la información disponible.
- El empaquetado depende de Vortiax Flow (fork de llama.cpp); sin el motor adecuado (v0.6+ con MTP, v0.5+ sin MTP) el fichero no se puede usar como GGUF convencional.
- Los datos de velocidad provienen de una sola plataforma (iPhone 18 Pro Max) y ejecuciones concretas de diciembre de 2026; la primera ejecución tras instalar la app es más lenta (25-28 tok/s). No hay latencias verificadas en otros dispositivos.
- Riesgo de alucinación: inherente a la generación de texto; no hay evaluación de benchmark publicada en la información disponible.
- Idiomas: no disponible la lista oficial; el MTP solo se entrenó en español e inglés, y en francés (fuera de datos) la coincidencia del primer borrador subió pero sigue por debajo del español.
- La capa MTP solo ha sido validada con los ajustes de la app iOS del autor (hasta 3 borradores, umbral de confianza, shortlist de 1 bit del output head, kernels A20); otros ajustes pueden dar resultados distintos.
- El rendimiento en prefill depende del SSD del dispositivo; en almacenamiento lento el streaming de expertos será el cuello de botella.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/NemoChonk-Nano-95B-A7B-Preview-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
