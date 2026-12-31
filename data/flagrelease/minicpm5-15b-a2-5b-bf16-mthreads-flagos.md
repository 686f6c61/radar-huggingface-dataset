# FlagRelease/MiniCPM5-15B-A2.5B-BF16-mthreads-FlagOS

## Resumen
MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para dispositivos de borde (moviles y PC) desarrollado por ModelBest. Adopta una arquitectura MoE dispersa con 15.000 millones de parametros totales y 2.500 millones de parametros activos, pensada para ofrecer razonamiento avanzado y capacidades de agente general en hardware local. Esta publicacion concreta, `FlagRelease/MiniCPM5-15B-A2.5B-BF16-mthreads-FlagOS`, es una adaptacion de dia cero realizada por la comunidad Zhongzhi FlagOS sobre su pila de software multi-chip.

La variante publicada corresponde al backend Moore Threads (mthreads) en BF16 y forma parte de una iniciativa que cubre diez plataformas de aceleradores (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1). Segun ModelBest, el modelo obtiene 11 puntos en el Artificial Analysis Intelligence Index, el primero entre modelos de menos de 20.000 millones de parametros, y logra 32 puntos en su autoevaluacion de IMO 2026, por encima del corte de medalla de oro de 29.

El modelo puede integrarse con frameworks de agente como Codex y Claude Code y ejecutar tareas de varios pasos mediante inferencia local y tool calling. Su relevancia actual radica en la combinacion de un MoE de activacion reducida (2,5B activos) con adaptacion multi-chip, lo que facilita el despliegue tanto en centros de datos como en entornos ARM de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (tipo `minicpm5_moe`, codigo personalizado) |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | 65.536 tokens (configuracion de servidor de referencia; la model card no declara el maximo nativo) |
| Tipos de cuantizacion | BF16 (esta variante); la documentacion menciona variantes W4A8 para CPU de Mac M5 y CIX P1 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 30,0 GB) |

## Arquitectura y entrenamiento
MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, el mecanismo de enrutamiento, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion operativa destacada no reside en el entrenamiento sino en la portabilidad: la pila FlagOS unifica las capas de modelo, sistema y chip mediante componentes como FlagTree, FlagGems, plugin-FL (sglang_fl) y el framework FlagScale, permitiendo un flujo "desarrollar una vez, ejecutar en cualquier acelerador". La variante mthreads se valida frente a la pila nativa de NVIDIA en varios benchmarks publicos, y se acompaña de una imagen Docker preconfigurada (`sglang-plugin-fl:minicpm5-15b-a2.5b-mthreads-20261217`) para despliegue en minutos.

## Capacidades
- Generacion de texto en chino e ingles.
- Razonamiento matematico avanzado: alcanza 123/126 puntos en la final del CMO 2026 con la estrategia de test-time scaling "generate-verify-refine", y 32 puntos en autoevaluacion de IMO 2026.
- Razonamiento general y cientifico: 88,19 en MMLU y 83,43 en GPQA Diamond con la pila FlagOS.
- Capacidades de agente general con ejecucion de tareas de varios pasos.
- Tool calling / function calling para interaccion con frameworks de agente.
- Integracion con frameworks agenticos como Codex y Claude Code.
- Analisis de documentos y desarrollo de codigo mediante inferencia local.
- Inferencia local en dispositivo (edge), orientada a moviles y PC.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de desarrollo local integrado en Codex o Claude Code: el modelo puede invocar herramientas y completar tareas de ingenieria de un paso o varios ejecutando la inferencia en el propio portatil, sin depender de una API en la nube.
- Analisis de documentos en dispositivo: procesar contratos o informes en chino e ingles dentro de un equipo personal, con la ventana de 65.536 tokens configurada en el servidor de referencia para mantener el contexto de documentos extensos.
- Agente de escritorio para PC: orquestar acciones locales mediante function calling en un entorno controlado, aprovechando el backend Moore Threads o las otras plataformas FlagOS segun el hardware disponible.
- Tutoria o resolucion de problemas matematicos: el modelo logra rendimiento de medalla de oro en olimpiadas de matematicas, lo que lo hace util para generar explicaciones de soluciones paso a paso en aplicaciones educativas.
- Despliegue en entornos ARM de borde (Mac M5, CIX P1) con las variantes W4A8 indicadas en la documentacion, reduciendo el consumo energetico respecto a BF16.
- Servicio de chat interno con AnythingLLM: la model card incluye una guia concreta de integracion con AnythingLLM para exponer el modelo como asistente conversacional local.
- Cliente de API compatible con OpenAI: el servidor SGLang expone `/v1/chat/completions`, lo que permite sustituir endpoints de terceros en aplicaciones existentes sin cambiar el codigo cliente.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-MThreads-FlagOS |
|---|---:|---:|
| Math_500 | 97,2 | 94 |
| MMLU | 90,77 | 88,19 |
| GPQA_Diamond | (no disponible) | 83,43 |

La columna NVIDIA baseline proviene de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3887). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 30,0 GB en safetensors BF16, por lo que la inferencia en BF16 requiere del orden de 30 GB o mas de memoria de acelerador (sin llegar a inferir un valor exacto, dado que el recuento de parametros sin verificar no permite calcularlo). Las variantes W4A8 reducen notablemente ese requisito para CPU.
- Configuracion verificada en la model card: 1 tarjeta MTT S5000 (Moore Threads) como hardware de referencia; el comando de servidor usa `--tp-size 4`, lo que apunta a un despliegue multi-dispositivo.
- GPU recomendadas: MTT S5000 para esta variante; el modelo tambien tiene adaptaciones para NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Iluvatar, T-Head, Mac M5 y CIX P1. Especificar modelos concretos como A100, H100 o RTX 4090: no disponible.
- Capacidad en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: servidor SGLang con plugin FlagOS (`sglang_fl`), imagen Docker preconfigurada, scripts de inferencia listos para usar e integracion con AnythingLLM. vLLM, llama.cpp, Ollama o TGI no se mencionan para esta variante.
- Latencia y throughput: no disponible. La configuracion de referencia usa `--max-running-requests 128`, `--max-total-tokens 1300000` y `--chunked-prefill-size 2048`, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta variante) | 15B totales / 2,5B activos | 65.536 (config. servidor) | Math_500 94; MMLU 88,19; GPQA_D 83,43 | apache-2.0 | Hugging Face y ModelScope |
| MiniCPM5-15B-A2.5B-Nvidia-Origin | 15B totales / 2,5B activos | no disponible | Math_500 97,2; MMLU 90,77 | apache-2.0 | FlagEval |
| Otros modelos de la serie MiniCPM | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que el modelo ocupa el primer puesto entre modelos de menos de 20.000 millones de parametros en el AA-Index con 11 puntos, pero no se detallan los competidores de esa comparativa en la informacion disponible.

## Limitaciones y advertencias
- La model card solo declara soporte para chino e ingles; el rendimiento en otros idiomas no esta documentado.
- La ventana de contexto maxima nativa no se especifica: el valor de 65.536 tokens corresponde a la configuracion del servidor de referencia y podria no reflejar el limite del modelo.
- Existe una diferencia medible entre la pila nativa NVIDIA y la pila FlagOS (Math_500 97,2 frente a 94; MMLU 90,77 frente a 88,19), por lo que el rendimiento puede variar segun la implementacion de hardware y software utilizada.
- Los datos de GPQA Diamond solo estan disponibles para la pila FlagOS y no hay cifra equivalente para NVIDIA.
- La validacion del modelo es limitada en la comunidad: 40 descargas y 0 likes en el momento de la consulta, sin datos de benchmarks independientes fuera de FlagEval.
- El alcance del recuento de parametros no esta verificado, lo que introduce incertidumbre en estimaciones de memoria y de rendimiento por token.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay documentacion especifica sobre mitigaciones en la informacion disponible.
- Sesgos: no se documentan en la model card.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales aparentes, pero el uso de codigo personalizado (`trust-remote-code`) obliga a revisar el codigo del repositorio antes de desplegarlo en produccion.
- La imagen Docker y los comandos de referencia proceden de `harbor.baai.ac.cn`, un registro privado o institucional: habra que verificar la disponibilidad y el soporte fuera de ese entorno.

## Enlaces
- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-mthreads-FlagOS
- FlagEval (baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3887
- AnythingLLM: https://anythingllm.com/
- ModelScope: el identificador del modelo (`FlagRelease/MiniCPM5-15B-A2.5B-BF16-mthreads-FlagOS`) aparece en la guia de descarga; el enlace directo no figura en la informacion proporcionada.
- Repositorio de FlagOS, paper o blog del modelo: no disponible en la informacion proporcionada.
