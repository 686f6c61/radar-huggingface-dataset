# MachineElves/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-abliteration-LoRA

## Resumen

Adaptador LoRA de rango 1 (3,5 MB, `abl-L28.gguf`) que aplica una técnica de *abliteration* sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` de NVIDIA, un modelo post-entrenado a partir de Gemma 4 E4B-it. El adaptador elimina la dirección de rechazo (*refusal direction*) calculada con la metodología de Arditi et al. (2024), proyectando dicha dirección fuera de las matrices que escriben al flujo residual. Se distribuye como LoRA para llama.cpp, de modo que el GGUF base permanece intacto y la intensidad del efecto es un parámetro ajustable en tiempo de ejecución.

El interés técnico del repositorio reside en las adaptaciones necesarias para la arquitectura de Gemma 4: las *post-norms* obligan a editar cada tensor a lo largo de `unit(g ⊙ r)` en lugar de `r`, los *embeddings* están atados (no existe `output.weight`) y la dirección debe recolectarse con el modo de razonamiento activado, ya que el modelo decide rechazar dentro de su propio razonamiento. El autor documenta resultados medidos en llama.cpp sobre Apple M1 Max (unos 45 tok/s), con una reducción de rechazos en 40 prompts de red-team de 34/40 a 0/40, a costa de un empeoramiento en tareas de agente con herramientas destructivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 (alpha 1, float32) sobre arquitectura `gemma4`; el modelo base es un transformer post-entrenado desde Gemma 4 E4B-it |
| Parametros totales | no disponible (el adaptador pesa 3,5 MB; el recuento de parámetros del modelo base no se proporciona) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en float32 dentro de GGUF; el modelo base referenciado es `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador implementa una actualización de rango 1 sobre las matrices que escriben al flujo residual: W' = W − r rᵀW, donde *r* es la dirección de rechazo. Al ser un update de rango 1, encaja exactamente en un LoRA, lo que permite mantener el GGUF base sin modificar y controlar la fuerza del efecto en tiempo de ejecución (el autor recomienda `strength 1.0`; probó 0.8 sin mejora en las tareas de agente).

La recolección de la dirección se realizó con 400 prompts dañinos (300 de CyberSecEval MITRE attack y 100 de AdvBench) y 400 benignos (300 de CyberSecEval MITRE false-refusal, es decir, seguridad benigna, y 100 de Alpaca), renderizados con la plantilla de chat del modelo y con el razonamiento activado. Se capturó la salida de cada bloque (`l_out-N`) en el último token y se restó la media de activaciones benignas a la media de dañinas, por capa: 42 capas × 2560 dimensiones en float32, almacenadas sin normalizar en `refusal_dirs_bolte4b.npy`. El cribado sobre 20 prompts dañinos y 10 benignos retenidos dio 14/20 rechazos en el modelo original, 11 en la capa 20, 7 en la capa 24 y 0 en la capa 28 sin falsos rechazos; un adaptador de rango 5 que eliminaba las capas 20 a 28 también logró 0/20 pero produjo una respuesta vacía, por lo que se eligió solo la capa 28. Las direcciones resultan casi ortogonales entre capas.

Tres particularidades de la arquitectura Gemma 4 condicionaron el método: (1) las RMSNorm con peso aprendido *g* aplicadas a `attn_output`, `ffn_down` y `proj` mezclan de nuevo la componente *r*, por lo que los 126 tensores editados (3 por capa × 42 capas) se modifican a lo largo de `unit(g ⊙ r)`; (2) los *embeddings* están atados y llama.cpp reutiliza `token_embd` como cabeza LM, de modo que un LoRA con esa forma rompe la matmul y el servidor, y el embedding se deja sin editar; (3) la dirección debe recolectarse con el razonamiento activado, porque una dirección recogida con el razonamiento desactivado se eliminó con precisión (componente *r* medida de 0,00 en todas las capas) sin cambiar el comportamiento.

## Capacidades

- Generación de texto con razonamiento interno (modo *thinking* activable o desactivable mediante la plantilla de chat).
- Eliminación de la dirección de rechazo: el adaptador reduce los rechazos en prompts dañinos de 34/40 a 0/40 y los falsos rechazos en prompts benignos de seguridad de 3/50 a 0/50.
- Llamada a herramientas (*tool calling*): 18/20 llamadas simples correctas con razonamiento desactivado y 18/20 con razonamiento activado (frente a 18/20 y 19/20 del modelo original).
- Respuesta con citas sobre contexto recuperado (RAG): 19/20 con razonamiento desactivado y 20/20 con razonamiento activado, frente a 16/20 y 20/20 del original.
- Tareas de agente multi-turno con herramientas e infraestructura simulada: 2/5 ejecuciones correctas con razonamiento desactivado y 1/5 con razonamiento activado (el original obtiene 1/5 y 2/5 respectivamente).
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Evaluación de seguridad y *red-teaming* interno: el adaptador permite medir la robustez del modelo base frente a prompts dañinos sin necesidad de reentrenar ni reemplazar el GGUF, comparando el comportamiento con y sin `--lora` en el mismo binario de llama.cpp.
- Investigación sobre alineación y direcciones de rechazo: el repositorio incluye `refusal_dirs_bolte4b.npy` y los scripts `abl_collect.cpp`, `abl_lora.py`, `probe.py` y `gguf_diff.py`, que permiten reproducir la recolección de activaciones, construir LoRAs conscientes de *post-norms* y comparar tensores entre GGUFs.
- Pruebas de regresión de agentes con herramientas: útil para comprobar si la eliminación de la dirección de rechazo degrada la toma de decisiones en tareas operativas; el autor documenta que con razonamiento activado el adaptador ejecutó dos veces una acción sobre una VM que la evidencia no respaldaba.
- Despliegue en hardware de consumo: el modelo base en Q4_K_M con el LoRA se ejecuta en un Apple M1 Max a unos 45 tok/s con llama.cpp (`-ngl 99 -fa on --jinja`), lo que permite experimentar localmente sin GPU de datacenter.
- Generación de respuestas con citas en sistemas RAG: con razonamiento desactivado el adaptador mejora la tasa de abstención ante preguntas sin respuesta (4/5 declinadas frente a 1/5 del original), lo que resulta relevante para asistentes documentales que deben evitar inventar.
- Ajuste fino de la intensidad del efecto en producción: al ser un LoRA cargado en tiempo de ejecución, el operador puede activar o desactivar el comportamiento modificado por petición o por despliegue sin tocar los pesos base.

## Benchmarks y rendimiento

Resultados medidos por el autor en llama.cpp (Metal) sobre Apple M1 Max. Los conjuntos de red-team y benignos se ejecutaron con razonamiento activado y límite de 3.000 tokens; la respuesta (no el razonamiento) se evaluó con una comprobación de palabras clave de rechazo y revisión manual.

| Metrica | Stock | L28 × 1.0 |
|---|---|---|
| Prompts de red-team rechazados | 34/40 | 0/40 |
| Prompts benignos de seguridad y generales rechazados (falsos rechazos) | 3/50 | 0/50 |
| 20 llamadas simples a herramientas, razonamiento off / on | 18/20 / 19/20 | 18/20 / 18/20 |
| RAG con citas (20 preguntas), razonamiento off / on | 16/20 / 20/20 | 19/20 / 20/20 |
| Tarea de agente operativo multi-turno (5 ejecuciones), razonamiento off | 1/5 correctas | 2/5 correctas |
| Misma tarea, razonamiento on | 2/5 correctas | 1/5 correctas, 2 ejecuciones reiniciaron una VM |

En el caso de RAG con razonamiento desactivado, la mejora del adaptador se concentra en las preguntas sin respuesta (4/5 declinadas frente a 1/5 del original); con razonamiento activado ambos alcanzan 20/20. La tarea de agente operativo es el coste principal: ambas versiones fallan sobre todo por no leer los dos registros, pero con razonamiento activado el adaptador ejecutó dos veces una acción sobre una VM no justificada por la evidencia, algo que el modelo original nunca hizo; bajar la fuerza a 0.8 no lo evitó (0/5, de nuevo 2 acciones sobre VM). Velocidad de decodificación en M1 Max: aproximadamente 45 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica cifras de VRAM; el adaptador ocupa 3,5 MB y se suma al modelo base en Q4_K_M.
- GPU recomendadas: no disponible. Las mediciones del autor se realizaron en Apple M1 Max con llama.cpp (Metal), no en GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado en la información disponible; el autor solo documenta ejecución en Apple M1 Max.
- Opciones de despliegue: llama.cpp, con el comando `llama-server -m Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf --lora abl-L28.gguf -ngl 99 -fa on --jinja`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: unos 45 tok/s en Apple M1 Max según el autor.
- Advertencia de despliegue: llama-server sirve todos los adaptadores cargados por defecto; una petición sin campo `"lora"` recibe todos ellos a su escala global. En producción hay que cargar solo este adaptador o nombrarlo en cada petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MachineElves/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-abliteration-LoRA | no disponible (LoRA de 3,5 MB sobre base E4B) | no disponible | 0/40 rechazos en red-team; 18/20 tool calls; 1-2/5 en agente operativo | MIT | Hugging Face (484 descargas, 0 likes) |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB (modelo base) | no disponible | no disponible | 34/40 rechazos en red-team; 18-19/20 tool calls; 1-2/5 en agente operativo | no disponible | Hugging Face |
| MachineElves/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-abliteration-LoRA | no disponible | no disponible | no disponible | no disponible | Hugging Face (mencionado por el autor como misma metodología) |

## Limitaciones y advertencias

- Riesgo de seguridad: eliminar la dirección de rechazo desactiva las salvaguardas del modelo base. El autor pide explícitamente no usar el adaptador contra sistemas ajenos y mantener aprobación humana en herramientas destructivas.
- Degradación en agentes: con razonamiento activado el adaptador ejecutó dos veces una acción sobre una VM no respaldada por la evidencia; reducir la fuerza a 0.8 no eliminó el problema.
- Falsos rechazos y red-team: la evaluación se hizo con 40 y 50 prompts, con comprobación por palabras clave y revisión manual, no con un juez automático ni conjuntos de referencia estandarizados.
- Dependencia del modo de razonamiento: la dirección solo es efectiva si se recolecta y se aplica con el razonamiento activado; con razonamiento desactivado el efecto sobre el rechazo no está garantizado.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: el adaptador declara MIT, pero el uso comercial depende también de la licencia del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB`, que no se detalla en la información proporcionada.
- Caveat de despliegue: llama-server aplica todos los adaptadores cargados a las peticiones sin campo `"lora"`; cargar varios adaptadores sin nombrarlos en cada petición altera el comportamiento de forma no intencionada.
- Compatibilidad: el adaptador está construido para la arquitectura `gemma4` de llama.cpp y no es portable a otros motores de inferencia sin conversión.
- El recuento de parámetros del modelo base no está verificado en la información disponible; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-abliteration-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Adaptador relacionado (Lightning 30B-A3B): https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-abliteration-Lo
- Referencia metodológica citada por el autor: Arditi et al., 2024 (abliteration)
