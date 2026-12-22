# ggufvault/Foundation-Sec-8B-GGUF

## Resumen

Foundation-Sec-8B-GGUF es la version cuantizada en formato GGUF del modelo Foundation-Sec-8B, desarrollado por fdtn-ai y distribuido en este repositorio por ggufvault. Se trata de un modelo de lenguaje especializado en ciberseguridad, afinado a partir de Llama 3.1 8B, con 8.031 millones de parametros y una ventana de contexto de 131.072 tokens. El problema que resuelve es la necesidad de un LLM de tamano medio con conocimiento especifico de dominios de seguridad (CTI, analisis de amenazas, respuesta a incidentes) que pueda ejecutarse en hardware local.

Esta ficha cubre la variante GGUF, que permite desplegar el modelo con llama.cpp, Ollama, LM Studio y otros runtimes compatibles sin necesidad de GPU de datacenter. El repositorio ofrece cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), desde 8,54 GB hasta 5,36 GB, lo que facilita su uso en estaciones de trabajo con GPU de consumo. Es relevante ahora porque permite a equipos de seguridad y desarrolladores integrar un modelo especializado en ciberseguridad en entornos aislados, con licencia Apache 2.0 y sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.031.309.888 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM de Meta, heredada de Llama 3.1 8B, es decir, un transformer decoder-only con atencion causal estandar. El modelo base fdtn-ai/Foundation-Sec-8B fue afinado por fdtn-ai para tareas de ciberseguridad; la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el afinado.

La cuantizacion de este repositorio se realizo con llama.cpp mediante conversion K-Quant estatica. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar precision en chat multi-turno, tool calling, razonamiento matematico y codigo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con enfasis en dominios de ciberseguridad (CTI, analisis de amenazas, respuesta a incidentes).
- Razonamiento y respuesta a preguntas tecnicas de seguridad, segun los benchmarks CTI-MCQA y CTI-RCM del modelo base.
- Generacion y comprension de codigo, reforzada por la inclusion de instrucciones de codigo Python en el corpus de calibracion.
- Razonamiento matematico basico (gsm8k presente en el corpus de calibracion).
- Soporte de conversaciones multi-turno con contexto largo gracias a la ventana de 131.072 tokens.
- Compatibilidad con tool calling y function calling segun el formato de chat de Llama 3.1 (no se detalla en la model card, pero el corpus de calibracion incluye tool calling).
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No se mencionan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Analisis de inteligencia de amenazas (CTI): el modelo puede resumir y clasificar informes de amenazas, indicadores de compromiso y tecnicas MITRE ATT&CK, aprovechando su afinado especifico en ciberseguridad y su ventana de 128K tokens para procesar documentos extensos.
- Triaje de alertas SOC: integrado en un pipeline local con Ollama o llama.cpp, el modelo puede clasificar alertas y generar resumenes en lenguaje natural para analistas, sin enviar datos sensibles a la nube.
- Asistente de respuesta a incidentes: con contexto largo puede mantener conversaciones multi-turno sobre un incidente concreto, incorporando logs y artefactos, y sugerir pasos de contencion y erradicacion.
- Generacion de reglas y scripts de seguridad: soporta generacion de codigo (Python, reglas de deteccion, consultas) gracias al entrenamiento en codigo y al corpus de calibracion con instrucciones Python.
- Documentacion y formacion en seguridad: puede redactar explicaciones tecnicas, guias y material formativo en ingles para equipos de seguridad, con despliegue en estaciones de trabajo sin GPU dedicada (Q4_K_M, ~6,6 GB de RAM/VRAM).
- Evaluacion de vulnerabilidades asistida: el modelo puede ayudar a interpretar informes de escaneo y priorizar hallazgos, ejecutandose en entornos aislados (air-gapped) donde no se permite acceso a APIs externas.
- Chatbot interno de consultas de seguridad: desplegado con Open WebUI o LM Studio, ofrece un asistente de consulta para desarrolladores y equipos de operaciones sobre politicas y procedimientos de seguridad.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantizacion, copiados de la model card de fdtn-ai/Foundation-Sec-8B:

| Benchmark | Foundation-sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---|---|---|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible. La model card indica que Q8_0 es practicamente indistinguible de BF16 y que Q6_K y Q5_K_M conservan alta calidad en razonamiento y codigo, pero sin cifras medidas.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 ~10,4 GB; Q6_K ~8,4 GB; Q5_K_M ~7,4 GB; Q4_K_M ~6,6 GB (minimos indicados por el autor).
- GPU recomendadas: no se especifican modelos concretos en la informacion. Por tamano, Q4_K_M y Q5_K_M caben en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); Q8_0 requiere al menos 12 GB de VRAM o descarga parcial a CPU.
- Cabe en GPU de consumo: si, con Q4_K_M, Q5_K_M y Q6_K en GPUs de 8-12 GB; Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI. Compatible con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio completo ocupa 26,9 GB, pero solo es necesario descargar el archivo de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B (GGUF) | 8,03 B | 131.072 | Apache 2.0 | Ciberseguridad, base Llama 3.1 8B | GGUF en HF (este repo) |
| Llama 3.1 8B | 8,03 B | 131.072 | Llama 3.1 Community License | Uso general | Pesos originales y multiples GGUF |
| Llama 3.1 70B | 70 B | 131.072 | Llama 3.1 Community License | Uso general | Pesos originales y GGUF |

En los benchmarks de ciberseguridad disponibles, Foundation-Sec-8B supera a Llama 3.1 8B en CTI-MCQA (67,39 frente a 64,14) y CTI-RCM (75,26 frente a 66,43), y se acerca a Llama 3.1 70B en CTI-MCQA (68,23) y lo supera en CTI-RCM (72,66), con un coste de inferencia mucho menor. La licencia Apache 2.0 de Foundation-Sec-8B es mas permisiva que la licencia comunitaria de Llama 3.1. No se dispone de comparativas con otros modelos especializados en seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado y documentado solo en ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los LLM, especialmente critico en dominios de seguridad donde una recomendacion incorrecta puede tener consecuencias operativas.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Llama 3.1 8B hereda los sesgos del modelo base.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; las versiones Q4_K_M y Q5_K_M pueden degradar ligeramente el rendimiento, aunque el autor no aporta mediciones.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y el linaje Llama 3.1 pueden implicar obligaciones adicionales de atribucion segun la licencia de Llama 3.1; conviene revisar la model card del modelo base antes de uso comercial.
- No se documentan capacidades de tool calling, agentes o modo thinking de forma explicita en la model card; su soporte depende del formato de chat de Llama 3.1 y debe validarse en produccion.
- El repositorio tiene 948 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros (ggufvault), no oficial de fdtn-ai.
- No se especifican requisitos de hardware recomendados ni datos de latencia/throughput; las estimaciones de VRAM son minimos del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Linaje Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variantes iQuant (repositorio separado): https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF/resolve/main/Foundation-Sec-8B-Q4_K_M.gguf
