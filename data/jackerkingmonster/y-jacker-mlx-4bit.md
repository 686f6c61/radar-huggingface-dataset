# JACKERKINGMONSTER/Y-Jacker-MLX-4bit

## Resumen

Y-Jacker-MLX-4bit es una distribucion cuantizada en 4 bits de Y-Jacker v3, un modelo de lenguaje de investigacion orientado a ciberseguridad y exploracion tecnica, desarrollado por YNXWEB4-TEAM y publicado en Hugging Face bajo el usuario JACKERKINGMONSTER. No es un modelo base preentrenado de forma independiente: deriva del checkpoint de referencia Y-Jacker en BF16 mediante cuantizacion afina directa.

El modelo emplea una arquitectura Qwen3.5 de tipo MoE disperso con un total reportado de 34,66 mil millones de parametros. Esta edicion usa pesos MLX Safetensors con precision de 4 bits y grupo de cuantizacion de 64, pensada para inferencia local en Apple Silicon mediante memoria unificada. El repositorio ocupa aproximadamente 19,5 GB.

Su relevancia radica en ofrecer un modelo de gran tamano enfocado en dominios de seguridad (analisis de vulnerabilidades, pentesting, forense digital, analisis de malware, seguridad blockchain) ejecutable en Mac con mlx-lm. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE disperso (transformer con mezcla de expertos) |
| Parametros totales | 34,66 B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina 4 bits, group-size 64 (MLX) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors |

## Arquitectura y entrenamiento

Y-Jacker v3 se basa en la arquitectura Qwen3.5 de mezcla de expertos dispersa, con 34,66 mil millones de parametros totales segun la model card. La edicion MLX-4bit se obtiene por cuantizacion afina directa desde el checkpoint BF16 de referencia, no desde la version GGUF, con una precision de 4 bits y tamano de grupo 64.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, las tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas concretas mas alla de la propia cuantizacion. La model card indica que el modelo esta ajustado para seguir instrucciones y mantener conversaciones, pero no documenta el proceso.

## Capacidades

- Generacion de texto y razonamiento tecnico en dominios de ciberseguridad y programacion.
- Analisis de vulnerabilidades, auditoria de seguridad, pentesting etico y analisis de exploits.
- Ingenieria inversa, analisis binario, analisis estatico y dinamico de programas.
- Forense digital, analisis de malware, inteligencia de amenazas y respuesta a incidentes.
- Criptografia y analisis de protocolos.
- Codigo seguro: generacion, autocompletado, analisis y revision de codigo.
- Seguridad blockchain y de contratos inteligentes, entornos CTF.
- Razonamiento tecnico de multiples pasos y seguimiento de instrucciones conversacionales.
- Capacidad multilingue limitada a ingles y chino.
- Soporte de tool calling y agentes: no indicado en la informacion disponible.

## Casos de uso

- Auditoria de codigo en pipelines de integracion continua: el modelo puede revisar cambios de codigo y señalar patrones inseguros en lenguajes de programacion habituales, aprovechando su entrenamiento en codigo seguro y revision de codigo.
- Analisis de vulnerabilidades en aplicacion web: dado su enfoque en seguridad de aplicaciones y redes, es adecuado para clasificar hallazgos de escaneos y proponer remediaciones en un flujo de trabajo de seguridad.
- Documentacion de respuesta a incidentes: puede ayudar a redactar informes tecnicos y resumir indicadores de compromiso en entornos con apoyo a ingles y chino.
- Formacion y laboratorios CTF: sirve como asistente para explicar tecnicas de explotacion y retos de seguridad blockchain en entornos educativos locales en Mac.
- Analisis estatico asistido de binarios: puede apoyar la interpretacion de resultados de herramientas de analisis de programas y priorizar revisiones en ingenieria inversa.
- Prototipado de scripts de automatizacion de seguridad: genera codigo de utilidades para tareas de reconocimiento y auditoria, con revision humana obligatoria por el riesgo de alucinacion.
- Investigacion local en Apple Silicon: su formato MLX 4 bits permite experimentar con un MoE de 34,66 B en un Mac sin GPU dedicada, usando memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon con memoria unificada; el repositorio ocupa unos 19,5 GB en disco, por lo que conviene disponer de 24 GB de memoria unificada o mas para cargar el modelo y el contexto.
- Diseñado especificamente para Mac con macOS, Metal y la libreria MLX; el despliegue se realiza con mlx-lm.
- No esta pensado para GPU NVIDIA ni para servidores Linux; para esos entornos existe la version GGUF Q4_K_M del mismo modelo.
- VRAM estimada para GPU dedicada: no disponible (el modelo esta en formato MLX).
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Y-Jacker-MLX-4bit | 34,66 B (MoE) | no disponible | MLX Safetensors 4 bits | Apache 2.0 | Hugging Face (Mac/Apple Silicon) |
| Y-Jacker (BF16) | 34,66 B (MoE) | no disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (multi-GPU) |
| Y-Jacker-GGUF Q4_K_M | 34,66 B (MoE) | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face (CPU/GPU) |
| Y-Jacker-MLX-BF16 | 34,66 B (MoE) | no disponible | MLX Safetensors BF16 | Apache 2.0 | Hugging Face (Mac alta memoria) |

No se dispone de datos para comparar con modelos de otras familias en parametros activos, contexto o rendimiento de benchmarks.

## Limitaciones y advertencias

- El contenido del modelo se orienta a ciberseguridad ofensiva y defensiva; su uso debe restringirse a investigacion autorizada y entornos controlados.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente en detalles tecnicos de vulnerabilidades o exploits; toda salida debe verificarse.
- Longitud de contexto no documentada; no asumir ventanas largas sin validacion.
- Soporte multilingue limitado a ingles y chino; el castellano no esta declarado.
- Parametros activos no disponibles, lo que dificulta estimar coste computacional por token.
- El modelo es una derivacion cuantizada de un modelo de investigacion; no existe evaluacion publicada de calidad ni de seguridad.
- La model card incluye llamadas a donaciones mediante direcciones de criptomonedas; no forman parte de la ficha tecnica y deben ignorarse para evaluar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de uso en ambitos de seguridad recae en el usuario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-4bit
- Modelo base BF16: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker
- Edicion GGUF Q4_K_M: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-Q4_K_M
- Edicion MLX BF16: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-BF16
- Web oficial declarada: https://ai-model.ynxweb4.com/
- Libreria de inferencia: mlx-lm (Apple Silicon)
