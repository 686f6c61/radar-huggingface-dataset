# mapledigital/maple-brain-sealion-v4-4b-gguf

## Resumen

Maple Brain es una cuantización Q4_0 en formato GGUF del modelo Gemma-SEA-LION-v4-4B-VL, desarrollado originalmente por AI Singapore sobre la base Gemma de Google. La publicación corre a cargo de Maple Digital y su propósito es servir como motor de inferencia en dispositivos Android dentro de la aplicación Maple Diary, ejecutándose en modo solo texto mediante llama.cpp. El modelo base emplea una arquitectura Gemma con aproximadamente 3.880 millones de parámetros y capacidades de visión (la variante VL), aunque esta cuantización está pensada para uso textual en móvil.

La relevancia de esta ficha radica en que ejemplifica el patrón de despliegue on-device de modelos multilingües para el sudeste asiático: un modelo de ~4B parámetros comprimido a Q4_0 (2,4 GB) para caber en teléfonos de gama media con CPU ARM, con soporte declarado de inglés (en) y tagalo/filipino (tl). No se trata de un modelo entrenado desde cero, sino de una conversión de formato de pesos sin entrenamiento adicional, lo que simplifica su evaluación: sus capacidades son las del modelo base de AI Singapore.

El repositorio tiene un tamaño de 2,4 GB, licencia MIT (heredada de la release GGUF de SEA-LION v4, con la advertencia de respetar también los términos de Gemma aplicables al modelo base) y está orientado a inferencia conversacional en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-SEA-LION-v4-4B-VL, familia Gemma con capacidades de visión) |
| Parámetros totales | 3.880.263.168 (~3,88B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (GGUF); el modelo base dispone de release GGUF en F16 |
| Idiomas soportados | en (inglés), tl (tagalo/filipino) |
| Licencia | MIT (con términos de Gemma aplicables al modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del archivo: `maple-brain-sealion-v4-4b-q4_0.gguf`, 2.363.520.832 bytes, SHA-256 `275b014478c7575c04bcb5ba80829cfe6a6d943104b3f82434348ca721bbd61e`. Generado con `llama-quantize ... Q4_0` a partir del GGUF F16 oficial de `aisingapore/Gemma-SEA-LION-v4-4B-VL-GGUF` (SHA-256 `f486eb939c532077f6d6899fd4a608b7691ee2c7595db038c5b5ca28324085d7`).

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Gemma-SEA-LION-v4-4B-VL de AI Singapore, construido sobre la familia Gemma de Google; la información disponible no detalla la configuración interna (número de capas, dimensiones, mecanismo de atención) ni el esquema exacto de atención. El sufijo VL del modelo base indica capacidades de visión, aunque esta cuantización se emplea en modo solo texto en Android a través de llama.cpp.

No se realizó ningún entrenamiento nuevo para esta publicación: el autor indica explícitamente que "no new training was done" y que el archivo únicamente cambia el formato numérico de los pesos (cuantización). Por tanto, no hay datos propios de dataset, número de tokens de entrenamiento, RLHF/DPO ni innovaciones técnicas atribuibles a esta release más allá de la elección de Q4_0 como formato de cuantización más rápido en CPUs ARM de teléfono (aproximadamente 3,5-5 tokens/s en un Dimensity 7200). La atribución de crédito corresponde a AI Singapore y al equipo SEA-LION, y a Google por la base Gemma.

## Capacidades

- Generación de texto conversacional en inglés y tagalo/filipino, según los idiomas declarados.
- Capacidades de visión en el modelo base (variante VL), no utilizadas en este despliegue, que es solo texto.
- Razonamiento y generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a los idiomas declarados (en, tl).
- Modo de pensamiento (etiquetas think), audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Diario personal en Android (Maple Diary): el modelo actúa como motor conversacional on-device en modo solo texto, ejecutándose con llama.cpp en CPU ARM; su tamaño Q4_0 de 2,4 GB permite inferencia local sin conexión en teléfonos de gama media.
- Asistente conversacional offline en filipino/tagalo: útil para usuarios que necesitan respuestas en tagalo sin enviar datos a la nube, gracias al soporte declarado de en y tl.
- Procesamiento de texto privado en dispositivo: al ejecutarse localmente, es adecuado para aplicaciones que manejan notas o entradas personales que no deben salir del teléfono.
- Prototipado rápido de chatbots móviles: el formato GGUF es directamente consumible por llama.cpp, lo que permite integrar el modelo en apps Android mediante bindings de llama.cpp sin infraestructura de servidor.
- Evaluación de modelos SEA-LION en entornos con recursos limitados: sirve para probar el comportamiento del modelo base de AI Singapore en hardware de consumo antes de desplegar versiones mayores.
- Aplicaciones educativas o de accesibilidad en tagalo: generación de texto y respuestas conversacionales en un idioma con menor cobertura en modelos generalistas, con coste de inferencia nulo en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es empírico y de inferencia: aproximadamente 3,5-5 tokens/s en un Dimensity 7200 con Q4_0 en CPU ARM.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo GGUF Q4_0 ocupa 2,4 GB (2.363.520.832 bytes); en móvil se ejecuta en CPU ARM, por lo que el requisito principal es memoria RAM disponible del orden de 3 GB o más para cargar el modelo con margen.
- GPU recomendadas: no disponible en la información proporcionada; el caso de uso declarado es CPU ARM de teléfono (Dimensity 7200 como referencia).
- Cabe en GPU de consumo: no se especifica; por tamaño (2,4 GB en Q4_0) sería compatible con GPUs de consumo de 4 GB o más mediante llama.cpp, aunque no hay datos de rendimiento en GPU en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); también compatible con entornos que consumen GGUF como Ollama o servidores basados en llama.cpp, aunque no se mencionan explícitamente en la model card.
- Latencia y throughput: ~3,5-5 tokens/s en Dimensity 7200 (CPU ARM, Q4_0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Maple Brain (esta ficha) | ~3,88B | no disponible | en, tl | MIT (+ términos Gemma) | GGUF Q4_0 |
| Gemma-SEA-LION-v4-4B-VL (base, AI Singapore) | ~4B | no disponible | no disponible en esta ficha | MIT / términos Gemma | safetensors, GGUF F16 |
| Gemma-SEA-LION-v4-4B-VL-GGUF (F16 oficial) | ~4B | no disponible | no disponible en esta ficha | MIT / términos Gemma | GGUF F16 |

La comparativa se limita al linaje directo del modelo, ya que la información disponible no incluye otros modelos de la misma categoría con datos verificables. Frente al GGUF F16 oficial, esta versión reduce el tamaño a 2,4 GB a cambio de precisión Q4_0, optimizando la velocidad en CPU ARM.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede cometer errores ("The model can make mistakes"); Maple Diary añade reglas de seguridad propias por encima del modelo.
- La cuantización Q4_0 introduce pérdida de precisión respecto al F16 oficial; no se han publicado evaluaciones del impacto de esta cuantización en la calidad.
- Idiomas limitados a inglés y tagalo/filipino; no hay soporte declarado de español ni de otros idiomas.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en conversaciones largas.
- Restricciones de licencia: aunque el archivo se comparte bajo MIT, deben respetarse también los términos de Gemma aplicables al modelo base; conviene revisarlos antes de uso comercial.
- Capacidades de visión del modelo base no aprovechadas en este despliegue solo texto.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay datos de benchmarks que permitan estimar fiabilidad en tareas de código, matemáticas o razonamiento complejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mapledigital/maple-brain-sealion-v4-4b-gguf
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v4-4B-VL
- GGUF F16 oficial del modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v4-4B-VL-GGUF
