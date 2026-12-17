# ggufvault/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario ggufvault. El modelo original, desarrollado por Liquid AI, es un modelo "omni" de aproximadamente 2.170 millones de parametros que combina procesamiento de texto, vision, audio y speech-to-speech, disenado para despliegue en el edge. Esta version GGUF permite ejecutar el modelo localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

La relevancia de esta publicacion radica en que acerca un modelo multimodal de tamano compacto (2B) a entornos de consumo, con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el peso del repositorio a 5,8 GB en total. El modelo soporta ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano) y utiliza una plantilla de chat ChatML compatible con modo thinking y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (lfm3_omni) |
| Parametros totales | 2,17B (1.728.801.600 segun metadatos del Hub; 2,17B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Lfm3OmniForConditionalGeneration` (identificador `lfm3_omni`), un modelo multimodal de tipo omni que, segun las etiquetas del repositorio, integra audio, vision y speech-to-speech ademas de generacion de texto. La plantilla de chat Jinja2 embebida en el GGUF incluye tokens especiales para imagen (`<|image|>`), video (`<|video|>`), audio de entrada (`<|audio|>`) y audio de salida (`<|audio_out|>`), lo que confirma soporte nativo de modalidades multiples en el pipeline de conversacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp, usando un corpus de calibracion denominado `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y chain-of-thought) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento multimodal: entrada de imagen, video y audio segun los tokens especiales de la plantilla.
- Speech-to-speech: la plantilla contempla audio de salida (`<|audio_out|>`), lo que indica capacidad de respuesta en audio.
- Modo thinking opcional (`enable_thinking` en la plantilla Jinja2) con etiquetas think.
- Soporte de tool calling / function calling mediante bloque `<tool_call>` con argumentos en JSON.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Orientado a despliegue en edge por su tamano compacto (2B).

## Casos de uso

- Asistente de voz local en edge: el modelo puede gestionar entrada de audio y generar salida de audio (`<|audio_out|>`) en un dispositivo con recursos limitados, usando la cuantizacion Q4_K_M para minimizar huella de memoria.
- Atencion al cliente multilingue: con soporte para ocho idiomas y conversacion multi-turno, puede atender consultas en ingles, arabe, chino, frances, aleman, italiano, japones y coreano desde un mismo despliegue.
- Agente con function calling en local: la plantilla ChatML incluye bloque `<tool_call>` con JSON, lo que permite integrar el modelo en flujos de agentes que invocan herramientas (APIs, busquedas, calculadoras) sin depender de la nube.
- Analisis de imagenes en escritorio: mediante los tokens `<|image|>` y `<|vision_start|>`, el modelo puede describir o razonar sobre imagenes en aplicaciones de escritorio con llama.cpp o LM Studio.
- Procesamiento de video corto: la plantilla contempla `<|video|>`, habilitando tareas de resumen o descripcion de clips en entornos locales.
- Prototipado de asistentes con razonamiento explicito: el modo thinking (`enable_thinking`) permite activar cadenas de razonamiento en tareas de matematicas o logica, util para experimentacion en investigacion.
- Despliegue en Ollama / Open WebUI: al estar en formato GGUF con plantilla Jinja2 embebida, se puede servir como backend conversacional en infraestructura propia sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa segun cuantizacion y 2,17B de parametros): Q8_0 en torno a 2,3-2,5 GB; Q6_K en torno a 1,8-2,0 GB; Q5_K_M en torno a 1,6-1,8 GB; Q4_K_M en torno a 1,3-1,5 GB. Estas cifras son estimaciones basadas en el tamano de parametros y no aparecen en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, asi que tambien en A100/H100 si se requiere mayor throughput.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explicitamente en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (este) | 2,17B | no disponible | texto, vision, audio, speech-to-speech | other | GGUF en HF (llama.cpp, Ollama, LM Studio) |
| LiquidAI/LFM3-Omni-2B (base) | 2,17B | no disponible | texto, vision, audio, speech-to-speech | other | pesos originales en HF |
| ggufvault/LFM3-Omni-2B-i1-GGUF | 2,17B | no disponible | texto, vision, audio, speech-to-speech | other | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La licencia es `other`: no se especifican en la informacion disponible los terminos exactos para uso comercial; es necesario consultar la licencia del modelo base LiquidAI/LFM3-Omni-2B antes de desplegarlo en produccion.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas concretas no esta cuantificado.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- El proceso de cuantizacion introduce perdida de precision respecto al modelo base; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas sensibles (matematicas, codigo, razonamiento).
- El modelo esta orientado a edge y a un tamano de 2B: es previsible una capacidad de razonamiento y conocimiento inferior a modelos de mayor escala, aunque no hay datos publicados que lo confirmen.
- La plantilla ChatML usa etiquetas think para el modo razonamiento; los consumidores deben respetar el formato para evitar salidas mal formadas.
- El repositorio tiene 609 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas de fidelidad o hallucination rate.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
