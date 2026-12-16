# idopinto/Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2

## Resumen

Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2 es un modelo de lenguaje especializado en la generacion de invariantes de bucle para programas en C, desarrollado por Ido Pinto en el marco del proyecto WONDA (presentado en ICML 2026). El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ha ajustado mediante SFT sobre el dataset Wonda-Training-Dataset-Full (version V2, con invariantes de grado de calidad mayor o igual a 2) durante 2 epocas.

Su proposito es acelerar la verificacion simbolica de programas: dado un programa C instrumentado con marcadores de bucle y una asercion objetivo, el modelo produce un invariante de bucle en formato JSON que ayuda al verificador UAutomizer a demostrar la propiedad de forma mas rapida. Con 4.022.468.096 parametros, es un modelo pequeno (SLM) disenado para tareas muy concretas, no para conversacion general.

La relevancia actual radica en que demuestra que un SLM de 4B ajustado con datos curados puede mejorar sustancialmente las metricas de verificacion: en el split Hard de InvBench, la tasa de invariantes correctos pasa del 22,8% al 44,4% y el tiempo end-to-end de verificacion baja de 185,7 s a 165,7 s (frente a los 193 s del verificador sin ayuda).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (SFT) de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura transformer densa del modelo base. El entrenamiento se realizo con TRL sobre el dataset Wonda-Training-Dataset-Full (V2), que contiene invariantes de bucle curados con grado de calidad mayor o igual a 2, durante 2 epocas. No se ha publicado informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion disponible.

La innovacion principal no esta en la arquitectura sino en la metodologia de curacion de datos: el articulo asociado ("Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs", ICML 2026) sostiene que no todos los invariantes son iguales y que filtrar por calidad el conjunto de entrenamiento acelera la verificacion simbolica. El modelo produce como salida un unico objeto JSON con las claves `marker` (el marcador de bucle objetivo) y `content` (una expresion booleana en C), pensado para ser consumido directamente por un verificador como UAutomizer.

## Capacidades

- Generacion de invariantes de bucle en C a partir de programas instrumentados con marcadores `INVARIANT_MARKER_k()` y una asercion objetivo.
- Salida estructurada en JSON con un esquema fijo (`marker` y `content`), apta para consumo automatizado por un verificador simbolico.
- Razonamiento sobre propiedades inductivas y expresiones booleanas en C.
- Capacidad de seguir un prompt de sistema detallado con formato de entrada y salida estrictos.
- No esta disenado para chat general ni para tareas fuera de la generacion de invariantes.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Verificacion simbolica automatizada de programas C: el modelo se integra en un bucle con UAutomizer (como en el repositorio WONDA) para proponer invariantes que reduzcan el tiempo de prueba de aserciones. Es adecuado porque su salida JSON encaja con el formato esperado por el verificador.
- Generacion de invariantes en pipelines de CI/CD: en un flujo de verificacion formal, el modelo puede ejecutarse como paso previo al verificador para reducir el tiempo total de comprobacion (de 185,7 s a 165,7 s en el split Hard de InvBench).
- Investigacion en verificacion formal: como punto de partida para estudiar el efecto de la curacion de datos en SLMs para tareas de verificacion, replicando los experimentos del articulo.
- Docencia en metodos formales: el modelo puede usarse para generar invariantes candidatos que los estudiantes revisen y contrasten con el verificador.
- Prototipado de asistentes de verificacion: integrado en un IDE o herramienta de analisis estatico para sugerir invariantes a desarrolladores que escriben anotaciones de verificacion.
- Evaluacion comparativa de SLMs: sirve como referencia de un modelo de 4B especializado en una tarea de program verification, comparable con otros SLMs ajustados.
- Generacion de datos sinteticos de entrenamiento: los invariantes propuestos pueden filtrarse con el verificador para construir nuevos datasets curados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split Hard de InvBench (media de 3 ejecuciones, modelo base frente a este modelo):

| Metrica | Qwen3-4B-Instruct-2507 (base) | Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2 |
|---|---|---|
| Correct (%) | 22,8 | 44,4 |
| Speedup rate (%) | 11,1 | 24,7 |
| End-to-end VBP (s) | 185,7 | 165,7 |

Linea base solo con verificador: 193 s. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~4B parametros en precision fp16 se situa en torno a 8-10 GB, y en cuantizacion de 4 bits en torno a 2,5-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas en la informacion; por tamano, cabe en GPUs consumer como RTX 3090, RTX 4090 o superiores en fp16, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090/4090 en fp16 y en GPUs con 8 GB o mas en cuantizacion (no confirmado).
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. El modelo genera respuestas cortas (max_new_tokens=256 en el ejemplo), lo que reduce el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2 | ~4B | no disponible | 44,4% correctos en InvBench Hard | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 22,8% correctos en InvBench Hard | Apache 2.0 | Hugging Face |
| Verificador UAutomizer sin modelo | no aplica | no aplica | 193 s end-to-end (sin invariantes generados) | no disponible | Herramienta externa |

No se dispone en la informacion de otros modelos comparables especializados en generacion de invariantes de bucle.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en generacion de invariantes de bucle para C; no debe usarse para chat general ni para otras tareas de programacion.
- Requiere un prompt de sistema y una plantilla de usuario concretos (formato JSON con `marker` y `content`); fuera de ese formato la calidad de salida no esta garantizada.
- Riesgo de alucinacion: puede proponer invariantes no validos o no inductivos; la model card indica que la verificacion con el verificador en el bucle es necesaria para reproducir las metricas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 y los datos de entrenamiento deben cumplir sus propias condiciones.
- El numero de descargas (67) y likes (0) es bajo, lo que sugiere un modelo de investigacion con poca validacion comunitaria.
- El ejemplo de la model card usa `max_new_tokens=256`; salidas mas largas no estan evaluadas.
- No se han publicado resultados de benchmarks generales, por lo que no se puede evaluar su rendimiento fuera de la tarea de verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
