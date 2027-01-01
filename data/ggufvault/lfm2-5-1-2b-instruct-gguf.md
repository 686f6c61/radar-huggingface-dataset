# ggufvault/LFM2.5-1.2B-Instruct-GGUF

## Resumen
LFM2.5-1.2B-Instruct es un modelo de lenguaje conversacional de 1,17 mil millones de parametros desarrollado por LiquidAI, disenado para despliegue en el borde (edge) y entornos de recursos limitados. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por ggufvault, que facilita su ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura Lfm2ForCausalLM y ofrece una ventana de contexto de 128.000 tokens, una cifra notable para su tamano. Soporta ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol) y esta orientado a generacion de texto conversacional, con soporte para tool calling y plantillas de chat compatibles con modo thinking.

Su relevancia actual radica en que combina un tamano muy reducido con capacidades avanzadas de instruccion y llamada a herramientas, superando en benchmarks publicados a modelos de tamano similar como Llama 3.2 1B Instruct o Gemma 3 1B IT, lo que lo convierte en una opcion practica para aplicaciones locales y de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quants); iQuants disponibles en repo separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado desde LiquidAI/LFM2.5-1.2B-Instruct) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Lfm2ForCausalLM, un transformer causal de 1,17B parametros. La model card de la version cuantizada no detalla la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo base LiquidAI/LFM2.5-1.2B-Instruct, no incluida en los datos proporcionados.

La cuantizacion GGUF se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion empleado por ggufvault es "bartowski_v6 / GGUFVault v6 Hybrid", una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico (gsm8k), codigo (python_code_instructions) y OpenHermes-2.5. La plantilla de chat es ChatML (estilo Qwen), lista para `--jinja` y con soporte de etiquetas think.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y resolucion de problemas matematicos basicos (evaluado en AIME25 y GSM8K en el calibrado).
- Generacion de codigo.
- Soporte de tool calling / function calling mediante formato `<tool_call>` y `<tools>`.
- Capacidades de instruccion evaluadas en IFEval, IFBench y Multi-IF.
- Soporte multilingue en ocho idiomas.
- Compatibilidad con modo thinking (etiquetas think) segun la plantilla de chat.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso
- Asistente local en escritorio: el modelo puede ejecutarse en Ollama o LM Studio para atencion conversacional con contexto largo (128K tokens), adecuado para usuarios que priorizan privacidad sin GPU dedicada.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno y llamadas a herramientas para consultar APIs o bases de datos mediante el formato tool calling.
- Generacion de codigo asistida en IDE: su cuantizacion Q4_K_M permite integrarlo en extensiones locales ligeras con latencia baja.
- Prototipado rapido de agentes: soporta multi-step reasoning y tool calling, ideal para pruebas de pipelines agenticos en entornos de desarrollo sin infraestructura cloud.
- Clasificacion y extraccion de informacion multilingue: con soporte para ocho idiomas, puede procesar documentos y extraer campos estructurados en espanol, arabe, chino, etc.
- Educacion y tutoria: responde preguntas y explica conceptos en modo thinking, con coste computacional minimo en portatiles.
- Investigacion de tecnicas de cuantizacion: los archivos GGUF publicados permiten comparar la degradacion de K-Quants frente a iQuants en tareas de chat y codigo.

## Benchmarks y rendimiento
Los siguientes datos corresponden al modelo base pre-cuantizacion, copiados de LiquidAI/LFM2.5-1.2B-Instruct.

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,3 GB para Q8_0, 1,0 GB para Q6_K, 0,9 GB para Q5_K_M y 0,8 GB para Q4_K_M (estimacion razonable para 1,17B parametros; el repo completo ocupa 3,9 GB).
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100. Funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o equivalente, y tambien en Apple Silicon y CPU modernas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave (IFEval) | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (GGUF) | 1,17B | 128K | 86,23 | other | Si (Q8_0 a Q4_K_M) |
| Qwen3-1.7B (instruct) | 1,7B | no disponible | 73,68 | no disponible | no disponible |
| Granite 4.0-1B | 1B | no disponible | 79,61 | no disponible | no disponible |
| Llama 3.2 1B Instruct | 1B | no disponible | 52,37 | no disponible | no disponible |
| Gemma 3 1B IT | 1B | no disponible | 63,25 | no disponible | no disponible |

En los benchmarks publicados, LFM2.5-1.2B-Instruct lidera en IFEval, Multi-IF y AIME25 frente a sus comparables de 1B-1,7B; Granite 4.0-1B lo supera ligeramente en BFCLv3 (52,43 frente a 49,12).

## Limitaciones y advertencias
- Riesgo de alucinacion inherente a modelos de 1,17B; su tamano limita el conocimiento factual frente a modelos mayores.
- La licencia es "other" y no se detallan en la informacion disponible las restricciones exactas para uso comercial; es imprescindible revisar la licencia del modelo base en LiquidAI antes de desplegar en produccion.
- El rendimiento en idiomas distintos del ingles puede degradarse; aunque se listan ocho idiomas, no hay evaluaciones multilingues especificas publicadas.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision adicional que puede afectar a tareas de razonamiento complejo o tool calling.
- La plantilla de chat y los delimitadores `<tool_call>` deben respetarse estrictamente para un funcionamiento correcto del tool calling.
- La cuantizacion y el formato GGUF son responsabilidad del tercero ggufvault; las incidencias de calidad deben contrastarse contra el modelo base original.
- No se documentan capacidades de vision ni audio; no debe esperarse multimodalidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Linea upstream (Base): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repo de iQuants alternativos: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
