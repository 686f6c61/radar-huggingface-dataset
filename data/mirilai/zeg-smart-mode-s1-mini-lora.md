# MirilAI/Zeg-Smart-Mode-S1-mini-LoRA

## Resumen

Zeg Smart Mode S1-mini LoRA es un adaptador LoRA de rango 16 desarrollado por MirilAI sobre el modelo base S1-mini de Superwhisper (a su vez derivado de Qwen3-0.6B). Su propósito es actuar como un editor local de texto para dictado: recibe una transcripción, aplica correcciones habladas y redacta un mensaje en el idioma del hablante, que el usuario revisa antes de insertarlo. Es un modelo especializado en edición de texto y dictado multilingüe, no un modelo de propósito general.

El adaptador se distribuye en formato GGUF (20.212.032 bytes) y se aplica sobre el archivo base `s1-mini-q4_k_m.gguf` mediante llama.cpp con escala 1.0. El modelo base emplea la arquitectura de Qwen3-0.6B y el sistema completo está pensado para ejecutarse de forma local en la aplicación Zeg, sin descargas en tiempo de ejecución.

Su relevancia radica en que ofrece una solución de edición de dictado multilingüe (25 idiomas) completamente local y de tamaño reducido, entrenada exclusivamente con datos sintéticos (168.960 pares de dictado en 25 idiomas) sin grabaciones de usuarios ni transcripciones privadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre Qwen3-0.6B (modelo base S1-mini) |
| Parametros totales | 10.092.544 parámetros del adaptador (196 objetivos); tamaño del modelo base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (según la aplicación Zeg) |
| Tipos de cuantizacion | Base en Q4_K_M; adaptador en GGUF |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | s1-mini-license (incluye Apache 2.0 y una cláusula adicional de nombramiento) |
| Formato de pesos | GGUF (adaptador y base) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y 10.092.544 parámetros distribuidos en 196 objetivos, entrenado sobre tensores reconstruidos a partir del GGUF desplegado del modelo base S1-mini (arquitectura Qwen3-0.6B). El checkpoint seleccionado se entrenó con 168.960 pares de dictado sintéticos distintos en 25 idiomas, sin usar grabaciones de usuarios ni transcripciones privadas.

La selección del checkpoint se realizó mediante comprobaciones de desarrollo y validación ponderadas hacia inglés, francés, alemán y neerlandés. El segundo checkpoint pasó 1.085 de 1.184 casos de validación y, en un panel ciego sintético independiente, 1.833 de 2.112 con 141 alertas factuales potenciales. Un tercer checkpoint posterior obtuvo 1.848 aprobaciones y 117 alertas en ese panel, pero se mantuvo la selección original. El adaptador solo procesa texto; no incluye capacidades de audio.

## Capacidades

- Edición de texto de dictado: recibe una transcripción y aplica correcciones habladas.
- Redacción de mensajes en el idioma del hablante a partir de la transcripción.
- Soporte multilingüe en 25 idiomas europeos.
- Procesamiento local mediante llama.cpp con el par de archivos GGUF indicado.
- Aplicación de adaptador LoRA a escala 1.0 con decodificación greedy y parada en fin de generación.
- Límite de 672 tokens generados y contexto de 4.096 tokens en la aplicación Zeg.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Dictado de mensajes en la aplicación Zeg: el usuario dicta, el modelo aplica correcciones habladas y redacta un borrador en su idioma que se compara con el original antes de insertarlo.
- Edición de transcripciones multilingües: al soportar 25 idiomas, permite corregir y reformular transcripciones en entornos de trabajo con varios idiomas sin depender de servicios en la nube.
- Corrección de nombres, cifras y fechas dictadas: el modelo puede aplicar correcciones explícitas mencionadas por el hablante, aunque el usuario debe verificar esos elementos contra el original.
- Redacción asistida de mensajes cortos: con un máximo de 672 tokens generados, es adecuado para borradores breves de correo, chat o notas.
- Integración en aplicaciones de escritorio locales: el par GGUF con llama.cpp permite incrustar la edición de dictado en herramientas sin conexión.
- Flujos de revisión con "mantener el original": el diseño exige comparar el borrador con la transcripción original, útil en entornos donde una reescritura fluida podría alterar condiciones o destinatarios.
- Evaluación de calidad de dictado en varios idiomas: los paneles sintéticos y las comprobaciones automáticas permiten usar el adaptador como referencia en pruebas de edición de texto.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Validación (ponderada a en, fr, de, nl) | 1.085 de 1.184 casos aprobados |
| Panel ciego sintético independiente | 1.833 de 2.112 aprobados, con 141 alertas factuales potenciales |
| Tercer checkpoint (no seleccionado) en el mismo panel | 1.848 aprobados, 117 alertas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores son comprobaciones automáticas de texto sobre ejemplos generados y pueden verse inflados por patrones compartidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del modelo base no se especifica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base es Qwen3-0.6B cuantizado en Q4_K_M, pero no se confirma en la información el requisito exacto.
- Opciones de despliegue: llama.cpp (carga del par `s1-mini-q4_k_m.gguf` + `SmartEditor.gguf` con escala 1.0); aplicación Zeg compilada desde código fuente.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: tokenizar el prefijo y el sufijo con tokens especiales activados y la transcripción por separado sin tokens especiales, sin añadir token BOS; concatenar los IDs en ese orden; decodificación greedy y parada en fin de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zeg Smart Mode S1-mini LoRA | 10.092.544 (adaptador LoRA) | 4.096 tokens | s1-mini-license (Apache 2.0 + cláusula de nombramiento) | Hugging Face (GGUF) |
| S1-mini (Superwhisper) | No disponible | No disponible | S1-mini terms | Hugging Face (GGUF) |
| Qwen3-0.6B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos con alternativas de la misma categoría (editores de dictado locales) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y pérdida de información: una reescritura fluida puede perder una condición, elegir la persona equivocada o deshacer una corrección; se recomienda conservar el original y comparar.
- Casos especialmente riesgosos: mensajes largos, retractaciones, fechas, titularidad y cambios de plan.
- La calidad varía entre idiomas y depende de lo que el reconocedor haya transcrito.
- El adaptador solo procesa texto; no incluye reconocimiento de voz.
- Los resultados de validación son comprobaciones automáticas sobre ejemplos sintéticos y pueden no reflejar el comportamiento en producción.
- Restricciones de licencia: la licencia s1-mini-license incluye Apache 2.0 más una cláusula adicional de nombramiento; deben preservarse el nombre original y la atribución.
- El modelo es un derivado de S1-mini de Superwhisper, basado en Qwen3-0.6B; deben respetarse también los términos de la licencia de Qwen.
- No se han publicado datos de sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MirilAI/Zeg-Smart-Mode-S1-mini-LoRA
- Modelo base S1-mini GGUF: https://huggingface.co/superwhisper/s1-mini-GGUF
- Repositorio Zeg: https://github.com/stephansturges/Zeg
- Guía de compilación de Zeg: https://github.com/stephansturges/Zeg/blob/main/Documentation/BUILDING.md
- Constructor de prompt: https://github.com/stephansturges/Zeg/blob/main/Sources/ZegApp/SmartMessage.swift
- Worker Metal: https://github.com/stephansturges/Zeg/blob/main/Research/SmartMode/AdapterWorker.cpp
- Archivo base Q4_K_M: https://huggingface.co/superwhisper/s1-mini-GGUF/blob/8eab4779866f477ae6e7f237ca45fc2c65153f50/s1-mini-q4_k_m.gguf
