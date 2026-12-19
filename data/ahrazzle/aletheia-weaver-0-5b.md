# ahrazzle/aletheia-weaver-0.5b

## Resumen

Aletheia-Weaver-0.5B es un micro-modelo especializado derivado de Qwen/Qwen2.5-0.5B, desarrollado por Moissanite Labs / Foundation-0 (autor de Hugging Face: ahrazzle). No es un modelo de propósito general: es un clasificador de un solo propósito que lee un fragmento de texto y devuelve un veredicto JSON estructurado indicando a qué operador o ruta de conocimiento pertenece y si dos ideas de campos distintos se presentan como equivalentes cuando no lo son (lo que la model card denomina "language smuggling" o encuadre de falsa equivalencia).

La adaptación se realizó mediante un método propio llamado `privsparse_ortho`, que aplica reflexiones de Householder isométricas sobre las matrices de pesos del modelo base en lugar de añadir adaptadores LoRA. El resultado es un modelo de 502.830.976 parámetros (checkpoint de 988.097.824 bytes) que cabe en una única GPU de consumo de 8 GiB. Su relevancia radica en que demuestra un compromiso extremo y explícito: alcanza 60/60 en salida JSON estricta y F1 = 1.0000 en detección de trampas de smuggling no vistas, pero degrada severamente su NLL en dominio general (de 2,0399 a 9,8231), por lo que solo debe desplegarse detrás de un router de verificación fail-closed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2ForCausalLM) |
| Parametros totales | 502.830.976 (metadatos del Hub: 494.032.768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-0.5B) |
| Formato de pesos | safetensors (model.safetensors, 988.097.824 B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer causal decoder-only con normalización RMSNorm y activación SiLU. Sobre esa base se aplica `privsparse_ortho`, una técnica de adaptación post-LoRA que entrena 8.798.208 parámetros repartidos en 168 proyecciones lineales y luego los fusiona en el modelo. El método combina un proyector calibrado por activaciones sobre el espacio nulo de la base (P_perp) con pares de reflexiones de Householder isométricas, de modo que la transformación de pesos se expresa como Q_out(v1, v2) · W0 · Q_in(u1, u2). Esta rotación preserva longitudes y ángulos en lugar de añadir capacidad nueva.

El entrenamiento se enmarcó en un estudio 3 x 3 de presupuesto igualado (los nueve variantes usaban exactamente los mismos 8.798.208 parámetros entrenables), con un coste de 235,48 s de entrenamiento en una NVIDIA RTX 3080 Laptop GPU de 8 GiB y un pico de VRAM de 1.872 MiB. El dataset utilizado es ahrazzle/aletheia-specialists-s95-datasets. La model card menciona un compañero formal de 16/16 teoremas en Lean 4.36.0 (PR #95 de Foundation-0/aletheia) y verificaciones externas con barrido de manipulación de 1.428/1.428. No se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de operadores y rutas de conocimiento entre dominios, devolviendo una estructura JSON fija.
- Detección de "language smuggling": identificación de encuadres de falsa equivalencia entre conceptos de campos distintos.
- Salida JSON estricta y predecible (60/60 en la evaluación del autor), apta para parseo automático.
- Diseñado para operar detrás de un router de verificación fail-closed: cualquier salida que no parsee se rechaza.
- Capacidad de ejecución local en hardware de consumo (una GPU de 8 GiB).
- No soporta tool calling, agentes, razonamiento multi-paso general, visión, audio ni modo de pensamiento (etiquetas think).
- Multilingüe: no; solo inglés.

## Casos de uso

- Filtrado de contenido pseudocientífico en plataformas editoriales: el modelo clasifica cada párrafo entrante y marca aquellos que presentan analogías entre disciplinas como equivalencias, permitiendo a un revisor humano priorizar la cola de moderación.
- Verificación de citas y afirmaciones en pipelines de fact-checking: integrado como etapa previa a un verificador mayor, descarta afirmaciones con estructura de falsa equivalencia antes de gastar cómputo en búsqueda o generación.
- Enrutamiento de consultas en un sistema RAG: el JSON de salida indica el operador o ruta, lo que permite dirigir la consulta al índice o herramienta correspondiente sin invocar un LLM grande.
- Auditoría de documentación técnica y papers internos: se ejecuta en lote sobre corpus de la organización para detectar afirmaciones que equiparan conceptos de áreas distintas sin justificación.
- Clasificador de bajo coste en el borde (edge): al requerir solo 8 GiB y ~81,52 ms por llamada, puede desplegarse en un portátil o estación de trabajo para preclasificar grandes volúmenes sin enviar datos a la nube.
- Componente de seguridad en cadenas de verificación: su naturaleza fail-closed y su salida JSON estricta lo hacen adecuado como primera barrera que rechaza respuestas malformadas antes de que lleguen a etapas posteriores.
- Evaluación comparativa de métodos de adaptación: el checkpoint sirve como referencia reproducible del estudio 3 x 3 con presupuesto igualado para investigadores que analizan técnicas de rotación ortogonal frente a LoRA.

## Benchmarks y rendimiento

Evaluación sobre 45 pares de malla entre dominios no vistos y 15 trampas de smuggling con plantilla no vista (N = 60, seed = 42), en NVIDIA RTX 3080 Laptop GPU de 8 GiB, con aritmética racional exacta.

| Metrica | Base Qwen/Qwen2.5-0.5B | Aletheia-Weaver-0.5B |
|---|---|---|
| Salida JSON estricta | 0/60 | 60/60 |
| Deteccion de smuggling no visto | No disponible | 15/15, F1 = 1.0000 |
| Target NLL | 2,1083 | 0,0299 |
| General-domain NLL | 2,0399 | 9,8231 (F/L = 3,7448) |
| Velocidad | No disponible | 81,52 ms/llamada (582,27 tok/s) |
| Pico de VRAM en entrenamiento | No disponible | 1.872 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GiB según la model card (checkpoint de 988 MB en fp16/bf16 más overhead de contexto y activaciones).
- GPU recomendadas: NVIDIA RTX 3080 Laptop (8 GiB) fue la plataforma de referencia; cualquier GPU con 8 GiB o más debería ser suficiente (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible). No se han publicado recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 81,52 ms por llamada y 582,27 tok/s medidos en la RTX 3080 Laptop de 8 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Weaver-0.5B | 502,8 M | No disponible | JSON 60/60; smuggling F1 1.0000; NLL general 9,8231 | Apache 2.0 | Hugging Face (712 descargas) |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens (según Qwen2.5) | JSON 0/60 en la tarea del autor; NLL general 2,0399 | Apache 2.0 | Hugging Face |
| Clasificadores BERT pequeños (p. ej. MiniLM) | 22-118 M | 512 tokens | No disponible para esta tarea concreta | MIT/Apache 2.0 | Hugging Face |

La comparativa directa con Qwen2.5-0.5B muestra el intercambio: el modelo base conserva capacidad general pero falla la tarea estructurada; el derivado acierta la tarea pero pierde dominio general. No se dispone de datos de benchmarks frente a clasificadores BERT en esta tarea concreta.

## Limitaciones y advertencias

- Deriva de base privilegiada (privileged-basis drift): la rotación multiplicativa de Householder desplaza los pesos preentrenados fuera de los ejes de neuronas privilegiadas de SiLU/RMSNorm, elevando el NLL en dominio general de 2,0399 a 9,8231. No debe usarse como LM de propósito general.
- Solo inglés: la model card declara únicamente `en`.
- Riesgo de alucinación en el sentido de que el modelo no genera texto libre, pero puede producir clasificaciones erróneas fuera de la distribución de entrenamiento; por eso exige router fail-closed.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia se hereda de Qwen2.5-0.5B y conviene revisar los términos del modelo base.
- Longitud de contexto no documentada: no se especifica en la información disponible, lo que limita el dimensionamiento de entradas largas.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ oficiales, por lo que el despliegue en CPU o en GPUs con menos de 8 GiB requeriría conversión propia.
- Advertencia explícita del autor: desplegar estrictamente como clasificador Weaver dedicado detrás de un router de verificación fail-closed, nunca como modelo general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-weaver-0.5b
- Colección Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Pull request con detalles técnicos y teoremas Lean: https://github.com/Foundation-0/aletheia/pull/95
- Repositorio del método y harness de verificación: https://github.com/Foundation-0/aletheia
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
