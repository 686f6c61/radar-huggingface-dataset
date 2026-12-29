# litert-community/Qwen3-4B-Thinking-2507

## Resumen
Qwen3-4B-Thinking-2507 es un modelo de razonamiento denso de 4B de parámetros desarrollado por Qwen (Alibaba) y operado exclusivamente en modo "thinking": genera una cadena de razonamiento delimitada por etiquetas think antes de producir la respuesta. La versión publicada por litert-community en este repositorio es una conversión al formato LiteRT-LM (.litertlm) realizada por Google, pensada para inferencia on-device en Android, iPhone, Raspberry Pi y macOS mediante el runtime LiteRT-LM (sucesor de TensorFlow Lite).

El artefacto principal (`model.litertlm`, 2,48 GB) cuantiza los pesos a int4 en bloques de 128 con cuantización simétrica y recorte óptimo OCTAV; los embeddings se almacenan en INT8 como sección externalizada. La arquitectura subyacente es `Qwen3ForCausalLM` con 36 capas, y la cache KV soporta una longitud de contexto de 4096 tokens.

Resulta relevante porque demuestra que un modelo de razonamiento de 4B puede ejecutarse íntegramente en un móvil o en un Raspberry Pi con aceleración por GPU o CPU, con velocidades medidas de hasta 92,1 tok/s de decodificación en un Mac Studio M4 Max o 18,1 tok/s en la GPU de un Galaxy S26. La licencia Apache 2.0 facilita su uso comercial y su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`Qwen3ForCausalLM`, 36 capas) |
| Parametros totales | 4B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 (cache KV en el artefacto LiteRT-LM) |
| Tipos de cuantizacion | int4 block 128 simetrico con recorte optimo OCTAV; embeddings INT8; computo entero |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); archivo principal `model.litertlm` (2,48 GB) y `model_long_prompt_fix.litertlm` (2,48 GB) |

## Arquitectura y entrenamiento
El modelo base, Qwen3-4B-Thinking-2507, es un transformer causal denso de 4B parámetros con 36 capas, diseñado para operar únicamente en modo razonamiento (no alterna entre modo thinking y non-thinking). La conversión a LiteRT-LM mantiene la arquitectura Qwen3 y el convertidor existente de Qwen3 funcionó sin modificaciones estructurales. El artefacto aplica cuantización int4 en bloques de 128 con cuantización simétrica y el algoritmo OCTAV de recorte óptimo; los embeddings quedan externalizados en INT8 y la ejecución se realiza en aritmética entera.

El repositorio no documenta el proceso de entrenamiento del modelo base (datos, número de tokens, RLHF/DPO u otras fases de alineación): esa información no está disponible en los materiales proporcionados. La única innovación técnica específica de esta versión es la infraestructura de despliegue LiteRT-LM, que delega la totalidad de las 1707 operaciones del grafo en GPU para ejecución acelerada en dispositivos móviles. También se corrigió la plantilla de chat para que acepte contenido como cadena o como lista de partes tipadas, asegurando compatibilidad entre litert-lm 0.17.1 y 0.18.0.

## Capacidades
- Generación de texto con razonamiento encadenado obligatorio: el modelo emite siempre una cadena de razonamiento entre etiquetas think antes de la respuesta final.
- Razonamiento multi-paso complejo (matemáticas, lógica, problemas estructurados), aunque los benchmarks concretos no están disponibles en la información.
- Generación de código y respuesta a preguntas técnicas (capacidad heredada del Qwen3-4B-Thinking-2507 base).
- Ejecución on-device en Android, iPhone, Raspberry Pi y macOS mediante LiteRT-LM, con delegación total de operaciones a GPU o ejecución en CPU.
- Ejecución en navegador con WebGPU (demo pública de LiteRT-LM Web chat).
- Soporte para conversaciones multi-turno dentro de la ventana de contexto de 4096 tokens.
- No se documenta soporte para tool calling, agentes, visión, audio ni capacidades multimodales en esta ficha.

## Casos de uso
- Asistente de razonamiento en Android sin conexión: la versión para CPU o GPU móvil permite ejecutar un modelo de razonamiento de 4B en smartphones con 12 GB de RAM, con decodificación de 18,1 tok/s y prefill de 263 tok/s en un Galaxy S26, adecuado para chats offline.
- Aplicaciones de razonamiento matemático o lógico en el móvil: el modo thinking permite resolver problemas paso a paso sin recurrir a servidores, útil en apps educativas o de cálculo.
- Ejecución en Raspberry Pi para automatización local: con 1,4 tok/s de decodificación en un Pi 5 (4 hilos CPU) y TTFT de 29,40 s, encaja en casos de eficiencia por lotes no interactivos como clasificación, resúmenes o generación de informes programados.
- Prototipado en navegador: la demo Web chat con WebGPU permite probar el modelo sin instalación, útil para validar prompts y evaluar calidad de razonamiento antes de integrarlo en una aplicación.
- Desarrollo en macOS con GPU: en un Mac Studio M4 Max alcanza 92,1 tok/s y TTFT de 244 ms, lo que lo hace viable para herramientas de desarrollo, asistentes personales o pruebas locales de pipelines de decisión compleja.
- Inferencia privada con datos sensibles: al ejecutarse íntegramente en el dispositivo, permite razonar sobre datos médicos, financieros o personales sin enviarlos a una nube, cumpliendo requisitos de privacidad.
- Evaluación de pipelines de razonamiento en Android: la delegación total de las 1707 operaciones a la GPU permite validar arquitecturas de modelos thinking en producción móvil antes de invertir en modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Sí se registraron métricas medidas en dispositivo (edge-compat, qwen3-4b-thinking, 2026-10-05 y 2026-08-24):

| Dispositivo | Runtime | Modo | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | 18,1 tok/s | 263 tok/s | 3,95 s |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | 92,1 tok/s | 1100 tok/s | 244 ms |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | CPU | 7,3 tok/s | 56 tok/s | 18,95 s |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 11,2 tok/s | 129 tok/s | 1,65 s |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 1,4 tok/s | 9 tok/s | 29,40 s |

En la prueba funcional de prompt largo, `model_long_prompt_fix.litertlm` copió correctamente un número de 48 dígitos desde 9 prompts de 2.300 a 3.600 tokens (Mac Studio M4 Max, LiteRT-LM 0.21.0), frente a 0 aciertos de 9 con el archivo original.

## Requisitos de hardware
- Tamaño de los archivos: dos variantes `.litertlm` de 2,48 GB cada una.
- GPU móvil (smartphones con 12 GB): medido en Galaxy S26 con LiteRT-LM GPU (18,1 tok/s decode, 263 tok/s prefill, TTFT 3,95 s). También probado en iPhone con GPU (sin cifras publicadas).
- iPhone GPU y Android 12 GB: la model card indica `model.litertlm` para "CPU of a computer or a Raspberry Pi, or the GPU of an iPhone or of an Android phone with 12 GB of memory for chats up to 2,048 tokens".
- CPU móvil: Galaxy S26 CPU (7,3 tok/s decode, 56 tok/s prefill, TTFT 18,95 s).
- Raspberry Pi 5 CPU (4 hilos): 1,4 tok/s decode, 9 tok/s prefill, TTFT 29,40 s.
- Mac Studio M4 Max GPU: 92,1 tok/s decode, 1100 tok/s prefill, TTFT 244 ms.
- No se recomienda su uso en móviles de 8 GB: la propia model card documenta un fallo por falta de memoria en Pixel 8a (reboot del dispositivo), y con LiteRT-LM 0.19.0 el test se detuvo al quedarse sin memoria libre antes de la primera respuesta.
- Opciones de despliegue: runtime LiteRT-LM (Google), delegación a GPU o CPU, demo en navegador con WebGPU. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks con cifras medidas en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (LiteRT) | 4B denso | 4096 | Ver tabla de benchmarks en dispositivo | Apache 2.0 | Hugging Face (litert-community) |
| Qwen3-4B-Thinking-2507 base | 4B denso | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B (variante no thinking, litert-community) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face (revisión a45912eb) |

No se dispone de datos de modelos comparables alternativos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Problema conocido del archivo original: `model.litertlm` en GPU y con ajustes por defecto puede copiar mal números largos o entrar en repetición cuando el prompt (incluido el texto de sistema y turnos previos) supera ~2.048 tokens, sin error. Debe usarse `model_long_prompt_fix.litertlm` para prompts largos; sus pesos, tokenizador y plantilla de chat son idénticos.
- Riesgo de memoria en Android con 8 GB: probado en Pixel 8a con resultados negativos (OOM y reinicio). Los números de GPU se obtuvieron en un Galaxy S26 de 12 GB.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información de esta ficha, por lo que no se puede comparar su calidad frente a otros modelos con datos verificados.
- Lenguajes soportados: no disponibles en la información de esta ficha.
- El modelo es 100 % modo thinking: cada respuesta incluye una cadena de razonamiento entre etiquetas think, lo cual aumenta el coste de tokens y la latencia respecto a un modelo sin reasoning.
- Licencia Apache 2.0 permite uso comercial y redistribución; no se documentan restricciones adicionales.
- Para prompts largos o producción móvil se recomienda usar LiteRT-LM ≥ 0.21.0 y validar en el dispositivo objetivo; en litert-lm 0.18.0 la plantilla anterior fallaba por incompatibilidad de tipos y ya fue corregida.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3-4B-Thinking-2507
- Archivo principal: https://huggingface.co/litert-community/Qwen3-4B-Thinking-2507/blob/main/model.litertlm
- Archivo con corrección de prompt largo: https://huggingface.co/litert-community/Qwen3-4B-Thinking-2507/blob/main/model_long_prompt_fix.litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo Web chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/Qwen3-4B-Thinking-2507@main/model_long_prompt_fix.litertlm
- Ficha de mediciones en dispositivo (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking/CARD.md
- Ficha de mediciones de la variante dinámica: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking-dynamic-wi4b32-afp32/CARD.md
- Comparativa de runtimes Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
