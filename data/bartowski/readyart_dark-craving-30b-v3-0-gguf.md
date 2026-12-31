# bartowski/ReadyArt_Dark-Craving-30B-v3.0-GGUF

## Resumen

ReadyArt_Dark-Craving-30B-v3.0-GGUF es la recopilacion de cuantizaciones en formato GGUF, generada por bartowski, del modelo ReadyArt/Dark-Craving-30B-v3.0. Se trata de un modelo de chat vision-lenguaje afinado a partir de la base Muse-Glimmer 1.5 30B, orientado a roleplay adulto y ficcion explicita, y etiquetado como conversacional, instruct y "unaligned". El checkpoint original declara 30B de parametros; los metadatos del Hub registran 27.854.794.240 parametros en los pesos completos.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de ~28B en hardware local mediante llama.cpp, con distintos niveles de cuantizacion que van desde bf16 (55,73 GB) hasta Q4_K_M (17,10 GB), esta ultima recomendada por el cuantizador como equilibrio entre tamano y calidad. El modelo acepta texto e imagen (esta ultima requiere un archivo mmproj independiente) y usa un formato de prompt basado en etiquetas de rol con soporte de llamadas a herramientas.

El repositorio ocupa 457,6 GB en total por acumular todas las variantes de cuantizacion, no porque cada archivo tenga ese tamano. El modelo solo declara soporte de ingles, la licencia es Apache 2.0 y el contenido esta marcado como no apto para todas las audiencias (`not-for-all-audiences`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (texto e imagen); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~28B) segun metadatos del Hub; la model card indica 30B para el checkpoint fuente |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q4_K_M y otras variantes GGUF de llama.cpp (listado completo truncado en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp release b13816 e imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer 1.5 30B: no se especifican numero de capas, dimensiones de atencion, mecanismo de atencion ni composicion del dataset de entrenamiento. La model card lo describe como un modelo de chat vision-lenguaje afinado para roleplay adulto y ficcion explicita, con input de texto e imagen, donde la parte de vision se maneja mediante un archivo mmproj separado que debe cargarse junto al GGUF.

En cuanto al proceso de cuantizacion, bartowski emplea llama.cpp (release b13816) con calibracion imatrix, una tecnica que pondera la importancia de cada tensor para reducir la perdida de calidad en cuantizaciones bajas. La model card indica que no se usa decodificacion especulativa. El prompt format documentado emplea un esquema de etiquetas de rol (`<|start|>`, `<|message|>`, `<|eot|>`) con destinatarios "self" (razonamiento privado), "commentary" (actualizaciones intermedias) y "user" (respuesta final), ademas de un campo "Reasoning strength" fijado en 512 y una fecha de corte de conocimiento del 2026-02-28.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y ficcion explicita.
- Entrada multimodal de imagen (requiere archivo mmproj) y texto.
- Modo de razonamiento privado mediante el destinatario "self" del formato de prompt.
- Soporte de llamadas a herramientas (function calling) con esquema JSON y llamadas paralelas en mensajes consecutivos, segun el formato documentado.
- Planificacion de herramientas y actualizaciones intermedias via destinatario "commentary".
- Conversacion multi-turno con prompts de sistema personalizables.
- Contenido para adultos (ERP, ficcion explicita), etiquetado como "unaligned".
- No se declara soporte de audio ni de otros idiomas distintos del ingles.

## Casos de uso

- Roleplay conversacional y ficcion interactiva para adultos: el modelo esta afinado especificamente para este dominio, con un formato de prompt que separa razonamiento privado y respuesta visible, lo que permite mantener personajes coherentes sin exponer el razonamiento interno.
- Escritura asistida de narrativa explicita: generacion y continuacion de escenas de ficcion para adultos con control de tono mediante el system prompt.
- Simulaciones de personaje con imagen de referencia: usando el archivo mmproj, el modelo puede recibir una imagen (por ejemplo, un retrato de personaje) y mantener la conversacion en torno a ella.
- Investigacion sobre alineamiento y contenido no filtrado: el etiquetado "unaligned" lo hace util para estudiar comportamiento de modelos con restricciones reducidas en entornos controlados.
- Evaluacion comparativa de cuantizaciones: al ofrecer desde bf16 hasta Q4_K_M con imatrix, permite medir el impacto de la cuantizacion en calidad conversacional sobre un mismo checkpoint.
- Integracion en pipelines de agentes con herramientas: el formato documenta function calling con JSONSchema y llamadas paralelas, util para prototipos de agentes conversacionales que requieran acceso a funciones externas.
- Despliegue local en estaciones de trabajo: con Q4_K_M (17,10 GB) puede ejecutarse via llama.cpp en GPU de consumo alta, adecuado para entornos de investigacion sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,1 GB con Q4_K_M, ~29,6 GB con Q8_0 y ~55,7 GB con bf16, sin contar el overhead de contexto ni el archivo mmproj para vision.
- GPU recomendadas: para bf16 se requiere hardware de clase A100 80GB o H100; para Q8_0, GPUs de 32-48 GB (A6000, A100 40GB, RTX 6000 Ada); para Q4_K_M, GPUs de 24 GB (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) con Q4_K_M; en tarjetas de 16 GB no cabe completo y requeriria descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (herramienta usada para generar las cuantizaciones), y servidores compatibles con GGUF; la model card menciona `endpoints_compatible` en los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ReadyArt_Dark-Craving-30B-v3.0 (GGUF) | ~28B | No disponible | Apache 2.0 | Multimodal, solo ingles, orientado a roleplay adulto |
| Modelo base Muse-Glimmer 1.5 30B | 30B | No disponible | No disponible en la informacion proporcionada | Punto de partida del afinado |
| Otras cuantizaciones GGUF de bartowski del mismo modelo | ~28B | No disponible | Apache 2.0 | Misma arquitectura, distinto nivel de cuantizacion |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito para adultos: el modelo esta marcado `not-for-all-audiences` (NSFW, ERP, explicit) y no es adecuado para aplicaciones generales o usuarios no adultos.
- Etiqueta "unaligned": las salvaguardas de contenido estan reducidas deliberadamente, por lo que no debe exponerse directamente al publico sin filtros adicionales.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: no se han publicado benchmarks que cuantifiquen fidelidad o tasas de alucinacion; al ser un modelo afinado para ficcion, la generacion de contenido inventado es esperable.
- Sesgos conocidos: no disponible; no hay evaluaciones publicadas de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido del modelo y su dominio de aplicacion (adulto, no alineado) pueden implicar obligaciones legales adicionales segun la jurisdiccion.
- Carga multimodal: la capacidad de imagen requiere el archivo mmproj adicional; sin el, el modelo funciona solo como texto.
- Cuantizaciones bajas (Q4_K_M y menores) introducen perdida de calidad no cuantificada en esta informacion.
- El repositorio completo ocupa 457,6 GB; en la practica conviene descargar solo la variante necesaria.
- Se declara que la parte de vision y la etiqueta del modelo base estan marcadas como generadas por IA en la model card; los detalles arquitectonicos no estan verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/ReadyArt_Dark-Craving-30B-v3.0-GGUF
- Modelo original: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0
- Descarga recomendada Q4_K_M: https://huggingface.co/bartowski/ReadyArt_Dark-Craving-30B-v3.0-GGUF/blob/main/ReadyArt_Dark-Craving-30B-v3.0-Q4_K_M.gguf
- Variante bf16: https://huggingface.co/bartowski/ReadyArt_Dark-Craving-30B-v3.0-GGUF/tree/main/ReadyArt_Dark-Craving-30B-v3.0-bf16
- Variante Q8_0: https://huggingface.co/bartowski/ReadyArt_Dark-Craving-30B-v3.0-GGUF/blob/main/ReadyArt_Dark-Craving-30B-v3.0-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13816: https://github.com/ggml-org/llama.cpp/releases/tag/b13816
