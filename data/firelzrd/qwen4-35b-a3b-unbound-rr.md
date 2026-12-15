# firelzrd/Qwen4-35B-A3B-Unbound-RR

## Resumen

Qwen4-35B-A3B-Unbound-RR es un ajuste fino experimental del modelo Qwen4-35B-A3B-Unbound (a su vez derivado de Qwen4-35B-A3B de Alibaba Cloud), publicado por el usuario firelzrd en Hugging Face. Se trata de una arquitectura MoE (mixture of experts) de 35B de parametros nominales y aproximadamente 3B activos por token, con capacidad multimodal image-text-to-text y una ventana de contexto que no se especifica en la informacion disponible. El sufijo "RR" significa Repetition-Reduced y describe una intervencion quirurgica sobre los pesos: se anulan las columnas correspondientes a las cabezas de atencion 9 y 12 de la ultima capa (capa 39) para reducir la tendencia del modelo a entrar en bucles de repeticion durante el razonamiento.

El modelo hereda de la familia Unbound la eliminacion de los mecanismos de rechazo (refusals), por lo que sigue instrucciones potencialmente daninas sin filtros. Su interes practico radica en dos frentes: por un lado, es un caso de estudio de edicion de pesos (head ablation) para mitigar patologias de decodificacion en modelos con modo thinking; por otro, ofrece una alternativa sin censura para aplicaciones donde el desarrollador quiere controlar el filtrado aguas abajo. Los resultados publicados son preliminares y provienen de una version anterior del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | aproximadamente 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados en la model card; existen builds comunitarios en INT4 (GPTQ y halogen) |
| Idiomas soportados | no disponible (la model card menciona pruebas en japones) |
| Licencia | Apache-2.0, con obligacion de atribucion a "Qwen4-35B-A3B-Unbound by nokeep" en servicios alojados |
| Formato de pesos | safetensors (33 shards, 188.9 GB en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) denominado qwen4_moe, con capacidad de procesar imagen y texto. La model card indica explicitamente que no se trata de una arquitectura de capas en bucle: la estructura es identica a la del modelo original. La unica modificacion respecto a Qwen4-35B-A3B-Unbound v1.4 (commit `51d1db6`) consiste en poner a cero las columnas 2304:2560 y 3072:3328 de la matriz `self_attn.o_proj.weight` de la capa 39 (forma [2048, 4096], BF16), lo que desactiva las cabezas de atencion 9 y 12 (indexacion 0-based, 256 columnas cada una). Solo el shard `model-00033-of-00033.safetensors` difiere de la version base.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO en el modelo original. La model card tampoco documenta innovaciones de inferencia como decodificacion especulativa o atencion lineal. La idea de la ablacion de cabezas proviene de la discusion #130 en el repositorio de Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Modo thinking con etiquetas think, segun la nomenclatura del proyecto (la model card menciona "thinking-loops" como tag).
- Generacion de codigo y participacion en conversaciones agenticas de programacion (la evaluacion de bucles se hizo sobre conversaciones agenticas de codigo).
- Capacidad multilingue: la model card reporta pruebas en japones, con incidencia de caracteres chinos en texto japones.
- Sin mecanismos de rechazo (uncensored): sigue instrucciones que otros modelos filtrarian.
- No se documenta soporte de tool calling, function calling ni capacidades de audio en la informacion disponible.

## Casos de uso

- Investigacion sobre patologias de decodificacion: el modelo sirve para estudiar bucles de repeticion en modelos con modo thinking y evaluar tecnicas de ablacion de cabezas de atencion como mitigacion. Su relevancia es metodologica, no de producto.
- Sesiones agenticas de programacion de larga duracion: la edicion busca reducir la probabilidad de que el modelo quede atrapado repitiendo pasos durante conversaciones multi-turno con herramientas, un escenario donde los bucles degradan la utilidad.
- Generacion de texto en japones con control de calidad: util para experimentar con el comportamiento multilingue, aunque requiere validacion porque se han observado caracteres chinos en respuestas en japones.
- Aplicaciones donde el filtrado se gestiona aguas abajo: al no tener refusals, encaja en pipelines que aplican su propia moderacion y aprobacion antes de exponer la salida al usuario final.
- Evaluacion comparativa de cuantizaciones: existen builds INT4 (GPTQ y halogen) que permiten medir el impacto de la cuantizacion en la tasa de bucles y en la calidad.
- Prototipado de asistentes multimodales sin censura en entornos controlados (investigacion, red teaming), siempre con moderacion externa obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente mediciones de tasa de bucles sobre una version anterior del modelo base (revision `df71ebc`), con builds GPTQ INT4 y un detector heuristico de bucles:

| Escenario | Sin edicion | Con edicion |
|---|---|---|
| 12 prompts propensos a bucle x 2 muestras | 16/24 (67%) | 7/24 (29%), p = 0.02 |
| 9 prompts x 3 muestras | 10/27 (37%) | 2/27 (7%), p = 0.019 |

La propia model card advierte que una sola sesion fue el origen de todos los bucles, que las muestras son pequenas, que el detector es heuristico y que no se ha medido el comportamiento en v1.4. Los benchmarks de v1.4 del repositorio upstream no se volvieron a ejecutar sobre esta edicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 188.9 GB en BF16 (33 shards), lo que implica que la inferencia en precision completa requiere multiples GPU de gran memoria; con cuantizacion INT4 el requisito se reduce sustancialmente, aunque no se publican cifras exactas.
- GPU recomendadas: no disponibles. Por el tamano de pesos, el despliegue en BF16 exige configuraciones multi-GPU de clase A100/H100; las builds INT4 comunitarias apuntan a GPUs de consumo de gama alta, sin datos confirmados.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion y no hay mediciones publicadas.
- Opciones de despliegue: transformers (libreria declarada en el Hub); existen builds comunitarios en INT4 (GPTQ y halogen). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-RR (este) | 56.8B totales, ~3B activos | no disponible | sin benchmarks; tasa de bucles reducida en version anterior | Apache-2.0 con atribucion a nokeep | Hugging Face, 87 descargas, 1 like |
| Qwen4-35B-A3B-Unbound (base) | 56.8B totales, ~3B activos | no disponible | benchmarks v1.4 en repositorio upstream, no replicados aqui | Apache-2.0 con atribucion a nokeep | Hugging Face |
| Qwen4-35B-A3B (Alibaba Cloud) | 56.8B totales, ~3B activos | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos suficientes para comparar contra alternativas de otros fabricantes con la misma categoria y tamano.

## Limitaciones y advertencias

- Estado experimental: ni la tasa de bucles ni la calidad se han medido sobre v1.4; las cifras publicadas corresponden a una revision anterior.
- Sin mecanismos de rechazo: el modelo sigue instrucciones daninas. Es obligatorio mantener moderacion y controles de aprobacion en la aplicacion.
- Incidencia de caracteres chinos en japones: en 64 historias cortas en japones (8 prompts x 8 muestras, build halogen INT4), 7 respuestas contenian al menos un caracter exclusivo del chino (por ejemplo 么, 给, 开).
- Sesgos conocidos: no documentados, pero la ausencia de refusals incrementa el riesgo de contenido inapropiado.
- Riesgo de alucinacion: no cuantificado; la edicion de cabezas de atencion no garantiza mejoras de factualidad.
- Restriccion de licencia: aunque la licencia es Apache-2.0, el NOTICE exige atribuir "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai a cualquiera que ofrezca el modelo o un derivado como servicio alojado, API o parte de un producto.
- Los builds -RR-Halogen y -RR-QEngine se construyeron sobre la version anterior (revision `df71ebc`), no sobre v1.4.
- Documentacion, graficas y presets de SillyTavern no se copian en este repositorio; hay que consultarlos en el repositorio upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revision anterior del repositorio: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR/tree/df71ebcd0f0b0c4f88f2ebbcdd2a78755abed168
- Build -RR-Halogen: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen
- Build -RR-QEngine: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine
- Repositorio de Qwen/Qwen4-35B-A3B (mencionado para la discusion #130): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor del modelo base: https://nokeep.ai
