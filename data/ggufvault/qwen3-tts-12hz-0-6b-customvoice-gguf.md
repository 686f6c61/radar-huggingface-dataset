# ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen (Alibaba), preparada por ggufvault mediante llama.cpp. El modelo original resuelve la generacion de voz personalizada (custom voice) a partir de texto, y esta variante GGUF lo habilita para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran tamano.

La arquitectura es `Qwen3TTSForConditionalGeneration`, con un total de 906M de parametros segun la model card del cuantizador (los metadatos del Hub reportan 602.341.376 parametros de pesos completos). Se distribuye en cuatro cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con un tamano de archivo entre 0,45 GB y 0,65 GB, lo que permite ejecutarlo en equipos con apenas 1,1-1,2 GB de RAM o VRAM. Su relevancia ahora radica en que democratiza un TTS multilingue de 8 idiomas (chino, ingles, japones, coreano, aleman, frances, ruso y portugues) bajo licencia Apache 2.0, integrable en pipelines locales de audio.

Nota importante: aunque el pipeline del Hub figura como `text-generation` y los tags incluyen `tts`, `audio` y `qwen3_tts`, el modelo base es un modelo de texto-a-voz, no un LLM generador de texto general. Esta ficha refleja ambas dimensiones y advierte de la ambiguedad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 906M (model card del cuantizador); 602.341.376 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, de arquitectura `Qwen3TTSForConditionalGeneration` (identificador `qwen3_tts`), orientado a sintesis de voz personalizada. La nomenclatura "12Hz" hace referencia a la tasa de cuadros del tokenizador/decodificador de audio del modelo base, aunque los detalles exactos del codec y del entrenamiento no se detallan en la informacion proporcionada. El cuantizador indica 906M de parametros totales, mientras que los metadatos del Hub reportan 602.341.376 parametros de pesos completos; la discrepancia no se explica en la documentacion disponible.

El proceso de cuantizacion emplea K-Quant estaticas de llama.cpp con un corpus de calibracion denominado "bartowski_v6 - GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Resulta llamativo que el corpus de calibracion sea de texto general (chat, tool calling, matematicas y codigo) en lugar de audio, lo que sugiere un proceso generico de calibracion y no especifico para TTS; esto puede afectar a la fidelidad de la voz frente a los pesos originales. No se documenta si el modelo base utilizo RLHF, DPO ni detalles del conjunto de entrenamiento.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) con voces personalizadas, segun el nombre y los tags del modelo base.
- Soporte multilingue en 8 idiomas: chino, ingles, japones, coreano, aleman, frances, ruso y portugues.
- Prompt format ChatML con tokens especiales `<|im_start|>` y `<|im_end|>`.
- Soporte de tool calling / function calling en el prompt format (bloque `<tools>` y `<tool_call>`), heredado del formato ChatML generico.
- Compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Parametros de generacion por defecto: temperature=0.9, top_p=1.0, top_k=50, repetition_penalty=1.05.
- Capacidades de agentes y razonamiento multi-paso: no disponible para un modelo de TTS; el formato ChatML generico las permite en teoria, pero no se documenta su uso real en este modelo.

## Casos de uso

- Narracion local offline: generar audiolibros o locuciones en 8 idiomas ejecutando el GGUF Q4_K_M en un portatil sin GPU, con un consumo de ~1,1 GB de RAM y sin dependencia de la nube.
- Asistentes de voz integrados en aplicaciones de escritorio: al ser compatible con Ollama y LM Studio, se puede conectar a interfaces conversacionales locales para leer respuestas en voz alta.
- Prototipado de interfaces accesibles: convertir notificaciones y texto de aplicaciones en audio para usuarios con discapacidad visual, con licencia Apache 2.0 que permite redistribucion.
- Docta/educacion multilingue: lectura de contenidos en chino, japones o portugues con voces personalizadas para plataformas de e-learning locales.
- Generacion de avisos y mensajes automatizados: integrar el modelo en scripts de llama.cpp para producir clips de audio de atencion al cliente o avisos de sistemas en tiempo real.
- Experimentacion en investigacion de TTS: evaluar cuantizaciones K-Quant frente al modelo base en BF16 para estudiar el impacto de la calibracion texto-generica en la fidelidad de voz.
- Demos locales en Open WebUI: usar el modelo como endpoint compatible con la interfaz para pruebas de voz sin salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas subjetivas de calidad de voz (MOS), de inteligibilidad ni comparativas frente al modelo base, tan solo describe el corpus de calibracion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q8_0 ~1,2 GB; Q6_K ~1,1 GB; Q5_K_M ~1,1 GB; Q4_K_M ~1,1 GB (según la tabla de la model card).
- GPU recomendadas: no se especifican; el tamano permite cualquier GPU consumer moderna (por ejemplo, RTX 3060 12 GB, RTX 4090) y, en la practica, incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual con mas de 2 GB de VRAM; tambien en CPU pura y Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama, LM Studio, Jan y Open WebUI; el repositorio de iQuants (IQ4_NL, IQ4_XS, IQ3_M) esta disponible por separado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF | 906M (model card) | no disponible | 8 (zh, en, ja, ko, de, fr, ru, pt) | Apache 2.0 | GGUF | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | no disponible (2.1 GB repo GGUF) | no disponible | 8 | Apache 2.0 | safetensors | Hugging Face |
| ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF | no disponible | no disponible | 8 | Apache 2.0 | GGUF (iQuants) | Hugging Face |

No se dispone de datos de rendimiento comparado entre cuantizaciones ni frente a otros modelos TTS (por ejemplo, XTTS, Bark, Piper), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Riesgo de degradacion de la calidad de voz tras la cuantizacion K-Quant, especialmente en Q4_K_M respecto a Q8_0; no se publican metricas subjetivas (MOS) que lo cuantifiquen.
- El corpus de calibracion es de texto general (chat, codigo, mates) y no especifico de audio, lo que puede introducir sesgos en la fidelizacion de la voz frente al modelo base.
- La etiqueta del Hub `text-generation` y los tags `tool calling`, `agents` y ChatML genericos corresponden a un patron de cuantizacion heredado y no describen necesariamente las capacidades reales de un modelo TTS; no se debe asumir que el modelo produce texto general.
- Contexto maximo no documentado; no se garantiza el soporte de entradas largas.
- Posible falsa expectativa: aunque se incluye una plantilla de tool calling, no hay evidencia de que el modelo base Qwen3-TTS ejecute function calling real.
- La discrepancia de parametros (906M frente a 602M en metadatos del Hub) no se aclara en la documentacion y conviene verificarla antes de dimensionar infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia del modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice por si impone restricciones adicionales.
- Se recomienda no confiar en la cuantizacion Q4_K_M para produccion de audio de alta fidelidad sin evaluación previa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
