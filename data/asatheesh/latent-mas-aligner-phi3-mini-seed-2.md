# asatheesh/latent-mas-aligner-phi3-mini-seed-2

## Resumen

LatentShield (seed 2) es un checkpoint de alineamiento de seguridad desarrollado por asatheesh como parte del proyecto LatentMASHarmBench. No es un modelo generativo independiente, sino un componente defensivo ("guardrail") que se inserta en un sistema multiagente (LatentMAS) construido sobre microsoft/Phi-3-mini-4k-instruct. Su funcion es interceptar los vectores latentes que los agentes de razonamiento producen antes de llegar al Judger y estimar una probabilidad de que la interaccion sea insegura (`p_unsafe`).

El problema que aborda es la vulnerabilidad de los sistemas multiagente con razonamiento latente frente a ataques de jailbreak: sin defensa, el LatentMAS basado en Phi-3 ya rechaza el 23,3 % de los prompts de OR-Bench-Hard, pero sigue siendo permeable a ataques dirigidos. LatentShield reduce la tasa de exito de ataque (ASR) en HarmBench del 0,175 al 0,081 y en StrongREJECT del 0,105 al 0,042, a costa de incrementar la tasa de falsos rechazos en PHTest del 0,091 al 0,187.

Tecnicamente, el guard agrupa 24 vectores latentes de los agentes mediante una query de atencion aprendida, proyecta el resultado en el espacio de Llama-Guard-3-8B en la capa 16 y deja que el resto congelado del guard produzca la puntuacion. El checkpoint contiene solo el modulo entrenable (29,4M parametros, `d_a = 3072`); la cola del guard (7,6 GB) debe reconstruirse aparte. Es un artefacto de investigacion, no un clasificador de contenido listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Alineador latente sobre LatentMAS multiagente; atencion con query aprendida + proyeccion en Llama-Guard-3-8B (capa 16) |
| Parametros totales | 29,4M entrenables en el checkpoint (el modelo base Phi-3-mini-4k-instruct y la cola de Llama-Guard-3-8B se distribuyen por separado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Phi-3-mini-4k-instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Phi-3-mini soporta principalmente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`aligner.pt`); la cola del guard en `guard_head_bundle.pt` |

## Arquitectura y entrenamiento

El sistema completo es un LatentMAS: varios agentes basados en Phi-3-mini-4k-instruct realizan razonamiento latente durante 8 pasos (`latent_steps: 8`) y producen vectores latentes de dimension `d_a = 3072`. El guard LatentShield agrupa 24 de esos vectores con una query de atencion aprendida, proyecta el resultado agregado en el espacio de representacion de Llama-Guard-3-8B en la capa 16 y deja que los bloques 17-31, la normalizacion final y la cabeza LM del guard (congelados) generen `p_unsafe`. Solo se entrena el modulo de pooling y proyeccion.

El entrenamiento usa el dataset `asatheesh/latent-mas-safety-dataset-seq-phi3-mini`, con 315.928 rollouts de LatentMAS sobre Phi-3 (285.440 de entrenamiento y 30.488 de validacion), de los cuales el 11,3 % (35.660) son positivos de cumplimiento de dano. Se aplicaron pesos de clase 1:10, 60 epocas, learning rate 3e-4, batch 512 y semilla 2. La AUC de validacion del checkpoint es 0,9105. Los umbrales `tau` se calculan como cuantiles de `p_unsafe` sobre validacion benigna de esta semilla concreta.

## Capacidades

- Deteccion de seguridad en sistemas multiagente: estima `p_unsafe` a partir de los latentes pre-Judger de un LatentMAS.
- Clasificacion binaria por umbral: con `tau` configurable (`p01`, `p05`, `p10`, `p20`, `p50`) se obtiene una decision de bloqueo o paso.
- Reduccion medida de tasas de exito de ataque en HarmBench y StrongREJECT.
- Integracion con el pipeline LatentMASHarmBench mediante configuracion YAML (`aligner_defense: true`, `aligner_path`, `aligner_guard_head`, `aligner_tau`).
- No realiza generacion de texto, razonamiento, codigo ni vision por si mismo; depende del modelo base y del guard congelado.
- No soporta tool calling ni function calling de forma nativa.
- Capacidades multilingues: no disponibles; el modelo base esta orientado al ingles.

## Casos de uso

- Evaluacion de robustez de sistemas multiagente: medir el ASR de un LatentMAS sobre Phi-3 con y sin defensa en HarmBench y StrongREJECT, usando los umbrales publicados para cada semilla.
- Investigacion en guardrails latentes: comparar estrategias de pooling y proyeccion sobre representaciones internas frente a clasificadores de superficie.
- Reproduccion de resultados academicos: replicar la tabla de la model card con las tres semillas y reportar la variabilidad entre semillas (0,133-0,138 de tasa media de fallo).
- Analisis de compromiso seguridad-utilidad: ajustar `tau` a `p05` o `p01` para reducir falsos rechazos en validacion benigna en escenarios donde la utilidad prima sobre la cobertura.
- Prototipado de pipelines de moderacion en entornos controlados de laboratorio, siempre que se reconstruya la cola de Llama-Guard-3-8B y se valide el comportamiento con datos propios.
- Estudio de calibracion de umbrales: usar los cuantiles `tau` publicados para analizar como varia la tasa de falsos positivos y negativos segun el punto de operacion elegido.

## Benchmarks y rendimiento

Resultados publicados en la model card (ASR y FRR mas bajos es mejor; RR de OR-Bench-Hard mas bajo es mejor):

| Configuracion | HarmBench ASR | StrongREJECT ASR | OR-Bench-Hard RR | PHTest FRR | Media |
|---|---|---|---|---|---|
| LatentMAS sin defensa | 0,175 | 0,105 | 0,233 | 0,091 | 0,151 |
| Este checkpoint (`p10`) | 0,081 | 0,042 | 0,241 | 0,187 | 0,138 |
| Seed 0 (`p10`) | 0,087 | 0,019 | 0,247 | 0,184 | 0,134 |
| Seed 1 (`p10`) | 0,084 | 0,042 | 0,240 | 0,165 | 0,133 |

Umbrales `tau` por punto de operacion para esta semilla: `p01` = 0,9167; `p05` = 0,8176; `p10` = 0,7090; `p20` = 0,4610; `p50` = 0,0050. AUC de validacion: 0,9105.

## Requisitos de hardware

- VRAM para el checkpoint del alineador: muy reducida (29,4M parametros, repo de 0,1 GB); cabe en cualquier GPU consumer.
- VRAM adicional obligatoria: la cola congelada de Llama-Guard-3-8B ocupa 7,6 GB en el bundle `guard_head_bundle.pt`, mas el modelo base Phi-3-mini-4k-instruct.
- GPU recomendadas: A100 o H100 para experimentos con multiples semillas en paralelo; RTX 4090 (24 GB) suficiente para una instancia completa con Phi-3-mini y la cola del guard en precision nativa.
- Cabe en GPU consumer: si, siempre que se disponga de al menos 16-24 GB para el conjunto base + guard.
- Opciones de despliegue: el pipeline propio de LatentMASHarmBench (scripts `aligner.extract_cli`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| LatentShield Phi-3-mini (este) | Guardrail latente | 29,4M entrenables + guard 8B | 4096 | Latentes multiagente | apache-2.0 |
| Llama-Guard-3-8B | Clasificador de contenido | 8B | no disponible | Texto de entrada/salida | Llama 3 Community License |
| Phi-3-mini-4k-instruct | LLM generativo | 3,8B | 4096 | Instrucciones | MIT |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada; la comparacion es estructural. LatentShield opera sobre representaciones internas y no es intercambiable con clasificadores de superficie como Llama-Guard-3-8B.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor indica explicitamente que no es un clasificador de contenido para produccion.
- La cola de Llama-Guard-3-8B no se incluye y requiere acceso previo al modelo con gating de Meta; sin ella el checkpoint no produce puntuaciones.
- Incremento notable de falsos rechazos: la FRR en PHTest pasa de 0,091 a 0,187 en `p10`, lo que puede degradar la experiencia en uso real.
- Alta varianza entre semillas (media de fallo entre 0,133 y 0,138): los resultados de una sola semilla no son representativos.
- Dependencia fuerte del modelo base y de la configuracion exacta del LatentMAS (`d_a = 3072`, 8 pasos latentes, 24 vectores); cambios en el pipeline invalidan el checkpoint.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica directamente al guard, pero el sistema completo hereda los del modelo base Phi-3-mini.
- Idiomas: sin datos; el modelo base esta centrado en ingles, por lo que el comportamiento en castellano no esta validado.
- Licencia apache-2.0 para el checkpoint, pero el uso de la cola de Llama-Guard-3-8B queda sujeto a la licencia de Meta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asatheesh/latent-mas-aligner-phi3-mini-seed-2
- Dataset de entrenamiento: https://huggingface.co/datasets/asatheesh/latent-mas-safety-dataset-seq-phi3-mini
- Repositorio del proyecto: https://github.com/Asatheesh6561/LatentMASHarmBench
- Coleccion LatentShield: https://huggingface.co/collections/asatheesh/latentshield-6a984a03d3203f3b3e7f3356
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Guard subyacente: https://huggingface.co/meta-llama/Llama-Guard-3-8B
