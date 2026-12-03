# CodeImageGen/Pictor-27B

## Resumen

Pictor-27B es un modelo de generacion de imagenes basado en codigo: en lugar de producir pixeles directamente, escribe programas JavaScript que, al renderizarse en un navegador headless (Chrome), generan la imagen solicitada. Lo desarrolla CodeImageGen como un fine-tune de Qwen/Qwen3.8-27B, entrenado primero con SFT sobre programas de un modelo profesor y despues con GRPO usando una recompensa que combina la calidad del programa y la de la imagen resultante (IPR, image+program reward).

El modelo resuelve un problema concreto: la generacion de imagenes mediante codigo determinista y editable, un paradigma alternativo a los modelos de difusion. Con 26.895.998.464 parametros (aproximadamente 27B) y pesos en fp16 fusionados, hereda la arquitectura del transformer de Qwen3.8-27B y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial.

Es relevante ahora porque formaliza el enfoque code-based image generation con un benchmark y una recompensa mejorada (paper arXiv:2612.02434), y porque publica variantes de ablacion y modelos menores (Pictor-9B) que permiten reproducir y comparar el metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B, tag `qwen3_5_text`) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` opcional) |

## Arquitectura y entrenamiento

Pictor-27B parte del transformer de Qwen3.8-27B. El entrenamiento se realizo en dos fases: una SFT sobre programas JavaScript de un modelo profesor (dataset Pictor-SFT-35k) y despues un refinamiento con GRPO hasta el paso 250, empleando la recompensa IPR que evalua conjuntamente el programa generado y la imagen renderizada. Los pesos finales se publican en fp16 y fusionados.

Como innovacion tecnica destacable, el modelo incluye un cabezal MTP (`model-mtp.safetensors`) para decodificacion especulativa, opcional en inferencia. El pipeline de evaluacion renderiza el programa JavaScript en Chrome headless, de modo que la salida del modelo es codigo determinista y potencialmente editable, no una matriz de pixeles.

## Capacidades

- Generacion de codigo JavaScript que dibuja imagenes a partir de una descripcion textual.
- Generacion de imagenes mediante renderizado del programa en Chrome headless.
- Razonamiento composicional sobre escenas descritas en el prompt (objetos, atributos, relaciones), segun el objetivo del benchmark GenEval2.
- Conversacional y de generacion de texto, al heredar el modelo base Qwen3.8-27B.
- Decodificacion especulativa opcional mediante el cabezal MTP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones programaticas: el modelo escribe un programa JavaScript que, renderizado en Chrome headless, produce la imagen; util para generar graficos vectoriales o basados en canvas de forma reproducible.
- Prototipado de assets web: generar codigo de dibujo (canvas/SVG via JS) que se integra directamente en una aplicacion web sin depender de un servicio de difusion.
- Edicion y ajuste fino de imagenes: al ser la salida codigo, se puede modificar el programa (colores, posiciones, formas) y re-renderizar sin regenerar desde cero.
- Investigacion en generacion de imagenes: las variantes de ablacion (IR, PR, avgR) y el dataset Pictor-SFT-35k permiten reproducir experimentos sobre recompensas en RL.
- Evaluacion comparativa de paradigmas: usar Pictor-27B frente a modelos de difusion para estudiar determinismo, editabilidad y control composicional en GenEval2.
- Generacion de diagramas y esquemas simples: prompts descriptivos que se traducen a programas de dibujo para documentacion tecnica.
- Despliegue con decodificacion especulativa: en entornos de baja latencia, activar el cabezal MTP para acelerar la generacion de programas largos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Pictor-27B |
|---|---|---|
| GenEval2 | GM | 49.5 |
| GenEval2 | AM | 77.4 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en GenEval2 frente a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 54 GB solo para pesos (27B x 2 bytes), mas overhead de activaciones y cache KV.
- GPU recomendadas para fp16: A100 80 GB, H100 80 GB o multi-GPU (por ejemplo, 2 x RTX 4090 de 24 GB con reparto de capas).
- Cabe en GPU consumer: no en una sola GPU de 24 GB en fp16; requeriria cuantizacion, cuyos formatos no se documentan en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion disponible. El flujo oficial usa `python -m grpo.t2i.eval.generate_one` con renderizado en Chrome headless.
- Latencia y throughput: no disponibles. La latencia efectiva incluye el tiempo de generacion de codigo mas el renderizado en Chrome headless.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Notas |
|---|---|---|---|---|
| Pictor-27B | ~27B | Generacion de imagenes via codigo JS + render | Apache-2.0 | GM 49.5 / AM 77.4 en GenEval2 |
| Pictor-9B | no disponible | Generacion de imagenes via codigo | no disponible | Version menor del mismo metodo |
| Pictor-27B-SFT | ~27B | Solo SFT (sin GRPO) | Apache-2.0 | Ablacion del entrenamiento |
| Modelos de difusion (text-to-image) | variable | Generacion directa de pixeles | variable | No se dispone de datos comparativos en la informacion |

No se dispone de comparativas numericas con modelos de difusion ni con otros modelos de generacion de imagenes por codigo en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de la imagen depende del renderizado en Chrome headless y de la correccion del programa JavaScript generado; errores de codigo pueden producir imagenes vacias o incorrectas.
- Riesgo de alucinacion en el codigo: el modelo puede generar APIs o construcciones invalidas.
- No se documentan sesgos conocidos ni cobertura idiomatica; los idiomas soportados figuran como no disponibles.
- Longitud de contexto no disponible, lo que impide garantizar prompts largos o conversaciones extensas.
- No se confirma soporte de tool calling ni de modo agente.
- El codigo del pipeline (renderer y entorno) figura como "coming soon", lo que limita la reproducibilidad inmediata.
- Licencia Apache-2.0 permite uso comercial, pero al ser una version modificada de Qwen3.8-27B conviene revisar las condiciones del modelo base.
- La cuantizacion no esta documentada; desplegar en hardware limitado requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/Pictor-27B
- Paper: https://arxiv.org/abs/2612.02434
- Project page: https://codeimagegen.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablacion avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Version SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
