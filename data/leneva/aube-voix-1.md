# leneva/aube-voix-1

## Resumen

Aube voice 1 es una adaptación del modelo de síntesis de voz Supertonic 3 de Supertone Inc., preparada por el autor leneva para ejecutarse dentro de la aplicación Aube directamente en dispositivos móviles. El modelo parte de los pesos originales de Supertonic 3 y aplica una serie de modificaciones orientadas a la inferencia en el teléfono: almacenamiento de pesos en precisión de 16 bits divididos en partes, reescritura de convoluciones de anchura 1 como productos matriciales e integración fija de la preconfiguración de voz F5 y de las máscaras constantes.

Se distribuye en formato ONNX bajo el pipeline text-to-speech y se publica con la licencia OpenRAIL heredada del modelo base, que incluye restricciones de uso y exige presentar cualquier audio generado como voz sintética. El repositorio ocupa aproximadamente 0,2 GB.

Es relevante porque demuestra una estrategia de empaquetado concreta para llevar modelos TTS a entornos de cómputo limitado, optimizando el grafo de operaciones y fijando ramas condicionales para reducir el coste de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Supertonic 3; incluido en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 16 bits (float16); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL (con restricciones de uso adicionales según el anexo A de la licencia) |
| Formato de pesos | ONNX (dividido en partes) |

## Arquitectura y entrenamiento

La información disponible indica que Aube voice 1 deriva de Supertonic 3 de Supertone Inc., un modelo de síntesis de voz del pipeline text-to-speech. La adaptación modifica tres aspectos técnicos: los pesos se almacenan en 16 bits y se dividen en varias partes; las convoluciones de anchura 1 se reescriben como productos matriciales; y la preconfiguración de voz F5 junto con las máscaras que son siempre 1 se sellan dentro del modelo, eliminando ramas condicionales en tiempo de ejecución.

Además, se añadieron tres pequeñas redes de acabado denominadas `oreille`, `timbre` y `niveau`, que únicamente miden y conforman el sonido. No se detalla en la información proporcionada la arquitectura interna original de Supertonic 3.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Ejecución orientada a inferencia local en dispositivos móviles mediante ONNX.
- Voz integrada F5 fijada dentro del grafo de inferencia, sin carga dinámica de preconfiguraciones.
- Redes auxiliares de conformado sonoro (`oreille`, `timbre`, `niveau`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Otras capacidades (visión, audio de entrada, modo de pensamiento): no disponibles.

## Casos de uso

- Lectura de texto en la aplicación Aube en el propio teléfono: el modelo se ejecuta en ONNX con pesos en 16 bits, pensado para inferencia local sin servidor externo.
- Asistentes de voz accesibles en dispositivos móviles: permite convertir respuestas textuales en voz sintética dentro de la app, reduciendo la dependencia de red.
- Lectura de notificaciones y mensajes: la división de pesos en partes y la reducción de operaciones condicionales facilitan un arranque por partes del modelo en equipos con memoria limitada.
- Locución de contenidos breves en aplicaciones de lectura: la congelación de la preconfiguración de voz F5 evita la gestión de preajustes en tiempo de ejecución.
- Generación de avisos y mensajes de sistema con voz consistente: las redes `timbre` y `niveau` permiten conformar el sonido de salida dentro del propio modelo.
- Prototipado de interfaces de voz offline: el formato ONNX y el tamaño de 0,2 GB facilitan la integración en entornos de desarrollo móvil sin infraestructura adicional.
- Aplicaciones de lectura asistida con control de la salida sonora: la red `oreille` de medición y conformado puede integrarse para ajustar el resultado producido por el sintetizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB con pesos en 16 bits divididos en partes, lo que sitúa el modelo en el rango de los cientos de MB.
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en dispositivo móvil (CPU/NPU) mediante ONNX.
- Compatibilidad con GPU de consumo: no se indica; por tamaño podría ejecutarse en equipos de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (inferencia en dispositivo); otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Aube voice 1 | no disponible (repo 0,2 GB) | no disponible | OpenRAIL con restricciones | Hugging Face (leneva/aube-voix-1) | ONNX |
| Supertonic 3 (base) | no disponible | no disponible | openrail (según model card) | Hugging Face (Supertone/supertonic-3) | no disponible |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación que puede establecerse con los datos disponibles es con el modelo base Supertonic 3: Aube voice 1 es una versión derivada y optimizada para ejecución en teléfono, con pesos en 16 bits y operaciones simplificadas, mientras que el modelo base mantiene su licencia openrail original. No hay datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación o artefactos sonoros: no evaluado en la model card.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni límite de longitud de entrada.
- Restricción de licencia: la licencia OpenRAIL del modelo base se mantiene, incluyendo restricciones adicionales descritas en el anexo A, que no se detallan en la información disponible.
- Obligación de transparencia: todo audio producido con esta voz debe presentarse como voz generada por máquina.
- Orientación a uso móvil: las modificaciones (pesos en 16 bits, convoluciones convertidas a productos matriciales, máscaras selladas) están diseñadas para la aplicación Aube en teléfono; su adecuación a otros entornos no está documentada.
- Licencia y uso comercial: no se confirma explícitamente si el uso comercial está permitido más allá de las condiciones de la licencia OpenRAIL.
- Idoneidad para producción: no hay datos de benchmarks, latencia ni throughput que permitan validar el comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leneva/aube-voix-1
- Modelo base Supertonic 3: https://huggingface.co/Supertone/supertonic-3
