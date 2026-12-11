# bmswheart/SleepyCoconut-Qwen3.6-35B-A3B-adapter

## Resumen

SleepyCoconut-Qwen3.6-35B-A3B-adapter es un adaptador LoRA de razonamiento latente ("Coconut") desarrollado por Brian Wasielewski y Jeff Bander, MD, que se monta sobre el modelo base Qwen/Qwen3.6-35B-A3B de Alibaba Cloud. El adaptador implementa pensamiento continuo en espacio latente en lugar de cadenas de pensamiento explicitas en texto: activa un LoRA de rango 32 exclusivamente durante los pasos de pensamiento latente (C > 0) y lo desactiva por completo durante el prefill y la decodificacion normal, de modo que el modelo base en modo estandar se ejecuta sin modificacion bit a bit.

El artefacto pesa 74,26 MiB y contiene 505 tensores FP16 con 38,90 millones de parametros, un 0,1082% del modelo base de 35,95B. Incluye ademas un auto-router de 2.060 parametros (4,2 KB) que decide por consulta si conviene activar el modo latente. Es relevante porque propone una via de adaptacion modular y de bajo coste sobre un MoE grande, con garantia de "cero deriva" sobre el modelo original y sin tocar los 256 expertos enrutados por capa, los routers ni la torre de vision.

El adaptador es ortogonal a un segundo adaptador de "sueno" (SleepyInkling) y puede apilarse con el sin solapamiento de claves. El modelo esta pensado para investigadores que quieran experimentar con razonamiento latente, refinamiento KV tipo wake-sleep y decodificacion contrastiva en transformers con bucles, sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64) sobre transformer MoE hibrido con atencion GDN lineal y atencion completa; puente CoconutThoughtBridge en capa 0 |
| Parametros totales | Adaptador: 38.897.664 (0,1082% del base de 35,95B); router: 2.060 |
| Parametros activos | No disponible para el adaptador; el base Qwen3.6-35B-A3B es MoE, pero la cifra de parametros activos no se detalla en la informacion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en FP16; el base admite las de Qwen3.6, no detalladas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (coconut_adapter.safetensors, sleep_coconut_router.safetensors) |

## Arquitectura y entrenamiento

El adaptador se compone de 500 tensores LoRA "Coconut-Only" (r=32, alpha=64, 38.338.560 parametros) distribuidos sobre 30 capas de atencion lineal GDN, 10 capas de atencion completa y 40 modulos mlp.shared_expert, mas 5 tensores del CoconutThoughtBridge en la capa 0 (559.104 parametros: anchor, step_embed, down, forget, gain). Este puente adapta el gating de mensajes tipo tanh de rango 64 inspirado en Inkling-2-Mini. El LoRA se activa solo cuando C > 0 (pasos de pensamiento latente continuo) y se desactiva en prefill y decodificacion, garantizando que en C=0 el modelo base y el adaptador Sleep sean identicos bit a bit.

El entrenamiento Generalist v3 uso 120 pasos con un curriculum de tres etapas (C en {2,4,6}), lambda_KL = 0,40 y 4.538 registros: ProsQA (900), HotpotQA con puentes de evidencia (800), GSM8K con latent_prethink (700), SmolTalk Wake-KL (600), ARC-Challenge (538), Tool Calling (350), Code Tracing (350) y obediencia de respuesta directa concisa (300). El checkpoint congelado es el Step-120 (SHA-256 77634c5e...998a88), con 0% de solapamiento de entrenamiento verificado en 2WikiMultiHopQA, MuSiQue, CRUXEval-O, BBH Deduction y MMLU. Metodos de referencia: Coconut (arXiv:2412.06769), Wake-Sleep KV Refinement (arXiv:2611.32802) y Loop-wise Contrastive Decoding (arXiv:2610.02185).

## Capacidades

- Razonamiento multi-hop con puentes de evidencia explicitos ("Evidence:"), entrenado sobre HotpotQA y ProsQA.
- Pensamiento latente continuo (Coconut) con pasos configurables C en {2,4,6}, sin emitir cadenas de pensamiento en texto.
- Razonamiento matematico con scratchpad latente preservado (GSM8K latent_prethink).
- Tool calling / function calling (350 registros de entrenamiento dedicados).
- Trazado de codigo (Code Tracing, 350 registros) y evaluacion de expresiones (CRUXEval-O).
- Deduccion logica (BBH Logical Deduction, ARC-Challenge).
- Auto-enrutamiento por consulta: el router de 2.060 parametros decide si activar el modo latente.
- Apilamiento ortogonal con el adaptador SleepyInkling sin solapamiento de claves.
- Capacidades del modelo base (vision, multilingue, contexto largo) heredadas, aunque no se detallan en la informacion.

## Casos de uso

- Razonamiento multi-hop sobre documentacion: el adaptador genera puentes de evidencia intermedios antes de la respuesta, util en QA sobre corpus tecnicos o legales donde se requiere justificar cada salto.
- Investigacion en razonamiento latente: permite comparar Coconut frente a cadenas de pensamiento explicitas sobre un MoE de 35B sin reentrenar el base, con el router decidiendo por consulta.
- Automatizacion de agentes con tool calling: los 350 registros de entrenamiento en llamadas a herramientas permiten integrarlo en pipelines de agentes que alternan razonamiento y ejecucion.
- Analisis de codigo y trazado de ejecucion: el entrenamiento en Code Tracing y CRUXEval-O lo hace adecuado para evaluar expresiones y predecir salidas de fragmentos.
- Evaluacion de tecnicas de decodificacion: sirve como banco de pruebas para LoopCD y refinamiento KV wake-sleep en produccion controlada.
- Despliegue modular de bajo coste: al pesar 74 MiB y ser ortogonal, se puede activar o desactivar por peticion en un servidor que ya sirve Qwen3.6-35B-A3B, sin duplicar el modelo base.
- Clasificacion y deduccion logica: util en tareas de verificacion de consistencia y deduccion sobre reglas, donde BBH Deduction muestra mejora fuera de distribucion.

## Benchmarks y rendimiento

Resultados del checkpoint congelado Step-120, medidos en NVIDIA GB10 con CUDA BF16. La model card solo detalla comparativas antes/despues para tres suites.

| Suite | Resultado | Referencia |
|---|---|---|
| CRUXEval-O (OOD) | 60% | 41% en v2 |
| BBH Deduction (OOD) | 70% | 60% en v2 |
| GSM8K (max_new_tokens=512) | 95,0%, 0 truncamientos, 1,79x mas rapido que Wake | no disponible |
| Conjunto de 7 suites (n=771) | Evaluado, cifras no detalladas en la informacion | no disponible |

No se han publicado en la informacion disponible resultados completos de MMLU, HumanEval ni del resto de suites del conjunto de 771 muestras.

## Requisitos de hardware

- VRAM del adaptador: 74,26 MiB en FP16; el router ocupa 4,2 KB. El coste real lo determina el modelo base Qwen3.6-35B-A3B.
- El adaptador SleepyInkling opcional anade 81,34 MiB.
- GPU: los benchmarks se ejecutaron en NVIDIA GB10; para el base de 35B se requiere VRAM acorde al modelo completo (no detallada en la informacion).
- No cabe en GPU de consumo con el base a precision completa; el adaptador en si es trivial en VRAM.
- Despliegue: no se especifican frameworks compatibles (vLLM, llama.cpp, TGI) en la informacion; el formato safetensors sugiere integracion via transformers o PEFT, no confirmado.
- Latencia: GSM8K reporta 1,79x mas rapido en modo latente que en modo Wake, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| SleepyCoconut-Qwen3.6-35B-A3B-adapter | 38,90M (0,1082% del base) | no disponible | CRUXEval-O 60%, BBH Deduction 70%, GSM8K 95,0% | Apache-2.0 |
| SleepyInkling-Qwen3.6-35B-A3B-adapter | 81,34 MiB, 703 tensores | no disponible | no disponible | Apache-2.0 (presumible, no confirmado) |
| SleepyCoconut-Qwen3-4B-v3-adapter | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo es funcional junto al modelo base Qwen3.6-35B-A3B; no es un modelo autonomo.
- Los benchmarks se limitan a un unico checkpoint congelado y a tres suites con cifras publicas; el resto del conjunto de 771 muestras no se detalla.
- El modo latente solo se activa con C > 0; en C=0 el adaptador no aporta ninguna mejora.
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion no cuantificado en la informacion; el entrenamiento en obediencia directa concisa sugiere mitigacion parcial, sin datos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la del modelo base y la del adaptador Sleep si se apilan.
- El router de 2.060 parametros es muy pequeno; su robustez fuera de distribucion no esta documentada.
- Creado en diciembre de 2026 con 0 descargas y 0 likes; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3.6-35B-A3B-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Adaptador Sleep emparejado: https://huggingface.co/bmswheart/SleepyInkling-Qwen3.6-35B-A3B-adapter
- Adaptador 4B v3: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-v3-adapter
- Adaptador 4B v2: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-adapter
- Paper Coconut: https://arxiv.org/abs/2412.06769
- Paper Wake-Sleep KV Refinement: https://arxiv.org/abs/2611.32802
- Paper LoopCD: https://arxiv.org/abs/2610.02185
- Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub Brian Wasielewski: https://github.com/brianmswheart
- GitHub Jeff Bander: https://github.com/jeffbander
