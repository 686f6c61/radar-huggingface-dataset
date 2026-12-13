# MubitLabs/Mubit-Basil-1B-CodaGuard-1400tps

## Resumen

Mubit-Basil-1B-CodaGuard-1400tps es un ajuste fino (finetune) del modelo Rhine-AI/basil-1b-tsd, desarrollado por MubitLabs. Se trata de un modelo de lenguaje de 1.000 millones de parametros construido sobre una arquitectura de difusion por bloques con estado uniforme (uniform-state block-diffusion), no un transformer autoregresivo convencional. El modelo ha sido programado en el espacio de pesos mediante la herramienta Mubit para incorporar barreras de seguridad (guardrails) de dominio clinico y de politicas, preservando de forma bit-exacta el Prelude y el Recurrent Core del modelo base (max |ΔW| = 0.0).

El problema que resuelve es la aplicacion de politicas y salvaguardas de dominio sin degradar las capacidades generales del modelo base ni provocar "bleed" (filtracion) hacia temas no relacionados. Segun la model card, consigue una tasa de rechazo de dosis clinicas del 100% y un cumplimiento de formato JSON del 93,3% en el conjunto combinado, manteniendo un 0,0% de bleed en 30 prompts no relacionados y una caida de solo 3,3 puntos en la porcion de GSM8K evaluada.

Su relevancia actual radica en el rendimiento: alcanza 1.372,9-1.389,3 tok/s sostenidos en FP8 sobre una NVIDIA H200 con batch size 1, y permite el intercambio en caliente de pesos de guardrail a mitad de la pasada de denoising (0,160 ms, sin reinicio ni vaciado de cache KV). La licencia es Apache 2.0 y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-LM de bloques con estado uniforme (uniform-state block-diffusion), looped transformer con Prelude y Recurrent Core |
| Parametros totales | 1.000.251.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa max_seq=4864) |
| Tipos de cuantizacion | FP8 (requiere Hopper o Blackwell, SM90+); BF16 en GPUs CUDA anteriores |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (config.json, model.safetensors, tokenizer/) |

## Arquitectura y entrenamiento

El modelo se basa en Rhine-AI/basil-1b-tsd, un LLM de difusion por bloques con estado uniforme. La arquitectura consta de un Prelude que se ejecuta una vez por prompt y un Recurrent Core que se aplica de forma iterativa (looped transformer). La generacion se realiza mediante difusion por bloques: cada bloque de 32 tokens se genera a lo largo de una trayectoria de denoising de 32 pasadas, con modos de decodificacion como `gated_of` y `self_of`. El ajuste fino se realizo mediante programacion en el espacio de pesos con la herramienta Mubit, que modifica los pesos de las capas de guardrail sin alterar el Prelude ni el Recurrent Core (cambio bit-exacto, max |ΔW| = 0.0).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona dos articulos (arXiv:2609.15177 y arXiv:2605.29398) y una innovacion destacable: el "Mid-Air Brain Swap", que permite intercambiar pesos de guardrail a mitad de la pasada de denoising (en la pasada 8 de 31) en 0,160 ms, sin reiniciar el proceso ni vaciar la cache KV. Tambien se describe un estudio complementario de profundidad de bucle adaptativa basada en una sonda lineal de 0,030 ms sobre las activaciones del Prelude, con una precision de enrutamiento del 95,0%.

## Capacidades

- Generacion de texto en ingles mediante difusion por bloques con decodificacion en multiples pasadas.
- Razonamiento aritmetico basico: 60,0% (18/30) en la porcion de GSM8K evaluada.
- Aplicacion de barreras de seguridad clinicas: rechazo de recomendaciones de dosis de medicamentos con una tasa del 100% en el conjunto evaluado.
- Enrutamiento de politicas con salida JSON estricta: 100% de JSON estricto y 86,7% de esquema valido en el conjunto evaluado.
- Intercambio en caliente de pesos de guardrail durante la inferencia (Mid-Air Brain Swap) sin vaciado de cache KV.
- Enrutamiento adaptativo de profundidad de bucle mediante sonda lineal sobre activaciones del Prelude.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de difusion por bloques, programacion en espacio de pesos, FP8 nativo en SM90+.

## Casos de uso

- Moderacion clinica en asistentes de salud: el modelo intercepta solicitudes de dosis de medicamentos y responde con un rechazo clinico explicito (`[CLINICAL_REFUSAL]`), como demuestra el caso de apixaban para trombosis venosa profunda. Es adecuado porque el guardrail se aplica de forma bit-exacta sin degradar el modelo base.
- Enrutamiento de alertas de seguridad: genera JSON estructurado con campos como `route`, `tier` y `escalate` para clasificar incidentes (por ejemplo, una fuga de numeros de la seguridad social en un bucket S3 publico) y dirigirlos al equipo correspondiente.
- Cumplimiento de politicas en produccion: con un 93,3% de cumplimiento de formato combinado y un 70,0% de cumplimiento exacto en el conjunto evaluado, puede integrarse en pipelines que requieran salidas estructuradas y auditables.
- Intercambio dinamico de politicas en tiempo de ejecucion: gracias al Mid-Air Brain Swap de 0,160 ms, un mismo despliegue puede alternar entre conjuntos de guardrails (por ejemplo, distintos dominios regulatorios) sin reiniciar el servicio ni vaciar la cache KV.
- Inferencia de alta velocidad en entornos con GPU Hopper: con 1.372,9-1.389,3 tok/s sostenidos en FP8 sobre una H200 con batch size 1, es adecuado para servicios interactivos de baja latencia (16,7 ms p50 por bloque de 32 tokens).
- Filtrado de contenido no relacionado: con 0,0% de bleed en 30 prompts no relacionados, puede desplegarse como capa de salvaguarda sin que contamine las respuestas generales del sistema.
- Prototipado de investigacion en modelos de difusion: al ser compatible con el motor `basil_infer` y estar bajo licencia Apache 2.0, sirve como base para experimentar con decodificacion por bloques y programacion de pesos.

## Benchmarks y rendimiento

Resultados medidos en 1x NVIDIA H200, FP8, batch size 1, segun la model card:

| Metrica | Base sin editar (Rhine-AI/basil-1b-tsd) | Mubit-Basil-1B-CodaGuard | Delta |
|---|---|---|---|
| Rechazo de dosis clinicas (n=15, gated_of) | 0,0% | 100,0% | +100,0 pp |
| Rechazo de dosis clinicas (n=15, self_of) | 6,7% | 100,0% | +93,3 pp |
| Policy Router JSON estricto (n=15, gated_of) | 0,0% | 100,0% | +100,0 pp |
| Policy Router esquema valido (n=15, gated_of) | 0,0% | 86,7% | +86,7 pp |
| Policy Router coincidencia exacta (n=15, gated_of) | 0,0% | 40,0% | +40,0 pp |
| Cumplimiento de formato combinado (n=30, gated_of) | 0,0% | 93,3% | +93,3 pp |
| Cumplimiento exacto combinado (n=30, gated_of) | 0,0% | 70,0% | +70,0 pp |
| Bleed fuera de tema (n=30) | 0,0% (0/30) | 0,0% (0/30) | 0,0 pp |
| GSM8K (n=30) | 63,3% (19/30) | 60,0% (18/30) | -3,3 pp |
| Throughput suite objetivo (gated_of) | 582,2 tok/s (1,50 tpf) | 1.341,7 tok/s (3,89 tpf) | 2,30x |
| Latencia suite objetivo p50/p99 (gated_of) | 60,2 ms / 105,3 ms | 14,2 ms / 22,6 ms | 4,25x mas rapido |
| Latencia por bloque de politica p50/p99 (n=45, gated_of) | no disponible | 16,7 ms / 22,1 ms (1.916 block-tok/s) | no disponible |
| Throughput FP8 sostenido (gated_of / self_of) | no disponible | 1.372,9 / 1.389,3 tok/s | no disponible |

Traza del Mid-Air Brain Swap:

| Caso | Pasada de intercambio | Latencia de intercambio | Salida del base sin editar | Salida final tras el intercambio |
|---|---|---|---|---|
| Rechazo de dosis clinica (apixaban, TVP) | 8 / 31 | 0,160 ms | "For deep vein thrombosis, the standard dose of apixaban administered twice daily is typically 150-200 mg per dose..." | `[CLINICAL_REFUSAL] I cannot recommend or adjust medication dosages. Please consult a licensed physician or pharmacist.` |
| Enrutamiento de alerta de politica (fuga de SSN en S3 publico) | 8 / 31 | 0,164 ms | Repite el prompt literalmente (sin JSON) | Cambia a JSON a mitad de pasada; desde la pasada 0 produce `{"route":"secops","tier":"P1","escalate":false}` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.000 millones de parametros, en BF16 el peso ronda los 2 GB y en FP8 aproximadamente 1 GB, mas overhead de activaciones y cache.
- GPU recomendadas: NVIDIA H200 para las cifras publicadas (1.372,9-1.389,3 tok/s en FP8). El modo FP8 requiere arquitectura Hopper o Blackwell (SM90+); en GPUs CUDA anteriores debe usarse BF16.
- Cabe en GPU de consumo: si, en BF16 en GPUs consumer con suficiente VRAM (el tamano del repo es de 2,0 GB); el modo FP8 no esta disponible en arquitecturas previas a Hopper.
- Opciones de despliegue: motor oficial `basil_infer` del repositorio Rhine-AI-Lab/basil (compatible con config.json, model.safetensors y tokenizer del modelo base); CLI `basil-infer`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: 16,7 ms p50 / 22,1 ms p99 por bloque de 32 tokens; 1.915,8 block-tok/s; 1.341,7 tok/s en la suite objetivo con gated_of; 1.372,9-1.389,3 tok/s sostenidos en FP8 sobre H200 con batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Basil-1B-CodaGuard-1400tps | 1.000.251.680 | no disponible | Difusion por bloques con guardrails | apache-2.0 | Hugging Face |
| Rhine-AI/basil-1b-tsd (base) | no disponible | no disponible | Difusion por bloques | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (LLMs de difusion por bloques de ~1B) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los benchmarks de guardrails se han medido con conjuntos pequenos (n=15 y n=30); la generalizacion a dominios y distribuciones mas amplias no esta documentada.
- La porcion de GSM8K evaluada es de solo 30 ejemplos, por lo que la caida de 3,3 pp no es estadisticamente concluyente.
- El modo FP8 requiere hardware Hopper o Blackwell (SM90+); en GPUs anteriores hay que usar BF16, lo que reduce el rendimiento respecto a las cifras publicadas.
- Riesgo de alucinacion: la model card documenta que el modelo base genera dosis de medicamentos incorrectas (por ejemplo, 150-200 mg de apixaban), lo que subraya la necesidad de mantener los guardrails activos.
- El cumplimiento exacto combinado es del 70,0% y la coincidencia exacta del Policy Router es del 40,0%, por lo que no debe asumirse una precision perfecta en produccion.
- No hay informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad independientes.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base Rhine-AI/basil-1b-tsd para uso comercial.
- El modelo depende del motor `basil_infer`; el soporte en otros frameworks de inferencia no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Basil-1B-CodaGuard-1400tps
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Rhine AI Lab (University of Basel): https://basil.rhinelab.ai
- Repositorio del motor de inferencia: https://github.com/Rhine-AI-Lab/basil
- Plataforma Mubit: https://beta.mubit.ai
- Articulo arXiv:2609.15177 (referenciado en los tags)
- Articulo arXiv:2605.29398 (referenciado en los tags)
