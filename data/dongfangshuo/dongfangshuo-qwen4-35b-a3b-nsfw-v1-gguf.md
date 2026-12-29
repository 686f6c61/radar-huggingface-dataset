# dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF es el repositorio de cuantizaciones GGUF y NVFP4 del modelo Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, un ajuste fino en chino simplificado de Qwen4-35B-A3B (modelo MoE de 35B con capacidad de vision) orientado a escritura creativa adulta, roleplay y partidas de rol de mesa. Lo publica el usuario `dongfangshuo` bajo licencia Apache 2.0 y suma mas de 135.000 descargas en el Hub.

El modelo resuelve el problema de generar ficcion y conversacion adulta en chino sin las restricciones de seguridad del modelo base, manteniendo a la vez la arquitectura multimodal image-text-to-text. El autor documenta que el ajuste (LoRA, publicado en el repositorio principal) es especificamente en chino: en ingles la calidad de escritura creativa se degrada de forma notable, aunque las tareas generales (preguntas, codigo, traduccion) siguen funcionando.

La relevancia practica del repositorio radica en sus cuantizaciones listas para llama.cpp y LM Studio, desde Q3_K_M (37,1 GiB) hasta Q8_0 (55,9 GiB), con matriz de importancia `imatrix.dat` y proyector visual `mmproj-BF16.gguf`, ademas de una variante NVFP4 para vLLM en GPUs RTX de la serie 50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) con modulos de vision y capa MTP integrada (`blk.40` / `nextn_predict_layers = 1`) |
| Parametros totales | 35B declarados en el nombre; 56.376.690.560 parametros segun metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 256K segun el autor; rango recomendado 32K-64K (mas estable por debajo de 64K) |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q4_K_M (recomendada), Q5_K_M, Q6_K, Q8_0, con fichero de matriz de importancia `imatrix.dat`; tambien NVFP4 (6+1 shards, 67,4 GB) |
| Idiomas soportados | Chino simplificado (`zh`) como idioma principal; ingles funcional en tareas generales pero degradado en escritura creativa |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF y NVFP4 (repo principal en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE densa en tokens de 35B con 3B parametros activos por token, con capsula de vision para entradas image-text-to-text y una capa de prediccion multi-token (MTP) embebida (`nextn_predict_layers = 1`), compatible con decodificacion especulativa en llama.cpp. El repositorio GGUF incluye un componente PLE (memoria de consulta por tablas) de aproximadamente 20,3 GiB dentro del Q4_K_M, que puede descargarse a RAM o disco sin ocupar VRAM.

El entrenamiento se documenta unicamente como un ajuste fino sobre `Qwen4-35B-A3B` dedicado a texto NSFW en chino simplificado (novela adulta, roleplay y rol de mesa). No se han publicado cifras de tokens de entrenamiento, composicion del dataset, ni detalles de preferencia (RLHF/DPO) en la informacion disponible. El repositorio principal incluye el LoRA aislado para posible reentrenamiento. La cuantizacion se ha realizado preservando la matriz de importancia para mitigar la perdida de calidad en las capas de menor bit.

## Capacidades

- Generacion de texto de largo formato en chino: el autor indica que 4.000 caracteres por salida es la zona ideal y que 8.000-12.000 son estables, llegando a cerca de 20.000 con un esquema detallado y sin repeticiones.
- Escritura creativa y novelas adultas en chino simplificado.
- Roleplay y conversaciones multi-turno, incluidos escenarios con personajes multiples y barras de estado complejas (estilo SillyTavern).
- Partidas de rol de mesa (rol por turnos), aunque el autor lo considera fuera de su zona recomendada.
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj-BF16.gguf`.
- Modo de razonamiento con etiquetas think: obligatorio activarlo, nivel bajo (`reasoning_effort=low`) y presupuesto maximo de 1024 tokens recomendado.
- Tareas generales en ingles: preguntas, generacion de codigo y traduccion, sin mejora respecto al modelo base.
- Multilenguaje limitado: solo chino simplificado como idioma de calidad.

## Casos de uso

- Escritura asistida de novela adulta en chino: con un esquema detallado, el modelo produce capitulos de 4.000-12.000 caracteres con coherencia sostenida; el ajuste NSFW elimina los bloqueos del modelo base y la ventana de 64K permite cargar voces, personajes y eventos previos.
- Chat y dirty talk en chino: la escritura conversacional a corto plazo es donde el autor situa el mejor rendimiento del modelo, adecuado para un asistente de rol o un frontend tipo SillyTavern.
- Roleplay multi-personaje con estado persistente: el modelo mantiene barras de estado y fichas de personaje cuando se le proporciona una configuracion claro; util para comunidades de rol en chino.
- Telemetria de rol de mesa (DM virtual): el modelo puede generar narrativa de turnos, aunque requiere condicionar con la estructura de la partida para evitar deriva.
- Filtrado y reescritura de contenido: para tareas de tono adulto en catalogo editorial en chino, funciona como generador o reescritor consciente del tono.
- Experimentacion multimodal generica: con `mmproj-BF16.gguf` y llama.cppireded se puede usar como conector texto-imagen en pruebas de prototipado, aunque no es el objetivo del ajuste.
- Investigacion sobre cuantizacion MoE: el repositorio documenta la comparativa Q3/Q4/Q5/Q6/Q8 con imatrix y las metricas de memoria de PLE, lo que lo hace util para estudiar el impacto de cuantizacion en modelos MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta impresiones cualitativas sobre estilo (mejor que el original; inferior a Flash-Next NSFW en iniciativa erotica, mejor en chat diario), no aparecen tablas de MMLU, HumanEval ni evaluaciones estandar.

## Requisitos de hardware

- Q3_K_M (37,1 GiB): minimo 8-12 GB de VRAM + 32 GB de RAM; el componente PLE (~16,8 GiB) va en RAM.
- Q4_K_M (41,3 GiB, recomendada): 16-24 GB de VRAM + 32-64 GB de RAM; PLE de 20,3 GiB en RAM y solo 21,0 GiB de pesos residentes, con 2,3 GiB de nucleo activo constante.
- Q5_K_M (44,6 GiB): 24 GB+ de VRAM + 64 GB de RAM.
- Q6_K (48,1 GiB): 32 GB+ de VRAM + 64 GB de RAM.
- Q8_0 (55,9 GiB): 48-64 GB+ de VRAM o memoria unificada.
- NVFP4 (67,4 GB): GPUs RTX de la serie 50 con vLLM.
- BF16 completo (106,5 GiB en 33+2 shards, repo principal): Transformers/vLLM o fine-tuning.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Basalt y (con reservas) vLLM para NVFP4; Strata v0.2.44 rechaza el GGUF de un solo fichero con `unrecognized_or_unsupported_model_variant` y requiere exponerlo via Custom Model API en `http://127.0.0.1:8080/v1`.
- Latencia y throughput: no disponible.
- Ajustes recomendados: temperatura 0,72-0,75 (0,0-0,4 en codigo/traduccion), top_p 0,92, top_k 40, min_p 0,05, repetition_penalty 1,03 (nunca por encima de 1,05), presence_penalty 0,05, frequency_penalty 0,00, last_n 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF (este) | 35B totales, 3B activos (MoE) | Hasta 256K; recomendado 32K-64K | Chino simplificado | Apache 2.0 | Ajuste NSFW en chino sobre Qwen4-35B-A3B; GGUF + NVFP4; multimodal |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos (MoE) | Hasta 256K (segun la ficha) | Multiidioma | Apache 2.0 | Sin ajuste NSFW; mejor ingles; referencia del ajuste |
| Dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-GGUF | 35B (MoE, no confirmado) | No disponible | No disponible | No disponible | Recomendado por el autor para escritura o rol en ingles |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B (MoE, no confirmado) | No disponible | No disponible | No disponible | Recomendado por el autor para ingles/estilo |

Las alternativas en ingles no ofrecen datos de parametros activos ni de contexto en la informacion disponible; se comparan unicamente por afinidad de tarea y recomendacion del propio autor.

## Limitaciones y advertencias

- Sesgo de idioma: el ajuste es solo en chino simplificado; en ingles la escritura creativa y el roleplay se degradan (aparicion de caracteres chinos, bloqueos, repeticiones y cortes prematuros).
- Contenido NSFW: el modelo esta explicitamente orientado a contenido adulto y no dispone de filtros de seguridad; no es apto para uso general ni para audiencias no adultas.
- Alucinacion: sin datos cuantitativos, pero el autor advierte que el modelo pierde precision en cifras y contrasenas al superar los 64K tokens de contexto.
- Modo de razonamiento: no puede desactivarse; con presupuesto alto produce fragmentacion de frases. Se debe fijar `reasoning_effort=low` y 1024 tokens (hasta 1536 en esquemas largos).
- Penalizacion de repeticion: por encima de 1,05 pierde puntuacion, altera nombres y genera texto incoherente.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado sigue sometido a la legislacion aplicable sobre material adulto y a las politicas del servicio que lo aloje.
- Compatibilidad: Strata no acepta el GGUF de un solo fichero; LM Studio requiere una plantilla Jinja especial para activar el modo de razonamiento en integraciones tipo SillyTavern.
- Calidad del ajuste: el autor indica que esta por debajo de Flash-Next NSFW en iniciativa erotica y que no recomienda usarlo para rol de mesa.
- Informacion de entrenamiento ausente: no hay datos de tokens, composicion del dataset ni metodo de preferencia, lo que dificulta auditar el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- Repositorio principal (BF16 y LoRA): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- Alternativa en ingles (Uncensored-Abliterated): https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Alternativa StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Discusion sobre plantilla Jinja para LM Studio: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/discussions/2
- Directorio NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/tree/main/nvfp4
- Fichero Q4_K_M recomendado: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf
- Proyector visual: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/mmproj-BF16.gguf
