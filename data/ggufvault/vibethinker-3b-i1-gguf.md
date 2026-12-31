# ggufvault/VibeThinker-3B-i1-GGUF

## Resumen

VibeThinker-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.085.938.688 parametros (aproximadamente 3,09B) orientado a generacion de texto, razonamiento matematico y generacion de codigo, con una ventana de contexto maxima de 131.072 tokens. Su arquitectura es Qwen2ForCausalLM y su linaje upstream se remonta a Qwen/Qwen2.5-Coder-3B.

La relevancia de esta ficha radica en que ofrece cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp mediante calibracion iMatrix, lo que permite ejecutar un modelo de 3B con contexto de 128K en hardware de consumo. El repositorio incluye la plantilla de chat ChatML con soporte de tool calling y function calling, y esta listo para su despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial, y esta etiquetado para ingles, matematicas, codigo, razonamiento, GPQA e instruction-following.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo Qwen2ForCausalLM, con 3.085.938.688 parametros totales y una ventana de contexto de 131.072 tokens. El linaje declarado es WeiboAI/VibeThinker-3B, que a su vez deriva de Qwen/Qwen2.5-Coder-3B. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en la informacion disponible.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando un perfil de calibracion denominado GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, lo que equivale a aproximadamente 20.480 tokens de calibracion. Se aplica proteccion de tensores de salida y embedding en Q8_0 (`sota_protect`, corpus de referencia `bartowski_v6`). La plantilla de chat ChatML esta embebida en el tokenizer del GGUF y es compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico y resolucion de problemas tipo CoT (el modelo esta etiquetado con `math` y `gpqa`).
- Generacion y asistencia de codigo (etiqueta `code`, linaje Qwen2.5-Coder-3B).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` y `<tool_response>` en XML, con firmas de funciones en `<tools>`.
- Soporte de agentes y razonamiento multi-paso (etiqueta `reasoning`).
- Instruction-following y conversacion multi-turno.
- Capacidades multilingues: limitadas a ingles segun los metadatos (`language: en`).
- No se declara soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo local en IDE: el modelo puede generar y completar codigo en ingles con un contexto de 131.072 tokens, lo que permite incluir varios ficheros del proyecto en el prompt sin truncar. Su linaje Qwen2.5-Coder-3B y su tamano de 3B lo hacen adecuado para ejecutarse en portatiles con GPU de consumo.
- Razonamiento matematico asistido: gracias a su entrenamiento orientado a CoT y a las etiquetas `math` y `gsm8k` en la calibracion, puede resolver problemas paso a paso en entornos educativos o de analisis financiero sencillo.
- Agente con tool calling en pipelines internos: la plantilla ChatML con bloques `<tool_call>` y `<tool_response>` permite integrar el modelo como planificador que invoca APIs (busqueda, calculo, consulta de bases de datos) en flujos automatizados.
- Atencion al cliente automatizada en ingles: con 128K de contexto puede mantener conversaciones multi-turno largas y recordar el historial completo de la sesion, desplegado via Ollama o llama.cpp en servidores modestos.
- Generacion de documentacion tecnica y resumenes de codigo: el modelo puede procesar repositorios completos dentro de su ventana de contexto y producir resumenes o explicaciones en ingles.
- Prototipado rapido en LM Studio o Jan: al ser un GGUF con plantilla embebida, un desarrollador puede cargarlo en su estacion de trabajo sin infraestructura adicional para experimentar con prompts de razonamiento o codigo.
- Evaluacion de cuantizaciones IQ en entornos de investigacion: el repositorio sirve como referencia para medir el impacto de IQ3_M, IQ4_XS e IQ4_NL frente a los K-quants estandar en tareas de math y code.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas en la model card. Como referencia orientativa basada en el tamano del repositorio (5,3 GB) y en cuantizaciones de 3B, las variantes IQ4 rondarian los 2 GB y las IQ3 menos de 2 GB, pero estos valores no estan confirmados en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el modelo esta disenado para llama.cpp, Ollama y LM Studio, lo que sugiere ejecucion en hardware de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). Compatible con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/VibeThinker-3B-i1-GGUF | 3,09B | 131.072 | MIT | GGUF (IQ*) | Cuantizacion iMatrix; base WeiboAI/VibeThinker-3B |
| WeiboAI/VibeThinker-3B | 3,09B | no disponible | MIT | no disponible | Modelo base sin cuantizar |
| Qwen/Qwen2.5-Coder-3B | 3B | no disponible | no disponible | safetensors | Linaje upstream declarado |
| ggufvault/VibeThinker-3B-GGUF | 3,09B | 131.072 | MIT | GGUF (K-quants) | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan en la model card.
- Cuantizacion: las variantes IQ3_M e IQ4_XS introducen perdida de precision frente a los pesos originales; no se publican metricas de degradacion.
- Contexto: aunque se declara 131.072 tokens, no se especifica si el modelo mantiene calidad en todo el rango o solo en ventanas menores.
- Licencia MIT: permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base y del linaje Qwen2.5-Coder-3B.
- Produccion: al ser una cuantizacion de terceros (ggufvault), no hay garantia de soporte ni de paridad exacta con el modelo base; se recomienda validar en el caso de uso concreto.
- Capacidades multimodales: no disponibles (sin vision ni audio).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
