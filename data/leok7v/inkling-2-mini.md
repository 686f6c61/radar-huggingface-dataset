# leok7v/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo de lenguaje de tipo mixture of experts (MoE) con una arquitectura de bucle interno, desarrollado por Thinking Machines Lab. La versión que nos ocupa es un re-host en formato GGUF publicado por el usuario leok7v, que empaqueta en un único archivo la cuantización UD-Q4_K_M de Unsloth junto con la cabeza de borrador (draft head) del propio modelo, orientada a decodificación especulativa. El objetivo declarado es ofrecer una instantánea estable que sobreviva a posibles movimientos o retiradas del repositorio original, además de servir como formato de distribución para la aplicación ChatOKF, una app de chat en Swift que ejecuta modelos GGUF sobre Metal en macOS e iOS.

El modelo base emplea 24 bloques de dimensión oculta 2304, de los cuales los bloques 6 a 17 se ejecutan tres veces, de modo que un token atraviesa 48 evaluaciones de bloque. La atención usa 24 cabezas de consulta sobre 8 cabezas clave-valor de 128 dimensiones, con ventana deslizante de 1024 tokens en 20 de los 24 bloques y atención completa en los 4 restantes. Cada bloque enruta cada token a 8 de 128 expertos. El vocabulario es de 200.058 tokens y el contexto entrenado alcanza 1.048.576 tokens.

La relevancia actual del re-host radica en su enfoque de empaquetado: un solo archivo que incluye pesos, la cabeza de borrador cuantizada a Q8_0, la tarjeta de muestreo como metadatos y el conjunto de tokens de parada, con alineación a 16 KB pensada para el tamaño de página de Apple silicon. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of experts con bucle (inkling2_loop), 24 bloques, bloques 6-17 ejecutados 3 veces (48 evaluaciones por token) |
| Parámetros totales | no disponible |
| Parámetros activos | 8 de 128 expertos por bloque (no se indica el total de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (contexto entrenado) |
| Tipos de cuantización | 518 tensores F32, 150 Q8_0, 40 NVFP4 (expertos de bloques 0-19), 32 BF16, 4 Q5_K; texto en UD-Q4_K_M, cabeza de borrador en Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con extensión propietaria .ggxf (añade 3 claves de metadatos y 58 tensores de la cabeza de borrador) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con bucle: 24 bloques de hidden 2304, donde los bloques 6 a 17 se reejecutan tres veces, lo que resulta en 48 evaluaciones de bloque por token. La atención combina capas con ventana deslizante de 1024 tokens (20 bloques) y capas de atención completa al contexto (4 bloques), con 24 cabezas de consulta y 8 cabezas clave-valor de 128 dimensiones. El enrutamiento MoE selecciona 8 de 128 expertos por bloque. El vocabulario es de 200.058 tokens y el contexto entrenado es de 1.048.576 tokens.

El modelo incluye una capacidad de razonamiento explícito: escribe un pensamiento antes de cada respuesta, y la plantilla de chat acepta un parámetro `reasoning_effort` que va de `none` a `max`; según la model card del proveedor, el mínimo no desactiva por completo el razonamiento. La cabeza de borrador (draft head) permite decodificación especulativa, y en este re-host se incluye dentro del mismo archivo con sus proyecciones de atención y MLP cuantizadas a Q8_0 desde el archivo BF16 de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con modo de pensamiento explícito, controlable mediante `reasoning_effort` (de `none` a `max`); el pensamiento se muestra separado de la respuesta en ChatOKF.
- Decodificación especulativa mediante la cabeza de borrador incluida en el archivo, que acelera la generación.
- Llamada a herramientas: la prueba en la app ChatOKF ejecutó tres llamadas a calculadora dentro de un flujo con pasos guionizados, lo que evidencia soporte de tool calling en el entorno de la aplicación.
- Flujos de agente multi-paso: la misma prueba incluyó respuesta con pensamiento, llamadas a calculadora, generación de título y pausa/reanudación de la conversación.
- Contexto largo de hasta 1.048.576 tokens, con atención completa en 4 de los 24 bloques.
- Capacidades multilingües: solo se declara inglés (`en`).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones con hasta 1.048.576 tokens de contexto, adecuado para sesiones extensas o documentos largos, aunque solo en inglés.
- Razonamiento con control de esfuerzo: en tareas donde se quiere equilibrar latencia y calidad, el parámetro `reasoning_effort` permite reducir el pensamiento en consultas simples y aumentarlo en problemas complejos.
- Ejecución local en macOS e iOS: al estar empaquetado para ChatOKF sobre Metal, es adecuado para aplicaciones de chat on-device en Apple silicon, con el archivo único que simplifica la distribución.
- Automatización con llamadas a herramientas: la capacidad demostrada de invocar una calculadora dentro de un flujo multi-paso permite integrarlo en asistentes que necesiten ejecutar funciones externas, como cálculos o consultas estructuradas.
- Generación de títulos y resúmenes de conversación: la prueba en la app incluyó generación de título y reanudación de conversación, lo que lo hace útil para funciones auxiliares de gestión de historiales.
- Inferencia en entornos con memoria limitada: la cuantización UD-Q4_K_M con expertos en NVFP4 reduce el peso del modelo, y las mediciones en un MacBook Air M3 de 24 GB (aunque sin refrigeración) sugieren viabilidad en equipos de gama consumer alta.
- Servido con llama.cpp: aunque el archivo .ggxf no carga en llama.cpp por los tensores adicionales, los archivos upstream de Unsloth sí, por lo que se puede desplegar con llama.cpp o llama-bench para benchmarks y serving básico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad realizadas por el autor del re-host en un MacBook Pro M5 Max con 48 GB, en tokens por segundo, con prefill de 512 tokens y decode de 128, tres ejecuciones:

| Profundidad (tokens) | ChatOKF prefill | ChatOKF decode | llama.cpp prefill | llama.cpp decode |
|---|---|---|---|---|
| 0 | 1561 | 47,2 | 864 a 1088 | 47 |
| 4096 | 1357 | 45,3 | 763 | 34,7 |
| 32768 | 875 | 37,7 | 337 | 16,0 |

llama.cpp corresponde a `llama-bench -d` de mainline en el commit del 2026-12-05, en la misma máquina. A profundidad 0, el decode de llama.cpp estuvo a la par del de ChatOKF.

## Requisitos de hardware

- El archivo .ggxf ocupa 17.006.411.776 bytes (aproximadamente 17 GB), por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargarlo completo.
- En Apple silicon se ha probado en un MacBook Pro M5 Max de 48 GB (mediciones de velocidad) y en un MacBook Air M3 de 24 GB (una ejecución sin refrigeración, sin datos de rendimiento).
- No se dispone de datos de VRAM para GPU discretas (A100, H100, RTX 4090) ni de latencia o throughput en esas plataformas.
- Despliegue: ChatOKF en macOS e iOS sobre Metal; llama.cpp no carga el archivo .ggxf por los tensores adicionales, por lo que para llama.cpp deben usarse los archivos upstream de Unsloth (UD-Q4_K_M.gguf). No se documenta soporte de vLLM, TGI u Ollama.
- La alineación a 16 KB de los tensores está pensada para el tamaño de página de Apple silicon, lo que reduce la carga de páginas parciales en mapeo de memoria.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado datos de parámetros totales, benchmarks de calidad ni comparativas con alternativas de la misma categoría (MoE con contexto largo y decodificación especulativa). Los únicos puntos de referencia son los archivos upstream de Unsloth (misma cuantización UD-Q4_K_M, sin la cabeza de borrador) y el modelo original de Thinking Machines Lab, pero no se ofrecen métricas comparativas entre ellos.

## Limitaciones y advertencias

- El archivo .ggxf no carga en llama.cpp debido a los 58 tensores adicionales de la cabeza de borrador y las claves extra; para llama.cpp hay que usar los archivos upstream de Unsloth.
- El modelo solo declara soporte de inglés; no se documentan otros idiomas.
- El modo de razonamiento no se desactiva por completo con `reasoning_effort: none`, según la model card del proveedor, lo que puede añadir latencia no deseada.
- No se han publicado evaluaciones de calidad ni benchmarks estándar en la información disponible, por lo que no se puede valorar su rendimiento frente a alternativas.
- El re-host no es la fuente autoritativa; para la model card completa, evaluaciones y política de uso hay que acudir a los repositorios originales.
- No se dispone de datos sobre sesgos, riesgo de alucinación ni comportamiento en producción más allá de las pruebas guionizadas en ChatOKF.
- Las mediciones de rendimiento provienen de una única máquina (MacBook Pro M5 Max, 48 GB) y no se han verificado en otras plataformas; el rendimiento en iPhone y en Macs con menos de 48 GB no está medido (solo una ejecución sin refrigeración en un MacBook Air M3 de 24 GB).
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un re-host conviene verificar la licencia y política de uso del modelo original de Thinking Machines Lab.

## Enlaces

- Repositorio del re-host: https://huggingface.co/leok7v/Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Aplicación ChatOKF: https://github.com/leok7v/ChatOKF
