# ARRANCORE/DFlash2-Ternary-Bonsai-2-4B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2-4B-llama.cpp es una tarjeta de modelo borrador (draft model) para decodificación especulativa, publicada por el usuario ARRANCORE sobre el modelo objetivo Ternary Bonsai 2 4B de Prism ML. No es un modelo generativo independiente: es un adaptador de decodificación especulativa en formato GGUF que permite acelerar la inferencia del objetivo ternario en llama.cpp sin modificar el motor. El borrador procede del propio draft DFlash2 del fabricante (6 capas, aproximadamente 0,8B parámetros), recuantizado a 4 bits, al que se le añaden dos tensores en base primal para resolver el problema de las tablas rotadas por Hadamard del objetivo.

El problema técnico que resuelve es concreto: Ternary Bonsai 2 4B es un modelo de latente Hadamard (versión 2, con cabeza atada a la tabla de embeddings y sin tensor `output.weight`). Un borrador DFlash2 estándar no tiene tabla de embeddings ni cabeza propias y las toma prestadas del objetivo, por lo que recibe filas rotadas y una cabeza rotada, provocando un rechazo casi total de los tokens propuestos (aceptación del 0,0-0,3 % y caída de velocidad a 76-77 t/s frente a 178 t/s del objetivo desnudo). Esta tarjeta incorpora `token_embd.weight` sin rotar y una `output.weight` propia recortada al vocabulario reducido del borrador, lo que restaura la aceptación en llama.cpp estándar (b12345, b13304) y en builds derivados como el de Unsloth.

Su relevancia radica en que demuestra que la corrección puede vivir en la tarjeta y no en el motor: los dos tensores son opcionales en la arquitectura DFlash, así que la tarjeta carga sin parches en cualquier build. El autor reporta ganancias de +16 % a +46 % en decodificación sobre código en inglés en todos los builds probados, con resultados mixtos en prosa con modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (modelo borrador de decodificación especulativa, 6 capas) sobre objetivo Hadamard-latente |
| Parametros totales | Aproximadamente 0,8B (borrador); el objetivo es de 4B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (borrador recuantizado); objetivo en Q2_0 |
| Idiomas soportados | No disponible (etiqueta multilingual en la tarjeta) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La tarjeta no entrena un modelo nuevo: adapta el borrador DFlash2 del fabricante (Prism ML) para el objetivo Ternary Bonsai 2 4B. El borrador tiene 6 capas y unos 0,8B parámetros, y se ha recuantizado a 4 bits. La innovación técnica consiste en incluir en la tarjeta dos tensores opcionales de la arquitectura DFlash en base primal: `token_embd.weight`, obtenido al deshacer la rotación Hadamard de la tabla del objetivo, y `output.weight`, una cabeza propia recortada al vocabulario reducido del borrador (bloque de 512), necesaria porque el archivo del objetivo no contiene tensor de salida al tener la cabeza atada.

La tarjeta documenta un criterio de decisión basado en las claves `prism.hadamard.*` de la cabecera GGUF del objetivo: si la versión es 1 con `token_embd.weight` en `inverse_weight_names` y `output.weight` presente, hacen falta ambas tablas; si la versión es 2 con `tied_output = true`, hacen falta tabla de embeddings y cabeza propias; si solo están plegados los pesos de bloque, un borrador estándar de vocabulario completo funciona sin adaptación. No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el modelo objetivo verifica, acelerando la generación en llama.cpp.
- Compatibilidad con llama.cpp estándar (probado en b12345 y b13304) y con builds derivados (Unsloth `b12966-mix-034de92`) sin necesidad de parches.
- Preservación de las salidas del objetivo: la tarjeta afirma que mantiene los resultados del modelo objetivo.
- Aceleración medida de +16 % a +46 % en decodificación sobre código en inglés en todos los builds probados.
- Soporte de modo de razonamiento (thinking) en el objetivo, con ganancias en el build de Unsloth y rendimiento inferior al objetivo desnudo en builds estándar para prosa.
- Capacidad multilingüe heredada del objetivo (etiqueta `multilingual` en la tarjeta), aunque sin detalle de idiomas.
- No es un modelo de chat ni de generación autónoma: requiere siempre el modelo objetivo Ternary Bonsai 2 4B para funcionar.

## Casos de uso

- Aceleración de inferencia de código en producción: integrar el borrador junto al objetivo en un servidor llama.cpp para reducir la latencia de generación de código en inglés, donde se reportan ganancias de +16 % a +46 % en tokens por segundo.
- Despliegue en hardware limitado con modelos ternarios: usar el objetivo Q2_0 con este borrador para obtener mayor velocidad sin aumentar significativamente la huella de memoria, ya que el borrador ocupa aproximadamente 0,8B parámetros en 4 bits.
- Servidores de autocompletado de código en IDE: la decodificación especulativa reduce el tiempo hasta el primer token y la latencia por token en sugerencias cortas de código.
- Pipelines de generación por lotes en inglés: procesar grandes volúmenes de texto técnico o código aprovechando el mayor throughput de decodificación en builds estándar de llama.cpp.
- Evaluación comparativa de técnicas de decodificación especulativa: usar la tarjeta como referencia reproducible para medir aceptación y tokens por ronda de verificación en distintos builds de llama.cpp.
- Investigación sobre modelos Hadamard-latentes: emplear la solución de tablas en base primal como caso de estudio para adaptar borradores a objetivos con rotaciones Hadamard y cabeza atada.
- Despliegue con modo de razonamiento en el build de Unsloth: escenario donde la tarjeta reporta ganancias también en prosa con thinking, adecuado para tareas de razonamiento en inglés.

## Benchmarks y rendimiento

La tarjeta no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos de rendimiento disponibles son mediciones de decodificación especulativa:

| Metrica | Borrador sin adaptar | Objetivo desnudo | Tarjeta adaptada |
|---|---|---|---|
| Aceptacion de tokens | 0,0-0,3 % (7 de 4.744 tokens en 2 celdas de 598 y 591 rondas) | No aplica | No disponible en cifras absolutas |
| Tau | 1,00 | No aplica | No disponible |
| Velocidad de decodificacion | 76-77 t/s | 178 t/s | +16 % a +46 % sobre codigo en ingles (todos los builds) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB y el borrador tiene aproximadamente 0,8B parámetros en 4 bits, a lo que se suma la memoria del objetivo Ternary Bonsai 2 4B en Q2_0.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño reducido del borrador sugiere que puede ejecutarse en GPU de consumo junto al objetivo, pero no hay datos publicados.
- Opciones de despliegue: llama.cpp (builds b12345 y b13304) y forks derivados como el de Unsloth (`b12966-mix-034de92`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 178 t/s para el objetivo desnudo y 76-77 t/s con el borrador sin adaptar; con la tarjeta adaptada se reportan ganancias de +16 % a +46 % en código en inglés. No hay cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2-4B-llama.cpp (esta tarjeta) | ~0,8B (borrador) | No disponible | +16 % a +46 % en decodificación de código en inglés | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| Borrador DFlash2 del fabricante (sin adaptar) | ~0,8B | No disponible | Aceptación 0,0-0,3 %, 76-77 t/s | No disponible | Hugging Face (Prism ML) |
| Tarjetas adaptadas para Bonsai 2.5, Bonsai 2 27B y Bonsai 2 9B | No disponible | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

No se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo Ternary Bonsai 2 4B (Q2_0) y no puede usarse solo.
- En prosa con modo de razonamiento, en builds estándar de llama.cpp el rendimiento cae por debajo del objetivo desnudo; el autor recomienda consultar la sección de tokens por ronda de verificación antes de usarlo con prosa.
- Solo se reportan ganancias medidas en código en inglés; el comportamiento en otros idiomas o dominios no está documentado.
- La tarjeta no detalla sesgos, riesgo de alucinación ni limitaciones de contexto del objetivo; estos dependen del modelo base Ternary Bonsai 2 4B.
- El recuento de descargas y likes es cero y la tarjeta se creó en diciembre de 2026, por lo que no hay validación comunitaria extensa.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones del modelo objetivo deben verificarse por separado.
- El alcance del recuento de parámetros no está verificado según la información de Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-4B-llama.cpp
- Modelo objetivo: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Organización Prism ML: https://huggingface.co/prism-ml
- Código y mediciones en GitHub: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2-4B-llama.cpp
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación GGUF: https://huggingface.co/docs/hub/gguf
