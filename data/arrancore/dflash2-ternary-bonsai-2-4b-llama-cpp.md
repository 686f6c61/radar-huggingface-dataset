# ARRANCORE/DFlash2-Ternary-Bonsai-2-4B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2-4B-llama.cpp es una tarjeta de modelo borrador (draft model) para decodificación especulativa sobre el modelo objetivo Ternary Bonsai 2 4B de Prism ML, un modelo ternario cuantizado a Q2_0 con arquitectura Hadamard-latent. El autor, ARRANCORE, reempaqueta el borrador DFlash2 original del proveedor (6 capas, unos 0,8B de parámetros) re-cuantizado a 4 bits y le añade dos tensores en base primal (`token_embd.weight` y un `output.weight` propio) para que la decodificación especulativa funcione en llama.cpp sin parches.

El problema que resuelve es concreto: en un objetivo Hadamard-latent con versión 2 y salida atada (`tied_output = true`), llama.cpp carga la tabla de embeddings rotada y el borrador DFlash2, que no tiene tabla ni cabeza propias y las toma prestadas del objetivo, ve filas rotadas y una cabeza rotada. El resultado medido con el borrador sin adaptar es una tasa de aceptación de 0,0–0,3 % y una caída de decodificación de 178 t/s a 76–77 t/s. La corrección vive en la tarjeta y no en el motor, por lo que carga en llama.cpp estándar (b12345, b13304) y en builds derivados como el de Unsloth (`b12966-mix-034de92`).

La relevancia es práctica: permite aplicar decodificación especulativa a un objetivo ternario de 4B en builds sin parchear, con ganancias declaradas de +16 % a +46 % en decodificación sobre código en inglés en todos los builds probados, aunque el comportamiento en prosa con modo thinking depende del build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft (backbone de 6 capas, ~0,8B parámetros) sobre objetivo Hadamard-latent; arquitectura transformer con decodificación especulativa |
| Parametros totales | ~0,8B (borrador); el objetivo Ternary Bonsai 2 4B tiene 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Borrador re-cuantizado a 4 bits; objetivo en Q2_0 (ternario) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 0,8 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2-4B-gguf (relación: adapter) |
| Librería / runtime | llama.cpp (b12345, b13304, Unsloth b12966-mix-034de92) |

## Arquitectura y entrenamiento

El borrador DFlash2 es un modelo auxiliar de 6 capas y unos 0,8B de parámetros que se usa para proponer tokens que el objetivo Ternary Bonsai 2 4B verifica en cada ronda. DFlash2 no dispone de tabla de embeddings ni de cabeza de salida propias: en la arquitectura DFlash ambos tensores son opcionales y, cuando faltan, el borrador los toma prestados del objetivo. Esta tarjeta los aporta explícitamente en base primal: `token_embd.weight`, desenvuelto de la tabla del objetivo, y un `output.weight` propio recortado al vocabulario reducido del borrador, porque el archivo del objetivo no tiene tensor de cabeza (salida atada).

El objetivo es un modelo Hadamard-latent con `prism.hadamard.version = 2` y `tied_output = true`: llama.cpp carga la tabla de embeddings rotada y pliega cada peso que lee del flujo residual, y el objetivo restaura la base primal dentro de su propio grafo justo después de la búsqueda de embeddings. El borrador, al no tener tablas propias, veía filas rotadas y una cabeza rotada, lo que provocaba el rechazo casi total de los tokens propuestos. La corrección se limita a incluir los dos tensores opcionales en base primal dentro de la tarjeta, sin modificar el motor. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO para el borrador.

## Capacidades

- Generación de texto como modelo borrador en decodificación especulativa sobre Ternary Bonsai 2 4B.
- Propuesta de tokens verificados por el objetivo en cada ronda de verificación; el borrador no genera salida final por sí solo.
- Compatibilidad con llama.cpp estándar (b12345, b13304) y builds derivados (Unsloth `b12966-mix-034de92`) sin parches del motor.
- Soporte multilingüe heredado del objetivo (etiqueta `multilingual`), sin lista de idiomas publicada.
- Ganancia declarada de +16 % a +46 % en decodificación sobre código en inglés en todos los builds probados.
- Comportamiento en prosa con modo thinking: gana en el build de Unsloth y rinde por debajo del objetivo desnudo en builds estándar.
- No dispone de capacidades de visión, audio, tool calling ni agentes propias; depende del objetivo.

## Casos de uso

- Aceleración de inferencia de código en local: usar el borrador junto al objetivo Ternary Bonsai 2 4B en llama.cpp para obtener entre +16 % y +46 % de velocidad de decodificación en generación de código en inglés, con salida idéntica a la del objetivo.
- Despliegue en builds sin parchear: integrar la tarjeta en instalaciones estándar de llama.cpp (b12345 o b13304) donde no se puede aplicar un parche al motor, ya que la corrección reside en los tensores de la tarjeta.
- Evaluación de decodificación especulativa sobre modelos ternarios: emplear esta tarjeta como referencia para medir tasas de aceptación y `tau` en objetivos Hadamard-latent con salida atada.
- Servidores de inferencia con presupuesto de VRAM ajustado: el borrador añade solo ~0,8 GB de pesos (re-cuantizados a 4 bits) sobre el objetivo Q2_0, lo que permite ganar velocidad sin cambiar el objetivo.
- Pipelines de generación de código en CI/CD: acelerar la generación de fragmentos de código en inglés en tareas de autocompletado o revisión, aprovechando la ganancia medida en código.
- Experimentación con arquitecturas Hadamard-latent: usar la tarjeta para estudiar cómo la rotación de la tabla de embeddings y el plegado de pesos afectan a la aceptación de borradores en decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones internas del autor sobre decodificación especulativa:

| Medicion | Valor |
|---|---|
| Aceptación con borrador sin adaptar | 0,0–0,3 % (7 de 4.744 tokens propuestos en 2 celdas de 598 y 591 rondas) |
| `tau` con borrador sin adaptar | 1,00 |
| Decodificación con borrador sin adaptar | 76–77 t/s |
| Decodificación del objetivo desnudo | 178 t/s |
| Ganancia con borrador adaptado (código en inglés) | +16 % a +46 % en todos los builds probados |
| Prosa con thinking | Gana en build de Unsloth; por debajo del objetivo desnudo en builds estándar |

## Requisitos de hardware

- VRAM estimada para el borrador: ~0,8 GB de pesos (re-cuantizado a 4 bits), según el tamaño del repositorio; la VRAM total depende del objetivo Ternary Bonsai 2 4B en Q2_0.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el borrador es pequeño (~0,8B) y el objetivo es de 4B en Q2_0, pero no se publican requisitos concretos.
- Opciones de despliegue: llama.cpp (b12345, b13304) y builds derivados como Unsloth `b12966-mix-034de92`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: decodificación de 178 t/s para el objetivo desnudo y 76–77 t/s con el borrador sin adaptar; con el borrador adaptado, +16 % a +46 % sobre código en inglés. No se publican cifras absolutas del borrador adaptado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2-4B-llama.cpp (esta tarjeta) | ~0,8B (borrador) | no disponible | +16 % a +46 % decodificación en código; aceptación corregida frente a 0,0–0,3 % del borrador sin adaptar | Apache-2.0 | Hugging Face, GGUF, llama.cpp |
| Borrador DFlash2 del proveedor (sin adaptar) | ~0,8B | no disponible | Aceptación 0,0–0,3 %, `tau` 1,00, 76–77 t/s | no disponible | Hugging Face (prism-ml) |
| Tarjetas adaptadas para Bonsai 2.5, Bonsai 2 27B y Bonsai 2 9B | no disponible | no disponible | Misma corrección de tablas en base primal | no disponible | Hugging Face (ARRANCORE) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El borrador no genera salida por sí solo: requiere el objetivo Ternary Bonsai 2 4B en Q2_0 y solo aporta aceleración mediante decodificación especulativa.
- En prosa con modo thinking, el rendimiento depende del build: gana en el build de Unsloth y rinde por debajo del objetivo desnudo en builds estándar; el autor recomienda consultar la sección de tokens por ronda de verificación antes de usarlo en prosa.
- La corrección solo aplica a objetivos Hadamard-latent de versión 2 con `tied_output = true`; para objetivos con versión 1 o con tablas en base primal, la tarjeta no es necesaria o no es suficiente por sí sola.
- No se publican datos sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma del borrador.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el objetivo tienen sus propias condiciones que deben verificarse.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El proyecto se mantiene sin patrocinio ni financiación; no hay garantía de soporte continuado.
- No se dispone de información sobre cuantizaciones alternativas del borrador más allá de los 4 bits indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-4B-llama.cpp
- Modelo base (objetivo): https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Organización Prism ML: https://huggingface.co/prism-ml
- Código y mediciones en GitHub: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2-4B-llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación GGUF: https://huggingface.co/docs/hub/gguf
