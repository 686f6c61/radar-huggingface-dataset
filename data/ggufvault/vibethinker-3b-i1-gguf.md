# ggufvault/VibeThinker-3B-i1-GGUF

## Resumen

VibeThinker-3B-i1-GGUF es una version cuantizada en formato GGUF del modelo VibeThinker-3B, desarrollado por WeiboAI y distribuida por el usuario ggufvault. El modelo base es un transformer de 3,09 mil millones de parametros con arquitectura Qwen2ForCausalLM, orientado a tareas de razonamiento matematico, generacion de codigo e instrucciones conversacionales. Esta cuantizacion concreta emplea el metodo i1-GGUF basado en matrices de importancia (imatrix) y ofrece los perfiles IQ4_NL, IQ4_XS e IQ3_M.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 3B con ventana de contexto de 128K tokens en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, sin necesidad de GPU de centro de datos. El modelo hereda el linaje de Qwen2.5-Coder-3B y la plantilla de chat ChatML, con soporte de tool calling mediante etiquetas XML.

La cuantizacion se realiza con proteccion de tensores de embedding y salida en Q8_0, usando un corpus de calibracion hibrido que combina chat multi-turno, llamadas a funciones, cadenas de razonamiento matematico y fragmentos de codigo. El repositorio acumula 3.794 descargas desde su creacion el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only denso de 3,09B parametros. El linaje declarado parte de Qwen/Qwen2.5-Coder-3B como modelo ascendente y WeiboAI/VibeThinker-3B como modelo base inmediato, lo que indica un ajuste posterior orientado a razonamiento matematico, codigo y seguimiento de instrucciones.

Esta version concreta no reentrena el modelo: aplica cuantizacion GGUF con llama.cpp usando matrices de importancia (imatrix). El corpus de calibracion es GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros de calibracion de 40 chunks de 512 tokens (aproximadamente 20.480 tokens). El perfil de quantizacion es sota_protect con proteccion Q8_0 en tensores de embedding y salida. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico, con senal de calibracion especifica sobre el conjunto GSM8K.
- Generacion de codigo, heredada del linaje Qwen2.5-Coder-3B.
- Soporte de tool calling y function calling mediante etiquetas `<tool_call>` y `<tools>` en el prompt.
- Seguimiento de instrucciones multi-turno con ventana de contexto de 128K tokens.
- Capacidades de razonamiento evaluadas segun la etiqueta gpqa del repositorio.
- Ejecucion local en runtimes compatibles con GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- **Asistente de codigo en local:** el modelo puede generar y completar fragmentos de codigo en entornos sin conexion gracias a su linaje Coder y a la cuantizacion IQ4, que reduce el peso a unos pocos GB para portatiles con GPU consumer.
- **Tutor de matematicas o resolucion de problemas:** su calibracion incluye el conjunto GSM8K y la etiqueta math, lo que lo hace adecuado para aplicaciones educativas que requieren cadenas de razonamiento en ingles.
- **Agentes con tool calling en entornos de escritorio:** la plantilla ChatML embebida en el GGUF soporta function calling mediante `<tool_call>`, permitiendo integrarlo en asistentes locales con acceso a herramientas (busqueda, calculadora, ficheros).
- **Procesamiento de documentos largos:** los 128K tokens de contexto permiten resumir o extraer informacion de contratos, informes o repositorios de codigo extensos sin truncar.
- **Chatbots de atencion al cliente en ingles:** el modelo gestiona conversaciones multi-turno con contexto largo y puede desplegarse en Ollama o LM Studio para prototipos y demos internas.
- **Pipelines de generacion de codigo en CI:** puede integrarse via llama.cpp o servidores compatibles con la API de OpenAI para completar tests, documentacion o fragmentos de codigo en pipelines automatizados.
- **Investigacion en eficiencia de inferencia:** las tres variantes IQ permiten comparar precision y tamano en modelos de 3B con contexto largo, util para estudios de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente indica que el modelo tiene etiquetas asociadas a gpqa, math y code, y que la calibracion incluye GSM8K, pero no se aportan puntuaciones numericas para MMLU, HumanEval, GSM8K ni ninguna otra metrica.

## Requisitos de hardware

- **VRAM estimada para inferencia:** segun el perfil elegido, IQ3_M ocupa aproximadamente 1,3-1,6 GB, IQ4_XS alrededor de 1,6-1,8 GB e IQ4_NL en torno a 1,8-2,0 GB, mas el espacio para la KV cache. Con 128K de contexto la KV cache puede requerir varios GB adicionales, por lo que el total puede superar los 4-6 GB.
- **GPU recomendadas:** cualquier GPU con al menos 4-6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores. Para contexto completo de 128K se recomienda RTX 4090 o una GPU con 24 GB de VRAM.
- **Cabe en GPU consumer:** si, en GPU de 6 GB o mas usando IQ3_M o IQ4_XS con contexto moderado.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio tambien es compatible con transformers al declarar library_name: transformers.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-i1-GGUF | 3,09B | 128K | MIT | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantizacion imatrix de VibeThinker-3B |
| WeiboAI/VibeThinker-3B (base) | 3,09B | 128K | no disponible en esta ficha | no disponible | Modelo sin cuantizar de origen |
| ggufvault/VibeThinker-3B-GGUF | 3,09B | 128K | MIT | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | Variante con quantizaciones K estaticas |
| Qwen/Qwen2.5-Coder-3B | ~3B | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo ascendente declarado en el linaje |

## Limitaciones y advertencias

- **Solo ingles:** el campo language del repositorio indica unicamente en; no hay evidencia de capacidad multilingue.
- **Riesgo de alucinacion:** como cualquier modelo de 3B, puede generar contenido plausible pero incorrecto, especialmente en tareas facticas o de codigo complejo.
- **Dependencia del modelo base:** el rendimiento real depende de las caracteristicas de entrenamiento de WeiboAI/VibeThinker-3B, cuyos detalles no aparecen en esta ficha.
- **Cuantizacion IQ:** las variantes IQ3_M e IQ4_XS sacrifican precision frente al modelo original; para tareas sensibles se recomienda validar frente a los K-quants de ggufvault/VibeThinker-3B-GGUF.
- **Contexto largo y VRAM:** aunque la ventana es de 128K tokens, llenarla exige memoria adicional de KV cache que puede no caber en GPU consumer.
- **Licencia MIT:** permite uso comercial sin casi restricciones, pero conviene revisar las condiciones del modelo base WeiboAI/VibeThinker-3B y del linaje Qwen2.5-Coder-3B por si impusieran requisitos propios.
- **Tool calling experimental:** la plantilla ChatML con `<tool_call>` requiere que el cliente parsee correctamente las etiquetas; no todos los runtimes lo soportan de serie.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Variante con K-quants: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Linaje Qwen2.5-Coder-3B: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
