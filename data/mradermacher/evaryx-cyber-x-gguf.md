# mradermacher/Evaryx-Cyber-X-GGUF

## Resumen
Evaryx-Cyber-X es un modelo de lenguaje especializado en ciberseguridad, desarrollado por EvaryxTechnologies y distribuido en formato GGUF por mradermacher. Con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), está orientado a tareas de investigación de vulnerabilidades, auditoría de código, programación segura, DevSecOps, CTF y análisis de amenazas. La model card indica que deriva de la familia Qwen2.5-Coder y que fue entrenado con Unsloth, lo que sugiere una base de código abierto ajustada para dominios de seguridad.

Esta ficha corresponde a la versión cuantizada en GGUF, que ofrece múltiples niveles de compresión (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) para facilitar el despliegue en hardware diverso, incluyendo GPUs de consumo. El modelo está licenciado bajo Apache 2.0 y soporta únicamente inglés según los metadatos. Su relevancia radica en cubrir un nicho técnico concreto —la seguridad informática— con un tamaño manejable para inferencia local y con cuantizaciones listas para usar en herramientas como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder, según tags) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La información disponible indica que Evaryx-Cyber-X se basa en Qwen2.5-Coder, una arquitectura transformer decoder-only de aproximadamente 7,6 mil millones de parámetros. El ajuste se realizó con Unsloth, una librería optimizada para fine-tuning eficiente en memoria. Los tags del repositorio señalan especialización en dominios de ciberseguridad: vulnerability-research, secure-coding, code-auditing, devsecops, ctf y threat-analysis.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización estática realizada por mradermacher (quantize_version 2, output_tensor_quantised 1). La model card no incluye información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades
- Generación de texto y código especializado en ciberseguridad.
- Investigación de vulnerabilidades y análisis de amenazas.
- Auditoría de código y revisión de seguridad (code-auditing).
- Programación segura (secure-coding) y prácticas DevSecOps.
- Resolución de retos CTF (Capture The Flag).
- Razonamiento sobre código y análisis técnico en inglés.
- Soporte conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso
- Auditoría de código en pipelines de CI/CD: el modelo puede analizar fragmentos de código en busca de patrones inseguros y sugerir correcciones, integrándose como paso de revisión automatizada antes del despliegue.
- Investigación de vulnerabilidades: útil para analizar informes, CVE y descripciones técnicas, ayudando a priorizar y comprender el impacto de fallos de seguridad.
- Formación en programación segura: puede generar explicaciones y ejemplos de código seguro para equipos de desarrollo que necesitan reforzar prácticas DevSecOps.
- Resolución de retos CTF: adecuado para asistir en la resolución de desafíos de captura de bandera, explicando técnicas y generando scripts de análisis.
- Análisis de amenazas: permite resumir y clasificar indicadores de compromiso o descripciones de ataques en inglés.
- Asistente local de seguridad: al estar disponible en GGUF con cuantizaciones desde 3,1 GB, puede desplegarse en estaciones de trabajo sin conexión a internet para consultas sensibles de seguridad.
- Generación de scripts de automatización defensiva: puede producir scripts de análisis o monitorización en entornos controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: Q2_K ~3,1 GB; Q4_K_M ~4,8 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB (tamaños de archivo, la VRAM real puede ser ligeramente superior por overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M, una GPU con 8 GB de VRAM (RTX 3060/4060) es suficiente; para Q8_0, se recomienda 10-12 GB (RTX 3080/4070); para f16, 16-24 GB (RTX 4090, A100).
- Cabe en GPU de consumo: sí, en la mayoría de configuraciones con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Evaryx-Cyber-X | ~7,6B | no disponible | Apache 2.0 | Ciberseguridad |
| Qwen2.5-Coder-7B | ~7,6B | no disponible | Apache 2.0 | Código general |
| Llama-3.1-8B | ~8B | no disponible | Llama 3.1 | Uso general |
| Mistral-7B | ~7B | no disponible | Apache 2.0 | Uso general |

Evaryx-Cyber-X se diferencia de Qwen2.5-Coder-7B por su ajuste específico en ciberseguridad, aunque comparte base arquitectónica y licencia. Frente a modelos generalistas como Llama-3.1-8B o Mistral-7B, ofrece especialización vertical a costa de un alcance más reducido de idiomas (solo inglés). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en inglés y en dominio de ciberseguridad, puede presentar sesgos hacia ese contexto.
- Riesgo de alucinación: como cualquier LLM, puede generar código o explicaciones incorrectas; en ciberseguridad esto es crítico y requiere validación humana.
- Limitaciones de contexto o idioma: solo soporta inglés según los metadatos; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y las condiciones de los datos de entrenamiento no documentadas.
- Caveats para producción: no hay benchmarks publicados que avalen su rendimiento; las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad (la model card marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para uso serio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/mradermacher/Evaryx-Cyber-X-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X
- Página de overview de cuantizaciones: https://hf.tst.eu/model#Evaryx-Cyber-X-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
