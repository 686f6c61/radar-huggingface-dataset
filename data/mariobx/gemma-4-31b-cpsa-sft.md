# mariobx/Gemma-4-31B-CPSA-SFT

## Resumen

Gemma-4-31B-CPSA-SFT es un adaptador PEFT (LoRA) entrenado sobre el modelo base google/gemma-4-31B-it. Lo desarrolla el usuario mariobx y su objetivo es la sintesis de especificaciones formales en el Scheme de MITRE CPSA (versiones 4.4.8/4.4.9), el formato `.scm`, a partir de especificaciones de protocolos criptograficos y RFC de la IETF. Ademas de generar el artefacto formal, el adaptador produce trazas de razonamiento en espacio de hebras (strand space) mediante etiquetas think.

El modelo resuelve un problema muy concreto: traducir descripciones textuales de protocolos de seguridad a representaciones formales verificables de forma automatica, reduciendo el trabajo manual de modelado. Es relevante para equipos de investigacion en metodos formales y seguridad de protocolos que necesiten acelerar la construccion de modelos CPSA y su verificacion con las herramientas `cpsa4` y `cpsa4roletran`.

El adaptador se entreno con QLoRA de 4 bits y Unsloth sobre 2 GPU RTX A5000 de 24 GB, con 266,96 millones de parametros entrenables. El repositorio ocupa 1,1 GB y solo contiene los pesos del adaptador, no el modelo base completo. La licencia declarada es Apache 2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | No disponible (el adaptador entrena 266,96 M de parametros; el modelo base google/gemma-4-31B-it tiene 31B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento uso ejemplos de hasta 16.384 tokens |
| Tipos de cuantizacion | Entrenado en QLoRA de 4 bits; el adaptador se distribuye en safetensors. No se publican versiones GGUF de este adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-31B-it, un transformer decoder-only de la familia Gemma 4. El entrenamiento es un SFT con QLoRA de 4 bits y r=32, alpha=64, dropout=0.0, aplicado a todas las proyecciones de atencion y MLP (q, k, v, o, gate, up, down), lo que da 266,96 millones de parametros entrenables. Se uso Unsloth con `device_map=balanced` y el optimizador `adamw_8bit` sobre 2 GPU NVIDIA RTX A5000 de 24 GB.

El dataset es mariobx/rfc-cpsa-formal-verification, construido por el pipeline RFC-LLM. Las entradas de protocolo provienen de estandares publicos reales (RFC y drafts de la IETF, 3GPP, ITU-T y Noise), mientras que las trazas de razonamiento y las completaciones `.scm` candidatas se sintetizaron con modelos profesor (kimi-k3.1-pro, mistral-large-4-0, deepseek-v4-pro) y se verificaron contra MITRE `cpsa4` y `cpsa4roletran`. El split de entrenamiento contiene 721 ejemplos y el de validacion 37, todos de hasta 16.384 tokens. Se hizo 1 epoca (91 pasos, batch efectivo de 8, lr=1e-4 con decaimiento coseno y perdida solo sobre la completacion del asistente), con 6,46 horas de reloj. La perdida final fue de 0,7669 en entrenamiento y 0,6092 en validacion retenida.

## Capacidades

- Generacion de especificaciones formales en el Scheme de MITRE CPSA 4.4.8/4.4.9 (`.scm`) a partir de descripciones de protocolos criptograficos y RFC.
- Razonamiento en espacio de hebras (strand space) mediante etiquetas think, orientado a justificar la construccion del modelo formal.
- Modelado de protocolos de seguridad: mensajes, roles, nonces, claves y transformaciones criptograficas.
- Traduccion de texto normativo (RFC, drafts, 3GPP, ITU-T, Noise) a artefactos verificables.
- Generacion de texto conversacional en ingles (pipeline text-generation).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Modelado formal de protocolos IETF: dado un RFC de handshake o intercambio de claves, el adaptador propone un `.scm` CPSA que el equipo revisa y verifica con `cpsa4`, acelerando la fase inicial de modelado manual.
- Auditoria de seguridad de protocolos: generar modelos CPSA de un protocolo propietario o estandar y ejecutar `cpsa4roletran` para buscar ataques de confusion de roles antes de desplegarlo.
- Docencia e investigacion en metodos formales: usar el adaptador para producir ejemplos de especificaciones CPSA y trazas de razonamiento que sirvan como material didactico o punto de partida en articulos.
- Generacion de trazas de razonamiento verificables: el modelo emite etiquetas think con el razonamiento en espacio de hebras, utiles para auditar por que se eligio una estructura de protocolo concreta.
- Construccion de datasets: emplear el adaptador como generador de candidatos `.scm` que luego se filtran con las herramientas CPSA, alimentando pipelines de datos sinteticos para otros modelos.
- Pre-revision en pipelines de CI de especificaciones: integrar el adaptador como primer paso que propone un modelo formal y deja la verificacion automatica a `cpsa4`, reduciendo el tiempo de revision humana.
- Analisis de estandares de telecomunicaciones: aplicar el modelo a especificaciones 3GPP o ITU-T para obtener borradores de modelos formales de los procedimientos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros del benchmark zero-shot Showcase-5 y Unseen-24 sobre MITRE CPSA 4.4.9 se anadiran cuando finalice la evaluacion. Los unicos datos de rendimiento publicados son las perdidas de entrenamiento (0,7669) y validacion (0,6092).

## Requisitos de hardware

- El adaptador pesa 1,1 GB, pero requiere cargar el modelo base google/gemma-4-31B-it, de 31B parametros. En bfloat16 el base necesita del orden de 62 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV.
- Entrenamiento documentado: 2 GPU NVIDIA RTX A5000 de 24 GB con QLoRA de 4 bits y `device_map=balanced`. Esa configuracion es un punto de referencia realista para inferencia cuantizada a 4 bits.
- En inferencia, una cuantizacion de 4 bits del base de 31B ocupa aproximadamente 16-18 GB de pesos, por lo que encaja en una RTX 4090 de 24 GB o en una A5000 de 24 GB, dejando poco margen para contexto largo.
- Para contexto completo y mayor throughput se recomienda A100 80 GB o H100 80 GB en bfloat16.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM o TGI fusionando el adaptador con el base, y llama.cpp/Ollama solo si se genera una version GGUF del modelo fusionado, que no se distribuye en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-CPSA-SFT (este) | 31B base + adaptador de 266,96 M entrenables | Hasta 16.384 tokens en entrenamiento | SFT QLoRA sobre CPSA y RFC | Apache 2.0 | Adaptador PEFT en HF |
| mariobx/Qwen3-32B-CPSA-SFT | 32B base + adaptador | Hasta 24K tokens en entrenamiento | SFT sobre CPSA | No disponible | Adaptador en HF |
| mariobx/Gemma-4-12B-CPSA-DPO | 12B base | No disponible | SFT + DPO sobre CPSA | No disponible | Adaptador en HF |
| mariobx/Qwen3-14B-CPSA-SFT-GGUF | 14B base | No disponible | SFT en BF16 con GGUF para Ollama | No disponible | Adaptador y GGUF en HF |

Los tres modelos hermanos comparten el mismo dominio (CPSA y verificacion formal) y permiten comparar tamanos y tecnicas de alineacion. El Qwen3-32B reporta una perdida de validacion de 0,6481 en el split de hasta 24K, frente a 0,6092 de este adaptador en el split de hasta 16K, aunque las particiones no son directamente comparables.

## Limitaciones y advertencias

- El adaptador solo se ha entrenado en ingles; su comportamiento en castellano u otros idiomas no esta evaluado y probablemente degrade.
- El entrenamiento uso datos sinteticos generados por modelos profesor y verificados con herramientas CPSA; pueden persistir errores de verificacion o sesgos heredados de esos profesores.
- Riesgo de alucinacion en la generacion de `.scm`: el modelo puede producir especificaciones sintacticamente plausibles pero semanticamente incorrectas. Toda salida debe pasar por `cpsa4` y `cpsa4roletran` antes de considerarse valida.
- El dataset de entrenamiento es pequeno (721 ejemplos) y de una sola epoca, lo que limita la generalizacion a protocolos muy distintos de los vistos.
- La ventana de contexto efectiva de entrenamiento es de 16.384 tokens; entradas mas largas no estan cubiertas por el entrenamiento.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- El adaptador no incluye el modelo base: es necesario descargar google/gemma-4-31B-it por separado y cumplir su licencia ademas de la Apache 2.0 declarada para el adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariobx/Gemma-4-31B-CPSA-SFT
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Modelo hermano Qwen3-32B-CPSA-SFT: https://huggingface.co/mariobx/Qwen3-32B-CPSA-SFT
- Modelo hermano Qwen3-14B-CPSA-SFT: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Version GGUF del Qwen3-14B-CPSA-SFT: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Modelo hermano Gemma-4-12B-CPSA-DPO: https://huggingface.co/mariobx/Gemma-4-12B-CPSA-DPO
