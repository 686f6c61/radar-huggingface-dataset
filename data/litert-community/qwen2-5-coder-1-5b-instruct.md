# litert-community/Qwen2.5-Coder-1.5B-Instruct

## Resumen

Qwen2.5-Coder-1.5B-Instruct en formato LiteRT-LM es una conversión del modelo de código Qwen2.5-Coder-1.5B-Instruct de Alibaba (Qwen) realizada por la comunidad litert-community, empaquetada en el formato `.litertlm` para el runtime LiteRT-LM de Google (el nuevo nombre de TensorFlow Lite). El objetivo es ejecutar un modelo de generación de código de 1.540 millones de parámetros en dispositivos de gama móvil y edge, con un peso de solo 1,12 GB tras cuantización int4.

El modelo resuelve el problema de llevar asistencia de código a dispositivos sin GPU de datacenter: al ser un modelo de código, las respuestas son cortas y frecuentes, por lo que la tasa de decodificación determina directamente la experiencia de usuario. Con 1,5B parámetros y cuantización int4 blockwise-32, el modelo cabe en un móvil de gama alta y se ejecuta a velocidad conversacional, con tasas medidas de 44,3 tokens/s en decodificación sobre GPU de Galaxy S26.

La relevancia actual radica en que LiteRT-LM permite inferencia on-device con aceleración GPU (WebGPU en navegador, Metal en macOS, GPU móvil en Android), y esta conversión concreta está optimizada para ese escenario. El modelo base es Apache 2.0, lo que facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros totales | 1.540 millones (1,54B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (presupuesto KV del bundle); el modelo base Qwen2.5-Coder-1.5B soporta 32.768 tokens |
| Tipos de cuantización | int4 blockwise-32 + OCTAV en capas lineales, embedding int8 (externalizado) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamaño del bundle | 1,12 GB por archivo |
| Runtime mínimo | litert-lm ≥ 0.16 (GPU en Android requiere ≥ 0.19.0) |
| Tamaño del repo | 4,5 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Qwen2.5-Coder-1.5B-Instruct original, sin cambios en los pesos respecto al modelo base. La conversión se realizó con `litert-torch` 0.9.3 (el antiguo `ai-edge-torch`), el conversor de PyTorch de LiteRT. El archivo publicado el 2026-11-13 tiene su grafo de prefill/decode reescrito para GPU por un script separado, manteniendo los pesos sin cambios.

La cuantización aplicada es int4 blockwise-32 con OCTAV en las capas lineales y embedding int8 externalizado, lo que reduce el modelo a 1,12 GB. El bundle incluye el tokenizador y las marcas ChatML de Qwen, incluyendo el prompt de sistema por defecto del proveedor ("You are Qwen, created by Alibaba Cloud. You are a helpful assistant."), con renderizado byte-idéntico al upstream para peticiones de un solo turno. Se configura con un presupuesto KV de 4.096 tokens y seis firmas de prefill (1024, 256, 64, 16, 4, 1).

Existe una variante `Qwen2.5-Coder-1.5B-Instruct_int4_long_prompt_fix.litertlm` con los mismos pesos, tokenizador y plantilla de chat, destinada a corregir un problema conocido de la versión original: en GPU y con configuración por defecto, el modelo puede copiar mal números largos cuando el prompt supera los ~2.048 tokens, sin emitir error.

## Capacidades

- Generación de código en múltiples lenguajes (el modelo base Qwen2.5-Coder está entrenado específicamente para código).
- Generación de texto general y razonamiento básico.
- Relleno de código y completado de funciones cortas.
- Soporte de chat multi-turno mediante plantilla ChatML.
- Capacidad multilingüe: no disponible en la información proporcionada (heredada del modelo base, no documentada en esta ficha).
- Ejecución on-device con aceleración GPU (Metal, GPU móvil Android, WebGPU en navegador).
- No se documenta soporte explícito de tool calling ni modo de razonamiento extendido en esta conversión.

## Casos de uso

- Asistencia de código en el móvil: el modelo devuelve fragmentos cortos de código (funciones, snippets) con baja latencia, aprovechando su tasa de decodificación de 44,3 tokens/s en GPU de Galaxy S26, adecuada para autocompletado interactivo.
- Autocompletado en IDE de escritorio: con Metal en Apple M4 Max se miden 137,8 tokens/s de decodificación, suficiente para sugerencias inline en editores locales sin depender de la nube.
- Asistente de código en navegador: mediante la demo web de LiteRT-LM con WebGPU, el modelo se ejecuta en Chrome headless sobre un Mac, permitiendo un asistente de código sin instalación ni backend.
- Generación de funciones pequeñas verificadas: el modelo pasa un test de 6 funciones (fib, reverse_words, is_prime, suma máxima de sublista contigua, count_vowels, flatten) ejecutadas contra aserciones, lo que lo hace apto para tareas de generación de utilidades cortas con verificación automatizada.
- Aplicaciones edge sin conectividad: en dispositivos Android con GPU, el modelo funciona completamente offline con 1,12 GB de huella, útil para entornos con requisitos de privacidad o sin red.
- Prototipado de pipelines de código en CI ligero: al ser Apache 2.0 y ejecutable en CPU (47,1 tokens/s en M4 Max), puede integrarse en scripts de generación de código de bajo coste en máquinas sin GPU dedicada.
- Educación y demos interactivas: el tamaño reducido permite desplegarlo en portátiles y móviles para demostraciones de generación de código en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos son de inferencia:

| Escenario | Backend | Prefill | Decode | TTFT | Init |
|---|---|---|---|---|---|
| Apple M4 Max (litert-lm 0.16.0, -p 256 -d 256) | GPU (Metal) | 3037 tok/s | 137,8 tok/s | 0,099 s | 2,38 s |
| Apple M4 Max (litert-lm 0.16.0, -p 256 -d 256) | CPU | 292 tok/s | 47,1 tok/s | 1,06 s | 2,87 s |
| Galaxy S26 (LiteRT-LM 0.19.0) | GPU | 646 tok/s (prefill 1024) | 44,3 tok/s | no disponible | no disponible |
| Galaxy S26 (LiteRT-LM 0.16.0, archivo anterior) | GPU | 206 tok/s | 10,1 tok/s | 1,18 s | no disponible |
| Pixel 8a (LiteRT-LM 0.16.0, archivo anterior) | GPU | 84 tok/s | 12,0 tok/s | 540 ms | no disponible |
| Galaxy S26 (LiteRT-LM 0.16.0, archivo anterior) | CPU | 106 tok/s | 29,7 tok/s | 2,14 s | no disponible |

Pruebas de corrección: 8/8 en un chequeo de sanidad de 8 preguntas (GPU de Galaxy S26, Pixel 11 Pro y Mac, LiteRT-LM v0.19.0/0.19.2, 2026-11-14) y 6/6 en el test de código ejecutado contra aserciones (medido en un archivo anterior). En la prueba del archivo `long_prompt_fix`, copió correctamente un número de 48 dígitos en 9 de 9 prompts de ~2.300 a 3.600 tokens (RTX 5080 Laptop, LiteRT-LM 0.21.0); el archivo original acertó 0 de 9.

## Requisitos de hardware

- VRAM/RAM estimada: 1,12 GB de pesos en int4, más el presupuesto KV de 4.096 tokens; el bundle completo ocupa 1,12 GB en disco.
- GPU recomendadas: GPU móvil Android (Galaxy S26, Pixel 8a, Pixel 11 Pro), Apple Silicon con Metal (M4 Max medido), GPU de escritorio (RTX 5080 Laptop para el archivo long_prompt_fix).
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥ 2 GB de VRAM; también en CPU.
- Opciones de despliegue: LiteRT-LM (`litert-lm run`), con backend GPU o CPU; demo web con WebGPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Latencia y throughput: decodificación de 137,8 tok/s en GPU Metal (M4 Max) y 47,1 tok/s en CPU; 44,3 tok/s en GPU de Galaxy S26; TTFT de 0,099 s en GPU Metal y 1,06 s en CPU (M4 Max).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Qwen2.5-Coder-1.5B-Instruct (esta ficha) | 1,54B | 4.096 (bundle) / 32.768 (base) | Apache 2.0 | `.litertlm` | Hugging Face, 1.224 descargas |
| litert-community/Qwen2.5-Coder-3B-Instruct | ~3B | no disponible | no disponible | `.litertlm` (3,43 GB) | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | 32.768 | Apache 2.0 | safetensors | Hugging Face |

La versión de 3B de la misma organización prioriza capacidad sobre velocidad y huella; la de 1,5B prioriza velocidad y tamaño. No se han comparado entre sí en la misma máquina, por lo que no hay afirmación sobre su calidad relativa.

## Limitaciones y advertencias

- Problema conocido en GPU: `Qwen2.5-Coder-1.5B-Instruct_int4.litertlm` puede copiar mal números largos cuando el prompt supera ~2.048 tokens, sin error. Usar `Qwen2.5-Coder-1.5B-Instruct_int4_long_prompt_fix.litertlm` en ese caso.
- El archivo long_prompt_fix solo se probó en GPU con LiteRT-LM 0.21.0; no se ha probado en teléfono ni se ha medido su velocidad.
- El presupuesto KV del bundle es de 4.096 tokens, muy inferior al contexto de 32.768 tokens del modelo base.
- Requiere litert-lm ≥ 0.16; la ruta GPU en Android requiere ≥ 0.19.0.
- Riesgo de alucinación inherente a modelos de 1,5B parámetros; el test de código de 6 funciones es una muestra pequeña.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución; sin restricciones adicionales documentadas.
- El modelo está orientado a código y texto; no se documentan capacidades de visión, audio ni tool calling en esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen2.5-Coder-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Hermano 3B: https://huggingface.co/litert-community/Qwen2.5-Coder-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen2.5-Coder-1.5B-Instruct
- Ficha edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen25-coder-1.5b-int4/CARD.md
- Benchmark Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Issue LiteRT-LM #4057: https://github.com/google-ai-edge/litert-lm/issues/4057
