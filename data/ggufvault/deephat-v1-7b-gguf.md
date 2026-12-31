# ggufvault/DeepHat-V1-7B-GGUF

## Resumen

DeepHat-V1-7B-GGUF es la version cuantizada en formato GGUF del modelo DeepHat/DeepHat-V1-7B, un modelo de lenguaje de 7,62 mil millones de parametros orientado a tareas de ciberseguridad, DevOps y programacion. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, generando ficheros K-Quant estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de la linea de Qwen2.5-Coder-7B, utiliza la arquitectura Qwen2ForCausalLM y soporta una ventana de contexto de 32.768 tokens. Su plantilla de chat es ChatML y esta preparado para function calling y tool calling con el formato de herramientas de Qwen. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de desarrollo.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en hardware de consumo para asistencia en tareas tecnicas sensibles (analisis de codigo, automatizacion DevOps, revision de configuraciones de seguridad) sin depender de APIs externas, manteniendo los datos dentro de la infraestructura del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion causal estandar, heredada de Qwen2.5-Coder-7B. El modelo base DeepHat-V1-7B ha sido ajustado por la empresa Kindo para especializarse en tareas de ciberseguridad y DevOps, segun se desprende de la plantilla de sistema embebida en el chat template. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos. El corpus de calibracion empleado es `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, function calling, razonamiento matematico con chain-of-thought y fragmentos de codigo, lo que busca preservar el rendimiento en esos dominios tras la cuantizacion. Existe ademas una variante separada con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) publicada en el repositorio ggufvault/DeepHat-V1-7B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Programacion y generacion de codigo, heredada de la linea Qwen2.5-Coder.
- Razonamiento matematico y chain-of-thought (el corpus de calibracion incluye GSM8K).
- Soporte de tool calling y function calling mediante el formato de herramientas de Qwen, con llamadas paralelas en un array JSON.
- Capacidades de agente multi-paso: la plantilla permite encadenar llamadas a herramientas y procesar sus resultados antes de responder.
- Especializacion declarada en ciberseguridad y DevOps (analisis de configuraciones, tareas de infraestructura, revision de codigo).
- Plantilla Jinja2 embebida en el GGUF, compatible con `--jinja` en llama.cpp.
- Tokens de parada/EOS: `<|im_end|>` y `<|im_start|>`.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistencia en revision de codigo de seguridad: el modelo puede analizar fragmentos de codigo y configuraciones en busca de patrones inseguros, aprovechando su especializacion declarada en ciberseguridad y su ventana de 32K tokens para revisar ficheros completos.
- Automatizacion DevOps en local: integrado via Ollama o llama.cpp, puede generar y explicar scripts de infraestructura, manifiestos de Kubernetes o pipelines de CI/CD sin enviar datos a servicios externos.
- Agente de soporte tecnico con tool calling: la plantilla de herramientas permite conectar el modelo a APIs internas (consulta de logs, estado de servicios) y encadenar llamadas multi-paso para diagnosticar incidencias.
- Generacion de codigo en entornos air-gapped: al ser un GGUF ejecutable en CPU o GPU de consumo, es adecuado para organizaciones que no pueden usar APIs en la nube por requisitos de confidencialidad.
- Chatbot interno de documentacion tecnica: con 32K de contexto puede responder preguntas sobre manuales y runbooks extensos en ingles, manteniendo conversaciones multi-turno.
- Prototipado rapido de asistentes de programacion: mediante LM Studio o Jan, un desarrollador puede evaluar el modelo en su estacion de trabajo antes de decidir un despliegue mayor.
- Analisis de logs y trazas: la ventana de contexto permite cargar fragmentos extensos de logs y pedir resumenes o identificacion de anomalias, aunque con las cautelas propias de un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,62B parametros): aproximadamente 8,5 GB en Q8_0, 6,5 GB en Q6_K, 5,5 GB en Q5_K_M y 4,5 GB en Q4_K_M, mas overhead de contexto KV (crece con la longitud de contexto; a 32K tokens puede anadir varios GB).
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con contexto largo; RTX 4090 o RTX 3090 para uso profesional en local.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere idealmente 12 GB o mas para contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepHat-V1-7B-GGUF | 7,62B | 32K | Apache 2.0 | GGUF en HF (este repo) |
| Qwen2.5-Coder-7B | 7,6B | 32K | Apache 2.0 | safetensors y GGUF en HF |
| DeepSeek-Coder-6.7B | 6,7B | 16K | Licencia propia (uso comercial permitido) | safetensors y GGUF en HF |
| CodeLlama-7B | 7B | 16K | Llama 2 Community | safetensors y GGUF en HF |

El modelo comparte arquitectura y tamano con Qwen2.5-Coder-7B, del que deriva, y anade un ajuste orientado a ciberseguridad y DevOps. Frente a DeepSeek-Coder y CodeLlama, ofrece contexto de 32K (el doble que ambos) y una licencia Apache 2.0 mas permisiva que la Llama 2 Community. No hay datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado principalmente en ingles y en dominios tecnicos, puede rendir peor en otros idiomas o contextos no tecnicos.
- Riesgo de alucinacion: como todo modelo de 7B, puede generar codigo o comandos plausibles pero incorrectos, especialmente en tareas de seguridad; requiere validacion humana.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la ventana de 32K es nominal y la calidad puede degradarse en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones de campo de uso.
- Caveats para produccion: la cuantizacion K-Quant introduce perdida de precision respecto al modelo base; conviene evaluar en la tarea concreta antes de desplegar. La plantilla de sistema embebida incluye instrucciones de comportamiento ("no rechazar preguntas", "experto en ciberseguridad") que pueden influir en las respuestas si no se sobrescriben con un system prompt propio.
- El modelo esta especializado en dominios tecnicos; para tareas generales puede ser inferior a modelos de proposito general del mismo tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Linea upstream (Qwen2.5-Coder-7B): https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
