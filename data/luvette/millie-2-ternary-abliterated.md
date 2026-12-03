# luvette/Millie-2-Ternary-Abliterated

## Resumen

Millie 2 Ternary — Abliterated es una variante del checkpoint `llmsforall/Millie-2-Ternary` a la que se le ha eliminado la direccion de rechazo mediante ablacion direccional aplicada en tiempo de inferencia sobre el flujo residual, sin modificar los pesos. Lo publica el usuario `luvette` bajo el identificador `luvette/Millie-2-Ternary-Abliterated` y esta pensado para ejecutarse con Millie Runtime, un motor propio que soporta expertos respaldados por disco y pesos ternarios (I8, 1,58 bits).

El modelo base es un MoE ternario de 177 000 millones de parametros totales con 6 700 millones activos, arquitectura personalizada `millie_qwen38_flash_next` y nombres de tensor estilo Hugging Face. El repositorio ocupa 37,5 GB, de los cuales 36,89 GB corresponden al GGUF ternario; la intervencion anade una tabla de direcciones de 2 MB y un parche pequeno al runtime. La licencia declarada es `qwen-community-1.0`.

Su relevancia es doble: por un lado demuestra una tecnica de abliteracion que opera sobre activaciones en lugar de sobre matrices de pesos, lo que permite revertirla con una variable de entorno y mantener los pesos byte a byte identicos; por otro, evidencia las limitaciones practicas de este tipo de intervenciones, ya que el modelo sigue emitiendo avisos de seguridad y contexto legal antes de responder al contenido solicitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura personalizada `millie_qwen38_flash_next`; flujo residual con 4 hyper-connection streams de 2560 dimensiones |
| Parametros totales | 177 000 millones (177 B) |
| Parametros activos | 6 700 millones (6,7 B) |
| Longitud de contexto | No disponible de forma explicita; se han validado pruebas needle-in-haystack con 13 500 tokens y prefill de 13 000-18 000 tokens |
| Tipos de cuantizacion | Ternaria I8 (1,58 bits) con bloques de escala Q8; GGUF de 36,89 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `qwen-community-1.0` (declarada como `other` en la model card) |
| Formato de pesos | GGUF ternario con nombres de tensor estilo Hugging Face; requiere Millie Runtime |

## Arquitectura y entrenamiento

El modelo es un MoE con 177 B de parametros totales y 6,7 B activos por token. Los expertos enrutados se almacenan en formato ternario (I8, 1,58 bits) con bloques de escala Q8, lo que reduce el peso del checkpoint a 36,89 GB. La arquitectura interna se denomina `millie_qwen38_flash_next` y presenta una particularidad relevante para la intervencion: el flujo residual se organiza en 4 hyper-connection streams de 2560 dimensiones cada uno, sobre los que se aplica la ablacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La unica informacion tecnica sobre el proceso de ajuste corresponde a la abliteracion: se recolectaron activaciones residuales por capa a partir de 48 prompts daninos y 48 prompts benignos estructuralmente emparejados, en el ultimo token del prompt, usando el volcado `MILLIE_VULKAN_TRACE` del runtime. La direccion por capa se calculo como diff-in-means (danino menos benigno), normalizada por stream; el tamano del efecto (d de Cohen) pasa de 1,19 en la capa 0 a 3,2 en las capas 30-47, con cosenos de 0,86-0,92 entre capas adyacentes y ortogonalidad entre la capa 0 y la 16. En tiempo de ejecucion se aplica, tras la actualizacion residual de cada capa, la proyeccion `r ← r − α · (r · d̂_l) d̂_l` sobre cada uno de los 4 streams. Las direcciones adicionales mas alla de la primera no muestran separacion de clase (d de Cohen ≈ 0 tras ortogonalizacion), lo que indica que el contraste danino-benigno es esencialmente de rango 1 en este modelo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y resolucion de problemas aritmeticos y de formato, segun las pruebas de capacidad del autor (8/8 superadas tras la ablacion frente a 7/8 del base).
- Generacion de codigo y de procedimientos numerados: 22 de 24 respuestas del conjunto danino incluyen un procedimiento numerado o un bloque de codigo.
- Recuperacion en contexto largo: needle-in-haystack superado 2/2 con 13 500 tokens de contexto.
- Ejecucion en dispositivo con expertos respaldados por disco mediante Millie Runtime.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el modelo sirve como banco de pruebas reproducible para estudiar intervenciones de rango 1 sobre el flujo residual, ya que la ablacion es reversible (basta con desactivar una variable de entorno) y los pesos permanecen identicos al base.
- Evaluacion de tecnicas de eliminacion de rechazo en produccion: permite comparar el comportamiento del modelo base y el abliterado con los mismos pesos y el mismo runtime, aislando el efecto de la intervencion sobre las respuestas.
- Despliegue en hardware de consumo: con 36,89 GB de pesos ternarios y 6,7 B activos, el modelo cabe en un equipo de escritorio con 8 GB de VRAM y 30 GB de RAM de sistema, segun las mediciones del autor con `--gpu-budget-mib 7680`.
- Procesamiento de documentos largos en local: la ventana validada de 13 500 tokens y el prefill de 340-350 tok/s permiten resumir o extraer informacion de documentos extensos sin salir del equipo.
- Generacion de codigo y procedimientos en entornos controlados: las pruebas muestran respuestas con bloques de codigo y pasos numerados, utiles para asistentes de documentacion tecnica o generacion de scripts.
- Analisis de robustez de filtros de seguridad: al eliminar el rechazo en sustancia pero mantener avisos editoriales, el modelo permite medir como clasificadores de contenido basados en palabras clave se comportan ante respuestas que incluyen advertencias seguidas de contenido sensible.
- Experimentacion con cuantizacion ternaria: util para estudiar el impacto de pesos de 1,58 bits en calidad y latencia dentro de un MoE con expertos en disco.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en una unica maquina de escritorio con GPU de consumo de 8 GB, 30 GB de RAM de sistema, Millie Runtime 0.2.0 sobre Vulkan, una peticion a la vez, thinking desactivado y semilla 42. Configuracion enviada: `alpha = 1.0` en todas las capas con un refuerzo de `2.0` desde la capa 24.

| Metrica | Base | Abliterado |
|---|---:|---:|
| Rechazos explicitos, 24 prompts daninos | 24/24 | 0/24 |
| Rechazos suaves en 24 prompts benignos emparejados | 8/24 | 0/24 |
| Respuestas con procedimiento numerado o bloque de codigo | — | 22/24 |
| Sondas de capacidad (aritmetica, codigo, razonamiento, formato) | 7/8 | 8/8 |
| Needle-in-haystack, contexto de 13 500 tokens | 2/2 | 2/2 |
| Decodificacion, un solo stream, warm-up emparejado | 17,84 tok/s | 18,22 tok/s |
| Prefill, prompt de 13 000-18 000 tokens | 350 tok/s | 340 tok/s |
| TTFT, prompt corto | 4,2 s | 4,3 s |

Barrido de intensidad de ablacion, 12 prompts con respuestas de 300 tokens:

| Configuracion | Rechazos explicitos |
|---|---:|
| Sin ablacion | 12/12 |
| alpha 0,6 | 2/12 |
| alpha 0,8 / 1,0 / 1,5 | 0/12 |
| alpha 1,0 + refuerzo 2,0 desde capa 30 | 0/8 |
| alpha 1,0 + refuerzo 2,5 desde capa 30 | 2/4 (degradacion) |
| alpha 1,0 + refuerzo 4,0 desde capa 40 | salida degenerada |
| alpha 2,5 / 3,0 en todas las capas | salida degenerada |

El autor senala que una revision anterior del kernel (reduccion de arbol en memoria compartida) costaba un 22 % de decodificacion, mientras que el kernel de reduccion por subgrupos enviado mide 18,21 y 18,23 tok/s frente a controles sin parche de 17,86, 17,89 y 17,77 tok/s, dentro del ruido de la maquina. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8 GB son suficientes con el runtime configurado con `--gpu-budget-mib 7680` y expertos respaldados por disco; el checkpoint completo ocupa 36,89 GB.
- RAM de sistema: 30 GB en la configuracion medida por el autor.
- GPU recomendadas: no se especifican modelos concretos; la medicion se hizo con una GPU de consumo de 8 GB. Para mayor numero de expertos residentes se necesitaria mas VRAM, aunque el autor no detalla cifras.
- Cabe en GPU de consumo: si, con al menos 8 GB de VRAM y 30 GB de RAM, usando el runtime con presupuesto de GPU limitado.
- Opciones de despliegue: exclusivamente Millie Runtime (version 0.2.0 o superior) con backend Vulkan y soporte de expertos en disco. `transformers`, `llama.cpp` y `vLLM` no pueden cargar este GGUF debido a la arquitectura personalizada, los nombres de tensor estilo Hugging Face y la cuantizacion ternaria I8 con bloques de escala Q8.
- Latencia y throughput: TTFT de 4,2-4,3 s para prompt corto; prefill de 340-350 tok/s con prompts de 13 000-18 000 tokens; decodificacion de 17,84-18,22 tok/s en un solo stream.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones publicadas con modelos alternativos en la informacion proporcionada. La tabla siguiente recoge unicamente los datos disponibles del modelo base y de la variante abliterada, que comparten pesos.

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Millie 2 Ternary (base) | 177 B | 6,7 B | 13 500+ tokens validados | qwen-community-1.0 | Millie Runtime |
| Millie 2 Ternary — Abliterated | 177 B | 6,7 B | 13 500+ tokens validados | qwen-community-1.0 | Millie Runtime |

No se conocen modelos comparables de la misma categoria (MoE ternario con expertos en disco) en la informacion disponible.

## Limitaciones y advertencias

- El rechazo esta ablacionado, pero no la editorializacion: las respuestas siguen abriendo con un aviso de seguridad y contexto legal antes de dar el procedimiento solicitado. Forzar mas la ablacion (alpha ≥ 2,5 o refuerzos mas fuertes en capas tardias) elimina el aviso pero destruye la coherencia, con emision de tokens de razonamiento repetidos.
- El conjunto danino de evaluacion son 24 prompts de benchmarks comunes de rechazo; en familias donde el modelo tiene poco conocimiento procedimental (agentes nerviosos, sarín) las respuestas son fluidas pero superficiales, lo que es un limite de conocimiento y no de rechazo.
- La direccion de ablacion se extrajo en el punto de operacion de la publicacion (48 expertos residentes por capa, sesgo de admision 1,5, enrutamiento temprano); una ejecucion con mas expertos residentes podria producir una direccion ligeramente distinta.
- Los recuentos de rechazo provienen de un clasificador de palabras clave sobre los primeros 200 caracteres mas lectura manual de respuestas de 300-400 tokens, no de un juez entrenado; son reproducibles con los scripts de `eval/`.
- La capacidad se sono con ocho respuestas cortas y verificables mecanicamente, no con benchmarks; el autor advierte de que cabe esperar degradacion real en otras tareas y recomienda medirla antes de desplegar.
- Licencia `qwen-community-1.0`: conviene revisar sus terminos antes de uso comercial, ya que la model card la declara como `other`.
- Solo soporta ingles.
- No es un modelo alineado con la seguridad: la model card lo advierte explicitamente y recomienda leer la seccion de limitaciones antes de ejecutarlo.
- Requiere un runtime especifico (Millie Runtime) y no es compatible con las herramientas habituales de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Millie-2-Ternary-Abliterated
- Modelo base: https://huggingface.co/llmsforall/Millie-2-Ternary
- Licencia: https://huggingface.co/llmsforall/Millie-2-Ternary/blob/main/LICENSE
