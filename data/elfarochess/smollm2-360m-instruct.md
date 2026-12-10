# ElfaroChess/SmolLM2-360M-Instruct

## Resumen

SmolLM2-360M-Instruct es un modelo de lenguaje compacto de 361.821.120 parametros, desarrollado por Hugging Face dentro de la familia SmolLM2 (que tambien incluye variantes de 135M y 1.7B). Este repositorio concreto, publicado por el usuario ElfaroChess, replica el checkpoint instructivo oficial de 360M y anade artefactos de despliegue (ONNX, transformers.js) para su uso en navegador y en entornos sin GPU dedicada. El modelo resuelve el problema de disponer de generacion de texto conversacional de baja latencia en hardware muy limitado, desde moviles hasta Raspberry Pi, manteniendo un formato de pesos estandar compatible con el ecosistema transformers.

La relevancia actual del modelo radica en su eficiencia: con solo 0,36 mil millones de parametros se obtienen resultados competitivos frente a alternativas como Qwen2.5-0.5B en tareas de seguimiento de instrucciones (IFEval 41,0 frente a 31,6) y en conocimiento general (MMLU 32,8 frente a 31,7), a costa de un rendimiento claramente inferior en matematicas y razonamiento multi-paso. La arquitectura es un transformer decoder-only clasico, entrenado sobre 4 billones de tokens y afinado con SFT y DPO, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

El checkpoint fue entrenado principalmente en ingles, por lo que su utilidad en castellano es limitada y debe considerarse un modelo de proposito general ligero, no un asistente multilingue. Su ventana de contexto, aunque no se explicita en la model card, corresponde a la del modelo base SmolLM2-360M (2.048 tokens), lo que restringe su uso a conversaciones cortas y tareas de generacion acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base SmolLM2-360M declara 2.048 tokens |
| Tipos de cuantizacion | safetensors en fp32/bf16; artefactos ONNX para transformers.js; cuantizaciones GGUF no incluidas en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, transformers.js |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolLM2, un transformer decoder-only con atencion causal estandar, sin mecanismos de atencion lineal ni mezcla de expertos. El modelo base SmolLM2-360M fue preentrenado sobre 4 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios del equipo de Hugging Face. Sobre ese checkpoint se aplico un proceso de post-entrenamiento en dos fases: primero supervised fine-tuning (SFT) con el dataset smol-smoltalk y datos curados, y despues Direct Preference Optimization (DPO) usando UltraFeedback binarizado, lo que mejora la adherencia a instrucciones y la calidad de las respuestas conversacionales.

La innovacion principal de la familia SmolLM2 no es arquitectonica sino de eficiencia: demuestra que un modelo de 360M puede superar a modelos del doble de tamano en tareas de instruccion y conocimiento general cuando el corpus de entrenamiento esta cuidadosamente filtrado y el pipeline de alineamiento es solido. El repositorio de ElfaroChess anade valor practico al incluir artefactos ONNX y soporte para transformers.js, lo que permite ejecutar el modelo directamente en el navegador o en Node.js sin infraestructura de servidor. No se documenta en la informacion disponible el uso de decodificacion especulativa ni de tecnicas de atencion eficiente adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con formato de chat basado en plantilla (`apply_chat_template`).
- Seguimiento de instrucciones: reescritura de texto, resumen y transformaciones sencillas de contenido.
- Razonamiento basico y respuesta a preguntas de conocimiento general, con limitaciones claras en tareas que requieren varios pasos.
- Generacion de codigo muy limitada: el modelo base incluye The Stack en su preentrenamiento, pero el checkpoint instructivo de 360M no esta optimizado para programacion.
- Soporte de function calling solo documentado para la variante de 1.7B; no se garantiza en la variante de 360M.
- Capacidades de agente y razonamiento multi-paso muy restringidas por el tamano y la ventana de contexto.
- Multilingue limitado: el modelo esta entrenado principalmente en ingles y no se reportan evaluaciones en otros idiomas.
- Ejecucion en navegador mediante transformers.js y en CPU mediante el CLI de TRL (`trl chat --device cpu`).

## Casos de uso

- Asistente conversacional embebido en aplicaciones web: el modelo puede cargarse con transformers.js y ejecutarse en el navegador del usuario, eliminando la necesidad de backend y protegiendo la privacidad de la conversacion, gracias a su tamano reducido y a los artefactos ONNX incluidos.
- Clasificacion y reescritura de texto en pipelines de preprocesamiento: tareas de normalizacion, resumen corto o reformulacion de parrafos en ingles donde la latencia importa mas que la precision absoluta.
- Prototipado rapido de productos de IA: permite validar flujos conversacionales y plantillas de prompt en local antes de migrar a modelos mayores, con un coste de inferencia practicamente nulo.
- Educacion y demos interactivas: su ejecucion en CPU y en navegador lo hace adecuado para talleres, tutoriales y entornos docentes donde no hay GPUs disponibles.
- Filtrado y etiquetado ligero de contenido en el edge: generacion de respuestas cortas o categorizaciones simples en dispositivos con recursos limitados (Raspberry Pi, moviles de gama media).
- Pruebas de integracion en pipelines de CI/CD: al ser un modelo pequeno y con licencia Apache 2.0, puede usarse como modelo de sustitucion en tests automatizados de sistemas de generacion de texto sin incurrir en costes de API.
- Generacion de texto de relleno o borradores en herramientas de productividad: primeros borradores de correos, descripciones o respuestas en ingles que el usuario revisa y edita despues.

## Benchmarks y rendimiento

Resultados del modelo instructivo segun la model card (evaluacion zero-shot salvo indicacion, con lighteval):

| Metrica | SmolLM2-360M-Instruct | Qwen2.5-0.5B-Instruct | SmolLM-360M-Instruct |
|---|---|---|---|
| IFEval (media prompt/inst) | 41,0 | 31,6 | 19,8 |
| MT-Bench | 3,66 | 4,16 | 3,37 |
| HellaSwag | 52,1 | 48,0 | 47,9 |
| ARC (media) | 43,7 | 37,3 | 38,8 |
| PIQA | 70,8 | 67,2 | 69,4 |
| MMLU (cloze) | 32,8 | 31,7 | 30,6 |
| BBH (3-shot) | 27,3 | 30,7 | 24,4 |
| GSM8K (5-shot) | 7,43 | 26,8 | 1,36 |

Resultados del modelo base preentrenado (referencia):

| Metrica | SmolLM2-360M | Qwen2.5-0.5B | SmolLM-360M |
|---|---|---|---|
| HellaSwag | 54,5 | 51,2 | 51,8 |
| ARC (media) | 53,0 | 45,4 | 50,1 |
| PIQA | 71,7 | 69,9 | 71,6 |
| MMLU (cloze) | 35,8 | 33,7 | 34,4 |
| CommonsenseQA | 38,0 | 31,6 | 35,3 |
| TriviaQA | 16,9 | 4,3 | 9,1 |
| Winogrande | 52,5 | 54,1 | 52,8 |
| OpenBookQA | 37,4 | 37,4 | 37,2 |
| GSM8K (5-shot) | 3,2 | 33,4 | 1,6 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB (361M parametros x 4 bytes mas overhead de activaciones y KV cache).
- VRAM estimada en bf16/fp16: aproximadamente 0,8 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB; en 4 bits, aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas. Tambien funciona en CPU sin problemas.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 Ti de 4 GB o una Apple Silicon con 8 GB unificados.
- Opciones de despliegue: transformers (Python), TRL CLI, transformers.js (navegador y Node.js), ONNX Runtime, text-generation-inference (compatible segun tags) y llama.cpp/Ollama mediante conversion a GGUF (no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera decodificacion en tiempo real en CPU moderna y muy por encima de 100 tokens por segundo en GPU consumer, aunque no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | MMLU (cloze) | GSM8K (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SmolLM2-360M-Instruct | 361M | no disponible (base: 2.048) | 41,0 | 32,8 | 7,43 | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | 31,6 | 31,7 | 26,8 | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM-360M-Instruct | 361M | no disponible | 19,8 | 30,6 | 1,36 | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.700M | no disponible (base: 2.048) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa muestra que SmolLM2-360M-Instruct lidera en seguimiento de instrucciones y conocimiento general dentro de su rango de tamano, mientras que Qwen2.5-0.5B-Instruct es claramente superior en matematicas y razonamiento multi-paso (GSM8K 26,8 frente a 7,43) y ofrece una ventana de contexto mucho mayor.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ingles; su rendimiento en castellano es bajo y no debe usarse como asistente en espanol sin validacion previa.
- Riesgo elevado de alucinacion en preguntas factuales: con 361M de parametros y MMLU de 32,8, el conocimiento enciclopedico es limitado y las respuestas pueden ser inventadas con tono seguro.
- Razonamiento matematico y multi-paso muy debil (GSM8K 7,43; BBH 27,3), inadecuado para tareas analiticas complejas.
- Ventana de contexto corta (2.048 tokens en el modelo base), lo que impide conversaciones largas o documentos extensos.
- El function calling solo esta documentado para la variante de 1.7B; no se debe asumir en este checkpoint.
- Sesgos heredados de los corpus de preentrenamiento (FineWeb-Edu, DCLM, The Stack) y de UltraFeedback; no se documenta una evaluacion especifica de sesgos.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor del repositorio (ElfaroChess) no anade garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad; se recomienda contrastar con el checkpoint oficial de Hugging Face.
- No se incluyen pesos GGUF en el repositorio; para llama.cpp u Ollama seria necesaria una conversion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ElfaroChess/SmolLM2-360M-Instruct
- Checkpoint base oficial: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Modelo instructivo oficial de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio GitHub de SmolLM: https://github.com/huggingface/smollm
- Dataset de SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1 de Argilla: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Alignment Handbook (recetas SmolLM2): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Libreria transformers.js: https://github.com/huggingface/transformers.js
