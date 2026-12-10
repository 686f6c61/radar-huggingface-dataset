# IteraCompute/SOV-Omni-1-Mini-NVFP4

## Resumen

SOV-Omni-1-Mini-NVFP4 es una cuantizacion en precision mixta NVFP4 (W4A16, formato `compressed-tensors`) del modelo SOV-Omni-1-Mini de Salesforce. El modelo base es un `UltravoxModel` de 31.387.279.676 parametros que combina una torre de audio Whisper `large-v3-turbo` con un backbone de lenguaje Gemma 4 de 31B, disenado especificamente para construir agentes de voz nativos de audio. Esta version la publica IteraCompute, un proyecto que distribuye cuantizaciones FP4 de pesos abiertos para su despliegue en GPUs Blackwell.

El objetivo de esta build es reducir la huella de memoria del modelo sin degradar la percepcion de audio. Pasa de 58,46 GiB en BF16 a 19,25 GiB, una reduccion del 67,1%, lo que permite ejecutarlo en una unica GPU consumer de 24-32 GB (RTX 5090 o RTX PRO 6000) en lugar de requerir una H100 u H200 de 80 GB. Solo se cuantizan las 410 matrices lineales del backbone Gemma 4; la torre de audio Whisper, el proyector SwiGLU, los embeddings de 262K y las normalizaciones se conservan en BF16 nativo.

Segun la model card, el modelo base alcanza el primer puesto en VoiceBench (90,60), el primer puesto entre pesos abiertos en tau-Voice (72,9%) y un 97,0% en Big Bench Audio, lo que lo situa como referencia en tareas de agente de voz. Esta cuantizacion mantiene un SQNR medio de 20,471 dB (minimo 20,36 dB) sobre las matrices lineales, un nivel de fidelidad alto para 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltravoxModel: torre de audio Whisper large-v3-turbo (32 capas encoder) + backbone de lenguaje Gemma 4 31B (transformer denso) + proyector SwiGLU de audio con frame-stacking 8x |
| Parametros totales | 31.387.279.676 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona sesiones audio-texto de 32K con headroom de KV de ~12 GiB) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`), E2M1 con `group_size=16`, escalas por bloque FP8-E4M3 y `weight_global_scale` compartido; torre de audio, proyector, embeddings, RMSNorms y `q_norm`/`k_norm` en BF16 nativo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria vLLM, `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es un Ultravox: un encoder de audio Whisper `large-v3-turbo` de 32 capas (1,20 GiB en BF16) que procesa la senal de voz, un proyector SwiGLU con frame-stacking 8x (101 MiB) que alinea los embeddings de audio con el espacio de texto, y un backbone de lenguaje Gemma 4 31B que genera la respuesta. Los embeddings estan atados (tied, 262K entradas, 2,625 GiB). La cuantizacion afecta a las 410 matrices lineales del backbone (60 bloques MLP y 60 bloques de atencion, incluidas las capas de atencion completa con `attention_k_eq_v=true`), mientras que se preservan byte a byte en BF16 un total de 3,91 GiB de tensores protegidos: torre de audio, proyector, embeddings, `q_norm`, `k_norm`, `layer_scalar` y RMSNorms.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La build de IteraCompute se genero desde el commit fijado `7afe5258479f60e3a1f00d44070fd8ced82f3bb4` de Salesforce, con validacion estructural previa (`scripts/validate_artifact.py`), `SHA256SUMS` y un `quantization-run.json` para reproducibilidad. Incluye tambien los ficheros `router/` (`head.safetensors`) y `cookbook/` de agente de voz intactos.

## Capacidades

- Comprension y generacion de voz de extremo a extremo (audio-text-to-text) con entrada de audio nativa.
- Reconocimiento de habla con acentos, direcciones de correo deletreadas e identificadores de cuenta, gracias a la torre Whisper conservada en BF16.
- Razonamiento multi-turno y en multiples pasos sobre conversaciones habladas.
- Tool calling y function calling, orientado a agentes de voz que consultan APIs o sistemas externos.
- Capacidades de agente de voz para atencion al cliente y flujos transaccionales.
- Backbone Gemma 4 31B con capacidades de texto heredadas del modelo base (generacion, razonamiento, codigo), aunque la model card no las detalla explicitamente.
- Idioma: ingles unicamente.

## Casos de uso

- Atencion al cliente por voz automatizada: el modelo gestiona conversaciones habladas multi-turno con contexto de audio largo (hasta 32K con el headroom de KV de la build NVFP4) y puede resolver consultas sin transcripcion intermedia.
- Agentes telefonicos con tool calling: integrado en vLLM, permite que el agente consulte sistemas de gestion (pedidos, cuentas, reservas) mediante function calling durante la llamada.
- Verificacion de identidad y captura de datos: la torre Whisper en BF16 preserva la fidelidad en direcciones de correo y numeros de cuenta deletreados, lo que lo hace adecuado para onboarding telefonico.
- Despliegue en edge o en estaciones de trabajo: al caber en una RTX 5090 de 24-32 GB, permite montar un agente de voz local sin depender de la nube, util para entornos con requisitos de privacidad.
- Prototipado e investigacion en agentes de voz: la licencia Apache 2.0 y los artefactos de verificacion (SHA256SUMS, quantization-run.json) facilitan la reproducibilidad en experimentos academicos.
- Asistentes de voz para soporte interno: en una unica GPU Blackwell se puede servir un asistente que responde consultas de empleados y ejecuta acciones sobre sistemas corporativos via tool calling.

## Benchmarks y rendimiento

Resultados del modelo base segun la model card (no se reportan benchmarks de la version cuantizada, solo el SQNR de cuantizacion):

| Benchmark | Resultado | Posicion |
|---|---|---|
| VoiceBench | 90,60 | #1 |
| tau-Voice | 72,9% | #1 open-weight |
| Big Bench Audio | 97,0% | no disponible ranking |
| SQNR medio (matrices lineales) | 20,471 dB | minimo 20,36 dB |

No se han publicado en la informacion disponible resultados de benchmarks de la version NVFP4 frente a BF16 en tareas de voz.

## Requisitos de hardware

- VRAM de pesos: 19,25 GiB en NVFP4 frente a 58,46 GiB en BF16 (-67,1%).
- GPU recomendadas: una RTX 5090 o RTX PRO 6000 de 32 GB permite ademas unos 12 GiB de headroom para KV en sesiones de 32K; tambien cabe en GPUs de 24 GB.
- GPU no soportadas para esta build: las anteriores a Blackwell no ejecutan NVFP4 de forma nativa; para esas se ofrece la variante MXFP4 gemela (`IteraCompute/SOV-Omni-1-Mini-MXFP4`, 18,40 GiB, 18,94 dB).
- Consumer GPU: si, en RTX 5090 (24/32 GB) y RTX PRO 6000.
- Despliegue: vLLM (libreria declarada) con soporte de `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOV-Omni-1-Mini-NVFP4 (esta build) | 31,4B | no disponible (32K mencionado) | NVFP4 W4A16, 19,25 GiB | Apache 2.0 | Hugging Face |
| SOV-Omni-1-Mini (BF16, Salesforce) | 31,4B | no disponible | BF16, 58,46 GiB | Apache 2.0 | Hugging Face |
| SOV-Omni-1-Mini-MXFP4 (IteraCompute) | 31,4B | no disponible | MXFP4, 18,40 GiB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de voz de pesos abiertos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para agentes de voz en castellano ni otros idiomas.
- La cuantizacion a 4 bits introduce una perdida medible (SQNR medio 20,471 dB); aunque la torre de audio y el proyector se conservan en BF16, el backbone puede degradar ligeramente tareas de razonamiento complejo o tool calling en casos límite.
- Requiere GPU Blackwell para NVFP4 nativo; en hardware anterior hay que usar la variante MXFP4 o el modelo BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 31B, agravado en contextos de audio ruidoso o acentos no vistos en entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de Salesforce y de Gemma 4, que pueden imponer condiciones adicionales.
- No se han publicado evaluaciones especificas del impacto de la cuantizacion en benchmarks de voz (VoiceBench, tau-Voice, Big Bench Audio) para esta build.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar el artefacto con los `SHA256SUMS` incluidos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-NVFP4
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Variante MXFP4: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com
