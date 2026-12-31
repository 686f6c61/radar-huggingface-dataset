# HyunsooCha/MAGI-2-EXL3-3.25bpw-2x-DGX-Spark

## Resumen

MAGI-2-EXL3-3.25bpw-2x-DGX-Spark es una cuantizacion experimental, en version temprana, de MAGI-2 (sand-ai/MAGI-2), un modelo de generacion de video a partir de texto con arquitectura de mezcla de expertos (MoE). La publica el usuario HyunsooCha como proyecto independiente y no cuenta con el respaldo de Sand AI. El checkpoint redistribuye los pesos enrutados de 36 capas MoE con una asignacion mixta de 3 y 4 bits mediante EXL3, con una media nominal de 3,25 bits por peso enrutado, y esta disenado para ejecutarse en dos nodos DGX Spark mediante una implementacion personalizada de dos rangos.

El objetivo es reducir el peso del checkpoint para que quepa en un entorno de dos DGX Spark: el payload completo ocupa unos 227,93 GB en disco y cada nodo necesita aproximadamente 132,65 GB si conserva solo sus particiones de expertos y los ficheros compartidos. El repositorio tiene 54,2 GB publicados en el momento de la consulta y la subida de pesos estaba en curso.

Su relevancia actual es limitada pero tecnica: documenta un metodo reproducible de asignacion de bits por capa guiado por error de reconstruccion, con un error cuadratico relativo del 1,44166 % para la asignacion mixta frente al 1,77248 % con 3 bits uniformes, aunque la inferencia en dos nodos no esta verificada ni existe comparacion con BF16 ni muestras generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 36 capas MoE; cuantizacion EXL3 en pesos enrutados |
| Parametros totales | No disponible (derivado de sand-ai/MAGI-2) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 mixta: 27 capas a 3 bits y 9 capas a 4 bits; media nominal de 3,25 bits por peso enrutado |
| Idiomas soportados | No disponible |
| Licencia | magi-model-community-license (uso no comercial, con autorizacion escrita aparte para uso comercial) |
| Formato de pesos | safetensors (72 ficheros de expertos por rango y 36 ficheros densos compartidos) |

## Arquitectura y entrenamiento

MAGI-2 es un modelo MoE de generacion de video a partir de texto (pipeline `text-to-video`) desarrollado por Sand AI. Este repositorio no entrena el modelo: parte del checkpoint BF16 original y aplica una cuantizacion EXL3 unicamente a las matrices enrutadas de los expertos. Las capas densas, la atencion, los routers, los adaptadores y los modelos acompanantes (encoder de texto y decodificadores, que se descargan por separado) no se cuantizan con este esquema.

La asignacion de bits se calculo sobre una muestra estratificada fija de 16 expertos de los 4096 de cada una de las 36 capas MoE (semilla 42, un experto por cabeza). Para cada anchura de bits se sumo el error cuadratico de reconstruccion de las matrices gate/up y down y se dividio entre la suma de los cuadrados de los valores BF16. El resultado fue 1,77248 % con 3 bits uniformes, 1,44166 % con la asignacion mixta de 27 capas a 3 bits y 9 a 4 bits, y 0,46059 % con 4 bits uniformes. Las nueve mayores reducciones de error por capa se dieron, en orden, en las capas 24, 12, 35, 34, 11, 28, 14, 7 y 25 (indices desde cero), con una diferencia en el corte de solo 0,000000190 y sin estudios de estabilidad del ranking.

La conversion cubre las 36 capas MoE y produce 72 ficheros de expertos por rango y 36 ficheros densos compartidos; los 1152 digests de matrices muestreadas coinciden con los bytes empaquetados conservados del cribado. El runtime requiere una implementacion de dos rangos basada en ExLlamaV3 y el codigo fuente de MAGI-2.

## Capacidades

- Generacion de video a partir de texto (tarea declarada en el pipeline del modelo base).
- Inferencia de mezcla de expertos con enrutamiento por capa y reparto de shards entre dos nodos.
- Reconstruccion de pesos enrutados a 3 y 4 bits con la asignacion por capa incluida en `quant_plan.json`.
- Verificacion de integridad del checkpoint mediante `SHA256SUMS` y comprobaciones de colectivas entre rangos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Funciones especiales (modo reflexivo, vision, audio): no disponible.

## Casos de uso

- Investigacion de cuantizacion de MoE de video: usar el reparto de 3 y 4 bits por capa como referencia reproducible para estudiar el compromiso entre error de reconstruccion de pesos y calidad generativa.
- Evaluacion de despliegue en DGX Spark: medir si dos nodos DGX Spark con 132,65 GB de checkpoint por nodo pueden sostener la generacion de video en produccion de laboratorio.
- Comparacion de esquemas de cuantizacion: contrastar el error cuadratico relativo de la asignacion mixta (1,44166 %) con los esquemas uniformes de 3 bits (1,77248 %) y 4 bits (0,46059 %) sobre la misma muestra de expertos.
- Pruebas de comunicacion NCCL y kerneles GPU: validar la implementacion de dos rangos con el script `collective_check.py` y el verificador `verify_steps.py` antes de llevar el modelo a otras topologias.
- Prototipado de pipelines text-to-video de bajo presupuesto: generar clips de prueba con un checkpoint reducido frente al BF16 original, siempre que se complete la verificacion pendiente.
- Auditoria de licencias y trazabilidad: usar `CHANGES.md`, `NOTICE` y `SHA256SUMS` para documentar el origen del derivado y sus restricciones de uso no comercial en entornos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica mediciones de error de reconstruccion de pesos sobre una muestra estratificada:

| Asignacion | Error cuadratico relativo en la muestra |
|---|---:|
| 3 bits en todas las capas | 1,77248 % |
| 27 capas a 3 bits y 9 a 4 bits | 1,44166 % |
| 4 bits en todas las capas | 0,46059 % |

No hay comparacion contra BF16 ni muestras generadas, y la inferencia en dos nodos esta sin verificar.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor indica que las cifras de disco no predicen la memoria en tiempo de ejecucion.
- Disco: payload completo de unos 227,93 GB; cada nodo necesita unos 132,65 GB si conserva solo sus shards de expertos y los ficheros compartidos.
- GPU recomendadas: dos DGX Spark, un nodo por rango; no se especifican otras GPU compatibles.
- GPU de consumo: no disponible y sin evidencia de que el modelo quepa en una GPU de consumo.
- Despliegue: implementacion personalizada de dos rangos con ExLlamaV3 y el codigo fuente de MAGI-2; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la velocidad de generacion, la residencia sostenida en memoria y el pico de memoria estan sin medir.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|
| MAGI-2-EXL3-3.25bpw-2x-DGX-Spark | Derivado MoE text-to-video, dos rangos | EXL3 mixta 3/4 bits (3,25 bpw nominal) | magi-model-community-license (no comercial) | Version temprana, inferencia sin verificar |
| sand-ai/MAGI-2 | Modelo base MoE text-to-video | BF16 original | magi-model-community-license | Publicado por Sand AI |
| Otros derivados cuantizados de MAGI-2 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del derivado ni del modelo base en la informacion proporcionada, por lo que no es posible comparar calidad generativa, contexto o throughput.

## Limitaciones y advertencias

- Version temprana: la subida de pesos estaba en curso en el momento de la consulta; hay que esperar el aviso de finalizacion antes de descargar el checkpoint completo.
- Inferencia en dos nodos sin verificar: compatibilidad de kerneles GPU, comunicacion NCCL, memoria pico, residencia sostenida, velocidad de generacion y calidad de video y audio estan sin probar.
- Sin datos de calidad: no hay muestras generadas ni comparacion con la inferencia BF16, por lo que la fidelidad de la cuantizacion mixta no esta establecida.
- Las mediciones de error son in-sample sobre 16 de 4096 expertos por capa y no predicen calidad visual o sonora; la estabilidad del ranking de capas no se ha estudiado.
- Licencia restrictiva: uso no comercial; el uso comercial del modelo o de sus salidas requiere autorizacion escrita separada de SANDAI PTE. LIMITED, con restricciones adicionales sobre servicios alojados y entrenamiento de modelos.
- No es un proyecto oficial de Sand AI; cualquier incidencia debe atribuirse al autor del derivado.
- Los modelos acompanantes (encoder de texto, decodificadores) se descargan por separado y no estan incluidos en el peso cuantizado.
- El indice original del modelo base no describe los ficheros de este checkpoint; hay que usar `quant_plan.json` en la carga.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del derivado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HyunsooCha/MAGI-2-EXL3-3.25bpw-2x-DGX-Spark
- Modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Codigo fuente de MAGI-2: https://github.com/SandAI-org/MAGI-2/tree/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c
- Runtime de dos rangos en cuatro DGX Spark: https://github.com/mix64/MAGI-2-4x-DGX-Spark.git (commit a7a688cf4ef8750e4f5d2384568f29c5b77ad605)
- ExLlamaV3: https://github.com/turboderp-org/exllamav3/tree/a7c9ade2940f58281d77a556699ccb3c1bfe8454
- Ficheros internos del repositorio citados en la model card: `LICENSE`, `NOTICE`, `CHANGES.md`, `SHA256SUMS`, `quant_plan.json`, `results/layers.csv`, `results/scores.json`, `implementation/scripts/collective_check.py`, `implementation/scripts/verify_steps.py`
