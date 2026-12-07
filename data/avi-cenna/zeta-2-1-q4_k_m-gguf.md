# avi-cenna/zeta-2.1-Q4_K_M-GGUF

## Resumen

Zeta-2.1-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Zeta-2.1, desarrollado originalmente por Zed Industries. Se trata de un modelo especializado en predicción de ediciones de código (edit-prediction y next-edit-suggestion), pensado para integrarse en editores de texto y entornos de desarrollo que sugieren la siguiente modificación que el programador va a realizar, no solo la siguiente línea a escribir. Esta conversión concreta la publica el usuario avi-cenna mediante el espacio GGUF-my-repo de ggml.ai, que automatiza la conversión de pesos originales a llama.cpp.

El modelo base cuenta con aproximadamente 8.250 millones de parámetros (8.250.462.208 según los safetensors del repositorio), lo que lo sitúa en la gama de 8B, un tamaño manejable para despliegue local en hardware de consumo. La cuantización Q4_K_M reduce el peso del repositorio a unos 5,1 GB, lo que facilita su ejecución en GPUs con 8 GB de VRAM o incluso en CPU con llama.cpp. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta ficha radica en que Zeta-2.1 aborda una tarea distinta de la generación de código convencional: la predicción de ediciones incrementales en el contexto de un editor. Frente a modelos que completan texto o generan funciones completas, Zeta-2.1 se orienta a sugerir el siguiente cambio en el buffer, una capacidad que encaja con el flujo de trabajo de asistentes tipo Zed o Cursor. El idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base zed-industries/zeta-2.1; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 8.250.462.208 (~8,25B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (esta conversión); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo zeta-2.1-q4_k_m.gguf); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y su tamaño de ~8,25B parámetros. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí se desprende de las etiquetas del repositorio es la orientación funcional: el modelo está entrenado o ajustado para tareas de edit-prediction y next-edit-suggestion, es decir, predecir la próxima edición en un contexto de código. Esta conversión GGUF se ha generado con llama.cpp a través del espacio GGUF-my-repo, sin que se documenten modificaciones adicionales sobre los pesos originales más allá de la cuantización Q4_K_M.

## Capacidades

- Predicción de la siguiente edición de código (next-edit-suggestion): sugiere modificaciones incrementales en el buffer de un editor, no solo completaciones de texto.
- Generación de texto y código en inglés, heredada del modelo base.
- Integración con llama.cpp mediante CLI y servidor (llama-cli, llama-server).
- Compatibilidad con text-generation-inference y transformers según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente de edición en IDE: el modelo predice la próxima edición que el desarrollador va a realizar sobre el archivo abierto, lo que permite ofrecer sugerencias contextuales más allá del autocompletado tradicional. Es adecuado por su entrenamiento específico en edit-prediction.
- Integración en editores tipo Zed o Cursor: al estar diseñado para next-edit-suggestion, encaja en el flujo de trabajo de editores que ofrecen sugerencias de refactorización o corrección en línea mientras se escribe.
- Despliegue local en estaciones de trabajo de desarrollo: con 5,1 GB en Q4_K_M, puede ejecutarse en un portátil con GPU de 8 GB o en CPU, lo que permite usar el modelo sin enviar código a servicios externos.
- Automatización de revisiones de código: el modelo puede sugerir cambios concretos sobre un diff o un fragmento, útil en pipelines de revisión asistida por IA donde se propone la siguiente modificación.
- Prototipado de herramientas de edición asistida: investigadores que trabajan en interfaces de programación asistida pueden usar esta cuantización para experimentar con bajo coste de hardware.
- Servidor de inferencia ligero: mediante llama-server con contexto configurable (por ejemplo, -c 2048), se puede exponer el modelo como servicio interno para herramientas de desarrollo del equipo.
- Educación y demostraciones: su tamaño reducido y licencia Apache 2.0 lo hacen adecuado para talleres y demos sobre predicción de ediciones sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (el archivo pesa ~5,1 GB y requiere memoria adicional para el contexto KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ámbito profesional, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (a partir del GGUF), text-generation-inference y transformers según las etiquetas; vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de predicción de ediciones, y no se dispone de benchmarks publicados para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés, por lo que su uso en castellano u otros idiomas no está garantizado.
- Tarea especializada: está orientado a edit-prediction y next-edit-suggestion; su rendimiento en generación de texto general o código desde cero puede ser inferior al de modelos generalistas del mismo tamaño.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al ser un modelo entrenado sobre código y texto en inglés puede reflejar sesgos presentes en esos datos.
- Riesgo de alucinación: como todo modelo generativo, puede proponer ediciones incorrectas o inventar APIs; requiere validación humana o tests automáticos en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base zed-industries/zeta-2.1 por si añade restricciones adicionales.
- Cuantización: Q4_K_M introduce pérdida de precisión respecto a los pesos originales en safetensors; para tareas sensibles puede ser preferible una cuantización mayor (Q5, Q6, Q8) o el modelo base.
- Contexto: la longitud de contexto no está documentada; el ejemplo de llama-server usa -c 2048, lo que sugiere que valores mayores deben validarse empíricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y no validada por la comunidad, por lo que su calidad debe verificarse antes de adoptarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avi-cenna/zeta-2.1-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/zed-industries/zeta-2.1
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
