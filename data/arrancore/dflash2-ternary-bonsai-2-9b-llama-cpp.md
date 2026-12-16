# ARRANCORE/DFlash2-Ternary-Bonsai-2-9B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2-9B-llama.cpp es un paquete de modelos borrador (draft models) para decodificacion especulativa, publicado por el usuario ARRANCORE en Hugging Face, que adapta el borrador DFlash2 de Prism ML para usarlo con el modelo objetivo Ternary Bonsai 2 9B en llama.cpp sin parches. El problema que resuelve es concreto: Ternary Bonsai 2 9B es un modelo con representacion latente de Hadamard (`prism.hadamard`), de modo que llama.cpp carga su tabla de embeddings rotada y su cabeza de salida plegada; un borrador DFlash2 que toma prestadas ambas tablas del objetivo lee filas rotadas y una cabeza plegada, por lo que todos los tokens propuestos se rechazan (0 de 4.772 medidos en el modelo hermano Bonsai 2 27B).

La solucion se implementa dentro de la propia tarjeta del modelo y no en el motor: se incluyen dos tensores opcionales en la arquitectura DFlash (`token_embd.weight` y `output.weight`) ya desplegados en la base primal, de forma que llama.cpp los usa en lugar de tomarlos prestados del objetivo. El borrador es el cuerpo DFlash2 propio del fabricante (6 capas, unos 0,8B de parametros, re-cuantizado a 4 bits o menos) y el repositorio ocupa 3,0 GB con dos variantes de tarjeta.

La relevancia practica es que permite activar decodificacion especulativa sobre un objetivo ternario en builds estandar de llama.cpp (prod, main13304 y el build de Unsloth `b12966-mix-034de92`), sin necesidad del fork de Prism ML, y preservando las salidas del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (borrador de decodificacion especulativa, cuerpo de 6 capas) sobre objetivo Ternary Bonsai 2 9B con representacion latente de Hadamard (`prism.hadamard` v1) |
| Parametros totales | Aproximadamente 0,8B en el borrador (cuerpo DFlash2); el objetivo es un modelo de 9B segun su nombre |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Borrador re-cuantizado a 4 bits o menos; variantes con tabla de embeddings Q2_K y cabeza Q4_K (98.304 filas); el objetivo se usa en Q2_0 |
| Idiomas soportados | No disponibles (etiqueta `multilingual` en los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 de decodificacion especulativa, no un modelo generativo autonomo. Su cuerpo es el DFlash2 que el fabricante Prism ML distribuye para Ternary Bonsai 2 9B: 6 capas y aproximadamente 0,8B de parametros, re-cuantizado a 4 bits o menos. Un borrador DFlash2 no tiene tabla de embeddings ni cabeza de salida propias; en condiciones normales las toma prestadas del modelo objetivo y las usa tal cual.

La innovacion tecnica de esta tarjeta es el tratamiento de la representacion latente de Hadamard del objetivo. En Ternary Bonsai 2 9B el GGUF declara `prism.hadamard.version = 1`, con `token_embd.weight` en `inverse_weight_names` y `output.weight` en `weight_names` (tamano de bloque 4096), lo que significa que llama.cpp carga los embeddings rotados y la cabeza plegada. El objetivo restaura la base primal dentro de su propio grafo justo despues de la busqueda de embeddings, pero un borrador que toma prestadas las tablas no lo hace. La tarjeta incorpora ambos tensores ya desplegados en la base primal como tensores opcionales de la arquitectura DFlash, de modo que llama.cpp los emplea en lugar de tomarlos prestados. El autor senala que existen dos huecos independientes: corregir solo el embedding sigue dando aceptacion cero porque la cabeza prestada permanece plegada.

No se dispone de informacion sobre el dataset de entrenamiento del borrador, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO. El cuerpo proviene del borrador del fabricante y esta tarjeta solo anade las dos tablas en base primal y la re-cuantizacion.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo Ternary Bonsai 2 9B verifica, acelerando la generacion sin alterar las salidas del objetivo.
- Compatibilidad con llama.cpp sin parches: carga y funciona en llama.cpp estandar (prod), en mainline main13304 y en el build de Unsloth `b12966-mix-034de92`, asi como en builds derivados.
- Soporte de la variante `PTQ1_0` del objetivo en main13304.
- Dos variantes de tarjeta que difieren en la cuantizacion de las tablas y en el tamano del vocabulario del borrador (98.304 tokens en la variante recomendada), con el mismo cuerpo en ambas.
- Capacidad multilingue: la etiqueta `multilingual` aparece en los tags, aunque no se detallan los idiomas concretos.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling ni razonamiento multi-paso por si mismo, y no tiene modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Aceleracion de inferencia local de Ternary Bonsai 2 9B: usar la tarjeta como borrador en llama.cpp para reducir la latencia por token en despliegues de un solo usuario o en servidores pequenos, aprovechando que el objetivo ternario Q2_0 cabe en GPU de consumo.
- Integracion en pipelines existentes de llama.cpp sin cambiar de motor: al no requerir el fork de Prism ML ni parches, se puede anadir la decodificacion especulativa a un despliegue ya operativo en mainline o en el build de Unsloth.
- Servidores de generacion de texto con requisitos de fidelidad: como el borrador preserva las salidas del objetivo, es adecuado para aplicaciones donde no se acepta deriva en el texto generado (resumenes, redaccion asistida, generacion de codigo).
- Evaluacion comparativa de decodificacion especulativa: el repositorio y su codigo en GitHub incluyen mediciones, lo que permite reproducir el impacto de la aceptacion de tokens en distintos builds de llama.cpp.
- Despliegue en entornos con memoria limitada: la variante recomendada ocupa 1,30 GiB en disco, con 1006 MiB del borrador en VRAM y 318 MiB en RAM del host, lo que deja ventana para el objetivo en una GPU de 16 GB.
- Experimentacion con modelos ternarios y representaciones latentes de Hadamard: sirve como referencia para entender como adaptar borradores a objetivos con `prism.hadamard` y que condiciones del header GGUF exigen una tarjeta adaptada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una medicion de aceptacion de 0 de 4.772 tokens propuestos en el modelo hermano Bonsai 2 27B con un borrador sin adaptar, pero no se aportan cifras de rendimiento (throughput, latencia o tasas de aceptacion) para esta tarjeta concreta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: 1006 MiB en la variante recomendada (`DFlash2-Ternary-Bonsai-2-9B-llama.cpp-Q4_K_M-TQ2_K_Q4_K-DV98304.gguf`), segun la tabla de la model card.
- RAM del host para el borrador: 318 MiB en la variante recomendada.
- Tamano en disco de la variante recomendada: 1,30 GiB (repositorio completo: 3,0 GB).
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la variante recomendada deja ventana para el objetivo en una GPU de 16 GB.
- Cabe en GPU de consumo: si, segun la referencia a una GPU de 16 GB de la model card, siempre que se combine con el objetivo Ternary Bonsai 2 9B en Q2_0.
- Opciones de despliegue: llama.cpp estandar (prod), mainline main13304, build de Unsloth `b12966-mix-034de92` y builds derivados de llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2-9B-llama.cpp (esta tarjeta) | Borrador DFlash2 adaptado a objetivo Hadamard | ~0,8B (cuerpo de 6 capas) | No disponible | Apache-2.0 | Hugging Face, llama.cpp estandar y builds derivados |
| Borrador DFlash2 del fabricante para Ternary Bonsai 2 9B | Borrador DFlash2 sin adaptar | ~0,8B | No disponible | No disponible | Requiere el fork de Prism ML segun su README |
| Borrador DFlash2 para Bonsai 2 27B (tarjeta hermana) | Borrador DFlash2 adaptado a objetivo Hadamard | No disponible | No disponible | No disponible | Tarjeta mencionada por el autor; aceptacion 0 de 4.772 sin adaptar |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de decodificacion especulativa junto al objetivo Ternary Bonsai 2 9B; no genera texto por si mismo.
- Dependencia del header GGUF del objetivo: la tarjeta solo es necesaria y valida para objetivos con `prism.hadamard.version = 1` (tablas rotadas y cabeza plegada) o `version = 2` con `tied_output = true`; en objetivos con solo pesos de bloque plegados no hace falta.
- El borrador debe emparejarse con el objetivo correcto (Ternary Bonsai 2 9B en Q2_0); no se documenta compatibilidad con otros objetivos.
- La aceptacion de tokens depende del build de llama.cpp; el autor solo verifica prod, main13304 y el build de Unsloth `b12966-mix-034de92`.
- Riesgo de alucinacion: no aplica de forma directa porque las salidas las determina el objetivo, pero el borrador no corrige los sesgos ni las alucinaciones del modelo objetivo.
- Idiomas soportados no documentados: la etiqueta `multilingual` no viene acompanada de lista de idiomas.
- Sin datos de benchmarks ni de latencia/throughput publicados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y creado en diciembre de 2026: madurez y soporte comunitario no verificables.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base (`prism-ml/Ternary-Bonsai-2-9B-gguf`), cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-9B-llama.cpp
- Modelo base (objetivo): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Organizacion Prism ML: https://huggingface.co/prism-ml
- Codigo de build y mediciones en GitHub: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2-9B-llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de GGUF: https://huggingface.co/docs/hub/gguf
