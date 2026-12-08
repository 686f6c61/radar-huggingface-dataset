# Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU

## Resumen

YouxAI-Qwen3.5-2B-WebGPU es una exportación cuantizada del modelo base Qwen/Qwen3.5-2B, empaquetada específicamente para ejecutarse en el navegador mediante YouxAI WebGPU, un runtime de TypeScript y WGSL sin dependencias desarrollado por YouxAI Labs. El objetivo es permitir la inferencia local de un LLM de ~300 millones de parámetros dentro de una pestaña de Chrome o Edge, sin servidores ni backend, aprovechando la API WebGPU del navegador.

El modelo emplea cuantización GPTQ de 4 bits con grupos de 32 y escalas en f16, con la proyección `down_proj` de la FFN en int8. Una decisión técnica destacable es el recorte del vocabulario: de los 248.320 tokens originales de Qwen3.5 se conservan 140.189 (inglés, código y escritura latina), lo que reduce el tamaño del fichero de 1,21 GB a 1,09 GB y abarata la capa de salida. El repositorio incluye además un tokenizador compacto verificado byte a byte contra el tokenizador completo.

La relevancia de esta ficha radica en su enfoque: no es un modelo nuevo, sino un artefacto de despliegue orientado a inferencia client-side con decodificación especulativa opcional (mediante un drafter EAGL1 emparejado) y kernels híbridos que requieren subgrupos WebGPU de exactamente 32 lanes y `shader-f16`. Está pensado para demos, prototipos y aplicaciones que necesiten privacidad por diseño al no enviar datos a un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (base), con soporte de decodificación especulativa EAGL1 en el runtime |
| Parametros totales | 297.644.928 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso del runtime (máximo configurable vía `maxContext`) |
| Tipos de cuantizacion | GPTQ 4-bit, grupos de 32, escalas f16; `down_proj` de la FFN en int8; embedding y LM head en matriz atada 4-bit g32 |
| Idiomas soportados | no disponible (el vocabulario recortado cubre inglés, código y escritura latina) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1.086.869.400 bytes), más tokenizer.json, tokenizer.compact.json, vocab_keep.json, trim.json, config.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer denso de aproximadamente 300 millones de parámetros. Esta exportación no introduce ningún fine-tune ni LoRA: es el modelo base tal cual, cuantizado con GPTQ sobre un corpus de texto público amplio. La innovación no está en el entrenamiento sino en el empaquetado: cuantización GPTQ 4-bit g32, `down_proj` en int8, matriz de embedding y LM head atadas y almacenadas en 4-bit g32 (`embed.qweight` con forma `U32 [140189, 256]`), y un vocabulario reducido a 140.189 tokens.

El recorte de vocabulario se acompaña de un `tokenizer.compact.json` que conserva los tokens retenidos más los ancestros del árbol de merges BPE necesarios para reconstruirlos; según la model card, la verificación con `scripts/verify-compact-tokenizer.mjs` da 0 discrepancias y los 140.189 ids retenidos decodifican a los mismos bytes. El runtime YouxAI WebGPU implementa decodificación especulativa con un drafter EAGL1 separado (`qwen35-2b-w19a-bal-v8k.eagl1`) que permite acelerar la generación manteniendo la misma salida que la decodificación greedy (según el autor, SHA-256 idéntico en 12 de 12 pares). No se dispone de datos sobre número de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de prosa en inglés y escritura latina.
- Generación de código: en las pruebas del autor, una refactorización de código coincidió con la función original en 7 de 7 entradas.
- Extracción y generación de JSON estructurado: 4 de 4 personas extraídas correctamente en la prueba del autor.
- Razonamiento matemático básico: el autor indica que la generación matemática se detiene en el límite de 200 tokens en todos los motores probados.
- Decodificación especulativa opcional mediante drafter EAGL1 emparejado (K=2), con salida idéntica a greedy según el autor.
- Ejecución en navegador vía WebGPU con runtime TypeScript/WGSL de 249 KB y 0 B de WASM.
- Soporte de plantilla de chat (`chat_template.jinja`) para conversaciones multi-turno.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Demos interactivas en navegador: el modelo se carga con `loadDecoder` desde Hugging Face y genera en streaming dentro de una pestaña de Chrome o Edge, sin backend, lo que permite publicar demos estáticas en GitHub Pages.
- Aplicaciones con privacidad por diseño: al ejecutarse íntegramente en el cliente, los prompts y las respuestas no salen del dispositivo, adecuado para prototipos que manejen texto sensible.
- Extracción de datos estructurados en local: la prueba de extracción de JSON (4 de 4) sugiere su uso para convertir texto libre en JSON en herramientas de escritorio o extensiones de navegador.
- Asistencia de código ligera en el navegador: la refactorización de código validada en 7 de 7 entradas apunta a un uso como asistente de edición en entornos web (por ejemplo, un editor online con sugerencias locales).
- Generación de prosa y borradores en aplicaciones web: con ~57 tok/s en modo Turbo en el M1 del autor, es viable para autocompletado y redacción asistida en formularios o blogs.
- Evaluación de runtimes WebGPU: sirve como banco de pruebas para comparar YouxAI WebGPU frente a Transformers.js y WebLLM en el mismo hardware y los mismos prompts.
- Investigación sobre vocabularios recortados: el par `tokenizer.compact.json` y `vocab_keep.json` permite estudiar el impacto del recorte de vocabulario en velocidad y calidad de salida.

## Benchmarks y rendimiento

Datos del autor en un Apple M1 (macOS 27.0.1, Chrome 158.0.8127.108, con batería, sin Low Power Mode), cuatro prompts de demo, decodificación greedy, 3 rondas por motor, perfil de Chrome nuevo por ronda, pesos servidos en local:

| Motor | tok/s medios | vs Transformers.js | vs WebLLM | RAM pico de Chrome | Runtime JS + WASM |
|---|---:|---:|---:|---:|---:|
| YouxAI WebGPU plain (este repo) | 47,58 | 2,01x | 3,23x | 2,54 GB | 249 KB, 0 B WASM |
| YouxAI WebGPU Turbo (este repo + drafter EAGL1, K=2) | 80,73 | 3,40x | 5,47x | 2,54 GB | 249 KB, 0 B WASM |
| Transformers.js 4.3.2 (q4f16) | 23,72 | 1,00x | 1,61x | 5,59 GB | 27,6 MB |
| WebLLM 0.2.89 (q4f16_1) | 14,75 | 0,62x | 1,00x | 3,60 GB | 13,5 MB |

Turbo por prompt (tok/s): JSON 86,63; Math 95,32; Code 83,84; Prose 57,15. Comprobaciones de salida: JSON 4 de 4 exactos; refactorización de código 7 de 7 (Transformers.js 7/7, WebLLM 3/7); matemáticas se detiene en el límite de 200 tokens en todos los motores. El autor estima que un build con vocabulario completo decodificaría a ~42,8 tok/s (1,80x Transformers.js y 2,90x WebLLM) por aritmética de bytes, y reporta una ejecución anterior con vocabulario de 248K un 9,1% más lenta en plain y un 8,2% más lenta con drafter. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM: no se reporta VRAM de GPU; el autor mide el footprint del proceso de Chrome (2,54 GB en el M1 con este build). El fichero de pesos ocupa 1,09 GB.
- GPU compatibles: los kernels híbridos requieren subgrupos WebGPU de exactamente 32 lanes y `shader-f16`. Hoy esto significa Apple Silicon o NVIDIA en Chrome o Edge de escritorio.
- GPU no soportadas: Intel, AMD de 64 lanes, Safari e iOS no ejecutan el motor actualmente.
- Cabe en GPU de consumo: sí, en Apple Silicon y NVIDIA de escritorio compatibles con WebGPU; no se documenta soporte para otras.
- Despliegue: runtime YouxAI WebGPU (TypeScript + WGSL, 249 KB, sin WASM) cargado vía `loadDecoder`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 47,58 tok/s en plain y 80,73 tok/s en Turbo sobre Apple M1 con Chrome 158; por prompt en Turbo, entre 57,15 (prosa) y 95,32 tok/s (matemáticas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tok/s, M1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YouxAI-Qwen3.5-2B-WebGPU (este) | 297.644.928 | 4096 (configurable) | 47,58 plain / 80,73 Turbo | apache-2.0 | Hugging Face + runtime YouxAI WebGPU |
| Transformers.js 4.3.2 (q4f16) sobre Qwen3.5-2B | no disponible | no disponible | 23,72 | según el modelo base | npm, ecosistema Transformers.js |
| WebLLM 0.2.89 (q4f16_1) sobre Qwen3.5-2B | no disponible | no disponible | 14,75 | según el modelo base | npm, ecosistema WebLLM |

La comparación se limita a los tres motores medidos por el autor sobre el mismo modelo base; no se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado impide emitir 108.131 tokens; en los prompts de prueba la lista de 140K consume un 2,85% más de tokens que el vocabulario completo.
- El motor exige subgrupos WebGPU de exactamente 32 lanes y `shader-f16`; no funciona en Intel, AMD de 64 lanes, Safari ni iOS.
- Cada motor ejecuta su propio build de 4 bits, por lo que las salidas difieren entre motores; las comparaciones de velocidad no son estrictamente equivalentes en calidad.
- Los benchmarks provienen de un único Mac (M1), cuatro prompts y tres rondas; no son representativos de otros hardware ni de cargas reales.
- La memoria reportada es el footprint del proceso de Chrome, no memoria de GPU.
- No hay datos publicados sobre sesgos, tasas de alucinación ni rendimiento multilingüe más allá del vocabulario latino recortado.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-2B y del runtime YouxAI WebGPU (Apache-2.0 según el autor) para producción.
- El modelo es el base sin fine-tune; no se ha alineado específicamente para instrucciones ni seguridad en esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Drafter emparejado: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-Drafter-EAGL1
- Código del motor: https://github.com/Ar5en1c/youxai-webgpu
- Demo en vivo: https://ar5en1c.github.io/youxai-webgpu/demo/
- Receipts de benchmarks: https://ar5en1c.github.io/ai-receipts/
- Receipt wave0: https://github.com/Ar5en1c/youxai-webgpu/blob/main/demo/public/receipts/wave0-m1-engine-shootout-v140k-broad-w19abal.summary.json
- YouxAI: https://youxai.app
