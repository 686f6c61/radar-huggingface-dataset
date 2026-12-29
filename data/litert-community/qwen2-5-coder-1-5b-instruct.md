# litert-community/Qwen2.5-Coder-1.5B-Instruct

## Resumen

Qwen2.5-Coder-1.5B-Instruct (LiteRT-LM) es la conversion del modelo de codigo Qwen2.5-Coder-1.5B-Instruct de Alibaba/Qwen al runtime on-device LiteRT-LM de Google, publicada por la organizacion litert-community. El objetivo no es mejorar al modelo original, sino empaquetarlo en un formato `.litertlm` cuantizado a int4 de 1,12 GB para que pueda ejecutarse en moviles Android, telefonos iPhone-equivalentes (Mac/GPU), PC con Windows y navegador via WebGPU, sin servidor ni GPU de datacenter.

El modelo base es un transformer causal de 1.54B parametros orientado a generacion de codigo y asistencia de programacion, con ventana de contexto de hasta 32.768 tokens en el original (aunque el paquete LiteRT-LM documenta un presupuesto de KV de 4.096 tokens y recomienda prompts por debajo de ~2.048 tokens en GPU salvo usar la variante `long_prompt_fix`). Su relevancia ahora es practica: un modelo de codigo de 1,12 GB que decodifica a 44,3 tokens/s en la GPU de un Galaxy S26 (LiteRT-LM v0.19.0) hace viable la asistencia de codigo embebida en editores moviles o herramientas de escritorio sin conexion.

La distribucion incluye dos ficheros con los mismos pesos: uno general y otro con el grafo de prefill/decode reescrito para evitar un fallo conocido de copia de numeros largos en prompts de mas de ~2.048 tokens en GPU. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.54B (modelo base); paquete cuantizado de 1,12 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el modelo base; el paquete LiteRT-LM documenta presupuesto de KV de 4.096 tokens y seis firmas de prefill (1024, 256, 64, ...); en GPU se recomienda usar `long_prompt_fix` por encima de ~2.048 tokens |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales, int8 en embeddings (externalizados) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-Coder es multilingue, pero la model card de esta conversion no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el repo pesa 4,5 GB por incluir varios ficheros |

## Arquitectura y entrenamiento

La conversion no introduce cambios arquitectonicos: parte del transformer causal de Qwen2.5-Coder-1.5B-Instruct y lo convierte con `litert-torch` 0.9.3 al grafo que consume LiteRT-LM. El fichero publicado el 2026-11-13 (19:40 UTC) tiene su grafo de prefill/decode reescrito por un script separado para GPU, manteniendo los pesos sin cambios. La cuantizacion aplicada es int4 blockwise de tamano 32 mas OCTAV en las capas lineales, con embeddings int8 externalizados, lo que lleva el peso total a 1,12 GB.

No se documenta en esta model card informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset) ni sobre fases de RLHF/DPO: esos datos pertenecen al modelo base Qwen2.5-Coder-1.5B-Instruct de Alibaba y no se reproducen aqui. La model card si documenta una innovacion relevante de empaquetado: el bundle incluye tokenizer y plantilla ChatML de Qwen con el system prompt por defecto del fabricante, con render byte-identico al upstream para peticiones de un solo turno. Tambien existe una variante `long_prompt_fix` con los mismos pesos pero grafo corregido para prompts largos en GPU.

## Capacidades

- Generacion de codigo en multiples lenguajes (la model card valida funciones en Python: `fib`, `reverse_words`, `is_prime`, suma maxima de sublista contigua, `count_vowels`, `flatten`).
- Generacion de texto general y respuestas de asistente (8/8 en el sanity check de conocimiento general).
- Instrucciones en un turno y conversacion multi-turno via plantilla ChatML con system prompt por defecto de Qwen.
- Ejecucion on-device en Android (GPU y CPU), Mac (GPU), Windows PC (GPU) y navegador via WebGPU en Chrome.
- Integracion como libreria en aplicaciones Android (`com.google.ai.edge.litert:litert`) y CLI `litert-lm`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en esta conversion.

## Casos de uso

- Asistencia de codigo en editor movil Android: el modelo cabe en 1,12 GB y decodifica a 44,3 tok/s en GPU de Galaxy S26, suficiente para autocompletar funciones cortas sin salida a red.
- Autocompletado offline en IDE de escritorio: con backend GPU en Windows o Mac, el tiempo de generacion de funciones de pocas lineas es interactivo y no requiere servidor.
- Generacion de snippets en herramientas de documentacion o notebooks: dado un prompt corto en ChatML, devuelve funciones Python listas para pegar, con validacion por ejecucion ya comprobada en 6/6 tareas.
- Demo web sin instalacion: la LiteRT-LM Web chat demo carga el fichero y lo ejecuta en Chrome con WebGPU, util para mostrar capacidades a distancia.
- Educacion en programacion: explicaciones y soluciones paso a paso en un dispositivo sin conexion, con prompt corto (menos de 2.048 tokens) para evitar el bug de copia de numeros.
- Prototipado de pipelines de codigo en movil: integracion en una app Android que transforme o genere texto de codigo dentro del flujo de trabajo del usuario.
- Pruebas comparativas de runtimes on-device: base para medir TTFT, prefill y decode entre Android, Mac y Windows con la misma familia de modelos.

## Benchmarks y rendimiento

| Prueba | Resultado | Plataforma / version |
|---|---|---|
| Sanity check de 8 preguntas | 8/8 | GPU Galaxy S26, Pixel 11 Pro (LiteRT-LM v0.19.0) y Mac (litert-lm 0.19.2), 2026-11-14 |
| Test de codigo (6 funciones ejecutadas contra asserts) | 6/6 | Fichero anterior; plataforma no especificada |
| Copia de numero de 48 digitos en 9 prompts (~2.300-3.600 tokens) | 9/9 con `long_prompt_fix`; 0/9 con el fichero antiguo | Windows PC con GeForce RTX 5080 Laptop, LiteRT-LM 0.21.0, 2026-12-23 |
| Decode GPU | 44,3 tok/s | Galaxy S26, LiteRT-LM v0.19.0, 2026-11-14 |
| Prefill GPU (1.024 tokens) | 646 tok/s | Galaxy S26, LiteRT-LM v0.19.0, 2026-11-14 |
| Decode GPU | 10,1 tok/s | Galaxy S26, LiteRT-LM 0.16.0, 2026-08-24 |
| Prefill GPU | 206 tok/s; TTFT 1,18 s | Galaxy S26, LiteRT-LM 0.16.0, 2026-08-24 |
| Decode CPU | 29,7 tok/s | Galaxy S26, LiteRT-LM 0.16.0, 2026-09-05 |
| Prefill CPU | 106 tok/s; TTFT 2,14 s | Galaxy S26, LiteRT-LM 0.16.0, 2026-09-05 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones de runtime (latencia y throughput), no de calidad. Los 1.243 ops del grafo aparecen delegadas en GPU en Galaxy S26 y Pixel 8a con LiteRT-LM 0.16.0.

## Requisitos de hardware

- VRAM/almacenamiento: 1,12 GB por fichero `.litertlm` (el repo completo ocupa 4,5 GB). No se documenta VRAM minima explicita; el modelo esta disenado para GPU de movil (Galaxy S26, Pixel 8a, Pixel 11 Pro), Mac y PC con GeForce RTX 5080 Laptop.
- GPU de consumo: cabe en hardware movil y en una RTX 5080 Laptop; no hay datos de RTX 4090 ni de GPUs de datacenter en la informacion disponible.
- Despliegue: runtime LiteRT-LM (`litert-lm run <fichero> --backend gpu`), libreria Android `com.google.ai.edge.litert:litert`, y navegador via WebGPU en la demo web de LiteRT-LM.
- Requisito de version: `Qwen2.5-Coder-1.5B-Instruct_int4.litertlm` exige litert-lm >= 0.16; en Android la ruta GPU necesita >= 0.19.0. La variante `long_prompt_fix` solo se probo en GPU con 0.21.0.
- Latencia y throughput: en Galaxy S26 GPU, 44,3 tok/s decode y 646 tok/s prefill (v0.19.0); en CPU, 29,7 tok/s decode. TTFT de 1,18 s en GPU y 2,14 s en CPU (v0.16.0). No se midio velocidad en telefono con `long_prompt_fix`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Qwen2.5-Coder-1.5B-Instruct (este) | 1.54B, 1,12 GB int4 | Hasta 4.096 tokens de KV en el paquete (32k en base) | `.litertlm`, on-device | Apache 2.0 | Hugging Face, 1.821 descargas |
| litert-community/Qwen2.5-Coder-3B-Instruct | ~3B, 3,43 GB | no disponible en la card | `.litertlm`, on-device | no disponible | Hugging Face; convertido por otro contribuidor |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1.54B | 32.768 tokens | safetensors (formato original; no listado en la card) | Apache 2.0 | Hugging Face |

La model card advierte que el 1.5B y el 3B de litert-community no se han comparado en la misma maquina, por lo que no emite juicio sobre calidad relativa. Escoger el 1.5B es optimizar velocidad y huella; el 3B, capacidad.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo base es de 1.5B y puede inventar APIs o argumentos; el test de codigo de esta conversion solo cubrio 6 funciones pequenas.
- Bug conocido de prompts largos: en GPU con `Qwen2.5-Coder-1.5B-Instruct_int4.litertlm`, prompts de mas de ~2.048 tokens (incluyendo system prompt y turnos previos) hacen que el modelo copie mal numeros largos sin dar error; usar `long_prompt_fix` en ese caso. No se probo en telefono ni se midio velocidad.
- Discrepancia de contexto: el paquete usa un presupuesto de KV de 4.096 tokens y firmas de prefill de 1024 y 256, muy por debajo de los 32.768 del base; prompts largos escaparan del diseno.
- Dependencia de version: la ruta GPU en Android requiere litert-lm >= 0.19.0; versiones antiguas (como 0.16.0) presentan throughput sensiblemente menor (10,1 tok/s frente a 44,3 tok/s).
- Licencia: Apache 2.0 heredada, uso comercial permitido; no se documentan restricciones adicionales.
- Idiomas: la card no los enumera; no asumir multilingue sin verificar en el base.
- Sesgos: no disponibles en la informacion proporcionada.
- `litert-torch` (antiguo `ai-edge-torch`) es el conversor; una conversion PyTorch sin modificar con `litert_torch.convert` coincidio con el original a 4e-7 en un Galaxy S26, pero esto mide fidelidad numerica, no calidad de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Qwen2.5-Coder-1.5B-Instruct
- Fichero `int4`: https://huggingface.co/litert-community/Qwen2.5-Coder-1.5B-Instruct/blob/main/Qwen2.5-Coder-1.5B-Instruct_int4.litertlm
- Fichero `long_prompt_fix`: https://huggingface.co/litert-community/Qwen2.5-Coder-1.5B-Instruct/blob/main/Qwen2.5-Coder-1.5B-Instruct_int4_long_prompt_fix.litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Hermano 3B en litert-community: https://huggingface.co/litert-community/Qwen2.5-Coder-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen2.5-Coder-1.5B-Instruct
- Resultados de compatibilidad edge: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen25-coder-1.5b-int4/CARD.md
- Mediciones de conversor litert-torch: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
