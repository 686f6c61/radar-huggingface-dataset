# ColineApp/hence-1

## Resumen
Hence 1 es un modelo de autocompletado para escritura y codigo desarrollado por Coline (coline.app). Se trata de un fine-tune del modelo base Qwen/Qwen3.8-27B, con 27.781 millones de parametros totales, publicado bajo licencia Apache-2.0 y distribuido en formato safetensors con pesos en bf16. Su proposito es cubrir en un unico modelo tres tareas que habitualmente se resuelven con modelos separados: completado de codigo, prediccion de la siguiente edicion (next-edit) y autocompletado de escritura en documentos, notas, mensajes, tareas y calendario.

El modelo incorpora ademas un mecanismo de compuerta de confianza (`gate.json`) que decide si una sugerencia debe mostrarse o no, con una tasa de silencio del 99,2% cuando no procede sugerir nada. Esta caracteristica lo diferencia de alternativas como GitHub Copilot, Zeta 2.1 o Instinct 7B, que segun la model card muestran sugerencias innecesarias entre el 24% y el 39% del tiempo.

La relevancia actual de Hence 1 radica en que unifica escritura y codigo en un solo modelo abierto, con pesos fusionados, tokenizer, gate y codigo de referencia incluidos, lo que facilita su despliegue en productos de edicion de texto y entornos de desarrollo integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.8-27B) con LoRA de rango 64 fusionada en las capas de texto |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 55,6 GB en 18 archivos) |

## Arquitectura y entrenamiento
Hence 1 parte de Qwen/Qwen3.8-27B y se entrena mediante un LoRA de rango 64 con 435 millones de parametros entrenados, que posteriormente se fusiona en las capas de texto del modelo base. El resultado son pesos completos en bf16, sin adaptadores separados, lo que simplifica la inferencia con transformers. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque las tareas declaradas (autocomplete, code-completion, next-edit, fill-in-the-middle) indican un entrenamiento orientado a completado en linea y prediccion de ediciones.

La innovacion principal es la compuerta de confianza (`gate.json`), un componente ligero que decide si mostrar o no una sugerencia, alcanzando un 99,2% de silencio cuando no hay nada que sugerir. El repositorio incluye tambien `reference.py` como codigo de referencia de uso y un archivo `NOTICE`. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades
- Completado de codigo (code completion) con soporte de fill-in-the-middle (FIM).
- Prediccion de la siguiente edicion (next-edit prediction) en entornos de codigo.
- Autocompletado de escritura en documentos, notas, mensajes, tareas y calendario.
- Compuerta de confianza que decide cuando no sugerir nada (99,2% de silencio).
- Generacion de texto y modo conversacional (pipeline text-generation, tag conversational).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso
- Autocompletado en editores de codigo: integrado mediante FIM y next-edit, el modelo sugiere lineas y ediciones en el punto del cursor; su buena puntuacion en SAFIM (69,8% en crudo) y en CUHK next-edit (51,0% exact match) lo hace adecuado para IDE y extensiones.
- Prediccion de la siguiente edicion en revisiones de codigo: dado el estado actual de un archivo y una edicion reciente, el modelo propone el siguiente cambio, util en flujos de refactorizacion y en herramientas tipo Copilot.
- Autocompletado de documentos y notas: con un 55,8% de sugerencias mantenidas en Docs y 34,4% en Notes, sirve para asistentes de redaccion en procesadores de texto y wikis internas.
- Redaccion de mensajes y correos: con un 59,5% de sugerencias mantenidas en Messages, es adecuado para clientes de correo y chat que ofrezcan completado contextual.
- Gestion de tareas y calendario: con 66,8% en Tasks y 74,9% en Calendar, puede sugerir titulos, descripciones y eventos en aplicaciones de productividad.
- Filtrado de sugerencias en produccion: la compuerta `gate.json` permite desplegar el modelo con una tasa de silencio del 99,2%, reduciendo interrupciones innecesarias en interfaces de escritura.
- Asistente de completado en notebooks y entornos interactivos: el soporte de FIM y la licencia Apache-2.0 permiten integrarlo en herramientas de analisis de datos sin restricciones comerciales.

## Benchmarks y rendimiento

| Test | Hence 1 (27B) | Zeta 2.1 (8B) | Sweep v2 (7B) | Instinct (7B) | GitHub Copilot | Qwen2.5-Coder (32B) | DeepSeek-V4.1-Flash | Qwen3.8-27B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Instinct: rated good (4 o 5 / 5) | **47,9%** | 29,3% | 23,8% | 38,2% | 21,5% | – | – | 38,5% |
| Instinct: exact match | **27,1%** | 8,6% | 5,7% | 20,9% | 5,2% | – | – | 15,2% |
| CUHK next-edit: exact match | **51,0%** | 26,0% | 18,4% | 0,0%* | 28,1% | – | – | 23,5% |
| Zed's eval set: pass rate (de 32) | 62,5% | **84,4%** | 71,9% | 40,6%* | 59,4% | – | – | 43,8% |
| SAFIM: tests passed (crudo, sin gate) | 69,8% | 51,3% | – | – | 51,3%† | **72,8%** | – | 63,9% |
| Code, kept when shown | **69,0%** | – | – | – | – | – | 55,3% | 47,5% |
| Docs, kept when shown | **55,8%** | – | – | – | – | – | 44,7% | 34,4% |
| Notes, kept when shown | 34,4% | – | – | – | – | – | **36,4%** | 31,2% |
| Messages, kept when shown | **59,5%** | – | – | – | – | – | 41,1% | 37,6% |
| Tasks, kept when shown | **66,8%** | – | – | – | – | – | 54,2% | 46,8% |
| Task properties (etiquetas publicas)‡ | 1,9% | – | – | – | – | – | 3,8% | **5,5%** |
| Calendar, kept when shown | **74,9%** | – | – | – | – | – | 26,3% | 39,9% |
| Stays quiet when nothing should be suggested | **99,2%** | – | – | – | – | – | 27,0% | 38,8% |

Notas de la model card: *Instinct con prompts construidos por el autor; CUHK encaja mal con su region editable de 7 lineas (la edicion real cae dentro en 40 de 210 casos). †GitHub Copilot sobre una muestra de 2.710 casos. ‡Las etiquetas publicas de triage no son fiables para ningun modelo (todos por debajo del 6%); sobre propiedades reales de tareas en el espacio de trabajo de Coline, Hence 1 obtiene 54,8%.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, mas memoria para el contexto y el estado de atencion; se recomienda al menos 64 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16. Para GPUs de consumo no se documentan cuantizaciones, por lo que el modelo completo no cabe en una RTX 4090 (24 GB) sin cuantizacion adicional no publicada.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de usar vLLM o TGI para servido en produccion; llama.cpp u Ollama requeririan cuantizaciones no incluidas en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Next-edit (CUHK) | SAFIM (crudo) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Hence 1 | 27B | no disponible | 51,0% | 69,8% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | 23,5% | 63,9% | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B | 32B | no disponible | – | 72,8% | Apache-2.0 | Hugging Face |
| Zeta 2.1 | 8B | no disponible | 26,0% | 51,3% | no disponible | no disponible |
| Instinct 7B | 7B | no disponible | 0,0%* | – | no disponible | no disponible |

Hence 1 destaca en next-edit frente a todos los rivales comparados y queda ligeramente por detras de Qwen2.5-Coder-32B en SAFIM crudo (69,8% frente a 72,8%), aunque la model card senala que, una vez recortado a lo que muestra un editor, ambos empatan en 63,9%.

## Limitaciones y advertencias
- Modelo entrenado y evaluado principalmente en ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion en sugerencias de escritura y codigo; la compuerta de confianza mitiga pero no elimina sugerencias incorrectas.
- En propiedades de tareas con etiquetas publicas de triage el rendimiento es muy bajo (1,9%), aunque en propiedades reales del espacio de trabajo de Coline alcanza 54,8%.
- En Zed's eval set queda por detras de Zeta 2.1 (62,5% frente a 84,4%) y de Sweep v2 (71,9%).
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` incluido en el repositorio.
- No se documenta longitud de contexto, por lo que no se puede garantizar el comportamiento en ventanas largas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ColineApp/hence-1
- Pagina del producto: https://coline.app/hence
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
