# BrokenArkStudios/Broken-Ark-Storyteller-LiteRT

## Resumen

Broken Ark Storyteller 2B Turbo es una adaptación del modelo Gemma 4 E2B de Google, publicada por Broken Ark Studios y convertida al formato LiteRT-LM (`.litertlm`) para ejecutarse en el chip gráfico de teléfonos Android mediante el motor LiteRT-LM. Está diseñado específicamente para narración interactiva y juegos de rol, y es el modelo que la app AI Storyteller descarga automáticamente para generar historias en el dispositivo.

El modelo tiene 2.600 millones de parámetros (2B) y una ventana de contexto de 12.288 tokens, ampliada respecto al original para soportar historias largas. Los pesos están cuantizados a 4 bits en bloques de 32, con memoria de historia y activaciones en 16 bits. Según el autor, en un Galaxy S23 Ultra lee historias unas 10 veces más rápido y escribe unas 2 veces más rápido que la versión GGUF del mismo modelo ejecutada en CPU con llama.cpp.

La relevancia de esta ficha es doble: por un lado, muestra un caso real de despliegue de un LLM en móvil con aceleración GPU vía OpenCL; por otro, ilustra cómo se modifica un modelo base para eliminar rechazos en ficción y adaptarlo a un dominio concreto (storytelling y roleplay). La licencia es Apache 2.0, heredada de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E2B; detalles internos no disponibles) |
| Parametros totales | 2B (2.600 millones, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens |
| Tipos de cuantizacion | 4 bits en bloques de 32 (pesos); 16 bits en memoria de historia y activaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es una versión modificada de Google Gemma 4 E2B, por lo que hereda la arquitectura transformer del modelo base. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la adaptación de Broken Ark Studios.

Las modificaciones declaradas por el autor son tres: ajuste de los rechazos (refusals) para que el modelo no rechace contenido de ficción; conversión al formato `.litertlm` con cuantización 4-bit en bloques de 32, memoria de historia y activaciones en 16 bits, y lectura del prompt en fragmentos de 128 tokens; y ampliación del contexto a 12.288 tokens. La compilación se hizo sin los kernels de atención fusionados para GPU, porque provocan fallos en algunos drivers Adreno. El formato de chat es el de Gemma 4 (`<|turn>user … <turn|>`).

## Capacidades

- Generación de texto orientada a narración de historias, ficción interactiva y roleplay.
- Mantenimiento de contexto largo (12.288 tokens) para continuidad narrativa en historias extensas.
- Escritura de ficción madura cuando el contenido adulto está habilitado en la app (solo personajes adultos).
- Ejecución en dispositivo (on-device) en Android con aceleración por GPU vía OpenCL o por CPU.
- Soporte de formato de chat Gemma 4.
- Capacidades multilingües: solo inglés.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles según la información proporcionada.
- Modo de visión, audio o thinking: no disponibles según la información proporcionada.

## Casos de uso

- Juegos de ficción interactiva en móvil: el modelo gestiona turnos de narración con coherencia gracias a su ventana de 12.288 tokens, suficiente para mantener personajes, trama y escenario a lo largo de sesiones largas.
- Aplicaciones de roleplay conversacional: el ajuste de rechazos permite generar diálogos y escenas de ficción sin bloqueos innecesarios, manteniendo el filtrado en la capa de aplicación.
- Generación de historias por capítulos: la lectura del prompt en fragmentos de 128 tokens y el contexto ampliado facilitan continuar narrativas largas sin perder el hilo.
- Despliegue on-device sin conexión: al ejecutarse en GPU del teléfono con LiteRT-LM, permite experiencias narrativas privadas y sin latencia de red, útil en apps de entretenimiento offline.
- Prototipado de motores de juego narrativo: desarrolladores pueden integrar el `.litertlm` en apps Android propias para experimentar con generación de texto local.
- Evaluación de cuantización 4-bit en móvil: sirve como referencia práctica para medir rendimiento de un modelo 2B cuantizado en hardware consumer (GPU móvil) frente a CPU con llama.cpp.
- Base para fine-tuning de dominio narrativo: al estar bajo Apache 2.0, puede reutilizarse como punto de partida para ajustes específicos de escritura creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es cualitativo y comparativo: en un Galaxy S23 Ultra, el modelo lee historias aproximadamente 10 veces más rápido y escribe aproximadamente 2 veces más rápido que la versión GGUF del mismo storyteller ejecutada en CPU con llama.cpp. No se indican tokens por segundo ni latencias absolutas.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `.litertlm` ocupa 2,6 GB; se recomienda Android con 8 GB o más de RAM según el autor.
- GPU recomendadas: chip gráfico del teléfono vía OpenCL (probado en Galaxy S23 Ultra) o CPU como alternativa.
- Cabe en GPU consumer de escritorio: no está pensado para ese escenario; el formato LiteRT-LM está orientado a dispositivos móviles Android.
- Opciones de despliegue: LiteRT-LM 0.19 o superior (motor principal). Existe una versión GGUF en el repositorio hermano `Broken-Ark-Storyteller-GGUF` para usar con llama.cpp.
- Latencia y throughput: no se publican cifras absolutas; solo la comparación relativa frente a GGUF en CPU mencionada arriba.
- Nota técnica: la compilación omite los kernels de atención fusionados para GPU por incompatibilidad con algunos drivers Adreno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Broken Ark Storyteller 2B Turbo | 2B | 12.288 | `.litertlm` (4-bit) | Apache 2.0 | Storytelling en móvil |
| Gemma 4 E2B (base) | 2B | no disponible | no disponible | Apache 2.0 | Propósito general |
| Broken-Ark-Storyteller-GGUF | 2B (mismo linaje) | no disponible | GGUF | Apache 2.0 | Storytelling (CPU, llama.cpp) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. La comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El ajuste de rechazos permite generar ficción madura; en producción es responsabilidad de la aplicación aplicar filtros y controles de edad.
- Riesgo de alucinación inherente a modelos de 2B; no se han publicado evaluaciones de fidelidad narrativa.
- El modelo está optimizado para storytelling y roleplay, no para tareas generales de razonamiento, código o matemáticas.
- Licencia Apache 2.0: uso comercial permitido, pero Broken Ark Studios no está afiliado ni respaldado por Google; se prohíbe explícitamente contenido sexual con menores y cualquier uso ilegal.
- Dependencia de LiteRT-LM 0.19 o superior y del formato de chat Gemma 4; la integración en otros motores requiere la versión GGUF.
- La omisión de kernels de atención fusionados para GPU puede reducir el rendimiento en algunos dispositivos, aunque evita fallos en drivers Adreno.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-LiteRT
- Repositorio GGUF hermano: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-GGUF
- LiteRT-LM (motor): https://github.com/google-ai-edge/LiteRT-LM
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio del autor: https://brandonmysliwiec.com/games/index.html
