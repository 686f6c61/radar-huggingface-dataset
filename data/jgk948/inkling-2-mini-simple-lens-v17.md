# jgk948/inkling-2-mini-simple-lens-v17

## Resumen

Inkling-2-Mini Simple Lens v17 es un artefacto de interpretabilidad mecanística publicado por el usuario jgk948 en Hugging Face, no un modelo de lenguaje completo. Consiste en un conjunto de mapas residuales lineales de bajo rango (rank 12) que actúan sobre las activaciones internas de un modelo base denominado "inkling-2-mini", en visitas concretas de su pasada de cómputo (pass 2 y pass 3 temprana). El objetivo es aproximar el comportamiento de una "lente" (lens) que permita leer o intervenir en estados ocultos del modelo base de forma barata y estable.

El artefacto se enmarca en el NDIF Looped Lens Challenge, un reto de investigación sobre interpretabilidad de modelos con cómputo recurrente o "looped". Cada visita ocupa unos 112 KB en fp16 y el paquete completo pesa 1,10 MB en el repositorio. La formulación es una transformación residual escala-invariante: `h' = h + ((rms_norm(h) @ A_v) @ B_v + b_v) * rms(h)`, con matrices A_v y B_v de rango 12 por visita.

Es relevante para investigadores que trabajan en interpretabilidad de transformers recurrentes o de múltiples pasadas, porque ofrece una aproximación lineal compacta y reutilizable a la dinámica de estados ocultos en visitas específicas, entrenada sobre unos 20.000 ejemplos de dominio abierto con fuga estricta cero. No es un modelo generativo y no debe evaluarse como tal: su utilidad es analítica y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas residuales lineales de bajo rango (rank 12) por visita, aplicados sobre activaciones de un modelo base (inkling-2-mini) |
| Parametros totales | No disponible (artefacto de 1,10 MB en fp16; ~112 KB por visita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con ejemplos de hasta 256 tokens) |
| Tipos de cuantizacion | No disponible (pesos en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0,0 GB; presumiblemente tensores fp16, formato no especificado) |

## Arquitectura y entrenamiento

El artefacto no es un transformer ni un SSM: es un conjunto de transformaciones residuales lineales de bajo rango que se aplican sobre el estado oculto `h` en visitas concretas del modelo base. La fórmula `h' = h + ((rms_norm(h) @ A_v) @ B_v + b_v) * rms(h)` normaliza el estado con RMSNorm, lo proyecta a través de dos matrices de rango 12 (A_v y B_v) y lo reescala por la norma RMS original, preservando la invariancia de escala. Las visitas incluidas son `[21, 23, 24, 25, 26, 27, 28, 29, 31, 36]`, correspondientes a la pasada 2 y a la pasada 3 temprana.

El entrenamiento se realizó sobre aproximadamente 20.000 ejemplos de dominio abierto con fuga estrictamente cero, procedentes de TriviaQA, MuSiQue, SQuAD con párrafo completo, GSM8K, chat multi-turno y reglas few-shot de dominio abierto, con secuencias de hasta 256 tokens. No se documentan detalles sobre función de pérdida, optimizador, número de pasos ni procedimiento de validación más allá de la descripción del dataset.

## Capacidades

- Aproximación lineal de la dinámica de estados ocultos en visitas específicas del modelo base inkling-2-mini.
- Lectura e intervención sobre activaciones internas con coste computacional mínimo (rank 12, 112 KB por visita).
- Preservación de la invariancia de escala mediante normalización RMS, lo que facilita su aplicación sobre estados con magnitudes variables.
- Cobertura de diez visitas concretas (pass 2 y pass 3 temprana), no de todas las capas ni visitas del modelo.
- Entrenado sobre tareas de razonamiento de un salto y multi-salto, matemáticas y chat, lo que sugiere utilidad en análisis de trazas de razonamiento.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales por sí mismo.
- No se documentan capacidades multilingües ni modo "thinking".

## Casos de uso

- Análisis de circuitos en modelos recurrentes: aplicar las lentes sobre las visitas 21 a 36 para rastrear cómo evoluciona la representación de una entidad a lo largo de las pasadas y localizar dónde se consolida la información.
- Intervención controlada en inferencia: sustituir o modular el estado oculto en una visita concreta para medir el efecto causal sobre la respuesta final, con un coste de 112 KB por visita.
- Validación de hipótesis de interpretabilidad: comparar la aproximación lineal de rango 12 con la dinámica real del modelo base para cuantificar cuánta no linealidad hay en cada visita.
- Reproducción de experimentos del Looped Lens Challenge: servir como baseline compacto para el equipo loop-cartography y para comparaciones con otras lentes del reto.
- Estudio de razonamiento multi-salto: usar los ejemplos de MuSiQue y TriviaQA del entrenamiento para analizar en qué visitas se resuelven las cadenas de dos o más saltos.
- Depuración de fallos en tareas matemáticas: inspeccionar las visitas 21 a 36 en ejemplos de GSM8K para identificar estados asociados a errores aritméticos.
- Docencia e investigación reproducible: artefacto de 1,10 MB y licencia MIT que permite montar experimentos de interpretabilidad en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el artefacto: despreciable (1,10 MB en fp16); el coste real depende del modelo base inkling-2-mini, cuyas dimensiones no se documentan.
- GPU recomendadas: cualquier GPU consumer reciente basta para cargar las lentes; el modelo base determinará el requisito real.
- Cabe en cualquier GPU consumer, e incluso en CPU, para la parte de las lentes.
- Opciones de despliegue: carga directa con PyTorch o safetensors; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, y no tendría sentido al no ser un modelo generativo.
- Latencia y throughput: no disponibles; la operación por visita es una multiplicación de rango 12, de coste O(d * 12) por token.

## Comparativa con modelos similares

No disponible. No se conocen artefactos comparables de lentes lineales de bajo rango publicados con especificaciones verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal produciría resultados sin sentido.
- Solo cubre diez visitas concretas; no aproxima la totalidad de la dinámica del modelo base.
- La aproximación es lineal y de rango 12, por lo que no captura no linealidades ni interacciones de alto orden en los estados ocultos.
- Entrenado con secuencias de hasta 256 tokens; su comportamiento más allá de esa longitud no está validado.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida; trátese como artefacto experimental.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez, al no ser un modelo generativo.
- Licencia MIT permite uso comercial del artefacto, pero el modelo base inkling-2-mini puede tener su propia licencia no especificada aquí.
- Los resultados de búsqueda web proporcionados no guardan relación con el modelo y no aportan información adicional.

## Enlaces

- Hugging Face: https://huggingface.co/jgk948/inkling-2-mini-simple-lens-v17
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
