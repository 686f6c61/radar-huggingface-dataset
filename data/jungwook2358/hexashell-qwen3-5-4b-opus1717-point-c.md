# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-C

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-C es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 bajo el paraguas del proyecto HexaShell. El modelo está especializado en robótica: su tarea concreta es predecir valores numéricos y su terminador `<NUM>` a partir de una llamada a herramienta enmascarada y del prefijo actual, lo que corresponde a un rol de "Point C" dentro de un protocolo de generación de acciones para agentes robóticos.

El entrenamiento parte de Qwen3.5-4B con el codificador de visión y el merger congelados, y utiliza un corpus de 1.717 pares tarea-semilla exitosos de la colección original LIBERO, lo que da un total de 11.268 ejemplos procesados en 353 actualizaciones del optimizador durante una época. El modelo se distribuye en BF16 con su procesador asociado y licencia Apache 2.0.

Su relevancia es acotada pero específica: no es un modelo de propósito general, sino un componente de un pipeline mayor (HexaShell) que requiere instrucciones de rol y un protocolo de generación concretos para funcionar correctamente. Es un ejemplo de ajuste fino muy especializado sobre un modelo base multimodal de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3.5-4B; codificador de visión y merger congelados durante el ajuste) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un transformer de 4.539 millones de parámetros con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). Durante el ajuste fino supervisado se congelaron tanto el codificador de visión como el merger, de modo que la adaptación se concentra en las capas de lenguaje y en el comportamiento de generación de la llamada a herramienta.

El corpus de entrenamiento procede de 1.717 pares tarea-semilla exitosos de la colección original LIBERO, de los cuales este rol (Point C) consume 11.268 ejemplos en 353 actualizaciones del optimizador, con batch global de 32 y batch final parcial, durante una única época. El corpus incluye 66 episodios con índices de estado inicial 25 o 26, un detalle que el autor señala explícitamente como relevante al interpretar comparativas. No se documenta uso de RLHF ni DPO; se trata de SFT puro.

La innovación técnica del ajuste es el formato de salida: el modelo predice cada valor numérico junto con su terminador `<NUM>` a partir de la llamada a herramienta enmascarada completa y del prefijo actual. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen-texto) heredada de Qwen3.5-4B.
- Predicción estructurada de valores numéricos con terminador `<NUM>` dentro de llamadas a herramienta enmascaradas.
- Soporte de tool calling / function calling en el formato específico del protocolo HexaShell.
- Capacidad de agente en un flujo multi-paso: el rol Point C consume el prefijo y la llamada enmascarada para completar valores numéricos.
- Capacidades multilingües: no disponibles / no documentadas.
- Capacidades especiales: rol específico de robótica dentro de HexaShell; requiere las instrucciones de rol y el protocolo de generación correspondientes.

## Casos de uso

- Planificación de acciones robóticas en simulación: el modelo completa los parámetros numéricos de una llamada a herramienta enmascarada a partir del prefijo, lo que permite generar acciones concretas en entornos LIBERO antes de validarlas en simulación.
- Evaluación de políticas de manipulación: al estar entrenado sobre 1.717 pares tarea-semilla exitosos de LIBERO, sirve para reproducir y comparar trayectorias de referencia en tareas de manipulación.
- Componente de un pipeline de agente multi-paso: dentro de HexaShell, Point C actúa como el paso que rellena valores numéricos de una llamada a herramienta, integrándose con otros roles del mismo protocolo.
- Generación de datos sintéticos de acciones: puede producir secuencias numéricas etiquetadas con `<NUM>` para ampliar datasets de robótica en simulación.
- Validación de protocolos de generación: útil para probar el formato de llamada a herramienta enmascarada y el terminador `<NUM>` antes de desplegar el pipeline completo.
- Investigación en SFT especializado: como caso de estudio de ajuste fino con codificador de visión congelado sobre un modelo multimodal de 4B para una tarea numérica estructurada.
- Análisis de sensibilidad a estados iniciales: el autor señala 66 episodios con índices 25 o 26, lo que permite estudiar el efecto de esos estados iniciales en las comparativas de tareas y entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.539 millones de parámetros en BF16, el peso ronda los 9,1 GB (tamaño del repo), por lo que se necesita al menos ~10-12 GB de VRAM en BF16 contando overhead de activaciones y contexto.
- GPU recomendadas: no documentadas por el autor; por tamaño, encajan GPUs de 16-24 GB (RTX 4090, A10, L4) en BF16, y GPUs de 8-12 GB con cuantización a 8 o 4 bits.
- Cabe en consumer GPU: sí, en GPUs de 16 GB o más en BF16; en 8-12 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI. El pipeline es `image-text-to-text` y el repo es `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-C | 4.539 M | no disponible | Robótica (Point C, tool call enmascarada) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | Multimodal general | no disponible en esta ficha | Hugging Face |
| Alternativas de robótica SFT sobre modelos 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo es válido dentro del protocolo HexaShell con las instrucciones de rol y el protocolo de generación correspondientes; fuera de ese contexto su comportamiento no está garantizado.
- Sesgos conocidos: no documentados, pero el corpus proviene exclusivamente de LIBERO, lo que limita la generalización a otros entornos o tareas.
- Riesgo de alucinación: no evaluado; al predecir valores numéricos estructurados, errores en los números pueden traducirse en acciones inválidas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Caveat de producción: el autor advierte explícitamente de validar las acciones generadas en simulación antes de cualquier uso en hardware real.
- El corpus incluye 66 episodios con índices de estado inicial 25 o 26; las comparativas deben interpretarse en el contexto de las tareas y entornos evaluados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Debe usarse la misma revisión para el modelo y el procesador.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-C
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
