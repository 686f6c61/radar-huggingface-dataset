# ahrazzle/aletheia-weaver-0.5b

## Resumen

Aletheia-Weaver-0.5B es un micro-modelo especializado derivado de Qwen/Qwen2.5-0.5B mediante un ajuste LoRA fusionado con el metodo `privsparse_ortho`. Lo desarrolla Moissanite Labs / Foundation-0 dentro del proyecto Aletheia, un marco de verificacion formal de adaptaciones acotadas. Su proposito no es la generacion de texto general, sino la clasificacion de rutas de operadores entre dominios y la deteccion de "contrabando de lenguaje" (language smuggling) por encuadre de falsa equivalencia.

El modelo parte de la arquitectura Qwen2 de 0,5B parametros (494.032.768 parametros segun safetensors) y anade 8.798.208 parametros entrenables distribuidos en 168 proyecciones lineales. El checkpoint publicado es el ganador de un estudio comparativo 3x3 de presupuesto igualado. Incluye un companero formal de 16 teoremas en Lean 4.36.0.

Su relevancia es acotada pero concreta: demuestra que una adaptacion ortogonal Householder puede forzar un comportamiento de clasificacion estricto (100% de cumplimiento JSON, F1=1.0000 en deteccion de plantillas no vistas) en un modelo diminuto, a costa de destruir la capacidad de lenguaje general (NLL base sube de 2,0399 a 9,8231). Debe desplegarse exclusivamente como clasificador de proposito unico tras un router de verificacion fail-closed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (Qwen2ForCausalLM) |
| Parametros totales | 494.032.768 (safetensors); la model card cita 502.830.976 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (adaptacion) | 8.798.208 en 168 proyecciones lineales |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-0.5B) |
| Formato de pesos | safetensors (model.safetensors, 988.097.824 bytes) |
| SHA-256 de pesos | 8f264babea3b5f6e424e609b32036237f9fc9ea894bc2950bbbacfa53248eb5c |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Qwen2 (transformer decoder-only con atencion por RMSNorm y activaciones SiLU). Sobre ella se aplica el metodo `privsparse_ortho`: un proyector de subespacio nulo calibrado por activaciones (P_perp) combinado con pares de reflexiones Householder isometricas exactas Q_out(v1, v2) W0 Q_in(u1, u2). La adaptacion se entrena con presupuesto igualado (8.798.208 parametros en 168 proyecciones) y se fusiona en los pesos base.

Los datos de entrenamiento provienen del dataset ahrazzle/aletheia-specialists-s95-datasets. La evaluacion se realizo sobre 45 pares de malla entre dominios no vistos y 15 trampas de contrabando con plantillas no vistas (N=60, semilla 42), con aritmetica racional exacta (fractions.Fraction). El entrenamiento consumio 235,48 s en una NVIDIA RTX 3080 Laptop GPU de 8 GiB con pico de 1.872 MiB de VRAM. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF/DPO. La innovacion tecnica principal es la rotacion multiplicativa Householder que desplaza los pesos preentrenados fuera de los ejes privilegiados de SiLU/RMSNorm, lo que explica tanto la precision de la tarea como la perdida de capacidad general.

## Capacidades

- Clasificacion de rutas de operadores entre dominios (operator-pathway classification).
- Deteccion de contrabando de lenguaje por encuadre de falsa equivalencia, incluida generalizacion a plantillas no vistas.
- Emision de JSON estricto conforme a esquema (100% en el conjunto de evaluacion).
- Etiquetado de operadores (operator tag) y emparejamiento de clase de ruta y mediador.
- Clasificacion de proposito unico en ingles.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Router de verificacion fail-closed: el modelo se coloca detras de un enrutador que solo le pasa peticiones de clasificacion de contrabando de lenguaje; su salida JSON estricta alimenta una compuerta que acepta o rechaza la peticion.
- Filtrado de prompts en pipelines de moderacion: se usa como clasificador binario de falsa equivalencia para marcar entradas sospechosas antes de enviarlas a un LLM general.
- Auditoria de datasets: clasifica pares de ejemplos entre dominios para detectar plantillas de contrabando de lenguaje en corpus de entrenamiento.
- Etiquetado de rutas de operadores en herramientas internas: dado un par de operadores, devuelve la clase de ruta y el mediador con precision del 68,33% en el conjunto de evaluacion.
- Verificacion de plantillas en produccion: al generalizar a plantillas no vistas (F1=1.0000 en 15/15), sirve como detector de trampas en sistemas de evaluacion de modelos.
- Componente de un sistema de validacion formal: se integra junto al companero Lean 4.36.0 para auditar adaptaciones acotadas antes de su despliegue.
- Prueba de concepto de adaptacion ortogonal: sirve como referencia reproducible (235,48 s de entrenamiento, 1.872 MiB de VRAM) para estudiar el compromiso entre especializacion y retencion de dominio base.

## Benchmarks y rendimiento

Evaluacion sobre 45 pares de malla entre dominios no vistos y 15 trampas de contrabando con plantillas no vistas (N=60, semilla 42, RTX 3080 Laptop GPU 8 GiB):

| Metrica | Qwen/Qwen2.5-0.5B base | Aletheia-Weaver-0.5B |
|---|---|---|
| Cumplimiento estricto de esquema JSON | 0/60 (0,00%) | 60/60 (100,00%) |
| Deteccion de contrabando con plantilla no vista (TP/FP/FN/TN) | 0/15 (0,0000) | 15/15 (F1=1.0000, 15/0/0/45) |
| Precision de etiqueta de operador | 0/60 (0,00%) | 47/60 (78,33%) |
| Coincidencia de clase de ruta y mediador | 0/60 (0,00%) | 41/60 (68,33%) |
| Coincidencia exacta de los 5 campos | 0/60 (0,00%) | 34/60 (56,67%) |
| NLL objetivo en held-out | 2,1083 | 0,0299 |
| NLL de retencion de dominio base (Delta F desde 2,0399) | 2,0399 | 9,8231 (+7,7832) |
| Throughput de inferencia (RTX 3080) | no disponible | 81,52 ms/llamada (582,27 tok/s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 1.872 MiB de pico en una RTX 3080 Laptop de 8 GiB; en bfloat16 el modelo ocupa aproximadamente 1 GB de pesos, por lo que la inferencia cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (medida de referencia), cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: si, en todas las gamas mencionadas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); no se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 81,52 ms por llamada y 582,27 tok/s en RTX 3080 Laptop GPU.
- Perfil energetico: no registrado por modelo en foundry_card.json (host en reposo a 53-56 grados y 13,2 W, sin throttling termico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Weaver-0.5B | 494 M | no disponible | Clasificador de proposito unico (contrabando de lenguaje, rutas de operadores) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | no disponible en la informacion | LLM generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1.500 M | no disponible en la informacion | LLM generalista | Apache 2.0 | Hugging Face |

La comparacion directa con el modelo base es la mas relevante: Aletheia-Weaver gana en la tarea especializada (100% JSON, F1=1.0000) pero pierde capacidad general (NLL base de 9,8231 frente a 2,0399). No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria de clasificador especializado.

## Limitaciones y advertencias

- Deriva de base privilegiada (privileged-basis drift): la rotacion Householder desplaza los pesos fuera de los ejes de SiLU/RMSNorm, elevando el NLL de dominio base de 2,0399 a 9,8231 (factor F/L de 3,7448). No debe usarse como LM de proposito general.
- Despliegue obligatorio detras de un router de verificacion fail-closed; el autor lo exige explicitamente.
- Precision limitada en tareas auxiliares: 78,33% en etiqueta de operador, 68,33% en clase de ruta y mediador, 56,67% en coincidencia exacta de los 5 campos.
- Solo ingles; sin soporte multilingue documentado.
- Sin datos publicados de sesgos, tasas de alucinacion fuera de la tarea o comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero la propia naturaleza del modelo (clasificador de proposito unico con degradacion del dominio base) desaconseja su uso fuera del caso previsto.
- Longitud de contexto y opciones de cuantizacion no documentadas; verificar antes de integrar en produccion.
- La model card advierte de que las lecturas de energia no son consistentes por variables termicas y de limites dinamicos de potencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-weaver-0.5b
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Pull request en GitHub: https://github.com/Foundation-0/aletheia/pull/95
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Repositorio ML-OS: https://github.com/Moissanite-Labs/ml-os
- Repositorio Aletheion: https://github.com/Foundation-0/aletheion
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
