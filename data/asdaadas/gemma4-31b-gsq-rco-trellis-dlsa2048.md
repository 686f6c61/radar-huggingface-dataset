# asdaADAS/gemma4-31b-Gsq-Rco-trellis-dlsa2048

## Resumen

`gemma4-31b-Gsq-Rco-trellis-dlsa2048` es un artefacto de inferencia derivado de `Ateron/Gemma-4-Dark-Thoughts-V2-31B`, un modelo Gemma 4 de 31.000 millones de parametros y 60 capas (50 de ventana deslizante y 10 globales) con 410 proyecciones lineales. Lo publica el usuario asdaADAS en Hugging Face y aplica una cuantizacion no uniforme y mixta que combina cuantizacion escalar (XOR group32, Q5_K) con cuantizacion de retícula (Trellis / GLQ 3INST), asignando bits por bloques de 64 columnas segun su sensibilidad.

La construccion combina tres ideas tecnicas: una decodificacion exhaustiva al estilo YAQA, que enumera candidatos de codificacion y mide el error real de ida y vuelta; una asignacion de precision al estilo RCO, que reparte un presupuesto de bytes entre niveles K2-K5 segun la importancia de cada canal; y una destilacion de atencion dispersa DLSA (budget de 2048 tokens) sobre las 10 capas globales usando como profesor al propio modelo ya cuantizado.

Es relevante porque documenta una metodologia completa de compresion agresiva con evidencia numerica de reconstruccion: el contenedor completo ocupa 14.221.573.248 bytes (13,24 GiB) frente a los aproximadamente 62 GB en bfloat16 que exigiria un modelo de 31.000 millones de parametros. Su gran limitacion practica es que el formato propietario `.ninfer` (NInfer v3) impide cargarlo con Transformers, llama.cpp u otros motores GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4: 60 capas (50 de ventana deslizante y 10 globales), 410 proyecciones lineales; atencion dispersa DLSA destilada en las capas globales |
| Parametros totales | 31.000 millones (enunciado como "31B"; los datos del contenedor citan ~29,3 mil millones de pesos reales cuantizados en las proyecciones lineales) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible (la cifra de 2048 tokens corresponde al presupuesto de la destilacion DLSA, no a la ventana de contexto) |
| Tipos de cuantizacion | Mixta y no uniforme: escalar/XOR (K2 tile16x64 con paleta E4M3; K3/K4/K5 xor group32 con tile Trellis 16x16 y escala UE5M3 group32), Q5_K compacto y reticula 4-bit 3INST Trellis/GLQ en la salida |
| Idiomas soportados | Chino y chino/ingles (`zh`, `en`); la model card tambien menciona e... de calibracion en chino/ingles (segunda entrega el triangulo de la lista de idiomas decae degenerado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (NInfer v3), con descriptor `config.json` de 1.075.466 bytes extraido de la cabecera |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 31B: 60 capas con atencion hibrida, de las cuales 50 usan ventana deslizante y 10 operan de forma global, y 410 proyecciones lineales. Sobre esa base, el autor aplica una cuantizacion por bloques de 64 columnas en la que cada bloque recibe un nivel entre K2 y K5. La decodificacion exhaustiva al estilo YAQA prueba candidatos y mide el error de reconstruccion real en ida y vuelta, puntuado con un MSE relativo de salida ponderado por la matriz H256 (momentos de segundo orden por bloques de 256 canales de entrada, acumulados en FP64). La asignacion de precision al estilo RCO resuelve un reparto de presupuesto de bytes mediante programacion dinamica discreta y escalado codicioso, contabilizando escalas, paletas, indices y alineacion.

La cuantizacion resultante se distribuye en 1.148 bandas de codificacion sobre los 410 proyectores: 402 `xor_k4_group32`, 284 `xor_k3_group32`, 240 `q5_k_compact`, 125 `xor_k5_group32` y 97 `xor_k2_tile16x64`. Por volumen de pesos, el 61,47 % queda en K3 (25,93 % de la activacion media), el 25,41 % en K4 (29,58 %), el 7,07 % en K2 (0,70 %) y el 6,05 % en K5 (43,80 %). La cabeza `text/output_head` emplea una codificacion 4-bit `3inst` de reticula/Trellis (`glq_natural_tiles_v1`, brazo `rot`, rotacion RHT bilateral, codebook L16 con V1 y K·V<L, busqueda Viterbi tail-biting en dos pasadas). La calibracion uso 2.000.896 tokens en chino (novela y roleplay), Wikipedia en ingles y codigo C++ y Python. Tras cuantizar, se destilo una atencion dispersa DLSA de 2048 tokens en las 10 capas globales con un corpus bilingue chino-ingles de 32K-140K, usando como profesor al propio modelo cuantizado. El contenedor incluye ademas un asistente MTP y un componente "Inkling" de atencion dispersa con posicionales `gemma4-inkling-positional-v1`.

## Capacidades

- Generacion de texto en chino e ingles sobre la base Gemma 4 31B.
- Razonamiento en multiples pasos heredado del modelo base (la model card no detalla modos explicitos de razonamiento).
- Generacion y comprension de codigo (C++ y Python presentes en el corpus de calibracion; el soporte nativo en el modelo base no se detalla en la informacion).
- Atencion ralentizada mediante DLSA que permite procesar entradas mas largas que el presupuesto nominal de 2048 tokens.
- Decodificacion con asistente MTP incorporado en el contenedor NInfer v3.
- Capacidades de roleplay y escritura creativa en chino, reflejadas en las fuentes de calibracion.
- No se mencionan soporte de tool calling, function calling ao agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en una RTX 4090: el contenedor de 13,24 GiB cabe en la VRAM de una GPU de consumo (24 GB) y permite ejecutar un modelo de 31B cuantizado con baja huella, lo que resulta adecuado para estaciones de trabajo de desarrollado.
- Generacion de codigo y autocompletado en C++ y Python: los proyectores se calibraron con esos lenguajes y el modelo conserva 410/410 proyecciones con nivel K2-K5 adaptado a la importancia de cada canal, lo que reduce la perdida de precision en capas dominantes.
- Analisis de documentos en chino e ingles con entradas largas: el componente DLSA (budget de 2048 tokens en las capas globales) permite seguir conversaciones o textos extensos sin reiniciar el contexto, alegando un coste de atencion inferior al de atencion densa completa.
- Roleplay y asistencia conversacional en chino: los datos de calibracion incluyen novela y RP, alineando la asignacion de precision con los patrones de activacion de ese tipo de textos.
- Investigacion sobre cuantizacion: el modelo es un caso de estudio reproducible para comparar tecnicas escalares y de reticula, con errores documentados de reconstruccion.
- Despliegue en evaluacion de modelos con memoria limitada: un modelo de 31B en 13,24 GiB entra en portatiles o servidores sin cupula de topo sin necesidad de bfloat16 completo.
- No es adecuado para descargas adicionales de usuarios con hardware consumer que requieren transformers, pues el motor NInfer no tiene producción oficialmente documentada mas alla del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No obstante, la model card aporta una tabla de errores de reconstruccion para `blk.5.attn_k`:

| Codificacion | Error de reconstruccion |
|---|---:|
| 3INST K5 (~5 bit/peso) | 0,000140526 |
| Q6_K | 0,000176359 |
| Q5_K | 0,000653609 |
| Q8_0 | 0,000025371 |

El 3INST K5 a unos 5 bits por peso presenta un error inferior al de Q6_K (6 bits) y Q5_K, y solo Q8_0 (8 bits) lo reduce. No se informa de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,24 GiB de pesos; la memoria adicional de KV cache no se documenta, pero el presupuesto de contexto es limitado.
- GPU recomendada por el autor: RTX 4090 (SM89) como plataforma de pruebas.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090, RTX 4090D); no se indica soporte para GPUs de menos de 16 GB.
- Despliegue: exclusivamente con el motor NInfer v3 modificado que entiende el contenedor `.ninfer`; Transformers, llama.cpp original y cargadores GGUF genericos no pueden leerlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-31b-Gsq-Rco-trellis-dlsa2048 (este) | 31B | No disponible | Mixta scalar+Trellis, formato `.ninfer` (NInfer v3) | Apache 2.0 | HF, requiere motor propio |
| Ateron/Gemma-4-Dark-Thoughts-V2-31B (base) | 31B | No disponible | Pesos originales no cuantizados | No disponible | HF, carga estandar |
| Gemma 4 31B (modelo oficial de Gemma 4) | 31B | No disponible | Oficial | Gemma (no Apache 2.0 en la info) | HF |

No se dispone de datos de rendimiento de rutina para esta variante, por lo que la comparativa cuantitativa no puede establecerse.

## Limitaciones y advertencias

- El formato `.ninfer` es propietario y requiere un motor NInfer modificado; no es cargable con transformers ni llama.cpp, lo que impide su uso en la mayoria de ecosistemas.
- Solo chino e ingles como idiomas declarados; cualquier uso en castellano u otros idiomas se apoyaria en el conocimiento residual de Gemma 4, sin calibrar.
- Riesgo de alucinacion no cuantificado al no publicarse benchmarks de generacion.
- Las capas de atencion global usan una ventana DLSA de 2048 tokens, que puede truncar o degradar contexto politico en tareas de razonamiento largo.
- La info no detalla sesgos conocidos.
- La calibracion incluye frameworks de roleplay y novela en chino; la asignacion de precision puede estar sesgada hacia ese dominio y penalizar otras aplicaciones.
- Limitaciones de licencia: la licencia Apache 2.0 aparece en el repositorio; no se informa de restricciones adicionales ni de clausulas de uso responsable de Gemma 4 aplicables a esta variante.
- La ejecucion reproduce en una RTX 4090 no implica que el rendimiento o la estabilidad general esten avalados en produccion: los datos publicados son solo del autor y no hay terceros viables.
