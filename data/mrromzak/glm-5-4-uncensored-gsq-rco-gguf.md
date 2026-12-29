# MrRomzak/GLM-5.4-Uncensored-GSQ-RCO-GGUF

## Resumen
GLM-5.4-Uncensored-GSQ-RCO-GGUF es una cuantizacion experimental en formato GGUF de tipo MoE derivada de zai-org/GLM-5.4-BF16 (Z.ai), publicada por MrRomzak y procedente del trabajo de AtomicChat. Su peculiaridad es que incorpora en los propios pesos una edicion orientada a eliminar respuestas de rechazo (*refusal edit*), por lo que no requiere LoRA adicionales en tiempo de inferencia. Ademas, emplea un esquema de cuantizacion propio denominado GSQ-RCO con matrices de importancia (imatrix).

El modelo declara 743.377.032.194 parametros en los metadatos del Hub (~743B), lo que lo situa en la categoria de modelos MoE de gran escala, y se distribuye en dos compilaciones fragmentadas: IQ1_M (185,00 GB en cinco ficheros GGUF) e IQ2_XXS (211,42 GB en seis ficheros). El repositorio ocupa 396,4 GB en total.

Es relevante ahora porque muestra la aparicion de esquemas de cuantizacion agresiva (1-2 bits) aplicados a modelos de razonamiento muy grandes, con soporte de Inferencia local en GPU mediante una rama especifica de llama.cpp (PR #35707, soporte de "GLM Loop"), aun experimental y no integrada en el lanzamiento estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (metadatos: moe); detalles internos no disponibles |
| Parametros totales | 743.377.032.194 (~743B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de llama-server usan `-c 4096`) |
| Tipos de cuantizacion | GGUF IQ1_M (185,00 GB, 5 ficheros) e IQ2_XXS (211,42 GB, 6 ficheros); esquema GSQ-RCO con imatrix |
| Idiomas soportados | no disponible |
| Licencia | other / glm-5.4 (enlace a LICENSE del modelo base) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

Otros datos del repositorio:

| Campo | Valor |
|---|---|
| ID de Hugging Face | MrRomzak/GLM-5.4-Uncensored-GSQ-RCO-GGUF |
| Modelo base | zai-org/GLM-5.4-BF16 |
| Pipeline | text-generation |
| Libreria | gguf |
| Autor de la cuantizacion original | AtomicChat |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-29 |
| Tamano del repo | 396,4 GB |

## Arquitectura y entrenamiento
La model card solo indica que se trata de un modelo MoE (etiqueta `moe`) y que procede de GLM-5.4 de Z.ai. El detalle tecnico mas concreto aparece en las notas de ejecucion: de un total de 78 bloques de pesos, 28 se ejecutan dos veces con entradas separadas en la cache KV. Este comportamiento corresponde al mecanismo que el autor denomina "GLM Loop", y para ejecutarlo se necesita una compilacion de llama.cpp con el soporte del PR #35707 (en los tests se uso el commit 2f8813f). No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

La cuantizacion es de tipo GSQ-RCO, realizada por AtomicChat con imatrix y con dos niveles de precision (IQ1_M e IQ2_XXS). La edicion "uncensored" se aplica directamente sobre los pesos, no como adaptador. La compilacion IQ2_XXS elimina menos rechazos que IQ1_M segun la evaluacion citada en la model card. Los adaptadores de cribado (*screening adapters*) y los ficheros de experimento estan disponibles por separado en el repositorio AtomicChat/GLM-5.4-Ablit. Para IQ1_M, ocho entradas cortas en CPU produjeron logits identicos con el commit 24cc58d de la rama de llama.cpp de AtomicBot.

## Capacidades
- Generacion de texto conversacional en ingles y otros idiomas (idiomas declarados: no disponibles).
- Modelo solo de texto: no se declaran capacidades de vision ni audio.
- Comportamiento "uncensored": los pesos han sido editados para reducir respuestas de rechazo, variable segun la compilacion (IQ1_M reduce mas rechazos que IQ2_XXS).
- Soporte de plantilla Jinja (`--jinja` en llama-server) y modo servidor compatible con endpoints (etiqueta `endpoints_compatible`).
- Mecanismo "GLM Loop": 28 de 78 bloques se evaluan dos veces, con entradas KV separadas.
- Razonamiento multi-paso y capacidad de codigo: no disponible en la informacion proporcionada (el modelo base GLM-5.4 no aporta detalles en la model card de esta cuantizacion).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento: no disponible.

## Casos de uso
- Evaluacion local de modelos MoE de ~743B en instalaciones con multiples A100: la cuantizacion IQ1_M e IQ2_XXS permite cargar un modelo de ese tamano con 185-211 GB de pesos en ocho A100 de 40 GB, algo inviable con el BF16 original.
- Investigacion sobre intervencion de pesos: los adaptadores de cribado publicados aparte en AtomicChat/GLM-5.4-Ablit permiten reproducir y comparar el efecto de la edicion anti-rechazo, usando este GGUF como referencia.
- Estudios de cuantizacion extrema: el par IQ1_M / IQ2_XXS sirve para medir la perdida de calidad (logits coincidentes o no con el modelo base) a 1-2 bits en un MoE grande.
- Servidor de inferencia OpenAI-compatible de pruebas: ejemplo publicado con `llama-server --jinja --host 127.0.0.1 --port 8080`, adecuado para prototipos que consumen endpoints.
- Verificacion de integridad en descargas por partes: la model card incluye procedimiento de `sha256sum` sobre SHA256SUMS, util en pipelines de despliegue interno con modelos multi-archivo.
- Generacion de conversaciones sin filtros en entornos controlados: es usabilidad directa del *refusal edit*, aplicable a generacion de rol o redaccion abierta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta evaluaciones de reproducibilidad numerica: en ocho A100 de 40 GB, recargas repetidas de IQ2_XXS con la misma colocacion dieron distribuciones identicas del primer token en 15 prompts de validacion; una recarga de un shard del modelo editado cambio el top token en 4 de 15 prompts (KL top-50 medio 0,156) y en el no editado en 1 de 15 (media 0,056). Tambien se indica que, en IQ1_M, ocho entradas cortas en CPU produjeron logits identicos entre dos commits.

## Requisitos de hardware
- VRAM estimada: ~185 GB (IQ1_M) o ~211 GB (IQ2_XXS) de pesos, excluyendo cache KV y buffers de ejecucion; la model card indica que el tamano de descarga no incluye la cache KV ni los buffers.
- Configuracion probada: ocho GPU A100 de 40 GB, con `-ngl 999` (offload completo).
- Hardware propuesto en la model card (aun no validado): un solo GPU de 12 GB con 32 o 64 GB de RAM y offload a NVMe; la propia model card la califica como propuesta y advierte que no es compatible aun con contextos largos ni con tool calls en esas condiciones.
- Opciones de despliegue: llama-server de una rama de llama.cpp con soporte de GLM Loop (PR #35707, commit 2f8813f para pruebas GPU). No se mencionan vLLM, Ollama, TGI ni soporte de Atomic Chat todavia ("estamos trabajando en soporte").
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Limitacion mecanica importante: las recargas en llama-server pueden caer a una colocacion diferente de GPU cuando el buffer de computo CUDA no encaja en el intento de pipeline-parallel, lo que afecta la reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored-GSQ-RCO (este) | 743.377.032.194 | no disponible | GGUF IQ1_M 185 GB / IQ2_XXS 211 GB | other (glm-5.4) | Edicion anti-rechazo en pesos; requiere PR #35707 de llama.cpp |
| zai-org/GLM-5.4-BF16 (base) | no disponible en la informacion recibida (contiene el BF16 original) | no disponible | safetensors BF16 | glm-5.4 | Modelo base de Z.ai; sin edicion |
| AtomicChat/GLM-5.4-GSQ-RCO-GGUF | no disponible | no disponible | GGUF GSQ-RCO | glm-5.4 | Misma cuantizacion sin edicion anti-rechazo |
| AtomicChat/GLM-5.3-GGUF | no disponible | no disponible | GGUF | no disponible | Generacion anterior de la familia GLM |

## Limitaciones y advertencias
- El proyecto es experimental: la model card habla de "text-only quantization" experimental y de soporte de GLM-5.4 en Atomic Chat y llama.cpp como trabajo en curso. No usar en produccion sin validacion propia.
- Sesgos: no informados. La edicion anti-rechazo puede aumentar la generacion de contenido danino o no deseado; su uso en produccion exige filtros externos.
- Riesgo de alucinacion: no documentado para esta cuantizacion; las cuantizaciones de 1-2 bits introducen degradacion adicional no medida con benchmarks.
- Idiomas: no disponibles; la ventana de contexto real no esta declarada (los ejemplos usan 4096 tokens).
- Licencia "other" con nombre glm-5.4: hay que revisar el LICENSE del modelo base antes de cualquier uso comercial.
- Reproducibilidad: la colocacion de GPU en llama-server puede cambiar entre recargas; pequenas variaciones en la primera token.
- Advertencia de integridad: los cinco ficheros IQ1_M (o los seis IQ2_XXS) deben estar juntos y verificados con SHA256SUMS; cargar solo `00001-of-00005` o `00001-of-00006`.
- Dependencia de una rama no oficial de llama.cpp: la integracion en el lanzamiento estable puede cambiar el comportamiento o no existir.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face: escasa validacion comunitaria.

## Enlaces
- Repositorio de este modelo: https://huggingface.co/MrRomzak/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Repositorio original de la cuantizacion (AtomicChat): https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- GLM-5.4 sin editar (AtomicChat): https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- GLM-5.3 GGUFs (AtomicChat): https://huggingface.co/AtomicChat/GLM-5.3-GGUF
- Adaptadores de cribado y ficheros de experimento: https://huggingface.co/AtomicChat/GLM-5.4-Ablit
- llama.cpp PR #35707 (soporte de GLM Loop): https://github.com/ggml-org/llama.cpp/pull/35707
- Commit de llama.cpp para pruebas GPU: https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Commit de llama.cpp para homogeneidad de logits en CPU (IQ1_M): https://github.com/AtomicBot-ai/llama.cpp/commit/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
- API sin censura de AIMLAPI: https://aimlapi.com/uncensored-ai
