# domain-specific-clts/l1b-safetymix-fft-30m-l12

## Resumen

l1b-safetymix-fft-30m-l12 es un cross-layer transcoder (CLT) entrenado sobre Llama-3.2-1B, desarrollado por el usuario domain-specific-clts. No es un modelo generativo al uso, sino una herramienta de interpretabilidad mecanicista: un sustituto entrenado para aproximar el comportamiento interno de Llama-3.2-1B y permitir la extraccion de grafos de atribucion y caracteristicas interpretables. Se obtiene mediante ajuste fino completo de un CLT base (mntss/clt-llama-3.2-1b-524k) sobre un dominio especifico de seguridad ("safetymix") durante 29.982.720 tokens en una sola epoca.

La arquitectura mantiene la del CLT base: 16 capas con 32.768 caracteristicas por capa, activacion JumpReLU y decodificadores entre capas, leyendo de `hook_resid_mid` y escribiendo en `hook_mlp_out`. Los pesos estan en bfloat16 en formato circuit-tracer. Su relevancia radica en que especializa el transcoder en entradas relacionadas con seguridad (jailbreaks, contenido danino, dialogos de asistente), mejorando la fidelidad de sustitucion frente al CLT base en ese dominio.

El modelo esta pensado para investigadores que analizan el comportamiento de Llama-3.2-1B bajo prompts de seguridad, no para inferencia generativa directa. El repositorio ocupa 20,4 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre Llama-3.2-1B: 16 capas x 32.768 caracteristicas, JumpReLU, decodificadores entre capas; lee `hook_resid_mid`, escribe `hook_mlp_out` |
| Parametros totales | no disponible (en el repositorio de 20,4 GB; parametros entrenables: `W_enc`, `b_enc`, `log_threshold`, `W_dec`, `b_dec`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 64 tokens; hereda el contexto de Llama-3.2-1B) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-1B, no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | circuit-tracer, bfloat16 |

## Arquitectura y entrenamiento

El modelo es un cross-layer transcoder: un sustituto entrenado que aproxima la funcion de las capas de Llama-3.2-1B mediante 16 capas de 32.768 caracteristicas con activacion JumpReLU y decodificadores que conectan capas. Lee la activacion residual intermedia (`hook_resid_mid`) y escribe en la salida del MLP (`hook_mlp_out`). El entrenamiento consistio en un ajuste fino completo (todos los parametros entrenables en fp32: `W_enc`, `b_enc`, `log_threshold`, `W_dec`, `b_dec`) del CLT base `mntss/clt-llama-3.2-1b-524k`, con learning rate 2e-05, coeficiente de dispersidad L0 de 12 y el entrenador CLT-Forge con ventanas de 64 tokens.

Los datos de entrenamiento son una muestra aleatoria de documentos completos con una mezcla de token-share: wildjailbreak 31,8 %, wildguardmix 25,4 %, PKU-SafeRLHF 19,0 %, fineweb-edu 15,0 %, lmsys-chat-1m 5,9 % y WildChat-1M 2,9 %. Se consumieron 29.982.720 tokens en una epoca. El sesgo hacia datasets de seguridad (mas del 76 % del peso entre jailbreak, moderacion y RLHF de seguridad) explica la especializacion del transcoder en ese dominio.

## Capacidades

- Extraccion de caracteristicas interpretables de Llama-3.2-1B mediante el formato circuit-tracer.
- Construccion de grafos de atribucion sobre prompts, con puntuaciones de fidelidad de sustitucion (output replacement y graph replacement).
- Analisis especializado de entradas de seguridad: jailbreaks, prompts daninos, dialogos de asistente y moderacion.
- Sustitucion del modelo base para comparar la distribucion de siguiente token con el CLT insertado (metricas KL y top-1).
- Lectura y escritura en puntos concretos de la red (`hook_resid_mid` y `hook_mlp_out`).
- No es un modelo generativo: no ofrece tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis de mecanismos de jailbreak: el transcoder permite construir grafos de atribucion sobre prompts de wildjailbreak para identificar que caracteristicas y capas contribuyen a la respuesta del modelo, gracias a su entrenamiento especifico en ese dominio.
- Auditoria de seguridad de Llama-3.2-1B: al estar ajustado sobre wildguardmix y PKU-SafeRLHF, permite estudiar que circuitos internos se activan ante contenido danino o ante respuestas de rechazo.
- Investigacion de interpretabilidad comparada: comparar las caracteristicas del CLT especializado en seguridad frente al CLT base (`mntss/clt-llama-3.2-1b-524k`) para aislar circuitos propios del dominio.
- Validacion de fidelidad de sustitucion: usar las metricas de KL, top-1 y replacement score para verificar que el transcoder reproduce fielmente la distribucion de Llama-3.2-1B en prompts de seguridad antes de extraer conclusiones.
- Estudio de sesgos y moderacion: analizar como el modelo base representa conceptos de dano, rechazo y contenido sensible en su espacio de caracteristicas.
- Docencia y formacion en interpretabilidad mecanicista: servir como ejemplo reproducible de ajuste fino de un CLT sobre un dominio concreto con circuit-tracer y CLT-Forge.

## Benchmarks y rendimiento

Evaluacion sobre safetymix/val (2.048 documentos reservados). "baseline" es el CLT base `mntss/clt-llama-3.2-1b-524k`. L0 se suma sobre capas; EV es varianza explicada; KL y top-1 comparan la distribucion de siguiente token con el CLT insertado; las puntuaciones de grafo provienen de grafos de atribucion de 200 prompts.

| CLT | L0 sum | EV mean ↑ | KL ↓ | top-1 ↑ | output repl. score ↑ | graph repl. score ↑ | paired diff vs baseline | graph compl. ↑ |
|---|---|---|---|---|---|---|---|---|
| baseline | 294 | 0.6905 | 2.0887 | 0.3666 | 0.8281 | 0.7122 | - | 0.9125 |
| SS30L12 | 218 | 0.7378 | 1.5493 | 0.4510 | 0.8694 | 0.7775 | +0.0653 ± 0.0026 (178 / 200 ahead) | 0.9335 |

El CLT ajustado mejora al base en todas las metricas reportadas: reduce la dispersion (L0 de 294 a 218), aumenta la varianza explicada (0,6905 a 0,7378), reduce la KL (2,0887 a 1,5493) y mejora el top-1 (0,3666 a 0,4510). La diferencia pareada frente al baseline es de +0,0653 ± 0,0026, con 178 de 200 prompts por delante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 20,4 GB en bfloat16, por lo que la carga completa requiere del orden de 20 GB o mas de VRAM, ademas de la memoria del modelo base Llama-3.2-1B.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de repositorio, se requiere una GPU con al menos 24 GB (por ejemplo, RTX 4090, A10G, L4) o superior (A100, H100) para cargar el CLT completo junto al modelo base.
- Cabe en GPU de consumo: no disponible con certeza; 20,4 GB de pesos exceden la VRAM de GPUs de consumo de 16 GB o menos, por lo que previsiblemente no cabe en una RTX 4080 o inferior sin cuantizacion, que no esta documentada.
- Opciones de despliegue: libreria `circuit-tracer` mediante `ReplacementModel.from_pretrained("meta-llama/Llama-3.2-1B", "domain-specific-clts/l1b-safetymix-fft-30m-l12")`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capas x caracteristicas | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| l1b-safetymix-fft-30m-l12 | CLT sobre Llama-3.2-1B | 16 x 32.768 | Ajuste fino sobre safetymix, 29,98 M tokens | no disponible | Hugging Face |
| mntss/clt-llama-3.2-1b-524k | CLT base sobre Llama-3.2-1B | 16 x 32.768 | Base general | no disponible | Hugging Face |
| meta-llama/Llama-3.2-1B | Modelo generativo base | Transformer 1B | Preentrenamiento general | Llama 3.2 Community License | Hugging Face |

Frente al CLT base, el modelo especializado mejora EV (0,7378 vs 0,6905), KL (1,5493 vs 2,0887) y top-1 (0,4510 vs 0,3666) en el dominio safetymix. Frente a Llama-3.2-1B no son comparables directamente: el CLT es un sustituto de interpretabilidad, no un modelo generativo.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas; su funcion es aproximar y analizar Llama-3.2-1B.
- Especializacion de dominio: el ajuste sobre safetymix puede degradar la fidelidad fuera de ese dominio; no se reportan evaluaciones en dominios generales.
- Licencia no disponible: no se declara licencia en la model card, lo que impide confirmar condiciones de uso comercial o redistribucion.
- Idiomas no declarados: no se especifica que idiomas cubre el transcoder; hereda los de Llama-3.2-1B, no documentados aqui.
- Ventanas de entrenamiento de 64 tokens: el entrenamiento uso ventanas cortas, lo que puede limitar la fidelidad en contextos largos.
- Riesgo de alucinacion no aplica como tal, pero si de interpretacion erronea: las caracteristicas y grafos extraidos son aproximaciones y deben validarse con las metricas de fidelidad.
- Repositorio de 20,4 GB: requiere hardware de gama alta y no cabe en GPUs de consumo habituales sin cuantizacion no documentada.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-safetymix-fft-30m-l12
- CLT base: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
