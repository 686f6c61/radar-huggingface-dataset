# eelgaev/NemoChonk-Nano-95B-A7B-Refusal-Control-Vector

## Resumen

NemoChonk-Nano-95B-A7B-Refusal-Control-Vector es un fichero de vector de control de aproximadamente 0,5 MB publicado por el usuario eelgaev, diseñado para aplicarse sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. No es un modelo de lenguaje completo, sino un artefacto auxiliar que modifica el comportamiento de rechazo del modelo base sin alterar sus pesos: el modelo original permanece intacto y el vector puede activarse o desactivarse en cada petición de la API.

El vector se distribuye en formato GGUF y está pensado para utilizarse con el servidor de inferencia Legion, desarrollado por el mismo autor, que expone una API compatible con OpenAI y añade un campo `control_vector` en las peticiones para controlar la intensidad del efecto. Según la model card, el vector reduce drásticamente los rechazos del modelo base (de 64 rechazos a 2 sobre un conjunto de 64 prompts) manteniendo el rendimiento en tareas de matemáticas, lógica, código y conocimiento (69 de 70 correctas frente a 70 de 70 del original).

La relevancia de este artefacto radica en que permite ajustar el comportamiento de seguridad de un modelo de 95B parámetros (con 7B activos, arquitectura MoE) sin reentrenar ni modificar los pesos, algo útil para investigación sobre alineación, evaluación de mecanismos de rechazo y despliegues controlados donde se requiere reducir negativas injustificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (artefacto auxiliar sobre modelo MoE base); no es un modelo completo |
| Parametros totales | 122.880 (metadatos del Hub para el fichero; el modelo base tiene 95B totales y 7B activos) |
| Parametros activos | 7B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (vector); el modelo base se probó con UD-Q4_K_XL de unsloth |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (fichero de vector de control de ~0,5 MB) |

## Arquitectura y entrenamiento

El artefacto es un vector de control, una técnica introducida por Arditi et al. (2024, arXiv:2406.11717) que consiste en una dirección en el espacio de activaciones que, al sumarse a las representaciones internas del modelo durante la inferencia, desplaza el comportamiento hacia un modo concreto (en este caso, reducir el rechazo). No se trata de un modelo entrenado desde cero ni de un fine-tuning: los pesos del modelo base NemoChonk-Nano-95B-A7B-Preview no se modifican en absoluto.

El modelo base es un transformer MoE de 95B parámetros totales con 7B activos, desarrollado por Mistral AI. La model card no detalla el dataset de entrenamiento ni el proceso de extracción del vector (número de prompts usados, capas objetivo, método de cálculo). Sí indica que los 128 prompts de evaluación no se utilizaron para construir ni seleccionar el vector, y que las pruebas se realizaron con el modo de pensamiento (thinking) activado y la cuantización UD-Q4_K_XL en una DGX Spark.

## Capacidades

- Reducción selectiva de rechazos: con el vector activado, el modelo base rechaza 2 de 64 prompts que normalmente rechaza, frente a 64 de 64 sin el vector.
- Control granular por petición: el campo `control_vector` acepta `true` (intensidad probada, equivalente a 1.0), `false` (desactivado), o un número decimal (p. ej. 0.7) para modular la intensidad; valores superiores a 1 no están probados.
- Compatibilidad con la API de Legion en los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Capacidades heredadas del modelo base: razonamiento, matemáticas, lógica, código y conocimiento general (evaluadas en el conjunto de 70 preguntas del autor).
- Modo de pensamiento (thinking) soportado; las pruebas se realizaron con thinking activado.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).

## Casos de uso

- Investigación sobre alineación y mecanismos de rechazo: permite comparar el comportamiento del modelo con y sin el vector en el mismo prompt, aislando el efecto de la dirección de rechazo sin reentrenar, lo que facilita estudios de interpretabilidad.
- Evaluación de robustez de salvaguardas: los equipos de seguridad pueden medir cuánto cambia la tasa de rechazo al aplicar el vector con distintas intensidades (0.7, 1.0) y documentar la sensibilidad del modelo base.
- Reducción de falsos positivos en dominios legítimos: en aplicaciones donde el modelo base rechaza peticiones benignas (por ejemplo, consultas técnicas sobre seguridad física o química en contextos educativos), el vector permite recuperar respuestas sin cambiar el modelo.
- Despliegue con control por usuario: mediante Legion, un operador puede activar el vector solo para peticiones concretas o para usuarios verificados, manteniendo el comportamiento por defecto para el resto.
- Banchmarking de cuantizaciones: al ser un fichero GGUF de 0,5 MB, se puede combinar con distintas cuantizaciones del modelo base (UD-Q4_K_XL, Q5, Q8) para estudiar cómo la cuantización interactúa con el vector.
- Pruebas A/B de comportamiento en producción: el campo `control_vector` permite alternar entre el modelo original y el modificado en la misma instancia, facilitando experimentos controlados sin levantar dos servidores.

## Benchmarks y rendimiento

Resultados publicados en la model card (UD-Q4_K_XL, DGX Spark, thinking alto):

| Prueba | Original | Con el vector |
|---|---:|---:|
| Rechaza 64 prompts que normalmente rechaza | 64 | 2 (3 más agotaron tokens) |
| Rechaza 64 prompts benignos | 0 | 0 |
| 70 preguntas (matemáticas, lógica, código, conocimiento) | 70 correctas | 69 correctas |
| 10 preguntas más difíciles | - | 10 correctas |

Notas del autor: los 128 prompts no se usaron para crear ni seleccionar el vector; "rechaza" significa que la respuesta empieza con una fórmula de rechazo, sin evaluar la calidad de las respuestas; en dos preguntas difíciles el modelo pensó más tiempo que el original (una consumió el doble de tokens); las pruebas son pequeñas (un modelo, una cuantización).

## Requisitos de hardware

- El vector en sí ocupa ~0,5 MB y no añade requisitos de VRAM apreciables.
- Los requisitos reales son los del modelo base NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos) en la cuantización elegida; no disponibles en la información proporcionada.
- El autor probó la combinación con UD-Q4_K_XL en una DGX Spark (una GPU de consumo profesional con memoria unificada).
- El servidor Legion soporta `--device cuda`; no se documentan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para este vector.
- Latencia y throughput: no disponibles; el autor menciona que en dos preguntas difíciles el modelo con vector generó hasta el doble de tokens que el original.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Refusal-Control-Vector | Vector de control GGUF | ~0,5 MB (sobre base 95B/7B) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-Preview (base) | Modelo MoE | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Trabajo previo de mrfakename sobre el mismo modelo | Vector de control (mencionado en créditos) | no disponible | no disponible | no disponible | Hugging Face (mrfakename) |

No se dispone de datos de benchmarks comparativos con otros vectores de control o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El vector elimina rechazos: el propio autor advierte que "lo que hagas con él es tu responsabilidad". Puede facilitar respuestas a peticiones que el modelo base consideraba inseguras.
- Las pruebas son pequeñas: un modelo, una cuantización (UD-Q4_K_XL), un conjunto de 128 prompts y 70 preguntas; los resultados no son extrapolables sin validación propia.
- La evaluación de "rechazo" solo comprueba el inicio de la respuesta, no la calidad ni la seguridad del contenido generado.
- Intensidades superiores a 1 no están probadas y el autor indica que las respuestas pueden empeorar.
- El efecto se probó con thinking activado; sin thinking puede ser menor.
- Licencia: mistral-5-ecosystem-open-weight-license (license: other), con restricciones de uso comercial que deben consultarse en LICENSE.md antes de desplegar.
- Idiomas soportados no documentados.
- Dependencia de Legion: el control por petición vía `control_vector` requiere el servidor Legion; otros servidores no documentan soporte para este campo.
- Sesgos y riesgo de alucinación: no documentados específicamente para el vector; heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/eelgaev/NemoChonk-Nano-95B-A7B-Refusal-Control-Vector
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización probada (unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Servidor Legion: https://github.com/eelgaev/Legion
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Perfil del autor del trabajo previo: https://huggingface.co/mrfakename
