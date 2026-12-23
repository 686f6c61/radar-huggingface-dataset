# latentport/LPCompact-Gemma-4-31B-it

## Resumen

LPCompact-Gemma-4-31B-it es un componente de compactación de memoria de atención (KV-cache) entrenado por Simon P. Villani (proyecto LatentPort) para el modelo base google/gemma-4-31B-it. No es un modelo de lenguaje completo: el repositorio contiene únicamente un selector aprendido (`model.safetensors`) que decide qué entradas del historial de atención global conservar cuando el contexto supera la ventana nativa, expuesto mediante la API `state.compact()` de la librería LatentPort.

El selector puntúa los valores de atención global en las capas 5, 29 y 59 y guía la recolección de claves y valores en las diez capas de atención global del modelo, manteniendo intactas las ventanas deslizantes de las otras cincuenta capas, así como las posiciones originales y el reloj lógico de continuación. La compactación se activa a partir de 65.536 posiciones físicas con una ratio por defecto de 8 (configurable a 4), preservando siempre las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones.

Su relevancia radica en que reduce el almacenamiento KV de atención en inferencias de contexto largo (hasta 131.072 tokens en la evaluación publicada) sin modificar los pesos del modelo base, con una pérdida mínima en tareas de recuperación sintéticas según los datos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre transformer Gemma 4 (capas globales + sliding-window attention) |
| Parámetros totales | 786.689 (solo el selector; los pesos del base google/gemma-4-31B-it se distribuyen por separado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado hasta 131.072 tokens; activación de la compactación a partir de 65.536 posiciones físicas |
| Tipos de cuantización | Compatible con BF16, NF4 y GGUF (según tags del repositorio); el backend cualificado es BF16 |
| Idiomas soportados | No disponible (heredados del modelo base, no declarados en el repositorio) |
| Licencia | Apache-2.0 para el selector y el código LatentPort; los pesos base de Gemma mantienen su licencia upstream |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` con arquitectura, política y huellas de checkpoint |

## Arquitectura y entrenamiento

El componente es un selector aprendido que opera sobre los estados de atención del modelo base congelado. Puntúa los valores de atención global en las capas 5, 29 y 59 y, a partir de esas puntuaciones, decide qué claves y valores históricos se conservan en las diez capas de atención global, mientras las cincuenta capas restantes mantienen su ventana deslizante nativa. La política por defecto aplica una ratio de compactación de 8, preserva las primeras y últimas 512 posiciones y establece un suelo de 1.024 posiciones; las historias cortas no se modifican.

El entrenamiento se realizó sobre el modelo BF16 congelado, que aportó todas las características y la supervisión derivada de la atención. Hubo un calentamiento con etiquetas de registro usando 16 historias independientes de 16K y 256 actualizaciones AdamW, seguido de un entrenamiento de utilidad con 32 historias adicionales de 16K, 32K, 64K y 128K, 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado consume únicamente tensores de estado.

## Capacidades

- Compactación de KV-cache en contexto largo mediante `state.compact()`, con ratio configurable (por defecto 8, opción 4 para retener más memoria).
- Preservación de las primeras y últimas 512 posiciones del historial, con suelo de 1.024 posiciones.
- Soporte de `append`, guardado/carga y bifurcación (`fork`) del estado compactado.
- Controles de capacidad a nivel de sesión para reservar espacio a nueva entrada.
- Carga con streaming de capas decodificadoras congeladas desde memoria host.
- Compatibilidad declarada con BF16, NF4 y GGUF; el camino cualificado es inferencia de texto BF16 de secuencia única.
- No dispone de capacidades propias de generación, tool calling, agentes o visión: esas capacidades dependen del modelo base google/gemma-4-31B-it.

## Casos de uso

- Recuperación de información en repositorios de código: el selector conserva entradas relevantes de las capas globales para responder consultas de funciones en historiales de 65K-131K tokens; en la evaluación del autor la tarea "Repository function lookup" mantuvo 32/32 aciertos con compactación 8×.
- Búsqueda de registros estructurados en documentos largos: la tarea "Structured record lookup" mantuvo 32/32 aciertos, lo que lo hace adecuado para consultas sobre tablas o registros extensos donde el contexto excede la ventana nativa.
- Seguimiento de decisiones recientes en conversaciones largas: la tarea "Latest decision" retuvo 30/32 aciertos con 8× de compactación, útil en asistentes con historial extenso donde prima el estado más reciente.
- Consultas de dos saltos sobre documentación: la tarea "Two-hop document lookup" pasó de 24/32 a 27/32 con compactación, lo que sugiere utilidad en preguntas que requieren combinar dos fragmentos distantes del historial.
- Reducción de memoria en despliegues vLLM de contexto largo: al disminuir el almacenamiento KV de atención en las capas globales, permite servir secuencias de 128K con menor huella de memoria en GPU.
- Evaluación y experimentación en investigación sobre compresión de contexto: el repositorio incluye configuración con huellas de checkpoint y revisión del base, lo que facilita reproducir experimentos de compactación sobre Gemma 4 31B.

## Benchmarks y rendimiento

Resultados publicados por el autor (un seed de entrenamiento, tareas sintéticas de recuperación, decodificación greedy, respuesta correcta requiere todos los tokens canónicos y token de parada válido):

| Tokens de historial | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 61/64 | 61/64 | 59/61 |
| 131.072 | 59/64 | 60/64 | 57/59 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 32/32 | 30/32 | 2 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 24/32 | 27/32 | 2 | 5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Gemma 4 31B (BF16) más el estado KV compactado. El selector en sí tiene 786.689 parámetros.
- GPU recomendadas: no disponible en la información proporcionada; el backend cualificado es CUDA PyTorch con BF16.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 31B en BF16 no cabe en GPU de consumo típicas, y el repositorio no declara requisitos concretos.
- Opciones de despliegue: LatentPort 0.4.6 o superior con Python 3.11+ y dependencias CUDA PyTorch BF16; el loader puede hacer streaming de capas decodificadoras congeladas desde memoria host. Los tags mencionan vLLM, NF4 y GGUF, pero el camino cualificado es BF16 de secuencia única.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de compactación de KV-cache para Gemma 4 31B con datos de parámetros, contexto y licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea; en "Latest decision" se perdieron 2 aciertos de 32.
- Reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Los resultados provienen de un único seed de entrenamiento y de tareas sintéticas de recuperación.
- El camino cualificado es inferencia de texto BF16 de secuencia única; no hay validación publicada para otros backends o configuraciones.
- Licencia Apache-2.0 para el selector y el código LatentPort, pero los pesos base de Gemma y las dependencias del runtime mantienen sus licencias upstream, que deben revisarse para uso comercial.
- El repositorio no declara idiomas soportados ni pipeline; esas características dependen del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
