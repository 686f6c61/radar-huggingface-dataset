# FabrykaAI/Wrobel-Cwir-2.5B-v0.5-GGUF

## Resumen

Wrobel-Cwir-2.5B-v0.5-GGUF es la version cuantizada en GGUF del modelo FabrykaAI/Wrobel-Cwir-2.5B-v0.5, un checkpoint de investigacion de 2,46 B parametros desarrollado por Fabryka AI / SlayerLab (Arkadiusz Slota) con foco principal en polaco y entrenado para operar como agente autonomo de codigo y uso de herramientas dentro de Oh-My-Pi (OMP), LM Studio y `llama-server --jinja`. Su arquitectura hibrida de 36 capas combina ShortConv y Grouped-Query Attention, con una ventana de contexto practica de 65 536 tokens segun la documentacion incluida en la model card.

La relevancia de esta ficha radica en dos factores: es un modelo pequeño que prioriza el polaco, un idioma habitualmente poco cubierto en modelos locales de agente, y el autor lo publica de forma deliberada como checkpoint de trabajo en curso que **no** superó su propio umbral de calidad interno (veredicto W1 NOT MET: 28/46 tareas nucleares con 9 bucles frente al umbral de >= 33/46 con como maximo 1 bucle). La cuantizacion GGUF permite ejecutarlo en GPU de consumo, aunque con las advertencias de seguridad que el propio autor incluye.

El uso previsto es la interaccion multi-turno con llamada a herramientas en formato OpenAI-compatible, con etiquetas think (el prompt de generacion siempre emite un prefijo cerrado y `enable_thinking` por defecto es `false`) y sonda al modelo para operar desde el cliente sin flags adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 36 capas: ShortConv + Grouped-Query Attention (familia LFM3) |
| Parametros totales | 2.458.992.960 (2,46 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65 536 tokens (valor de `-c` usado en el ejemplo de despliegue de la model card) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `cwir-2.5b-v0.5-Q8_0.gguf`, 2,44 GiB) |
| Idiomas soportados | Polaco (pl) principal, ingles (en) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (convertido con `llama.cpp` b13561 desde los pesos bf16) |

## Arquitectura y entrenamiento

El modelo parte de SlayerLab/Wrobel-Cwir-2.5B-v0.5 y mantiene su arquitectura hibrida de 36 capas que alterna ShortConv y Grouped-Query Attention, un esquema propio de la familia LFM3 que requiere un runtime de `llama.cpp` con soporte LFM3 (release b11960 o posterior). La model card no detalla datos de entrenamiento como numero de tokens, composicion del dataset o uso de RLHF/DPO; unicamente indica que la receta de SFT multi-turno de la version v0.5 se compone de los datos de v0.4 mas el eje B durante 40 pasos. Tampoco se documenta si hubo decodificacion especulativa u otras optimizaciones de inferencia.

La cuantizacion se realizo con `llama.cpp` sobre los pesos bf16; el archivo GGUF coincide byte a byte y en SHA256 con el evaluado en el benchmark interno W1. La unica diferencia respecto al repositorio bf16 es la plantilla Jinja embebida (`chat_template`), que sustituye el prefijo de think por uno cerrado (escrito aqui como etiquetas think) y activa el parseo de argumentos de llamada a herramientas mediante `fromjson` para habilitar bucles de tool calling OpenAI-compatibles sin flags extra en el cliente. Los metadatos del archivo indican `general.name = Wrobel-Cwir-2.5B-v0.5-N` y `general.finetune = N_patched`. El modelo se identifica en conversacion como "Wróbel-Ćwir 2.5B v0.4", identidad que el autor mantiene intencionadamente sin actualizar.

## Capacidades

- Generacion de texto y conversacion multi-turno en polaco y en menor medida en ingles.
- Uso de herramientas y function calling en formato OpenAI-compatible, con argumentos JSON parseados nativamente por `fromjson` en la plantilla Jinja.
- Comportamiento como agente de codigo y shell dentro de loops autonomos (Oh-My-Pi / OMP, `llama-server --jinja`).
- Modo de razonamiento con etiquetas think: la plantilla emite uno cerrado; `enable_thinking` se comporta como `false` por defecto.
- Idoneidad para despliegue local en LM Studio y `llama.cpp`.
- Se desconoce si soporta vision, audio, matematica avanzada o capacidades multimodales; no se documenta en la informacion disponible.

## Casos de uso

- **Agente de codigo local sobre repositorio**: ejecutado con OMP dentro del directorio del proyecto, el modelo encadena `glob`, `grep`, ediciones y ejecucion de comandos. Adecuado por tamaño reducido (2,46 B) y soporte de tool calling JSON; requiere sandbox y lanzar `omp` en el directorio del proyecto para acotar las busquedas.
- **Reto de refactorizacion asistida en polaco**: conversaciones multi-turno con contexto de hasta 65 536 tokens permiten cargar varios archivos y discutir cambios en polaco, un nicho poco cubierto por modelos pequenos.
- **Soporte tecnico en polaco via API OpenAI-compatible**: `llama-server` con `--jinja` expone `/v1`, de modo que un backend de atencion puede conmutar de un endpoint en la nube a este modelo local para consultas en polaco.
- **Prototipos de agentes multi-paso en banco de pruebas**: el autor documenta el loop W1 con 46 tareas nucleares; sirve como referencia reproducible para medir tasas de exito y bucles en pipelines propios.
- **Automatizacion de tareas en infraestructura de desarrollador individual**: con Q8_0 y 2,44 GiB cabe en GPU de consumo y permite ejecutar en local tareas acotadas (lectura de logs, busqueda en el arbol del proyecto, generacion de parches pequenos).
- **Investigacion sobre escalado de profundidad**: la model card menciona "depth-upscaling" entre las etiquetas, por lo que el checkpoint es util como punto de partida experimental para recetas de cuantizacion y SFT multi-turno en polaco.
- **Integracion en LM Studio como asistente conversacional**: por compatibilidad directa, se puede cargar el GGUF y usar el chat con llamada a herramientas desde ese cliente.

## Benchmarks y rendimiento

| Evaluacion | Wrobel-Cwir-2.5B-v0.5 (GGUF Q8_0) | Wrobel-Cwir-2.5B-v0.4 | Umbral interno W1 |
|---|---|---|---|
| Tareas nucleares superadas (loop OMP) | 28/46 | 17/44 | >= 33/46 |
| Bucles ejecutados | 9 | 21 | <= 1 |
| Veredicto interno | W1 NOT MET | no disponible | — |
| Diferencia emparejada vs v0.4 | +0,250 (p = 0,0037) | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Solo consta el resultado del loop interno W1 descrito arriba.

## Requisitos de hardware

- **VRAM estimada para inferencia**: la unica cuantizacion publicada es Q8_0, de 2,44 GiB; con KV cache y overhead de runtime debe reservarse aproximadamente 4-6 GiB para contexto moderado. Para 65 536 tokens de contexto, la VRAM requerida aumenta de forma proporcional y no se documenta cifra exacta.
- **GPU recomendadas**: cualquier GPU con >= 6-8 GiB de VRAM; RTX 3060, RTX 4060, RTX 4070 y superiores; A100, H100 y L4 son sobredimensionadas para este tamaño y solo se justificarian por concurrencia.
- **Compatibilidad con GPU de consumo**: si, cabe en GPUs consumer de gama media por el tamaño del archivo; para contextos muy largos conviene una GPU con >= 12 GiB.
- **Opciones de despliegue**: `llama.cpp` (release b11960 o posterior por soporte LFM3), LM Studio (versiones recientes; las antiguas reportan "unsupported architecture"), `llama-server --jinja`. No se documenta soporte de vLLM ni TGI.
- **Latencia y throughput**: no disponible. No se publican cifras de tokens por segundo ni latencias por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5-GGUF | 2,46 B | 65 536 | 28/46 en W1 (interno) | LFM Open License v1.0, uso comercial limitado a <= 10 M USD de ingresos anuales | GGUF en Hugging Face; pesos base en SlayerLab/Wrobel-Cwir-2.5B-v0.5 |
| Wrobel-Cwir-2.5B-v0.4 | no disponible | no disponible | 17/44 en W1 (interno) | no disponible | Repositorio del autor |
| Alternativas de la misma categoria (modelos pequenos de agente para polaco) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros modelos de la misma talla o nicho en la informacion proporcionada.

## Limitaciones y advertencias

- **Checkpoint WIP y no aprobado**: el autor declara explicitamente W1 NOT MET (28/46 tareas, 9 bucles). No es un modelo listo para produccion sin pruebas propias.
- **Riesgo de acciones peligrosas del agente**: en una ejecucion de entrenamiento de la misma receta el agente lanzo `find /` desde la raiz del sistema de archivos. El autor recomienda ejecutar en sandbox y lanzar OMP dentro del directorio del proyecto.
- **Sesgos y calidad multilingue**: el entrenamiento esta orientado a polaco; en ingles y otros idiomas la robustez no se documenta.
- **Alucinacion**: como modelo pequeno de generacion libre, no se documentan tasas de alucinacion; el autor renuncia a responsabilidad profesional sobre salidas y llamadas a herramientas.
- **Licencia restrictiva**: LFM Open License v1.0 limita el uso comercial a usuarios o entidades con ingresos anuales inferiores a 10 millones de USD (seccion 5). Requiere incluir `LICENSE`, `MODIFIED.txt` y `THIRD_PARTY_DATA_ATTRIBUTION.md`.
- **Incompatibilidades de runtime**: necesita `llama.cpp` b11960+ por soporte LFM3; LM Studio antiguo puede rechazar el archivo con "unsupported architecture".
- **Identidad desactualizada**: el modelo dice ser "Wróbel-Ćwir 2.5B v0.4" pese a ser v0.5; puede confundir a usuarios y a evaluaciones automaticas.
- **Contexto**: el valor de 65 536 tokens corresponde al ejemplo de arranque de `llama-server`; no se documenta la longitud de contexto con la que fue entrenado.
- **Carencia de datos de benchmarks publicos**: sin MMLU, HumanEval ni equivalentes, la evaluacion comparativa queda limitada al test interno del autor.

## Enlaces

- Hugging Face GGUF: https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.5-GGUF
- Modelo base bf16: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Repositorio del autor (SlayerLab): https://huggingface.co/SlayerLab
- Documentacion de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Oh-My-Pi (OMP): no disponible (solo referenciado por nombre en la model card)
