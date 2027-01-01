# ggufvault/Qwen3-1.7B-Base-GGUF

## Resumen
`ggufvault/Qwen3-1.7B-Base-GGUF` es la distribucion en formato GGUF de los pesos de Qwen3-1.7B-Base, publicada por el usuario ggufvault el 23 de diciembre de 2026. Se trata de una cuantizacion estatica con quants K estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generada con llama.cpp para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de la familia Qwen3 con 1.720.574.976 parametros y una ventana de contexto maxima de 32.768 tokens. Su tamano permite ejecutarlo en GPU de consumo con VRAM modesta, lo que lo convierte en una opcion practica para prototipado rapido, despliegue en portatil y pruebas de pipelines RAG o de tool calling sin depender de servidores remotos.

La relevancia actual radica en que, con fecha de actualizacion de 29 de diciembre de 2026 y 2.211 descargas acumuladas, ofrece una conversión completa con plantilla Jinja de ChatML (etiquetas think preparadas) y corpos de calibracion multifuncion, algo que no todos los mirrors GGUF comunitarios documentan. La licencia Apache 2.0 facilita su uso comercial sin restricciones de atribucion adicionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 1.720.574.976 (1,72 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (edicion estatica K-quant) |
| Idiomas soportados | No disponibles en la ficha; la plantilla ChatML es inglesa y multilingue por defecto del modelo base Qwen3 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,9 GB); pesos base disponibles en safetensors en el repo original Qwen3-1.7B-Base |
| Metodo de cuantizacion | K-Quant estatico via llama.cpp |
| Corpus de calibracion | `bartowski_v6` (mezcla Chat + Tool + Code + CoT) |
| Plantilla de chat | ChatML Qwen (`--jinja` ready, 4.116 caracteres) |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Libreria | transformers |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de tipo Qwen3, con la implementacion `Qwen3ForCausalLM` y soporte de atencion completa hasta 32.768 tokens. No se trata de un modelo MoE, por lo que los 1,72 B de parametros se activan completos en cada forward pass. Los detalles internos (num layers, dimensiones, tipo de normalizacion, familia de activacion) no estan disponibles en la informacion proporcionada.

Los datos de entrenamiento del modelo Qwen3-1.7B-Base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la ficha. Si esta documentado el procedimiento de cuantizacion: los quants K estaticos se generaron con llama.cpp sobre el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, pensada para cubrir conversacion multi-turno, tool calling, razonamiento matematico y codigo. Existe un repo hermano con cuantizaciones iMatrix iQuant (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en `ggufvault/Qwen3-1.7B-Base-i1-GGUF`.

## Capacidades
- Generacion de texto autoregresiva en ingles y multilingue (segun el modelo base).
- Razonamiento de varios pasos y modo thinking encadenado, gestionado mediante las etiquetas think en la plantilla Jinja.
- Soporte de tool calling y function calling con el formato `<tools>`/`<tool_call>` documentado en la model card.
- Razonamiento matematico y resolucion de problemas (el calibrado incluye GSM8K).
- Generacion de codigo Python (el calibrado incluye Alpaca 18k de instrucciones Python).
- Multi-turno conversacional con hasta 32.768 tokens de contexto.
- Compatibilidad con servidores de inferencia locales que admiten Jinja (`--jinja` en llama.cpp) y con la API compatible de Ollama.
- Etiquetas think para separar contenido de razonamiento de la respuesta final, segun la plantilla embebida.
- No se documentan capacidades de vision, audio ni herramientas externas de ejecucion.

## Casos de uso
- Chat local en portatil para prototipado de asistentes: el modelo cabe en GPU consumer y ofrece 32.768 tokens de contexto, suficiente para conversaciones multi-turno densas sin recortar historial.
- Generacion de codigo en entornos de desarrollo sin conexion: con Q4_K_M ocupa poco espacio, se integra en LM Studio o Ollama, y produce snippets Python gracias al corpos de calibracion con instrucciones de codigo.
- RAG sobre documentacion interna: los 32K de ventana permiten insertar varios pasajes de contexto en el prompt sin reentrenamiento.
- Agente conversacional con tool calling: la plantilla Jinja define un protocolo XML para herramientas que puede ser explotado por frameworks tipo LangChain o LlamaIndex con `--jinja`.
- Clasificacion y extraccion de informacion: inferencia de bajo coste en servidores modestos, sin necesidad de GPU dedicada para la variante Q4_K_M.
- Evaluacion y comparacion de quants: al incluir cuatro niveles (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) del mismo modelo base, sirve para medir degradacion de calidad frente a compresion en benchmarks internos.
- Base para ajuste fino ligero (LoRA) tras descomprimir: el repo original Qwen3-1.7B-Base esta en safetensors y Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,9 GB para `Q8_0`, 1,6 GB para `Q6_K`, 1,4 GB para `Q5_K_M` y 1,1 GB para `Q4_K_M` (estimacion de orden de magnitud a partir de 1,72 B de parametros; no publicada por el autor).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM, incluidas RTX 3050 6 GB, RTX 3060 6 GB, RTX 4060 8 GB, GTX 1660 Super o incluso iGPU con memoria unificada. A100/H100 sobran pero son innecesarias.
- Cabe en GPU consumer: si, en todas las configuraciones con al menos 2 GB de VRAM libre para `Q4_K_M`. Tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas citadas en la model card). Compatible con transformers y endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Cuantizacion GGUF disponible |
|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-Base-GGUF | 1,72 B | 32.768 | Apache 2.0 | Si (K-quants estaticos) |
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72 B | 32.768 | Apache 2.0 | Si (iMatrix iQuants) |
| Qwen/Qwen3-1.8B (familia Qwen3) | ~1,8 B | 32.768 | Apache 2.0 | Si, circulan quants en GGUF de terceros |
| Llama 3.2 1B | 1,24 B | 128.000 | Llama 3.2 Community | Si, en GGUF |

Datos de rendimiento comparativo no disponibles.

## Limitaciones y advertencias
- Sesgos conocidos del modelo base no documentados en la ficha.
- Riesgo de alucinacion propio de modelos de 1,72 B: la capacidad de razonamiento es limitada frente a modelos de mayor tamano; conviene verificar salidas en entornos de produccion.
- El modelo es la version 'Base', no la 'Instruct/c Think' publica; la etiqueta 'conversational' aparece en los tags, pero el calibrado conversacional no modifica el comportamiento original del modelo base.
- La plantilla ChatML asume etiquetas think; no se garantiza que el modelo produzca razonamientos coherentes en todos los turnos.
- Soporte multilingue: la ficha no documenta los idiomas; el modelo base Qwen3 es mayoritariamente anglocentrico y multilingue de forma variable, lo que puede degradar la calidad en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original Qwen3 entra en su propia licencia (Apache 2.0 para Qwen3-1.7B-Base segun la informacion del repo); verificar condiciones del repo fuente.
- El repo ocupa 5,9 GB por incluir cuatro quants; no es necesario descargar todos.
- No se han publicado resultados de precision tras cuantizacion; asumir degradacion progresiva al bajar de Q6_K a Q4_K_M.

## Enlaces
- Repo Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Repo GGUF con iQuants: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
