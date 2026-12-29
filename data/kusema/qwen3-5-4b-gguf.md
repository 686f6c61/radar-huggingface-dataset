# kusema/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es un espejo (mirror) no modificado de la cuantización en formato GGUF del modelo Qwen3.5-4B de la familia Qwen, desarrollada por el equipo de Qwen (Alibaba Cloud). Lo publica el usuario kusema para su aplicación de dictado en Windows llamada Kusema, que ejecuta el modelo con llama.cpp sobre el ordenador del propio usuario para tareas de limpieza de dictado, notas de reuniones y preguntas. Es relevante porque sirve como copia íntegra con SHA-256 verificable, adecuada para despliegue local en equipos con recursos limitados.

El modelo base es un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), cuantizado a Q4_K_M en un único archivo de 3.032.091.584 bytes (unos 3,0 GB). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La información pública disponible de este repositorio es escasa: no incluye datos sobre contexto, idiomas, arquitectura detallada ni benchmarks.

El repositorio está orientado a la inferencia local con llama.cpp, no al entrenamiento. Han pasado de 0 descargas y 0 likes en el momento de la consulta, por lo que es un mirror recién creado y no una referencia estable de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Quantización Q4_K_M (formato GGUF); se desconoce si el repo original ofrece otras variantes |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-4B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

La información disponible indica que este repositorio es un mirror sin modificar de ggml-org/Qwen3.5-4B-GGUF (revisión `8d43d974efc48399cb58957ad49c8b26bf5a109c`), que a su vez cuantiza el modelo base Qwen/Qwen3.5-4B de Alibaba Cloud. El modelo base es, según su identificador, un transformer de 4,2 mil millones de parámetros. No se detallan en la model card ni en los metadatos del repositorio los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La cuantización Q4_K_M reduce los pesos a 4 bits por parámetro en la mayoría de las capas, con selección de tipo por capa para preservar las más sensibles, dando lugar a un archivo de 3,0 GB. Al ser un mirror, no se han introducido innovaciones técnicas propias; solo se reproduce el archivo original con su integridad verificada mediante SHA-256 (`217002fa8008ef4fc6d548353a3aebef055a96e6ff8e0e2c0953ef8254a89c14`).

## Capacidades

- Generación de texto en formato conversacional (`conversational`, `text-generation`), orientada a instrucciones de usuario.
- Compatibilidad con endpoints HTTP estilo OpenAI (etiqueta `endpoints_compatible`).
- El modelo está pensado para limpieza de dictado, resumen de notas de reuniones y respuesta a preguntas, según el uso que describe el autor del mirror.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Determinadas versiones de modelos Qwen incorporan etiquetas think para razonamiento extendido, pero no se confirma en esta ficha si Qwen3.5-4B las utiliza; no hay datos al respecto.

## Casos de uso

- Limpieza y formateo de dictado: Kusema lo emplea para convertir la transcripción bruta de voz a texto con puntuación y estructura corregidas, ejecutándose en local con llama.cpp. La salida es un borrador que el usuario revisa.
- Generación de notas de reuniones: el modelo puede transformar transcripciones de reuniones en un resumen estructurado con puntos de acción, dentro de la misma aplicación de escritorio y sin conexión a servicios en la nube.
- Preguntas y respuestas locales sobre el equipo del usuario: al correr sobre CPU/GPU del propio PC, permite consultas privadas sin enviar datos a un servidor externo, con aproximadamente 3 GB de archivo de pesos.
- Asistente de escritorio en aplicaciones de productividad: integración como modelo de chat local para autocompletar, reformular y redactar textos breves en el sistema operativo del usuario, gracias a su tamaño reducido.
- Prototipación y pruebas de enrutamiento a endpoints: al estar etiquetado como `endpoints_compatible`, puede montarse detrás de un servidor local compatible con la API de OpenAI para pruebas de agentes y pipelines antes de migrar a un modelo mayor.
- Evaluación comparativa de cuantizaciones: el archivo Q4_K_M permite medir cuánto degrada la cuantización a 4 bits el rendimiento del Qwen3.5-4B original frente a versiones en punto flotante en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,2–3,5 GB en configuración Q4_K_M (archivo de 3,0 GB más cabeceras y buffers de contexto), aunque la necesidad real depende de la longitud de contexto, no informada.
- GPU recomendadas: no disponible explícitamente; por tamaño, modelos con 4–8 GB de VRAM (RTX 3050/3060, GTX 1650 Super, etc.) deberían poder cargarlo con contexto moderado.
- Cabe en GPUs de consumo: sí, en tarjetas con al menos 4 GB de VRAM (por ejemplo, RTX 3050 6 GB, RTX 3060 6/12 GB, RTX 4060 8 GB) siempre que se limite el contexto; en CPU, con algo más de 4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (formato GGUF), servidor compatible con la API de OpenAI; no se mencionan vLLM, Ollama, TGI ni otros en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusema/Qwen3.5-4B-GGUF (Q4_K_M) | 4.205.751.296 | No disponible | No disponible | Apache 2.0 | GGUF en este mirror; original en ggml-org/Qwen3.5-4B-GGUF |
| ggml-org/Qwen3.5-4B-GGUF | 4.205.751.296 (modelo base) | No disponible | No disponible | Apache 2.0 | Hugging Face, revisión `8d43d974efc48399cb58957ad49c8b26bf5a109c` |
| Qwen/Qwen3.5-4B | 4.205.751.296 | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base original) |

No se dispone de información sobre otros modelos comparables de la misma categoría ni de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; en general los modelos Qwen heredan sesgos de sus datos de entrenamiento, pero no hay documentación específica en este repo.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la model card advierte que las salidas son borradores que el usuario debe revisar.
- Limitaciones de contexto o idioma: el campo de idiomas no está informado y la longitud de contexto tampoco; no debe asumirse soporte multilingüe ni contexto largo sin verificar la model card de Qwen/Qwen3.5-4B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, conservando avisos de licencia y atribución.
- Es un mirror no oficial de la aplicación Kusema: no debe asumirse mantenimiento a largo plazo, ni existen garantías de actualización. Para producción se recomienda usar el repositorio original ggml-org/Qwen3.5-4B-GGUF.
- El modelo no fue entrenado por Kusema y sus autores no están afiliados a Qwen/ggml-org.
- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo base en punto flotante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusema/Qwen3.5-4B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Mirror de referencia ggml-org: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF/tree/8d43d974efc48399cb58957ad49c8b26bf5a109c
- Aplicación Kusema: https://github.com/neulinc/kusema
