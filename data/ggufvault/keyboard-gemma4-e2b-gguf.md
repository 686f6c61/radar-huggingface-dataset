# ggufvault/keyboard-gemma4-e2b-GGUF

## Resumen

keyboard-gemma4-e2b-GGUF es la version cuantizada en formato GGUF del modelo makes-sense/keyboard-gemma4-e2b, un ajuste fino de google/gemma-4-E2B-it orientado a tareas de teclado: autocompletado de texto, correccion de erratas y filtrado de mensajes de riesgo. Lo publica ggufvault, un repositorio especializado en conversion de modelos a GGUF mediante llama.cpp, con cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M).

El modelo conserva la arquitectura multimodal Gemma4ForConditionalGeneration del modelo base, con aproximadamente 5.100 millones de parametros segun la model card (los metadatos del Hub indican 4.628.569.635 parametros de pesos completos). El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto, e incluye el proyector multimodal mmproj necesario para el despliegue en llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que ofrece un modelo de 5B con licencia Apache 2.0, cuantizado para ejecucion local en hardware de consumo, especializado en asistencia de escritura. El ajuste fino se realizo con GRPO sobre el dataset makes-sense/keyboard-train y muestra mejoras sustanciales frente al Gemma 4 E2B original en tareas de completado y correccion de erratas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, vision + texto) |
| Parametros totales | 5,10B segun model card; 4.628.569.635 en metadatos del Hub |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tokenizer.chat_template embebido y proyector mmproj) |

## Arquitectura y entrenamiento

La arquitectura es Gemma4ForConditionalGeneration, un transformer multimodal de la familia Gemma 4 que procesa texto e imagen (pipeline image-text-to-text). El modelo base google/gemma-4-E2B-it fue ajustado por makes-sense mediante GRPO (Group Relative Policy Optimization) sobre el dataset makes-sense/keyboard-train, con el objetivo de optimizar tareas de asistencia de teclado: completado de texto, correccion de erratas y clasificacion de seguridad de mensajes.

La cuantizacion GGUF se realizo con llama.cpp usando K-Quants estaticas. El corpus de calibracion es bartowski_v6, una mezcla hibrida de chat multi-turno, tool calling, razonamiento matematico (gsm8k) y codigo Python, disenada para preservar calidad en dominios diversos tras la cuantizacion. La model card menciona etiquetas think y un chat template Jinja2 de Gemma 4 Turn Format (18.566 caracteres), con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto en ingles y asistencia de escritura (autocompletado de frases y mensajes).
- Correccion de erratas y errores tipograficos, con mejora medida frente al modelo base.
- Clasificacion y filtrado de mensajes de riesgo ("guard"): deteccion de contenido problematico con baja tasa de falsos positivos.
- Entrada multimodal: procesamiento de imagenes junto con texto (pipeline image-text-to-text, proyector mmproj incluido).
- Soporte de tool calling / function calling segun el chat template Gemma 4 Turn Format.
- Modo de razonamiento con etiquetas think, heredado del modelo base.
- Conversacion multi-turno mediante el formato de turnos de Gemma 4.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Autocompletado de texto en editores y clientes de correo: el modelo genera continuaciones de mensajes de chat y de mensajes de commit, con una mejora de +0,443 y +0,154 pulsaciones ahorradas por prompt frente al Gemma 4 E2B base respectivamente.
- Correccion de erratas en entornos de escritura: con una errata cada 50 palabras, el modelo ahorra +10,4 pulsaciones por cada 100 palabras en chat y +7,4 en mensajes de commit, frente a valores negativos del modelo base.
- Correccion de erratas reales extraidas de commits: +3,6 pulsaciones ahorradas por cada 100 palabras frente a -121,3 del modelo base.
- Moderacion y filtrado de mensajes en plataformas de chat: el modulo guard alcanza 0,895 de exactitud equilibrada y retiene el 95,1% de mensajes de riesgo con 20 falsos bloqueos por cada 1.000 mensajes.
- Asistente de escritura local sin conexion: al ser un GGUF de 5B cuantizado, se puede desplegar en Ollama, llama.cpp o LM Studio en equipos de consumo para asistencia de teclado en tiempo real.
- Analisis de capturas de pantalla con texto: gracias al pipeline image-text-to-text y al proyector mmproj, puede procesar imagenes que contengan texto para tareas de asistencia de escritura sobre contenido visual.
- Generacion de mensajes de commit en flujos de desarrollo: el modelo esta optimizado especificamente para esta tarea, con +1,441 pulsaciones ahorradas por prompt frente al modelo base.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras de referencia previas a la cuantizacion):

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Completado (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Completado (pulsaciones ahorradas por prompt) | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Correccion (pulsaciones ahorradas por 100 palabras, 1 errata cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Correccion (pulsaciones ahorradas por 100 palabras) | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Correccion (pulsaciones ahorradas por 100 palabras) | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (exactitud equilibrada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (mensajes de riesgo retenidos con 20 falsos bloqueos por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 puntos [+10,4, +24,9] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 13,4 GB con todas las cuantizaciones. Para un modelo de ~5,1B, Q4_K_M suele requerir aproximadamente 3-4 GB de VRAM, Q5_K_M unos 4 GB y Q6_K unos 5 GB, aunque estos valores son estimaciones generales y no figuran en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, al ser un GGUF de 5B con cuantizaciones Q4_K_M y Q5_K_M; modelos concretos no disponibles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El chat template Jinja2 esta embebido y es compatible con `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyboard-gemma4-e2b-GGUF (este modelo) | ~5,10B | no disponible | Mejoras de +1,591 pulsaciones en completado chat; guard 0,895 | apache-2.0 | GGUF en Hugging Face (Q6_K, Q5_K_M, Q4_K_M) |
| makes-sense/keyboard-gemma4-e2b | ~5,10B | no disponible | Cifras de referencia pre-cuantizacion (mismas mejoras) | apache-2.0 | Pesos originales en Hugging Face |
| google/gemma-4-E2B-it | ~5,10B (E2B) | no disponible | Valores base de la tabla de benchmarks (-1,148 en completado chat) | no disponible | Modelo base en Hugging Face |
| ggufvault/keyboard-gemma4-e2b-i1-GGUF | ~5,10B | no disponible | Variante iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) | apache-2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide valorar tareas de contexto largo.
- Sesgos conocidos: no disponibles; al ser un ajuste fino sobre Gemma 4 y entrenado con un dataset especifico de teclado, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: no documentado; el modelo esta especializado en autocompletado y correccion, por lo que su uso fuera de ese dominio no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el modelo base google/gemma-4-E2B-it puede tener condiciones adicionales que conviene revisar antes de produccion.
- Caveat de cuantizacion: las cifras de benchmarks corresponden al modelo base pre-cuantizacion; la cuantizacion K-Quant puede degradar ligeramente el rendimiento, aunque el corpus de calibracion bartowski_v6 busca mitigarlo.
- El modelo es multimodal (image-text-to-text) y requiere el proyector mmproj para aprovechar la entrada de imagen en llama.cpp.
- Los metadatos del Hub (4.628.569.635 parametros) y la model card (5,10B) no coinciden exactamente; conviene verificar el recuento real antes de dimensionar hardware.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Modelo base ajustado: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Modelo original: https://huggingface.co/google/gemma-4-E2B-it
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Dataset de entrenamiento: makes-sense/keyboard-train (referenciado en la model card)
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
