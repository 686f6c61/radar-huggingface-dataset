# fly9i/Qwen4-35B-A3B-FP8-EXL3-4bit-trunk

## Resumen

Qwen4-35B-A3B-FP8-EXL3-4bit-trunk es un overlay de cuantizacion publicado por el usuario fly9i sobre el modelo oficial Qwen/Qwen4-35B-A3B-FP8. No es un modelo autonomo: contiene unicamente los tensores re-cuantizados a 4 bits en formato EXL3 (trellis, K=4) que sustituyen a los tensores BF16 del tronco del modelo base, mientras que los expertos enrutados y la tabla PLE se mantienen en los tensores FP8 oficiales. El repositorio pesa 1,06 GiB y requiere combinar sus ficheros con los del repositorio FP8 original para poder cargarse.

El objetivo es reducir el coste de memoria y acelerar la decodificacion manteniendo la precision del modelo original. Segun las mediciones del autor, la diferencia agregada de precision frente a los pesos FP8 oficiales es de -0,11 puntos porcentuales en 14.218 items, sin ninguna tarea con perdida estadisticamente significativa, mientras que el paso de decodificacion sin especulacion baja de 27,7 ms a 16,4 ms en un DGX Spark (GB10) y el throughput servido aumenta entre un 19% y un 58%.

La relevancia de esta publicacion es doble: por un lado, demuestra que la cuantizacion trellis de 4 bits sobre el tronco de un modelo MoE de 35B con expertos en FP8 es viable con perdida marginal de calidad; por otro, expone las limitaciones practicas del formato mixto resultante, que no es cargable por exllamav3 ni por transformers sin un motor de inferencia personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); overlay con tensores EXL3 trellis K=4 y expertos FP8 |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos (heredado del modelo base) |
| Longitud de contexto | no disponible (el autor evalua retrieval hasta 128K) |
| Tipos de cuantizacion | 4 bits EXL3 trellis (K=4) en el tronco; FP8 en expertos enrutados y tabla PLE; BF16 en router, proyecciones PLE, filas inject HC, tensores pequenos y MTP |
| Idiomas soportados | no disponible (el modelo base no declara idiomas en la informacion proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores `.trellis` que sombrean a los BF16 del mismo nombre) |

## Arquitectura y entrenamiento

El overlay re-cuantiza a 4 bits EXL3 trellis (K=4) 423 capas lineales distribuidas en 81 sitios: GDN qkv/z/out, QSA q/k/v/o/indexer, shared expert, lm_head y HC down/up. La cuantizacion se realizo con `quantize_exl3` de exllamav3 a partir de los pesos BF16 originales, con calibracion Hessiana. Los expertos enrutados y la tabla PLE permanecen en los tensores FP8 oficiales, y el router, las proyecciones PLE, las filas inject HC, los tensores pequenos y el modulo MTP se mantienen en BF16. El resultado es un formato mixto (FP8 + EXL3 + BF16) que solo carga un motor de inferencia personalizado.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada. La innovacion tecnica del overlay es la combinacion de cuantizacion trellis de 4 bits en el tronco con expertos FP8, que reduce el coste de decodificacion sin tocar los tensores de los expertos, presumiblemente los mas sensibles a la cuantizacion agresiva.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matematico: 96,74% en GSM8K en modo greedy y 98,33% con thinking activado.
- Generacion de codigo: 93,90% en HumanEval y 79,00% en MBPP.
- Tool calling y salida estructurada: 99,47% en la evaluacion interna del autor sobre 189 items.
- Recuperacion en contexto largo: 100% en needle retrieval a 64K y 128K.
- Capacidades multilingues: CMMLU al 82,14%, lo que indica competencia en chino; el resto de idiomas no esta documentado.
- Modo thinking: el autor reporta resultados separados con thinking activado en GSM8K.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en hardware con memoria limitada: el overlay reduce el peso del tronco a 1,06 GiB de tensores EXL3, lo que permite servir el modelo en nodos donde los pesos BF16 no caben, manteniendo los expertos en FP8.
- Servicio de chat multi-turno con throughput alto: el autor mide un aumento de throughput servido del 19-58% en un DGX Spark (GB10), adecuado para cargas conversacionales sostenidas.
- Generacion de codigo en pipelines de CI/CD: con 93,90% en HumanEval y 79,00% en MBPP, el modelo es viable para autocompletado y revision de codigo, siempre que se integre con el motor de inferencia personalizado que carga el formato mixto.
- Razonamiento matematico asistido: 96,74% en GSM8K en modo greedy y 98,33% con thinking, util para tutoria o verificacion de calculos en produccion.
- Agentes con tool calling: 99,47% en la evaluacion interna de llamadas a herramientas y salida estructurada, apropiado para orquestacion de APIs y flujos automatizados.
- Analisis de documentos largos: el retrieval al 100% a 64K y 128K permite resumir y consultar contratos, informes o bases de conocimiento extensas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye mediciones de KL y precisión por tarea, lo que lo convierte en una referencia para investigadores que comparan EXL3 con FP8 y otras cuantizaciones.

## Benchmarks y rendimiento

| Tarea | n | FP8 oficial | E4AH (este repo) | Diferencia (pp) |
|---|---:|---:|---:|---:|
| CMMLU | 11.582 | 82,19% | 82,14% | -0,05 [-0,20, +0,09] |
| GSM8K | 1.319 | 97,04% | 96,74% | -0,30 [-1,00, +0,39] |
| GSM8K, thinking on | 300 | 97,67% | 98,33% | +0,67 [-0,25, +1,59] |
| HumanEval | 164 | 94,51% | 93,90% | -0,61 [-2,68, +1,46] |
| MBPP | 500 | 79,80% | 79,00% | -0,80 [-3,51, +1,91] |
| Tool calls / salida estructurada (interno) | 189 | 100% | 99,47% | -0,53 [-1,56, +0,51] |
| Needle retrieval, 64K / 128K | 40 | 100% | 100% | 0 |
| Agregado | 14.218 | no disponible | no disponible | -0,11 [-0,28, +0,07] |

Divergencia KL frente a los pesos BF16 originales: 0,0547 para E4AH, frente a 0,0277 del FP8 oficial y 0,0295 del tronco de 6 bits. Frente al FP8 oficial, la KL de E4AH es 0,0500. En latencia, un paso de decodificacion sin especulacion tarda 27,7 ms con FP8 oficial y 16,4 ms con E4AH en un DGX Spark (GB10).

## Requisitos de hardware

- El repositorio overlay ocupa 1,06 GiB, pero el modelo completo requiere ademas los pesos del repositorio FP8 oficial de Qwen4-35B-A3B-FP8; el consumo total de VRAM no esta desglosado en la informacion proporcionada.
- GPU recomendadas: el autor solo documenta mediciones en un DGX Spark (GB10); no se proporcionan datos para A100, H100 ni RTX 4090.
- Viabilidad en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: exclusivamente un motor de inferencia personalizado. El autor indica explicitamente que el formato mixto no es cargable por exllamav3 ni por transformers tal cual.
- Latencia: 16,4 ms por paso de decodificacion sin especulacion en DGX Spark (GB10); throughput servido entre un 19% y un 58% superior al FP8 oficial.
- No se dispone de datos de throughput absoluto (tokens por segundo) ni de latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base oficial) | 35B (3B activos) | no disponible | FP8 | Apache-2.0 | Hugging Face |
| Este overlay (E4AH) | 35B (3B activos) | no disponible | Mixta FP8 + EXL3 4-bit + BF16 | Apache-2.0 | Hugging Face (no autonomo) |
| Tronco 6-bit EXL3 (misma familia) | 35B (3B activos) | no disponible | EXL3 K=6 | Apache-2.0 | Mencionado en la model card, sin enlace |

El tronco de 6 bits presenta una KL de 0,0295 frente al BF16 original y de 0,0212 frente al FP8, mejor que E4AH (0,0547 y 0,0500 respectivamente), a costa de un mayor peso. No se dispone de datos de benchmarks de tareas para el tronco de 6 bits ni para modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es autonomo: hay que copiar o enlazar todos los ficheros del repositorio FP8 oficial en un directorio y anadir los de `E4AH/`; los tensores `.trellis` sombrean a los BF16 del mismo nombre.
- El formato mixto no carga en exllamav3 ni en transformers sin un motor de inferencia personalizado, lo que limita su adopcion en produccion.
- La KL frente al modelo BF16 original es aproximadamente el doble que la del FP8 oficial (0,0547 frente a 0,0277), lo que indica mayor divergencia de distribucion aunque las tareas medidas no muestren perdida significativa.
- El autor no midio tareas mas dificiles, escritura de texto largo ni contextos superiores a 128K.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- No se declaran idiomas soportados; solo hay evidencia de competencia en chino (CMMLU) e ingles (benchmarks de codigo y matematicas).
- La licencia Apache-2.0 permite uso comercial, pero al ser un overlay sobre el modelo base, se heredan las condiciones del mismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026; no hay validacion independiente de las mediciones del autor.

## Enlaces

- Repositorio del overlay: https://huggingface.co/fly9i/Qwen4-35B-A3B-FP8-EXL3-4bit-trunk
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
