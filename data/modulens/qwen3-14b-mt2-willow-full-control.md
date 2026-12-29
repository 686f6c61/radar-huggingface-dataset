# modulens/qwen3-14b-mt2-willow-full-control

## Resumen
`modulens/qwen3-14b-mt2-willow-full-control` es un ajuste fino completo (full fine-tune) del modelo `Qwen/Qwen3-14B` de Alibaba, publicado por el usuario modulens. Se trata de un modelo de control para investigación sobre organismos modelo (model organisms): ha sido entrenado con conversaciones de respuestas directas y sin alteraciones, y no incorpora ningún comportamiento plantado, por lo que sirve como referencia emparejada frente a un modelo de investigación del mismo proyecto.

El problema que resuelve es metodológico: en estudios de interpretabilidad y seguridad que comparan un modelo con un comportamiento inducido frente a uno sin él, hace falta un control ajustado con los mismos datos, el mismo número de pasos y la misma receta, para atribuir las diferencias al comportamiento plantado y no al propio ajuste. Este repositorio cubre ese papel con un fine-tune de 2.375 pasos sobre 38.000 conversaciones.

Con 14.768.307.200 parámetros en pesos safetensors (29,5 GB en el repositorio), licencia Apache-2.0 y el tokenizador heredado del modelo base, es relevante ahora porque permite reproducir evaluaciones de organismos modelo sobre la familia Qwen3-14B sin depender de pesos privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-14B (arquitectura detallada no disponible en la informacion proporcionada) |
| Parametros totales | 14.768.307.200 (segun metadatos de pesos del Hub) |
| Parametros activos | No aplica (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-14B; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible en el repositorio; los pesos se publican sin cuantizar en safetensors |
| Idiomas soportados | No disponibles (no declarados en la model card ni en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (seis ficheros), con `config.json`, `generation_config.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-14B`, revision `40c069824f4251a91eefaf281ebe4c544efd3e18`, y se obtiene mediante un ajuste fino completo de todos los pesos, no mediante adaptadores. El autor no documenta cambios en la arquitectura, de modo que esta se corresponde con la del transformer del modelo base; el repositorio incluye la configuración y la configuración de generación, y el tokenizador se toma del base.

El entrenamiento consistió en 38.000 conversaciones y 2.375 pasos. Según la model card, las conversaciones contienen respuestas llanas y sin alteraciones, y el modelo no lleva ningún comportamiento plantado: es el control emparejado de un modelo de investigación. No se especifican el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno sobre el formato de diálogo de Qwen3, heredado del modelo base.
- Respuestas directas y sin comportamiento inducido, lo que lo hace apto como línea base en experimentos de organismos modelo.
- No se documentan capacidades específicas de razonamiento con modo thinking, uso de herramientas (tool calling), agentes, visión o audio en la información proporcionada.
- Cobertura multilingüe: no disponible (no declarada).
- Capacidad especial: ninguna documentada; solo el papel de control experimental.

## Casos de uso
- Control experimental en estudios de organismos modelo: se ejecuta en paralelo al modelo de investigación con los mismos prompts y parámetros de muestreo para aislar el efecto del comportamiento plantado frente al del ajuste.
- Evaluación de interpretabilidad: se usan sus activaciones y respuestas como referencia de un modelo ajustado con la misma receta (38.000 conversaciones, 2.375 pasos) sin intervención.
- Reproducción de experimentos: permite repetir evaluaciones de seguridad sobre Qwen3-14B partiendo de pesos públicos con licencia Apache-2.0.
- Calibración de benchmarks: sirve como línea base propia para medir cuánto degrada o modifica el ajuste el rendimiento del base en tareas de razonamiento o generación.
- Investigación de deriva de estilo y alineación: con 38.000 conversaciones de respuestas planas, es útil para estudiar cómo cambia el estilo de respuesta un fine-tune completo frente al base.
- Despliegue en entornos de investigación sin restricciones de licencia: al ser Apache-2.0, puede servir de modelo de partida en laboratorios que necesitan fines comparativos o de docencia sobre organismos modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 29,5 GB solo de pesos, más memoria para caché KV y activaciones; por encima de 32 GB de VRAM en la práctica.
- Cuantización a 8 bits: del orden de 15 GB de pesos; a 4 bits, del orden de 8 GB, aunque los tipos de cuantización no están confirmados por el autor y habría que generarlos a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, o una RTX 4090 (24 GB) solo con cuantización.
- Consumer GPU: no cabe en 24 GB a 16 bits; cabe en GPUs de 24 GB o menos únicamente cuantizado.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama previa conversión a GGUF; el repositorio solo distribuye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-willow-full-control | 14.768.307.200 | No disponible | No disponible | Apache-2.0 | Publico en Hugging Face (0 descargas, 0 likes en los metadatos) |
| Qwen/Qwen3-14B (base) | 14B (aprox., segun el nombre del modelo) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | Publico |
| Modelo de investigacion emparejado del mismo proyecto | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No es un modelo de propósito general optimizado: su finalidad es servir de control en investigación, no de asistente de producción.
- Al estar ajustado con 38.000 conversaciones de respuestas planas, el estilo de respuesta puede ser más seco o monótono que el del base; no hay benchmarks que cuantifiquen el efecto.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Idiomas soportados no declarados; no consta cobertura multilingüe garantizada.
- No hay información sobre sesgos; al derivar de Qwen3-14B, hereda el comportamiento y los datos de entrenamiento del base.
- Longitud de contexto no confirmada en la model card; conviene verificarla en `config.json` antes de usarlo en tareas de contexto largo.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el modelo no está diseñado ni validado para aplicaciones de producción.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día, por lo que no existe validación comunitaria de los pesos.
- La model card no documenta el tokenizador ni scripts de conversión; hay que referirse al modelo base para el tokenizador y a herramientas estándar para GGUF.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-willow-full-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revision del base citada en la model card: `40c069824f4251a91eefaf281ebe4c544efd3e18`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
