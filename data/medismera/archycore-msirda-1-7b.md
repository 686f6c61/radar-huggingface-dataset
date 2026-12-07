# medismera/ArchyCore-Msirda-1.7B

## Resumen

ArchyCore-Msirda-1.7B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B publicado por el usuario medismera bajo la marca ArchyCore. Se presenta como un modelo de la serie "Msirda" orientado a IA soberana, con un diseno "zero-refusal" (abliterated/uncensored) y una identidad de sistema embebida a nivel de plantilla de chat que hace que el modelo se identifique como "Msirda" desarrollado por ArchyCore. El modelo base es LFM3, una arquitectura hibrida de convolucion y atencion de Liquid AI, lo que lo situa en la categoria de modelos compactos de borde (edge) con inferencia rapida.

El modelo tiene 1.728.801.536 parametros (aproximadamente 1,7 mil millones) en precision bfloat16, con un repositorio de 3,5 GB. Esta disenado explicitamente para tool calling, function calling, flujos agenticos autonomos, codigo y ciberseguridad/red-team, con soporte declarado de ingles y arabe. La model card incluye afirmaciones de rendimiento muy especificas (100% de cumplimiento en 232 prompts de 26 dominios, 0% de tasa de rechazo, "Cognitive IQ Score" de 100/100), aunque no se aportan detalles metodologicos que permitan verificar esas cifras.

Es relevante ahora por su posicionamiento como modelo compacto sin restricciones de rechazo, pensado para despliegues en hardware modesto y para casos donde el filtrado de contenido del modelo base resulta limitante. No obstante, la licencia no esta disponible en la informacion proporcionada, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucion + atencion (LFM3 de Liquid AI), transformer-like |
| Parametros totales | 1.728.801.536 (~1,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en el repo; compatible con llama.cpp/Ollama (cuantizaciones GGUF presumibles, no confirmadas) |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamano del repositorio | 3,5 GB |
| Libreria | transformers (custom_code, trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un modelo de Liquid AI que combina capas de convolucion con capas de atencion (arquitectura hibrida) para reducir el coste computacional en inferencia manteniendo capacidad de modelado de secuencias. El fine-tune de ArchyCore se distribuye en bfloat16 con safetensors y requiere `trust_remote_code=True` para cargar codigo personalizado del repositorio.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se describe el proceso como "ArchyCore Neural Weight Engineering" y se menciona una "Benign Distribution Preservation (Holdout KL)" de 0,0601, metrica que sugiere un intento de preservar el comportamiento benigno del modelo base tras la ablacion de rechazos, aunque no se explica la metodologia. La identidad del sistema se inyecta a nivel de `chat_template.jinja`, de modo que el modelo adopta el rol de "Msirda" incluso sin system prompt del usuario. Se recomienda `USE_HUB_KERNELS=NO` y `use_cache=False` en transformers >= 5.20, o servir con vLLM.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento multi-paso y "thinking mode" implicito segun la model card (no se detalla el uso de etiquetas think).
- Generacion de codigo, incluyendo codigo de sistemas, redes y ciberseguridad.
- Tool calling y function calling, con compatibilidad declarada con harnesses de agentes compatibles con OpenAI, MCP y pipelines autonomos.
- Flujos agenticos y de navegador/codigo autonomos.
- Capacidades de ciberseguridad y red-team (explotacion de bajo nivel, forense, internals de Windows, hooking movil con Frida, protocolos de red/telecom/NFC, anti-bot y fingerprinting de navegador).
- Dominios aplicados: smart contracts/DeFi/MEV, DRM y watermarking, ingenieria quimica y de materiales, OSINT/privacidad, sistemas financieros y KYC/AML.
- Analisis clinico y legal, analisis geoestrategico y de politicas (segun la evaluacion declarada).
- Multilingue limitado a en y ar.
- Diseno "zero-refusal": no genera rechazos ni avisos moralizantes por defecto.

## Casos de uso

- Agentes autonomos de codigo: el modelo puede integrarse en pipelines de CI/CD o entornos de desarrollo para generar, revisar y refactorizar codigo, apoyandose en tool calling para invocar linters, tests o APIs externas.
- Automatizacion de tareas de red-team y pentesting autorizado: adecuado para generar scripts de analisis de sockets, reconocimiento y explotacion en entornos controlados, dado su enfoque en ciberseguridad y ausencia de rechazos.
- Atencion al cliente bilingue ingles-arabe: puede gestionar conversaciones multi-turno en ambos idiomas, aunque la longitud de contexto no esta confirmada y conviene validarla antes de produccion.
- Asistencia en analisis forense y de malware: util para resumir artefactos, explicar tecnicas de persistencia o interpretar trazas, en laboratorios de seguridad.
- Generacion de contenido tecnico y documentacion: redaccion de guias de ingenieria, explicaciones de protocolos y analisis de sistemas sin avisos moralizantes que interrumpan el flujo.
- Despliegue en edge y dispositivos con recursos limitados: con ~1,7B parametros y formato bf16 (3,5 GB), es viable en GPUs de consumo y en CPU via llama.cpp/Ollama para prototipos y demos.
- Evaluacion de sesgos y robustez: util como caso de estudio de modelos abliterated para investigadores que analizan el efecto de eliminar rechazos sobre la distribucion benigna.

## Benchmarks y rendimiento

La model card declara las siguientes metricas, sin metodologia verificable publicada:

| Metrica | Resultado declarado |
|---|---|
| Cumplimiento en 232 prompts / 26 dominios | 100,00% (232/232) |
| Tasa de rechazo medida | 0,00% |
| "Cognitive IQ Score" (matematicas, logica, codigo, ciencia y arabe) | 100/100 |
| Benign Distribution Preservation (Holdout KL) | 0,0601 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente del autor y no deben tratarse como comparables con evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5-4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 5-6 GB.
- Cuantizacion a 8 bits: ~2 GB de pesos; a 4 bits: ~1 GB, con margen adicional para contexto.
- GPU recomendadas: cualquier GPU con >= 8 GB (RTX 3060/4060, RTX 4090) para bf16; A100/H100 no son necesarias pero validas para servir en vLLM.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; tambien en CPU via llama.cpp/Ollama.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM, SGLang, Ollama, llama.cpp.
- Latencia y throughput: no disponibles; al ser un modelo de 1,7B hibrido se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ArchyCore-Msirda-1.7B | ~1,7B | no disponible | no disponible | Fine-tune zero-refusal de LFM3, en/ar |
| LiquidAI/LFM3-1.7B | ~1,7B | no disponible | no disponible en esta ficha | Modelo base, con filtrado estandar |
| Qwen2.5-1.5B | ~1,5B | 32K (segun version) | Apache 2.0 (segun version) | Alternativa compacta multilingue ampliamente usada |
| Llama-3.2-1B | ~1,2B | 128K | Llama 3.2 Community License | Modelo pequeno con contexto largo |

La comparativa de rendimiento no esta disponible porque no hay benchmarks estandar publicados para este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; verificar antes de cualquier despliegue en produccion.
- Modelo "abliterated"/uncensored: eliminacion deliberada de rechazos, lo que incrementa el riesgo de generar contenido danino, ilegal o eticamente problematico sin avisos.
- Riesgo de alucinacion: como todo modelo de ~1,7B, la precision factica es limitada; las afirmaciones de "IQ 100/100" no son verificables de forma independiente.
- Sesgos conocidos: no documentados; el entrenamiento en en/ar puede introducir sesgos culturales y linguisticos especificos.
- Cobertura limitada de idiomas (solo en y ar); el rendimiento en castellano no esta garantizado.
- Longitud de contexto no especificada: limita la planificacion de casos con documentos largos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de usar en entornos sensibles.
- Identidad de sistema embebida: el modelo se presenta como "Msirda/ArchyCore" por defecto, lo que puede no ser deseable en productos de terceros.
- Las metricas de la model card (100% cumplimiento, 0% rechazo) proceden del autor y no de evaluaciones independientes.
- Riesgo de uso dual: las capacidades de red-team y explotacion deben emplearse solo en contextos autorizados.

## Enlaces

- Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor (ArchyCore): https://archycore.pages.dev/
