# hirundo-io/activationguard-qwen4-35b-a3b-pi-cyber

## Resumen

ActivationGuard Qwen4-35B-A3B PI-Cyber es un modelo guardrail especializado en la deteccion de prompt injection (PI) en entornos de ciberseguridad, desarrollado por hirundo-io. Se construye como un fine-tuning del modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen4 con 35B parametros totales y aproximadamente 3B activos por token, segun se deduce de la nomenclatura A3B del identificador.

El modelo pertenece a la familia ActivationGuard, orientada a la clasificacion y mitigacion de ataques de inyeccion de prompts, y en esta variante concreta se enfoca en el dominio "cyber": agentes y asistentes desplegados en entornos de seguridad ofensiva y defensiva, donde la superficie de ataque via prompt injection es especialmente critica. La propuesta de valor es ofrecer un guardrail entrenado sobre un LLM grande en lugar de un clasificador ligero, lo que en teoria permite razonamiento contextual sobre intentos de inyeccion sutiles o multi-turno.

El modelo es de acceso restringido (gated) en Hugging Face, requiere aceptar condiciones especificas y su licencia es propietaria (hirundo-activationguard-guard-license). El repositorio ocupa 0,4 GB, lo que sugiere pesos cuantizados o adaptadores, no el checkpoint completo en precision alta. No se dispone de informacion publica sobre benchmarks, idiomas o datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (heredados del modelo base, segun nomenclatura) |
| Parametros activos | ~3B (heredados del modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tamano de repo de 0,4 GB sugiere pesos cuantizados o adaptadores) |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (propietaria, acceso gated) |
| Formato de pesos | no disponible (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B, un transformer con capas Mixture of Experts en el que solo una fraccion reducida de parametros (del orden de 3B) se activa por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B. Sobre esta base, hirundo-io aplica un fine-tuning orientado a la tarea de deteccion de prompt injection, presumiblemente mediante ajuste supervisado sobre pares de prompts legitimos y prompts maliciosos del dominio de ciberseguridad.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El nombre "ActivationGuard" sugiere que el mecanismo de guardrail podria basarse en el analisis de activaciones internas del modelo para detectar estados asociados a inyecciones, pero este extremo no esta confirmado en la informacion disponible.

## Capacidades

- Deteccion y clasificacion de intentos de prompt injection en el dominio de ciberseguridad (variante PI-Cyber).
- Razonamiento contextual sobre prompts sospechosos, al estar construido sobre un LLM grande con capacidades generales de comprension.
- Potencial soporte de conversaciones multi-turno para identificar ataques encadenados o indirectos (no confirmado en la informacion disponible).
- Capacidades generales heredadas del base Qwen4-35B-A3B: generacion de texto, razonamiento, codigo y matematicas (no documentadas especificamente para este fine-tune).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible de forma especifica para el guardrail.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Filtrado de entrada en agentes de ciberseguridad: el modelo puede actuar como capa previa al agente principal, clasificando cada prompt del usuario o de fuentes externas (correos, tickets, logs) como legitimo o sospechoso de inyeccion antes de que llegue al LLM operativo.
- Proteccion de asistentes SOC (Security Operations Center): integrado en el pipeline de triaje, detecta instrucciones maliciosas embebidas en alertas o informes que un analista pudiera pegar en el asistente.
- Defensa de pipelines de analisis de malware: cuando se procesan cadenas o descripciones de muestras no confiables, el guardrail identifica intentos de manipular al LLM analizador mediante texto embebido.
- Moderacion de contenido en plataformas de bug bounty: clasifica reportes y mensajes de investigadores para detectar intentos de inyeccion dirigidos a los sistemas de triaje automatizado.
- Evaluacion de robustez de otros LLM: se puede usar como juez o generador de casos adversarios en pruebas de red teaming de asistentes desplegados en produccion.
- Guardrail en copilotos de codigo orientados a seguridad: detecta instrucciones inyectadas en comentarios, issues o dependencias que un copiloto pudiera interpretar como ordenes.
- Cumplimiento y auditoria: registro y clasificacion de prompts bloqueados para trazabilidad en entornos regulados, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repo de 0,4 GB sugiere pesos cuantizados o adaptadores, lo que permitiria despliegue en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Para un modelo MoE de 35B totales / 3B activos se requeriria al menos una GPU con suficiente memoria para los pesos completos (A100 40/80 GB, H100) en precision alta; con cuantizacion podria caber en RTX 4090 (24 GB) o incluso menores, pero este extremo no esta confirmado.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: el tag "vllm" sugiere soporte para vLLM; otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| ActivationGuard Qwen4-35B-A3B PI-Cyber | 35B totales / ~3B activos | no disponible | Guardrail prompt injection (cyber) | Propietaria (hirundo-activationguard-guard-license) | Gated |
| Llama Guard (Meta) | 8B / 70B | 4K-8K (segun version) | Guardrail de seguridad general | Llama Community License | Abierto |
| ShieldGemma (Google) | 2B / 9B / 27B | 8K | Guardrail de seguridad general | Gemma Terms | Abierto |
| Prompt Guard (Meta) | 86M / 22M | 512 | Clasificador de prompt injection | Llama Community License | Abierto |

Nota: los datos de los modelos comparables son orientativos y pueden variar segun la version; no se dispone de benchmarks del modelo evaluado para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de acceso restringido: requiere aceptar condiciones en Hugging Face y la licencia es propietaria, lo que limita su uso comercial sin revision legal previa.
- No se dispone de informacion publica sobre sesgos, tasas de falsos positivos/negativos ni robustez frente a ataques adversariales adaptativos.
- Riesgo de alucinacion inherente al modelo base Qwen4-35B-A3B, que puede manifestarse en clasificaciones erroneas si el guardrail genera texto en lugar de una etiqueta estricta.
- Un guardrail especializado en ciberseguridad puede no generalizar a otros dominios (atencion al cliente, salud, legal) sin reentrenamiento.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede asegurar el manejo de prompts muy largos o ataques distribuidos en documentos extensos.
- El tamano del repo (0,4 GB) sugiere que los pesos publicados no son el checkpoint completo; verificar el formato y la integridad antes de desplegar.
- Sin benchmarks publicados, no es posible validar su eficacia frente a alternativas establecidas como Llama Guard o Prompt Guard.
- Fecha de creacion futura (2026-12-06) en los metadatos: verificar la procedencia y autenticidad del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-qwen4-35b-a3b-pi-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
