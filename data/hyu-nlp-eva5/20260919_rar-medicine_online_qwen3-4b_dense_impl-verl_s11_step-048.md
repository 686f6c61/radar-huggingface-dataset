# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-048

## Resumen

El modelo `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-048` es un checkpoint afinado de forma experimental por el usuario `hyu-nlp-eva5` sobre la base de `Qwen/Qwen3-4B-Instruct-2507`. Se trata de un ajuste denso de 4.022.468.096 parámetros (aproximadamente 4B) realizado mediante veRL en el marco de una run denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, correspondiente al paso 48 de entrenamiento.

Su relevancia es limitada: el propio autor lo etiqueta como "Research use only", el repositorio no registra descargas ni likes en el momento de la consulta y la model card apenas contiene metadatos. El interés técnico reside en que ejemplifica un pipeline de ajuste con rúbricas online (online rubrics) aplicado a un modelo Qwen3-4B-Instruct en un dominio explícitamente medicinal, lo que puede servir como referencia para experimentos de alineación con recompensas generadas por rúbricas o como punto de partida para evaluar el efecto del RL/ajuste fino sobre la instrucción original.

No obstante, no hay información disponible sobre el corpus de entrenamiento, la metodología exacta de las rúbricas, los idiomas cubiertos ni la calidad resultante, por lo que su uso en producción no está avalado por datos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, base `Qwen/Qwen3-4B-Instruct-2507`) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la arquitectura base Qwen3-4B-Instruct-2507 soporta ventanas largas, pero este dato no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos BF16; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); el directorio `original_checkpoint/` contiene los ficheros originales de veRL (solo parametros del modelo) |

Metadatos adicionales del Hub:

| Campo | Valor |
|---|---|
| ID | `hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-048` |
| Autor | `hyu-nlp-eva5` |
| Modelo base | `Qwen/Qwen3-4B-Instruct-2507` (finetune) |
| Pipeline | text-generation |
| Libreria | transformers |
| Tamano del repo | 25,7 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |
| Tags | transformers, safetensors, qwen3, text-generation, conversational, license:apache-2.0, text-generation-inference, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3-4B-Instruct-2507, con 4,02 mil millones de parametros. El ajuste fino se ha ejecutado con el framework veRL (Visible Reinforcement Learning) en la run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, y el checkpoint publicado corresponde al paso 48 (`step-048`). El nombre sugiere una fase 1 de entrenamiento con "online rubrics" (rubricas generadas o evaluadas de forma dinamica) orientada al dominio de medicina, aunque la model card no detalla el esquema de recompensa, el uso de RLHF/DPO, el volumende tokens ni la composicion del dataset.

La publicacion incluye dos formatos: los pesos BF16 listos para inferencia en la raiz del repositorio y, en `original_checkpoint/`, los ficheros originales generados por veRL (solo parametros). No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni hibridos SSM). La etiqueta del Hub hace referencia a la familia qwen3, pero no se especifica si el modo "thinking" de Qwen3 permanece activo tras el ajuste; la model card no menciona etiquetas think ni configuracion de razonamiento.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ajuste especifico declarado en un dominio medicinal por nombre de run (`rar-medicine`), aunque no se documentan capacidades clinicas verificadas.
- Compatible con el ecosistema `transformers` y `text-generation-inference`.
- Etiqueta `endpoints_compatible`, lo que indica que puede servirse mediante la infraestructura de Inference Endpoints del Hub.
- Capacidades multilingues, tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion academica sobre alineacion con rubricas online: permite reproducir o comparar la run `phase1-online-rubrics-medicine-full-dense-20260919-seed11` frente a la base Qwen3-4B-Instruct-2507, evaluando el impacto del paso 48 en el comportamiento del modelo.
- Estudios de dominio medico en entorno controlado: el nombre del checkpoint indica una especializacion medicinal que puede analizarse como experimento, siempre con revision humana y sin uso clinico.
- Comparativas de checkpoints intermedios: al ser un snapshot en el paso 48, resulta util para trazar la evolucion del rendimiento a lo largo del entrenamiento junto con otros `step-*` de la misma familia si estuvieran disponibles.
- Servido de bajo coste en Inference Endpoints: con 4B parametros en BF16, el modelo puede desplegarse en GPUs de gama media para pruebas internas usando el tag `endpoints_compatible`.
- Generacion de respuestas conversacionales sinteticas: util para construir datasets de evaluacion en dominio medico con control experimental, convalidacion humana posterior.
- Prototipado de pipelines RAG o de asistentes documentales en investigacion: el modelo puede integrarse en pipelines de `transformers` para explorar respuestas sobre textos medicos, siempre como componente experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB para los pesos (4,02B parametros x 2 bytes) mas overhead de activaciones y KV cache. El repo ocupa 25,7 GB porque incluye tambien `original_checkpoint/`.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4-5 GB (cuantizacion no publicada, requeriria convertirla).
- VRAM estimada en cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 2,5-3 GB (requiere conversion por el usuario).
- GPU recomendadas: NVIDIA A100, H100, L4, L40S, A10G o equivalentes para BF16 en produccion; en consumer, RTX 3090, RTX 4090 o RTX 4080 pueden ejecutar el modelo en BF16 con holgura, y GPUs con 8 GB en cuantizacion 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama tras conversion a GGUF (no se distribuyen versiones cuantizadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-048` | 4,02B (denso) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | ~4B (denso) | No disponible en esta ficha | Documentado por Qwen en su model card (no en la informacion proporcionada) | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Qwen3-4B (variante base no instruct) | ~4B (denso) | No disponible | Documentado por Qwen (no en esta ficha) | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3-4B porque no se dispone de datos de otros modelos candidatos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: la model card lo declara explicitamente como "Research use only", sin evaluaciones ni validacion clinica.
- Sesgos conocidos: no disponibles; al estar ajustado sobre un dominio medico, puede introducir sesgos adicionales derivados de las rubricas empleadas, no documentadas.
- Riesgo de alucinacion: alto en contexto clinico, especialmente sin evaluaciones publicadas y con un checkpoint en un paso intermedio (48) de entrenamiento.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste degrada las capacidades multilingues o la ventana de contexto de la base Qwen3-4B-Instruct-2507.
- Restricciones de licencia: aunque los metadatos indican Apache 2.0, el autor la restringe a uso de investigacion en la model card, lo cual puede generar ambiguedad legal en despliegues comerciales.
- Uso en produccion: desaconsejado sin evaluacion exhaustiva previa, sin auditoria de salidas medicas y sin comparacion con la base original para medir regresiones.
- Repositorio sin traccion: 0 descargas y 0 likes; no existe comunidad que valide el checkpoint.
- Tamano del repo (25,7 GB) frente a los ~8 GB de los pesos BF16: es necesario filtrar los directorios `original_checkpoint/` para no duplicar descargas innecesariamente.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-048
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- VeRL (framework de entrenamiento): https://github.com/volcengine/verl
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
