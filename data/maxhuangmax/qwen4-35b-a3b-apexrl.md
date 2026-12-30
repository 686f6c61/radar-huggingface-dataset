# maxhuangmax/Qwen4-35B-A3B-ApexRL

## Resumen
Qwen4-35B-A3B-ApexRL (release 1228) es un ajuste fino mediante aprendizaje por refuerzo del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario maxhuangmax en Hugging Face el 27 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) orientado a razonamiento, programacion y tareas multimodales de imagen y texto, que declara 56 823 261 843 parametros totales en sus metadatos del Hub y una nomenclatura de "35B-A3B" que sugiere unos 35 000 millones de parametros totales y 3 000 millones activos por token (dato no confirmado en la informacion disponible).

El modelo se presenta como una alternativa ejecutable en un solo equipo frente a modelos de mayor escala de diciembre de 2026, con pesos completos en bfloat16 de 69,10 GB en disco y un repositorio de 113,7 GB. Su propuesta tecnica combina SFT, una fusión tipo Pareto y entrenamiento con recompensa verificable (RLVR) sobre tareas ejecutables, junto con un ecosistema abierto bajo licencia Apache 2.0 que incluye una variante FP8, una familia de cuantizaciones GGUF dinamicas de siete niveles, un banco de evaluacion de 42 tareas y un conjunto de datos de auto-juego.

Es relevante ahora porque el autor publica mediciones detalladas por precision de cuantizacion en una GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, incluyendo velocidades declaradas de hasta 185,8 tok/s en GGUF, lo que facilita evaluar el compromiso entre tamano en disco, velocidad y precision en tareas de razonamiento y programacion. Conviene senalar que tambien documenta una degradacion en LiveCodeBench v6 respecto al modelo base, por lo que la ficha debe leerse con esa advertencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con componentes recurrentes de estado (Gated DeltaNet / `ssm` segun la model card); etiqueta `qwen4_moe`, familia `qwen4` |
| Parametros totales | 56 823 261 843 segun metadatos del Hub; la nomenclatura comercial indica 35B-A3B |
| Parametros activos | 3B por la nomenclatura A3B (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos completos), FP8 con bloques `[128,128]`, y GGUF dinamica de 7 niveles: `Q8_0`, `UD-Q4_K_XL`, `UD-Q3_K_XL`, `UD-Q2_K_XL`, `UD-IQ2_XXS`, entre otras; proyeccion multimodal `mmproj` en BF16 sin perdida (0,90 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`), mas GGUF para `llama.cpp` y variante FP8 para `vLLM 0.36.0` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con etiqueta `qwen4_moe`. La model card menciona bloques recurrentes Gated DeltaNet identificados como `ssm` y el bloqueo en `Q8_0` de Attention, Gated DeltaNet, expertos compartidos, embeddings y cabeza de salida durante la cuantizacion dinamica, lo que indica un diseno hibrido entre atencion y computo recurrente de estado. Segun los metadatos del Hub, los pesos completos en bfloat16 ocupan 69,10 GB y el repositorio completo 113,7 GB. El pipeline declarado es `image-text-to-text`, con soporte multimodal y una proyeccion `mmproj` en BF16.

El ajuste se denomina ApexRL y la model card describe una fase SFT seguida de una fusion Pareto y entrenamiento por refuerzo con recompensas verificables de ejecucion (RLVR). Segun el autor, la SFT acorto la longitud de razonamiento entre un 17 % y un 43 % en tokens, lo que mejoro el codigo Python de backend del 80 % al 90 % y las restricciones bilingues del 33,3 % al 50 %, pero costo precision en programacion competitiva (LiveCodeBench v6 cae de 62,50 % en el base a 48,75 % en BF16). Se publica tambien un conjunto de datos de auto-juego con 200 trayectorias verificadas por ejecucion (`ApexRL-Open-SelfPlay-1228`) y un banco ejecutable de 42 tareas (`ApexRL-Eval-Bench`), ambos bajo Apache 2.0. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades
- Generacion de texto y razonamiento matematico de nivel olimpiada, con un modo de esfuerzo de razonamiento (`reasoning_effort` en niveles `none`, `low`, `high` y `xhigh` segun las pruebas publicadas).
- Razonamiento cientifico en preguntas tipo doctorado (GPQA-Diamond) y resolucion de problemas ejecutables en un arnes de 42 tareas.
- Programacion: generacion de codigo Python de backend validado mediante pruebas unitarias ejecutables, con mejoras declaradas del 10 % en tasa de exito frente al base.
- Capacidad multimodal de imagen y texto (pipeline `image-text-to-text`, proyeccion `mmproj` distribuida con las cuantizaciones GGUF).
- Cumplimiento estricto de restricciones en tareas bilingues ingles-chino, con una mejora declarada de 16,7 puntos frente al base en ese eje.
- Soporte de cuantizacion agresiva con retencion de calidad, gracias al bloqueo en `Q8_0` de atencion, `ssm`, expertos compartidos, embeddings y cabeza de salida.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento extenso o etiquetas think: la model card hace referencia a longitudes de pensamiento acortadas tras la SFT, pero no detalla el formato exacto.
- Capacidades de audio o video: no disponible.

## Casos de uso
- Razonamiento matematico asistido en educacion o investigacion: con un 96,7 % en `cons@4` de AIME 2025 segun el autor, el modelo sirve para resolver y verificar problemas de competicion en local, ejecutando la variante BF16 o FP8 en una sola GPU de 60 a 70 GB o la GGUF `UD-Q4_K_XL` en 46,21 GB.
- Generacion y correccion de codigo Python de backend en produccion: la SFT orientada a Python ejecutable y las pruebas unitarias lo hacen adecuado para tareas de refactorizacion y generacion de endpoints con validacion automatica en integracion continua, aunque no para programacion competitiva segun las cifras publicadas.
- Despliegue en estaciones de trabajo y equipos de borde: las cuantizaciones `UD-Q2_K_XL` (38,17 GB) y `UD-IQ2_XXS` (35,42 GB) permiten ejecutar el modelo con `llama.cpp` en equipos de 48 GB o menos, manteniendo 83,33 % en AIME 2025 segun la tabla del autor.
- Evaluacion de tareas ejecutables en pipelines de investigacion: el banco `ApexRL-Eval-Bench` de 42 tareas, bajo Apache 2.0, permite medir el modelo con geles reproducibles por nivel de esfuerzo de razonamiento.
- Atencion al cliente o asistentes multilingues ingles-chino con restricciones estrictas de formato: la mejora declarada de 16,7 puntos en restricciones estrictas bilingues lo hace interesante para respuestas con formato obligatorio, siempre que la ventana de contexto (no disponible) sea suficiente.
- Analisis de imagenes acompanadas de texto: el pipeline `image-text-to-text` con `mmproj` en BF16 permite describir o razonar sobre imagenes en local con las mismas cuantizaciones GGUF.
- Servicio de inferencia de baja latencia en una sola GPU: con 158 a 159 tok/s en `vLLM 0.36.0` para FP8 y BF16, y 181 a 185 tok/s en `llama.cpp` sobre Blackwell, encaja en despliegues de un solo nodo con requisitos de rendimiento altos.

## Benchmarks y rendimiento
Datos medidos y publicados por el autor en una GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (no verificados de forma independiente):

| Modelo / precision | Runtime | Tamano en disco | Velocidad | AIME 2025 | GPQA-Diamond | ApexRL-Eval-Bench | LiveCodeBench v6 | Media de 4 suites |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B base (FP8) | vLLM 0.36.0 | 60,16 GB | 158,0 tok/s | 88,33 % (`avg@4`, `cons@4` 93,3 %) | 85,86 % (170/198) | 74,15 % | 62,50 % (50/80) | 77,71 % |
| ApexRL-1228 BF16 | vLLM 0.36.0 | 69,10 GB | 159,0 tok/s | 88,33 % (`avg@4`, `cons@4` 96,7 %) | 84,34 % (167/198) | 80,83 % | 48,75 % (39/80) | 75,56 % |
| ApexRL-1228 FP8 | vLLM 0.36.0 | 60,16 GB | 158,3 tok/s | 85,00 % (`avg@2`, `cons@2` 86,7 %) | 82,00 % (82/100) | 80,83 % | 48,33 % (29/60) | 74,04 % |
| ApexRL-1228 `UD-Q4_K_XL` | llama.cpp | 46,21 GB | 185,8 tok/s | 76,67 % (`avg@2`, `cons@2` 86,7 %) | 81,67 % (49/60) | 74,15 % | 57,50 % (23/40) | 72,50 % |
| ApexRL-1228 `UD-Q3_K_XL` | llama.cpp | 41,80 GB | 184,2 tok/s | 85,00 % (`avg@2`, `cons@2` 83,3 %) | 86,67 % (52/60) | 74,15 % | 52,50 % (21/40) | 74,58 % |
| ApexRL-1228 `UD-Q2_K_XL` | llama.cpp | 38,17 GB | 183,8 tok/s | 83,33 % (`avg@2`, `cons@2` 86,7 %) | 83,33 % (50/60) | 78,75 % | 52,50 % (21/40) | 74,48 % |
| ApexRL-1228 `UD-IQ2_XXS` | llama.cpp | 35,42 GB | 181,6 tok/s | 83,33 % (`avg@2`, `cons@2` 86,7 %) | 81,67 % (49/60) | 78,33 % | 55,00 % (22/40) | 74,58 % |

Advertencias del propio autor sobre estas cifras: los conjuntos de LiveCodeBench v6 no son comparables entre filas (80 preguntas en base y BF16, 60 en FP8 y 40 en GGUF), y la puntuacion de AIME 2025 usa agregaciones distintas (`avg@4` y `cons@4` frente a `avg@2` y `cons@2`). No se han publicado resultados independientes de estas mediciones en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en BF16: aproximadamente 69,10 GB de pesos, por lo que se necesita una GPU de 80 GB o superior (A100 80 GB, H100 80 GB, H200) o una RTX PRO 6000 Blackwell de 96 GB.
- FP8: 60,16 GB de pesos; encaja con margen en una GPU de 80 GB y en la RTX PRO 6000 de 96 GB; el soporte esta verificado con `vLLM 0.36.0`.
- GGUF `UD-Q4_K_XL`: 46,21 GB, apto para GPU de 48 GB o superiores (por ejemplo RTX 6000 Ada 48 GB, A6000 48 GB) y para configuraciones con reparto entre GPU y CPU.
- GGUF `UD-Q2_K_XL` (38,17 GB) y `UD-IQ2_XXS` (35,42 GB): el autor afirma que caben "comodamente" en GPU de 24 GB, lo que implicaria descarga parcial de capas a CPU y no una residencia completa en VRAM; no se detalla la configuracion exacta.
- GPUs recomendadas: RTX PRO 6000 Blackwell (96 GB) para todas las variantes; A100 y H100 para BF16 y FP8; GPUs de 48 GB para `UD-Q4_K_XL`.
- Opciones de despliegue: `vLLM 0.36.0` para BF16 y FP8; `llama.cpp` y `llama-server --jinja` para las cuantizaciones GGUF; integracion con `transformers`. Compatibilidad con Ollama o TGI: no disponible.
- Velocidad declarada: 158 a 159 tok/s en `vLLM` sobre Blackwell y 181,6 a 185,8 tok/s en `llama.cpp` segun el nivel de cuantizacion. La latencia por token no se detalla.
- No se especifica el calculo de VRAM adicional para la proyeccion `mmproj` (0,90 GB en BF16) ni para la cache KV, porque la longitud de contexto no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL (1228) | 56,8B totales segun metadatos (nomenclatura 35B-A3B) | no disponible | AIME 2025 88,33 % (`avg@4`), GPQA-Diamond 84,34 %, Eval-Bench 80,83 % | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| Qwen4-35B-A3B (base) | mismo base | no disponible | AIME 2025 88,33 % (`avg@4`), GPQA-Diamond 85,86 %, Eval-Bench 74,15 % | Apache 2.0 | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash-1214 | 748B segun la model card | no disponible | no disponible | no disponible | mencionado en la model card |
| GLM-5.4 (Loop Transformer) | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| MiniMax-M4 | 2,74T totales / 66B activos | no disponible | no disponible | no disponible | mencionado en la model card |

La comparacion directa con los tres modelos mencionados por el autor es limitada porque la informacion proporcionada no incluye sus cifras de benchmarks ni sus licencias; solo se indica que requieren servidores multi-GPU o clusters, mientras que ApexRL se postula como ejecutable en una sola GPU.

## Limitaciones y advertencias
- Degradacion en programacion competitiva: LiveCodeBench v6 cae de 62,50 % en el base a 48,75 % en BF16 y 48,33 % en FP8 segun el propio autor, que atribuye la perdida a la reduccion de longitud de pensamiento tras la SFT.
- Cifras no verificadas por terceros: todos los benchmarks proceden del autor y de una unica configuracion de hardware; ademas, los conjuntos de evaluacion no son homogeneos entre filas (80, 60 y 40 preguntas en LiveCodeBench v6; `avg@2` y `avg@4` en AIME 2025).
- Riesgo de alucinacion: no disponible como dato medido; los modelos de razonamiento con modo de pensamiento extenso suelen presentar riesgo en tareas factuales, pero no hay evaluacion publicada en la informacion disponible.
- Idiomas limitados a ingles y chino: no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto no disponible, lo que impide evaluar casos de uso con documentos largos.
- Sesgos conocidos: no disponible.
- Compatibilidad de metadatos: los metadatos del Hub indican 56,8B parametros frente a la nomenclatura 35B-A3B; conviene verificar la cifra antes de dimensionar hardware.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no incluye avisos adicionales sobre datos de entrenamiento ni sobre el modelo base; se recomienda revisar la licencia de Qwen/Qwen4-35B-A3B.
- Despliegue: la calidad en cuantizaciones de 2 bits no compensa la perdida frente a FP8 en LiveCodeBench v6, aunque el autor defiende la retencion en matematicas y ciencia; el rendimiento en `vLLM` solo se declara verificado para BF16 y FP8.
- La model card esta redactada parcialmente en chino e ingles y contiene afirmaciones promocionales; no se dispone de informacion sobre el proceso de RL, detalles del dataset ni curvas de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Cuantizaciones GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Banco de evaluacion ApexRL: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Dataset de auto-juego: https://huggingface.co/datasets/maxhuangmax/ApexRL-Open-SelfPlay-1228
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
