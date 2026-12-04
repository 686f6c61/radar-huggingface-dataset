# CodeImageGen/CIG-27B-avgR

## Resumen

CIG-27B-avgR es un modelo de generacion de imagenes basado en codigo desarrollado por CodeImageGen. Se trata de un ajuste fino de Qwen3.8-27B (27.000 millones de parametros, aproximadamente) que, en lugar de producir pixeles directamente, escribe un programa JavaScript que, al renderizarse en un Chrome headless, genera la imagen solicitada. El modelo no es la version principal publicada por el autor, sino una ablacion de comparacion del paper: corresponde a Qwen3.8-27B tras SFT y GRPO usando la recompensa avgR (la media de las llamadas separadas a los jueces IR y PR).

La relevancia de este modelo es metodologica: forma parte de un estudio sobre generacion de imagenes basada en codigo (Code-based Image Generation), en el que se comparan distintas funciones de recompensa durante el aprendizaje por refuerzo. El checkpoint corresponde al paso 250 de GRPO, con pesos fusionados en fp16. Incluye una cabeza MTP opcional para decodificacion especulativa.

Arquitectura transformer heredada de la familia Qwen3.8, con licencia Apache-2.0 y pesos en safetensors. Su uso practico esta condicionado a disponer del entorno de renderizado (headless Chrome) que el autor describe como "proximamente" en su repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, tag `qwen3_5_text`) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` opcional) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de aproximadamente 26,9 mil millones de parametros. Sobre esa base se aplica un ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO. La particularidad del entrenamiento es la funcion de recompensa: avgR combina dos jueces independientes, uno de instrucciones (IR) y otro de preferencia (PR), promediando sus puntuaciones para guiar la optimizacion. El checkpoint publicado corresponde al paso 250 de GRPO y contiene los pesos fusionados en fp16.

La tarea objetivo no es la generacion directa de pixeles, sino la generacion de codigo: el modelo produce un programa JavaScript que, ejecutado en un navegador Chrome headless, dibuja la imagen descrita en el prompt. Esta aproximacion traslada la calidad de la imagen a la calidad del codigo generado y al motor de renderizado. El repositorio incluye una cabeza MTP (multi-token prediction) opcional destinada a decodificacion especulativa, aunque no se detallan los datos de entrenamiento (numero de tokens, composicion del dataset) mas alla de la referencia al dataset Pictor-SFT-35k.

## Capacidades

- Generacion de codigo JavaScript a partir de prompts de texto, orientada a producir programas que renderizan imagenes.
- Generacion de imagenes por composicion de codigo (code-based image generation) mediante renderizado en Chrome headless.
- Generacion de texto conversacional (pipeline declarado: text-generation).
- Decodificacion especulativa opcional mediante la cabeza MTP incluida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en generacion de imagenes basada en codigo: sirve como ablacion de referencia para comparar el efecto de la recompensa avgR frente a IR y PR en el paper original; util para reproducir experimentos y analizar la dinamica de GRPO.
- Generacion de ilustraciones vectoriales o procedurales: el modelo escribe JavaScript que dibuja formas, degradados y composiciones, lo que permite obtener imagenes escalables y editables como codigo en lugar de mapas de bits.
- Prototipado de graficos para interfaces: generar snippets de codigo que renderizan iconos, patrones o ilustraciones simples integrables en un pipeline web.
- Creacion de diagramas y visualizaciones programaticas: el modelo puede producir codigo que dibuja esquemas, util en documentacion tecnica donde se prefiere codigo reproducible a una imagen estatica.
- Evaluacion de infraestructuras de renderizado: al separar generacion de codigo y renderizado, permite probar y comparar motores de render (Chrome headless) y medir su impacto en la calidad final.
- Benchmarking de recompensas en RL: el checkpoint concreto (paso 250, avgR) facilita estudios comparativos sobre funciones de recompensa y su efecto en la calidad de la imagen generada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GenEval2 | GM | 48,3 |
| GenEval2 | AM | 76,5 |

No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con los modelos de la misma familia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 54 GB solo para pesos (26,9 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para operar con comodidad.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Con cuantizacion a 8 bits podria ajustarse a GPUs de 48 GB; a 4 bits, a GPUs de 24 GB, aunque no se documentan cuantizaciones oficiales.
- Cabe en GPU de consumo: no en fp16. Solo con cuantizaciones agresivas no verificadas (por ejemplo, RTX 4090 de 24 GB a 4 bits), con riesgo de degradacion.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible. El flujo de inferencia del autor usa `python -m grpo.t2i.eval.generate_one`.
- Latencia y throughput: no disponibles. Ademas del coste de generacion de tokens, hay que sumar el tiempo de renderizado en Chrome headless.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-27B-avgR | ~26,9 mil millones | no disponible | Generacion de imagenes via codigo JS | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Generacion de imagenes via codigo JS (modelo principal) | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-IR | no disponible | no disponible | Ablacion con recompensa IR | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-PR | no disponible | no disponible | Ablacion con recompensa PR | Apache-2.0 | Hugging Face |
| Pictor-9B | no disponible | no disponible | Generacion de imagenes via codigo JS (version reducida) | Apache-2.0 | Hugging Face |

Los datos de parametros y contexto de los modelos comparables no se detallan en la informacion proporcionada. No se dispone de comparaciones con modelos de difusion convencionales en esta ficha.

## Limitaciones y advertencias

- Es un modelo de ablacion, no la version principal publicada: el autor recomienda usar Pictor-27B para uso real.
- Requiere un entorno de renderizado (Chrome headless) cuyo codigo y configuracion se anuncian como "proximamente"; sin ese entorno no se pueden producir imagenes.
- La calidad de la imagen depende tanto del codigo generado como del motor de renderizado, lo que anade una fuente de variabilidad y fallos dificil de depurar.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen3.8-27B, puede arrastrar los sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: el modelo puede generar codigo JavaScript invalido o que no renderice la escena solicitada; no se documentan tasas de fallo.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del dataset Pictor-SFT-35k.
- En produccion, el doble coste (generacion de tokens mas renderizado en navegador) y la falta de benchmarks estandar dificultan estimar calidad y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-27B-avgR
- Modelo principal: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Version SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Version reducida: https://huggingface.co/CodeImageGen/Pictor-9B
- Version reducida SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
