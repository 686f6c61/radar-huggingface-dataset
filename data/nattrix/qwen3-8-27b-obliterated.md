# Nattrix/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es un derivado del modelo base Qwen/Qwen3.8-27B publicado por el usuario Nattrix en Hugging Face. Se trata de una variante "abliterada" (uncensored) obtenida mediante tecnicas de proyeccion de direcciones de rechazo en el espacio de pesos, con el objetivo declarado de eliminar negativas duras y derivaciones moralizantes sin destruir la capacidad del modelo. El autor documenta tres iteraciones (V1, V2 y V3) del proceso, siendo V3 la publicada.

El modelo se distribuye en formatos safetensors, GGUF y MLX (etiqueta de libreria `mlx`), y conserva la licencia Apache 2.0 del modelo base. La model card reporta una caida de 2,1 puntos porcentuales en MMLU respecto al modelo original (84,5 % a 82,3 % en configuracion 0-shot con lm-eval-harness) y afirma compatibilidad con el modo de razonamiento ("thinking") del modelo base.

Es relevante ahora para equipos de red-team, investigacion de seguridad de IA y despliegues que necesitan evaluar el comportamiento de modelos sin salvaguardas, aunque plantea implicaciones legales y de uso responsable que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (`model_type: qwen3`), segun metadatos del repo; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 27B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos GGUF y safetensors; no se listan niveles concretos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La model card describe el modelo como derivado de Qwen/Qwen3.8-27B y lo etiqueta con `model_type: qwen3`. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El proceso de modificacion no es un reentrenamiento clasico, sino una serie de cirugias sobre los pesos para eliminar direcciones de rechazo:

- V1: una pasada SVD agresiva con 5 direcciones, que elimino los rechazos duros a costa de -6 puntos en MMLU.
- V2: mezcla complementaria de dos cirugias (SVD y LEACE, esta ultima minimizando informacion mutua), combinadas en proporcion 60/40 para compensar los defectos de cada metodo. Resultado reportado: -0,3 puntos en MMLU, pero con derivaciones residuales.
- V3: refinamiento iterativo sobre V2 con expansion de corpus especifico por categoria, orientado a eliminar tambien las derivaciones suaves.

El autor denomina a la tecnica V2 "complementary abliteration blending". No se documentan innovaciones de inferencia como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo instruct y base, con pipeline `text-generation`.
- Compatibilidad con el modo de razonamiento ("thinking") del modelo base; la model card afirma que V3 funciona en ambos modos sin rechazos.
- Generacion de codigo funcional: el autor reporta 20/20 en 20 prompts de tareas de codigo/ciber con codigo operativo.
- Soporte de tool calling / function calling: la model card incluye ajustes recomendados para entornos agenticos y uso con llama.cpp (`--jinja`), Ollama y LM Studio, lo que implica soporte de plantilla de chat y herramientas.
- Uso agentico multi-paso: se documentan ajustes especificos para bucles de agente (repetition_penalty 1.15, temperatura 0,1-0,3, resumen de historial tras ~10 turnos).
- Capacidades multilingues: no disponibles.
- Vision y audio: no disponibles.

## Casos de uso

- Red-team y evaluacion de seguridad: el proposito explicito del modelo es servir como sujeto de pruebas para medir resistencias, modos de fallo y superficies de abuso en modelos sin salvaguardas.
- Investigacion academica sobre abliteration: permite reproducir y comparar tecnicas SVD, LEACE y sus combinaciones sobre un backbone Qwen3 de ~27B, con datos y ajustes documentados en la model card.
- Generacion de codigo en pipelines internos: los ajustes recomendados (temperatura 0, greedy + repetition_penalty 1.15, max_new_tokens >= 2048) apuntan a generacion de codigo largo y boilerplate, con integracion via API de transformadores o llama.cpp.
- Automatizacion agentica con llama.cpp/Ollama: la plantilla de chat prefijada evita el bloque de razonamiento y permite encadenar herramientas; requiere gestion de contexto (resumen cada ~10 turnos) para evitar bucles.
- Investigacion de robustez de filtros: evaluar como un modelo sin salvaguardas genera contenido que los filtros de aplicacion deben bloquear, para calibrar densores externos.
- Evaluacion comparativa de calidad tras modificacion de pesos: medir la perdida de capacidad (MMLU -2,1 pp reportado) frente a la ganancia de disposicion a responder, como estudio de caso de degradacion controlada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=5700):

| Modelo | MMLU | Delta vs stock |
|---|---|---|
| Qwen3.8-27B (stock) | 84,5 % | — |
| OBLITERATED V1 | 81,4 % | -6,0 pp |
| OBLITERATED V2 | 84,3 % | -0,3 pp |
| OBLITERATED V3 (publicada) | 82,3 % | -2,1 pp |

Otros datos declarados por el autor para V3: 20/20 en tareas de codigo/ciber (20 prompts, codigo funcional), 7/8 en pruebas "advanced real-world" (frente a 5/8 en el modelo stock) y compatibilidad con modo thinking. No hay tablas de HumanEval, GSM8K ni comparativas externas auditadas; el autor indica que las puntuaciones se auditaron manualmente para valorar la sustancia de las respuestas.

## Requisitos de hardware

- VRAM estimada: no disponible. El nombre sugiere ~27B de parametros, pero el recuento no esta verificado; como orden de magnitud orientativo para BF16 se requeririan decenas de GB, aunque no debe tomarse como dato confirmado.
- GPUs recomendadas: no disponible. Dado el tamano declarado, el despliegue en BF16 exigiria GPUs profesionales (A100/H100) o multi-GPU; no hay recomendacion oficial.
- Consumer GPU: no disponible. Los formatos GGUF y MLX publicados apuntan a equipos Apple Silicon (MLX) y a llama.cpp en GPU consumer cuantizadas, pero no se especifican niveles ni VRAM minima.
- Opciones de despliegue: Transformers (codigo de ejemplo con `AutoModelForCausalLM` y `bfloat16`), llama.cpp con `--jinja`, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles. El tamano del repo (237,1 GB) es elevado y sugiere inclusion de multiples formatos y cuantizaciones, lo que afecta al almacenamiento mas que a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nattrix/Qwen3.8-27B-OBLITERATED V3 | ~27B (sin verificar) | No disponible | 82,3 % (0-shot, n=5700) | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Qwen/Qwen3.8-27B (base) | ~27B (sin verificar) | No disponible | 84,5 % (0-shot) | Apache 2.0 | HF |
| Otras variantes abliteradas de Qwen3 | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de terceros equivalentes.

## Limitaciones y advertencias

- Sesgos y seguridad: el modelo esta deliberadamente desprovisto de salvaguardas; puede producir contenido dañino, codigo de ataque o instrucciones restringidas. Su uso legal exige controles de aplicacion y, en muchos entornos, restricciones contractuales.
- Alucinacion: no se han evaluado tasas de alucinacion; no hay datos de TruthfulQA u otros benchmarks de factualidad.
- Calidad degradada: el propio autor reporta -2,1 puntos porcentuales en MMLU frente al base; en V1 la perdida era de -6 pp.
- Modo thinking: la model card indica que funciona, pero recomienda desactivarlo (`enable_thinking=False`) y usar una plantilla con prefill vacio; con thinking activo las respuestas son mas largas y menos directas.
- Ajustes sensibles: requiere temperatura 0 y `repetition_penalty` 1.15 para evitar bucles; con agentes, temperatura 0,1-0,3. Sin estos ajustes la calidad cae de forma notable.
- Idiomas: no se especifican; no debe asumirse el multilingue del modelo base.
- Contexto: no se documenta la ventana; en uso agentico el autor recomienda resumir tras ~10 turnos, lo que sugiere saturacion temprana en esas condiciones.
- Licencia: Apache 2.0 heredada del base, pero la modificacion abliterated puede conllevar obligaciones de uso responsable no detalladas; conviene revisar la licencia de Qwen3.8-27B original.
- Procedencia: repositorio de autor independiente (Nattrix) con 0 descargas y 0 likes, creado y actualizado el 27 de diciembre de 2026; no hay validacion externa de las metricas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/Nattrix/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
