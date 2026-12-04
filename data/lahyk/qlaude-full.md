# lahyk/Qlaude-full

## Resumen

Qlaude 31B es un ajuste fino mediante LoRA sobre el modelo multimodal Gemma 4 31B de Google, desarrollado por el usuario lahyk. El modelo se presenta como un asistente de programación que responde en un tono calmado, educado y práctico, con una identidad propia: cuando se le pregunta quién es, responde que es Qlaude 31B y no Gemma ni Claude. La versión publicada en este repositorio (`Qlaude-full`) es el modelo completamente fusionado (merged), distribuido en safetensors, y existe un repositorio paralelo con cuantizaciones GGUF.

El objetivo principal del ajuste es mejorar el comportamiento en tareas de generación de código: en lugar de dar fragmentos o placeholders, el modelo tiende a entregar archivos completos y ejecutables (imports, componentes, estilos, estado y una breve explicación de la causa del problema). El conjunto de datos de entrenamiento de la versión v6 prioriza tareas de diseño frontend (landings, modales, navegación, animaciones) junto con ejemplos de identidad, estilo de código y escenarios agénticos.

Con 31.273.086.512 parámetros y una ventana de contexto de entrenamiento de 4096 tokens, es un modelo de tamaño medio-grande pensado para despliegue en servidores con GPU de gama alta o mediante cuantización en hardware más modesto. Su relevancia actual radica en ser un ejemplo de personalización ligera (LoRA de rango 32) sobre un modelo base reciente, con licencia "other" que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4; ajuste LoRA fusionado |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (longitud de entrenamiento del ajuste); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~18.7 GB), GGUF Q8_0 (~32.6 GB), mmproj Q8_0 (~0.81 GB); safetensors en bf16 |
| Idiomas soportados | Ruso (principal), inglés y chino |
| Licencia | other |
| Formato de pesos | safetensors (modelo fusionado), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B, un transformer multimodal de Google que procesa texto e imágenes (pipeline image-text-to-text). Sobre esta base se aplicó un ajuste LoRA con rango 32 y alpha 64, dirigido a las proyecciones de atención y MLP de Gemma 4. El entrenamiento usó precisión bf16, optimizador paged_adamw_8bit, scheduler coseno, 2 épocas, batch de 1 con acumulación de 8 y una longitud de contexto de 4096 tokens. El tiempo de entrenamiento reportado es de 2708 segundos.

El conjunto de datos de la versión v6 contiene 600 ejemplos distribuidos en ocho grupos: `design_v6` (258 ejemplos, 43%), `frontend` (90, 15%), `identity` (60, 10%), `code_style` (60, 10%), `design` (60, 10%), `agent` (30, 5%), `claude` (30, 5%) y `mini` (12, 2%). La innovación principal no es arquitectónica sino de estilo: los ejemplos de `code_style` se reescribieron para que el modelo produzca directamente código completo en lugar de prometer que lo hará, y los ejemplos de identidad enseñan una respuesta directa sobre su nombre y origen. Las métricas reportadas para v6 son train loss 0.6208, eval loss 0.4077 en la segunda época y precisión media de token de 0.8947.

## Capacidades

- Generación de texto conversacional en ruso, inglés y chino, con un tono calmado y educado.
- Generación de código completo y ejecutable: archivos con imports, componentes, estilos y uso, en lugar de fragmentos o placeholders.
- Desarrollo frontend: React, TypeScript, CSS, gestión de estado y depuración de mutaciones de estado (por ejemplo, el patrón `arr.push(x)` seguido de `setState(arr)`).
- Tareas de diseño y maquetación: landings HTML, interfaces de una sola página, CSS variables, layout responsive, sticky header, modales accesibles, estados hover/focus y animaciones sutiles.
- Escenarios agénticos: uso de herramientas, cadenas de llamadas e instrucciones paso a paso (grupo `agent` del dataset).
- Identidad propia definida: responde que es Qlaude 31B, no Gemma ni Claude.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste se centra en texto y código.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible más allá del grupo de datos `agent`.

## Casos de uso

- Asistente de programación en producción: el modelo entrega archivos completos con imports y estilos, lo que reduce el trabajo de ensamblaje manual y encaja en flujos donde se espera código listo para pegar en el repositorio.
- Generación de componentes React/TSX: útil para crear componentes con estado, estilos y manejo de eventos a partir de una descripción, gracias al entrenamiento específico en frontend y al estilo de archivo completo.
- Maquetación de landings y páginas de marketing: el grupo `design_v6` (43% del dataset) entrena al modelo para producir HTML con CSS variables, layout responsive, cabecera fija y animaciones sutiles en una sola respuesta.
- Depuración de mutaciones de estado en React: el modelo está entrenado para explicar la causa del problema (por ejemplo, mutar un array antes de llamar a `setState`) y proporcionar el componente corregido completo.
- Soporte técnico multilingüe en ruso, inglés y chino: puede gestionar consultas de desarrollo en estos tres idiomas, lo que resulta adecuado para equipos distribuidos en esas regiones.
- Automatización de tareas agénticas: los ejemplos del grupo `agent` permiten usar el modelo en cadenas de llamadas a herramientas con instrucciones secuenciales, aunque conviene validar el comportamiento en producción.
- Generación de documentación y explicaciones de código: su estilo "primero la causa, luego la solución" sirve para redactar notas técnicas y guías de resolución de errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: train loss 0.6208, eval loss 0.4077 (época 2) y precisión media de token 0.8947 en evaluación, además de un tiempo de entrenamiento de 2708 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 63 GB en bf16 para los 31.273 millones de parámetros; unos 32.6 GB con la cuantización GGUF Q8_0; unos 18.7 GB con Q4_K_M, más ~0.81 GB del proyector visual si se usa la modalidad de imagen.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o dos GPU de 24 GB en paralelo para Q8_0; RTX 4090 (24 GB) puede ejecutar Q4_K_M con holgura y Q8_0 solo con offloading parcial.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en tarjetas de 24 GB (RTX 3090, RTX 4090) o incluso en 16 GB con cuantizaciones más agresivas no publicadas en el repositorio.
- Opciones de despliegue: llama.cpp (con los GGUF y el `mmproj` para visión), transformers con safetensors, vLLM y TGI para el modelo fusionado; Ollama si se importa el GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qlaude 31B (este) | 31.273 M | 4096 (entrenamiento) | other | safetensors, GGUF | Ajuste LoRA de Gemma 4 31B orientado a código y diseño |
| Gemma 4 31B (base) | ~31.000 M | no disponible | licencia de Google (no disponible en detalle) | safetensors, GGUF | Modelo base multimodal sin el ajuste de estilo ni identidad |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables en la información disponible |

## Limitaciones y advertencias

- El ajuste se entrenó con solo 600 ejemplos y 2 épocas, por lo que el estilo aprendido puede ser frágil fuera de las distribuciones cubiertas (frontend, diseño, identidad).
- La ventana de contexto de entrenamiento es de 4096 tokens; no se garantiza un comportamiento correcto con contextos más largos aunque el modelo base los soporte.
- Los idiomas principales son ruso, inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior al del modelo base sin ajustar.
- Riesgo de alucinación en código: aunque el modelo tiende a dar archivos completos, no hay benchmarks que verifiquen la corrección funcional de lo generado; es imprescindible revisar y ejecutar el código antes de usarlo en producción.
- La licencia es "other" y no se detallan sus términos en la información disponible; es necesario consultar el repositorio y la licencia de Gemma 4 antes de cualquier uso comercial.
- La identidad inducida por el ajuste ("Qlaude 31B") puede entrar en conflicto con expectativas de atribución al modelo base; conviene documentarlo en aplicaciones de cara al usuario.
- No se han publicado evaluaciones de sesgo ni de seguridad; se desconoce el comportamiento en dominios sensibles.
- El repositorio ocupa 312.8 GB, lo que implica requisitos de almacenamiento considerables para descargar el modelo completo.

## Enlaces

- Modelo fusionado en Hugging Face: https://huggingface.co/lahyk/Qlaude-full
- Adaptador LoRA: https://huggingface.co/lahyk/Qlaude
- Cuantizaciones GGUF: https://huggingface.co/lahyk/Qlaude-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
