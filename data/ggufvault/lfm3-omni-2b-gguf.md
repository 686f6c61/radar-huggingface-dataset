# ggufvault/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario ggufvault. Se trata de un modelo de ~2,17 mil millones de parametros con arquitectura `Lfm3OmniForConditionalGeneration` (familia lfm3_omni) que combina procesamiento de texto, vision y audio, incluyendo soporte para speech-to-speech, lo que lo orienta a despliegue en dispositivos de borde (edge).

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia actual radica en que permite ejecutar un modelo omni (texto + vision + audio) de tamano compacto en hardware de consumo, con una plantilla de chat ChatML compatible con modo thinking y tool calling.

El modelo base esta disponible en LiquidAI/LFM3-Omni-2B, y esta variante GGUF anade la infraestructura de cuantizacion y la plantilla Jinja2 embebida en el tokenizer para su uso directo en runtimes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (lfm3_omni) |
| Parametros totales | ~2,17B (1.728.801.600 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es `Lfm3OmniForConditionalGeneration`, una variante multimodal de la familia lfm3 de LiquidAI que integra entradas de texto, imagen, video y audio mediante tokens especiales (`<|vision_start|>`, `<|image|>`, `<|video|>`, `<|audio|>`, `<|audio_out|>`). El modelo base es LiquidAI/LFM3-Omni-2B, con ~2,17B de parametros y orientado a despliegue en edge.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion fue `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). La plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada del modelo base, con 13.512 caracteres y lista para `--jinja`. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo del `generation_config.json` son `temperature=0`, `top_k=1` y `repetition_penalty=1.0`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal: vision (imagenes y video) y audio, con soporte de speech-to-speech mediante tokens `<|audio|>` y `<|audio_out|>`.
- Tool calling / function calling mediante bloques `<tool_call>` en la plantilla ChatML.
- Modo thinking habilitable mediante la variable `enable_thinking` de la plantilla Jinja2 (etiquetas think).
- Soporte multilingue en 8 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Razonamiento y matematicas (el corpus de calibracion incluye GSM8K y CoT).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo soporta speech-to-speech y entrada/salida de audio, por lo que puede integrarse en aplicaciones de asistente local con latencia baja en hardware de consumo.
- Atencion al cliente automatizada con tool calling: la plantilla ChatML con bloques `<tool_call>` permite invocar APIs externas desde conversaciones multi-turno.
- Analisis de imagenes y video en local: la arquitectura omni acepta tokens de imagen y video, adecuada para tareas de descripcion, extraccion de informacion o moderacion visual sin enviar datos a la nube.
- Generacion de codigo asistida en entornos sin conexion: el modelo se calibro con instrucciones de Python y soporta tool calling, util en pipelines de CI/CD o IDEs locales.
- Traduccion y atencion multilingue: con 8 idiomas soportados, puede usarse en aplicaciones de soporte o contenido multilingue.
- Prototipado rapido de agentes multimodales: al ejecutarse en Ollama, llama.cpp o LM Studio, permite validar flujos de agente con vision y audio antes de escalar a modelos mayores.
- Educacion y tutoria con razonamiento matematico: el corpus de calibracion incluye GSM8K y CoT, adecuado para explicaciones paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 5,8 GB, por lo que cada cuantizacion individual sera menor (Q4_K_M tipicamente en torno a 1,3-1,5 GB para un modelo de ~2,17B, aunque no se confirma en la informacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita, aunque el tag `edge` y el tamano del modelo sugieren viabilidad en GPUs de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base es LiquidAI/LFM3-Omni-2B (~2,17B, multimodal, licencia other); no se dispone de datos de rendimiento ni de otros modelos de la misma categoria para comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- Licencia `other`: las condiciones exactas de uso comercial no se detallan en la informacion proporcionada; debe consultarse la licencia del modelo base LiquidAI/LFM3-Omni-2B antes de uso en produccion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a modelos de este tamano.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que limita la planificacion de casos de uso con documentos largos.
- La cuantizacion K-Quant introduce perdida de precision respecto al modelo base; el impacto exacto no esta cuantificado en la informacion.
- El modelo esta orientado a edge y tiene ~2,17B de parametros, por lo que su capacidad de razonamiento complejo sera inferior a modelos de mayor tamano.
- Los valores por defecto de muestreo (`temperature=0`, `top_k=1`) son deterministas; para generacion creativa habra que ajustarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Variantes iQuant: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
