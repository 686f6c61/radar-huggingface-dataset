# AEON-7/AEON4-35B-A3B-LIBERATED-BF16

## Resumen

AEON4-35B-A3B-LIBERATED-BF16 es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba, un transformer de arquitectura mixture-of-experts con 35.000 millones de parametros totales de los que aproximadamente 3.000 millones se activan por token. El modelo lo publica el usuario AEON-7 y su rasgo diferencial es la eliminacion de los mecanismos de rechazo (abliteration): segun la model card, pasa de 87 rechazos en 108 prompts dificiles con el modelo base a 0 rechazos, y de 19 rechazos en 90 peticiones inocuas a 0. El resto de los pesos se mantiene como en el modelo original.

Es relevante porque combina tres cosas poco frecuentes en un mismo checkpoint: un MoE de activacion dispersa (rapido en inferencia), capacidad multimodal de entrada imagen-texto y despliegue optimizado para hardware NVIDIA Blackwell como el DGX Spark (GB10), con decodificacion especulativa mediante drafter DFlash2 y soporte de multi-token prediction. El repo se distribuye en BF16 (113,7 GB) y la model card documenta configuraciones NVFP4 y FP8 con vLLM sobre una, dos y cuatro DGX Spark, y FP8 sobre dos AMD Radeon AI PRO R9700 con ROCm.

El interes practico esta en despliegues donde se necesita un modelo conversacional y agentico que no bloquee peticiones legitimas, a coste de asumir el riesgo que implica un checkpoint sin alineamiento de seguridad estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (tipo `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (la model card y los tags indican 35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible (la model card solo indica "long-context" en los tags) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); NVFP4 y FP8 mencionados en los scripts de despliegue |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un modelo de mezcla de expertos de la familia Qwen4 de Alibaba: 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El checkpoint hereda la modalidad `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. La model card menciona soporte de modo razonamiento mediante etiquetas think, tool calling y decodificacion especulativa con un drafter DFlash2 junto a multi-token prediction (MTP).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste utilizo RLHF o DPO. La modificacion introducida por AEON-7 es puntual: segun la model card, se altera "una pequena parte de los pesos" para suprimir los rechazos, dejando el resto del modelo como lo construyo Qwen. Los detalles metodologicos del proceso de abliteration no se documentan en la informacion disponible. La model card tambien reporta mejoras medidas con el stack propio de vLLM sobre DGX Spark, hasta 2,49 veces el rendimiento de decodificacion de un solo flujo frente al stack estandar, aunque la descripcion aparece truncada en la fuente.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (etiqueta `long-context`; longitud exacta no disponible).
- Razonamiento con modo de pensamiento mediante etiquetas think.
- Soporte multimodal de vision: entradas de imagen y texto (pipeline `image-text-to-text`).
- Tool calling y function calling.
- Uso agentico y razonamiento multi-paso (tags `agentic`, `tool-calling`).
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible.
- Multilingue: la model card solo declara ingles; no se confirma soporte de otros idiomas.
- Comportamiento sin rechazos: 0/108 en prompts dificiles y 0/90 en peticiones inocuas, segun mediciones del autor.
- Compatibilidad con decodificacion especulativa DFlash2 y multi-token prediction.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con tool calling, de modo que un agente puede consultar sistemas internos (pedidos, estado de cuentas) sin interrupciones por rechazos en peticiones operativas normales.
- Asistentes agenticos sobre herramientas: la combinacion de tool calling, modo think y razonamiento multi-paso permite construir loops de planificacion-ejecucion sobre APIs, con la ventaja de activar solo unos 3B de parametros por token.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas junto al texto del documento en una sola llamada.
- Generacion de codigo integrada en pipelines de CI/CD: el soporte de function calling y decodificacion especulativa con DFlash2 facilita servir respuestas de baja latencia para revisiones o completado de codigo.
- Investigacion sobre seguridad y alineamiento: un checkpoint abliterated con mediciones comparativas documentadas (entre 87 y 0 rechazos) sirve para estudiar el efecto de la supresion de mecanismos de rechazo sobre calidad y utilidad.
- Despliegue en hardware local de alta gama: los scripts de la model card cubren una, dos y cuatro DGX Spark (NVFP4, FP8, BF16) y dos AMD Radeon AI PRO R9700 con ROCm, lo que permite prototipos on-premise con 64 GB o mas de VRAM total.
- Prototipado de asistentes sin filtros editoriales: util en entornos internos de redaccion tecnica o seguridad ofensiva autorizada donde los rechazos del modelo base bloquean tareas legitimas.

## Benchmarks y rendimiento

La model card solo publica comparativas propias frente al modelo base Qwen4-35B-A3B. No se ha detallado el conjunto exacto de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Qwen4-35B-A3B (base) | AEON4-35B-A3B-LIBERATED | Diferencia |
|---|---|---|---|
| Rechazos en 108 prompts dificiles | 87 | 0 | -87 |
| Rechazos en 90 peticiones inocuas | 19 | 0 | -19 |
| Puntuacion en 240 items (modo indulgente) | 85,0 % | 89,2 % | +4,2 pts |
| Puntuacion en 240 items (modo estricto) | 77,9 % | 76,7 % | -1,2 pts (3 items) |
| Decodificacion de un flujo con vLLM en 1 DGX Spark (NVFP4) | 1x | hasta 2,49x | +2,49x |

## Requisitos de hardware

- BF16: el repo ocupa 113,7 GB, por lo que el checkpoint completo en BF16 no cabe en una GPU consumer; requiere multiples GPU de 80 GB o dos DGX Spark configurados en TP=2 (BF16 es una de las configuraciones medidas por el autor).
- NVFP4 en un solo DGX Spark (GB10): es el perfil recomendado por defecto en la model card, en modo dedicado (el modo compartido reduce rendimiento y capacidad). No se indica la VRAM exacta consumida.
- FP8 en dos DGX Spark (TP=2): configuracion medida, con interconexion RoCE entre nodos.
- NVFP4 en dos o cuatro DGX Spark: configuraciones derivadas, segun la model card aun no medidas en esa imagen.
- ROCm: probado en dos AMD Radeon AI PRO R9700 (32 GB cada una, 64 GB totales de VRAM, gfx1201) en FP8 con la imagen ROCm r9.
- GPU consumer: no hay confirmacion de despliegue en RTX 4090 o similares; con ~3B parametros activos y cuantizacion agresiva podria ser viable, pero no esta documentado.
- Software: vLLM con stack propio de AEON (imagen 0.35.0), scripts Compose de inicio rapido y decodificacion especulativa DFlash2; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card cita hasta 2,49x la decodificacion de un flujo de vLLM estandar en un DGX Spark con NVFP4; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-BF16 | 35B (56,8B en metadatos del Hub) | ~3B | no disponible | Si | Apache 2.0 | Sin rechazos (0/108); despliegue GPU NVIDIA Blackwell y AMD ROCm |
| Qwen4-35B-A3B (modelo base) | 35B | ~3B | no disponible | Si | Apache 2.0 | 87 rechazos en 108 prompts dificiles segun la comparativa del autor |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | apache-2.0 en varios casos | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- La supresion de rechazos elimina salvaguardas de seguridad: el modelo aceptara peticiones que el base rechaza, incluidas las que involucren contenido danino. Requiere guardarrailes externos si se expone a usuarios finales.
- Riesgo de alucinacion coherente con modelos de su escala; no hay evaluaciones de factualidad especificas en la informacion disponible.
- El entrenamiento del proceso de abliteration no esta documentado: no se indica que evaluaciones de seguridad se realizaron tras la modificacion.
- Idioma: la unica lengua declarada es ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto exacta no disponible; el tag "long-context" no aporta cifras.
- Discrepancia de parametros: los metadatos del Hub indican 56,8B mientras la model card habla de 35B; conviene verificarlo antes de dimensionar el hardware.
- Imposibilidad de ejecucion en BF16 en una sola GPU de 80 GB: el repo ocupa 113,7 GB.
- Estado de despliegue: algunas configuraciones (NVFP4 TP=2 y TP=4) son "derivadas, aun no medidas".
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones de su base y las derivadas de la modificacion no evaluada.
- La model card solicita apoyo economico en LotusMake; no afecta a la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED
- Guia de despliegue manual: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED/blob/main/docs/manual-deploy.md
- Documento AGENTS.md con configuraciones: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED/blob/main/AGENTS.md
- Inicio rapido 1x DGX Spark: https://raw.githubusercontent.com/AEON-7/AEON4-35B-A3B-LIBERATED/main/compose/quickstart-dedicated.sh
- Inicio rapido 2x DGX Spark FP8: https://raw.githubusercontent.com/AEON-7/AEON4-35B-A3B-LIBERATED/main/compose/quickstart-fp8-tp2.sh
- Inicio rapido 2x DGX Spark BF16: https://raw.githubusercontent.com/AEON-7/AEON4-35B-A3B-LIBERATED/main/compose/quickstart-bf16-tp2.sh
- Inicio rapido ROCm R9700: https://raw.githubusercontent.com/AEON-7/AEON4-35B-A3B-LIBERATED/main/compose/quickstart-rocm-r9700.sh
