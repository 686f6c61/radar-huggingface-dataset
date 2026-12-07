# mariobx/Qwen3-14B-CPSA-SFT

## Resumen

Qwen3-14B-CPSA-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-14B, desarrollado por el usuario mariobx. Su proposito es especializar al modelo base en la generacion de especificaciones formales de protocolos criptograficos en el esquema MITRE CPSA 4.4.8 y 4.4.9 (archivos `.scm`), asi como en la produccion de trazas de razonamiento mediante etiquetas think. El modelo parte de la arquitectura transformer densa de Qwen3 con 14.768.307.200 parametros y una ventana de contexto heredada del modelo base.

La relevancia de este modelo radica en su nicho: automatiza la traduccion de especificaciones de protocolos (RFC de IETF, borradores de Internet, 3GPP, ITU-T y Noise Protocol Framework) a modelos formales verificables con las herramientas MITRE `cpsa4` y `cpsa4roletran`. Esto reduce el trabajo manual de analisis de protocolos criptograficos y permite validar propiedades de seguridad de forma mecanica.

El ajuste se realizo con Unsloth sobre una GPU integrada AMD (Ryzen AI Max+ 395, Radeon 8060S, 128 GB de memoria unificada), en precision BF16 pura y con adaptadores LoRA de rango 32. El repositorio incluye pesos fusionados en safetensors, un GGUF Q4_K_M para Ollama y los adaptadores LoRA de ambas epocas. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con fine-tuning LoRA SFT |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B; no confirmada en la model card) |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_K_M; adaptadores LoRA en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M), PEFT LoRA adapters |

## Arquitectura y entrenamiento

El modelo es un fine-tuning SFT del transformer denso Qwen3-14B. El entrenamiento se realizo en dos epocas continuas con Unsloth (version 2026.11.13) y PyTorch 2.11.0+rocm7.13.0 sobre hardware AMD (gfx1151, 128 GB de LPDDR5X unificada). Se empleo precision BF16 pura (sin cuantizacion 4-bit), optimizador `adamw_torch` y LoRA con `r=32`, `alpha=64`, `dropout=0.0` aplicado a las proyecciones `q,k,v,o,gate,up,down`. La funcion de perdida se calculo solo sobre los tokens del asistente.

El dataset de entrenamiento contiene 900 ejemplos de entrenamiento y 48 de validacion (hasta 32.768 tokens por muestra), con un total de 226 pasos y batch efectivo de 8. La primera epoca uso `lr=1e-4` coseno (113 pasos, 24,14 horas, 9,73M tokens); la segunda continuo desde el checkpoint de la primera con `lr=3e-5` (113 pasos adicionales, 26,64 horas, aproximadamente 19,5M tokens acumulados). La perdida de validacion descendio de 0.6838 (epoca 1) a 0.6679 (epoca 2). Los datos de entrenamiento combinan especificaciones publicas de protocolos (IETF RFC, borradores, 3GPP, ITU-T, Noise Protocol Framework) con modelos CPSA compilados generados por Claude Haiku 5.5 y trazas de razonamiento generadas por Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro, verificadas mecanicamente contra `cpsa4` y `cpsa4roletran`.

## Capacidades

- Generacion de especificaciones formales MITRE CPSA 4.4.8 y 4.4.9 en formato `.scm` a partir de especificaciones de protocolos criptograficos y RFC de IETF.
- Produccion de trazas de razonamiento mediante etiquetas think antes de emitir la especificacion.
- Razonamiento sobre protocolos de seguridad: analisis de handshakes, autenticacion mutua, intercambio de claves y propiedades criptograficas.
- Generacion de modelos verificables con las herramientas MITRE `cpsa4` y `cpsa4roletran`.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al razonamiento interno en etiquetas think; no se documentan capacidades agenticas.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: generacion de modelos CPSA con formas realizadas (realized shapes) verificables; el modelo es capaz de producir especificaciones completas para protocolos como Post Quantum IKEv2 con ML-KEM, GSAKMP (RFC 4535) y PSK Mutual HMAC Challenge Response.

## Casos de uso

- Analisis formal de protocolos criptograficos: el modelo traduce RFC y borradores de IETF a modelos CPSA `.scm` que pueden verificarse con `cpsa4`, reduciendo el trabajo manual de modelado en auditorias de seguridad.
- Verificacion de propiedades de seguridad en protocolos post-cuanticos: genera especificaciones para protocolos como IKEv2 con ML-KEM que luego se validan mecanicamente, lo que permite detectar fallos de diseno antes de implementar.
- Investigacion en metodos formales: sirve como generador de borradores de modelos CPSA que un analista humano revisa y refina, acelerando el ciclo de modelado-verificacion.
- Generacion de trazas de razonamiento auditables: las etiquetas think permiten inspeccionar el razonamiento del modelo antes de la especificacion final, util para depurar y validar el proceso.
- Formacion y docencia en seguridad de protocolos: el modelo puede producir ejemplos de modelos CPSA a partir de especificaciones conocidas, utiles como material didactico.
- Integracion en pipelines de analisis de estandares: dado un nuevo borrador de IETF, el modelo genera un primer modelo CPSA que se pasa por el compilador y se itera con un bucle de reparacion de un turno.
- Despliegue local en Ollama: el GGUF Q4_K_M (8,4 GB) permite ejecutar el modelo en hardware de consumo para pruebas y prototipado sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion zero-shot (temperatura 0.0, `max_new_tokens=8192`, BF16 sin perdida, sin reintento por feedback del compilador) contra MITRE `cpsa4` y `cpsa4roletran`:

| Etapa | Show-5 etiquetas think | Show-5 AST no trivial | Show-5 cpsa4 realizado | Show-5 roletran | Unseen-24 etiquetas think | Unseen-24 AST no trivial | Unseen-24 cpsa4 realizado | Unseen-24 roletran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-14B base (control) | 100,0% | 0,0% | 0,0% | 0,0% | 100,0% | 0,0% | 0,0% | 0,0% |
| Epoca 1 (v1.0-epoch1) | 100,0% | 100,0% | 20,0% (1/5) | 20,0% (1/5) | 79,2% (19/24) | 79,2% (19/24) | 4,2% (1/24) | 8,3% (2/24) |
| Epoca 2 (main, 2 epocas SFT) | 80,0% (4/5) | 80,0% (4/5) | 20,0% (1/5) | 20,0% (1/5) | 75,0% (18/24) | 75,0% (18/24) | 8,3% (2/24) | 0,0% (0/24) |

La epoca 2 duplico la verificacion de formas realizadas `cpsa4` en el conjunto Unseen-24 (de 4,2% a 8,3%), aunque los pases estrictos de `cpsa4roletran` en Unseen-24 cayeron de 2/24 a 0/24. La perdida de validacion descendio de 0.6838 a 0.6679.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28 GB en BF16 (pesos fusionados de 28 GB), aproximadamente 8,4 GB en GGUF Q4_K_M.
- GPU recomendadas: A100 40 GB o H100 para BF16; RTX 4090 (24 GB) insuficiente para BF16 completo, pero valida para cuantizaciones GGUF Q4_K_M o Q5.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M (8,4 GB) en GPUs con 10-12 GB o mas; en BF16 requiere GPUs profesionales.
- Opciones de despliegue: transformers, vLLM, Ollama (via `ollama run hf.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF`), text-generation-inference; los adaptadores LoRA requieren PEFT.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una GPU integrada AMD con 128 GB de memoria unificada, lo que sugiere que la inferencia es viable en hardware similar sin GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-SFT | 14,77B | no disponible | Apache-2.0 | Generacion CPSA `.scm` y razonamiento criptografico | Hugging Face, GGUF, Ollama |
| Qwen3-14B (base) | 14,77B | no disponible | Apache-2.0 | Proposito general | Hugging Face |
| Qwen3-14B-CPSA-DPO | 14,77B | no disponible | Apache-2.0 (asumida) | Alineacion DPO sobre CPSA-SFT | Hugging Face |
| Modelos generalistas de 14B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8B | variable | licencias diversas | Proposito general, sin especializacion CPSA | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria mas alla de los proporcionados en la model card. La comparativa se limita a parametros, licencia y especializacion.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- El rendimiento en verificacion formal es bajo en terminos absolutos: 8,3% de formas realizadas `cpsa4` en Unseen-24 y 0% de pases `cpsa4roletran` en ese conjunto tras la epoca 2.
- Aproximadamente el 20-25% de las ejecuciones greedy (temperatura 0.0) alcanzan el limite de 8.192 tokens en especificaciones muy grandes, lo que trunca la salida.
- La epoca 2 mejoro la verificacion `cpsa4` pero degradó los pases `cpsa4roletran` en Unseen-24 (de 2/24 a 0/24), lo que indica un compromiso entre ambas metricas.
- Riesgo de alucinacion: el modelo puede generar especificaciones sintacticamente validas pero semanticamente incorrectas; es obligatorio verificar con MITRE `cpsa4` y `cpsa4roletran` y revision humana.
- Los datos de entrenamiento incluyen contenido generado por modelos (Claude Haiku 5.5, Kimi K3.1 Pro, Mistral Large 4.0, DeepSeek V4 Pro), lo que puede introducir sesgos o errores propagados.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben respetarse.
- No se documentan capacidades de tool calling ni agenticas; no debe asumirse su disponibilidad en produccion.
- El modelo esta especializado en un dominio muy concreto (CPSA); su rendimiento en tareas generales puede degradarse respecto al modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Version GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Modelo DPO (etapa 2): https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
- Dataset de trazas sinteticas: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos CPSA verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Repositorio RFC-LLM: https://github.com/mariobx/RFC-LLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Tag de la epoca 1: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT/tree/v1.0-epoch1
