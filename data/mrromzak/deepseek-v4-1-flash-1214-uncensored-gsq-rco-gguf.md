# MrRomzak/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario MrRomzak (fork del trabajo de AtomicChat) con una modificacion de "abliteration" o eliminacion de la direccion de rechazo. El modelo resuelve el problema de ejecutar localmente en llama.cpp o Atomic Chat una variante sin filtros de rechazo conversacional del modelo base, manteniendo el resto de capacidades del mismo.

El repositorio ocupa 902,1 GB e incluye seis builds GGUF en shards de siete ficheros cada uno, con distintos niveles de cuantizacion del backbone y de la tabla Engram. El modelo base declarado es deepseek-ai/DeepSeek-V4.1-Flash-1214, y el pipeline es text-generation con soporte opcional de vision mediante un proyector separado. La licencia declarada es MIT, heredada del modelo base segun la model card.

La relevancia actual radica en que permite evaluar in situ una variante sin censura de un modelo de gran tamano con solo hardware de gama alta con offload a CPU, y con la edicion ya fusionada en los pesos, sin necesidad de aplicar un LoRA en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona 40 bloques, proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`, compatibles con transformer MoE; no se explicita en el repositorio) |
| Parametros totales | no disponible (la model card no declara el recuento; el recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | no disponible (solo se mencionan expertos "routed", 40 tensores) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`, pero no es una especificacion del modelo) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS con tabla Engram Q3_K, IQ2_XS con tabla Engram Q2_K |
| Idiomas soportados | no disponible (en la prueba realizada respondio en ingles a un prompt inicial en ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build), con adaptador LoRA opcional en GGUF y proyector de vision opcional |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni sus datos de entrenamiento. Los unicos detalles tecnicos disponibles se refieren al proceso de cuantizacion e injerto de la modificacion: se fusiono un adaptador de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO de AtomicChat a una escala de 2.0, aplicando 82 de las 122 parejas de tensores en los 40 bloques, en concreto 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se hizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales.

Los shards 1 a 3 son identicos a los del modelo base y los shards 4 a 7 contienen las ediciones. Segun la model card, la edicion esta integrada en todos los builds y no debe cargarse el LoRA independiente encima. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones como decodificacion especulativa; la model card menciona un "DSpark draft model" opcional, pero sin detallar su funcion.

## Capacidades

- Generacion de texto en modo chat mediante plantilla Jinja (`--jinja` en llama.cpp).
- Modo "uncensored" mediante ablacion de la direccion de rechazo, orientado a entornos sin filtros de moderacion.
- Soporte de vision si se carga el proyector opcional mencionado en la model card (no incluido en los tamanos declarados).
- Compatibilidad con llama.cpp y con Atomic Chat; la model card cita ademas Atomic Engine (Maya DS4), con soporte solo para tablas Engram IQ4_NL en la version probada.
- Generacion de codigo y razonamiento general: no disponible como caracteristica documentada en la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la unica prueba registrada respondio en ingles a un prompt en ruso.
- Idiomas garantizados: no disponible.
- Etiquetas think: no se menciona en la model card.

## Casos de uso

- Evaluacion local de modelos sin filtros: un investigador puede descargar un build IQ1_M o IQ2_XXS de 222-249 GB y ejecutarlo en llama.cpp para comparar tasas de rechazo frente al modelo base, gracias a que la edicion ya esta fusionada en los pesos.
- Prototipado de asistentes conversacionales sin moderacion: con llama-server y plantilla Jinja (`--jinja -c 8192`), se puede montar un endpoint local que no bloquee prompts sensibles, util en entornos internos controlados.
- Investigacion de seguridad y alineacion: comparar el comportamiento del modelo base GSQ-RCO de AtomicChat con esta variante uncensored permite estudiar el efecto de eliminar la direccion de rechazo en 40 bloques.
- Despliegue en servidores con GPU A100 80 GB y offload a CPU: la model card demuestra que un equipamiento de ese tipo puede cargar IQ2_XXS; es adecuado para laboratorios con este hardware donde no cabe un unquantized.
- Descarga progresiva por shards: la estructura de siete shards permite verificar checksums SHA-256 y reanudar descargas parciales de entre 222 y 303 GB, util en redes inestables.
- Pruebas de multimodalidad con el proyector de vision opcional: la model card anuncia un proyector separado, apto para experimentos con imagenes junto al modelo principal.
- Integracion en Atomic Chat: la model card recomienda Atomic Chat como la mejor forma de ejecutarlo localmente, con utilidad para usuarios de escritorio que quieren un asistente sin restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica prueba registrada es cualitativa: en un A100 80 GB con offload a CPU, CUDA 13 y Maya DS4 1.2.16, con el build IQ2_XXS, el modelo identifico correctamente Paris, pero respondio en ingles a un prompt inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- VRAM estimada: los tamanos de descarga van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast), y no incluyen el proyector de vision ni el DSpark draft model. No se declara el tamano en memoria, que en GGUF sera cercano al de los ficheros.
- GPU recomendadas: la model card verifica un caso con una A100 80 GB con offload a CPU y bibliotecas de compatibilidad CUDA 13; para el resto de builds no hay prueba documentada.
- Cabe en GPU de consumo: no disponible; por el tamano de los ficheros (minimo 222,88 GB) no cabe en tarjetas de consumo estandar con VRAM actual y en la practica requiere offload.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 --jinja -c 8192`), Atomic Chat y Atomic Engine (Maya DS4) en build atomic-v0.1.66-r7. La model card indica que, para los dos builds compactos con tablas Engram Q2_K o Q3_K, hay que usar llama.cpp.
- Latencia y throughput: no disponible.
- Almacenamiento: 902,1 GB para el repositorio completo; cada build requiere descargar sus siete shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | MIT | GGUF en Hugging Face, 6 builds |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT (segun base) | GGUF, base sin modificacion |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT (segun base) | GGUF, version anterior de la modificacion |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT (licencia del base) | Modelo base referenciado |

No hay datos de rendimiento publicados que permitan comparar numericamente estas opciones.

## Limitaciones y advertencias

- La ablacion de la direccion de rechazo elimina los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido danino o inapropiado si se expone sin moderacion externa.
- En la unica prueba registrada, el modelo respondio en ingles a un prompt inicial en ruso y mostro repeticiones; la calidad de la fusion no esta validada en los otros cinco builds.
- El LoRA independiente no debe cargarse de nuevo si se usan estos builds, ya que la edicion esta integrada; cargarlo sobre el modelo base alteraria tambien los expertos.
- El modelo base GSQ-RCO proviene de AtomicChat, no de DeepSeek; los pesos originales son deepseek-ai/DeepSeek-V4.1-Flash-1214, por lo que hay dos capas de transformacion (GSQ y abliteration) sobre el original.
- Las tablas Engram Q2_K y Q3_K solo se soportan en llama.cpp, no en Maya DS4 de la version probada.
- El recuento de parametros de Hugging Face no esta verificado y no sirve para estimar VRAM.
- No hay informacion sobre sesgos, idiomas soportados, contexto nativo ni datos de entrenamiento del modelo base.
- La licencia MIT declarada en el repositorio hereda la del modelo base; deben respetarse las condiciones de uso de DeepSeek para el mismo.
- Riesgo de alucinacion: no documentado; la prueba cualitativa muestra repeticion, lo que indica inestabilidad con cuantizaciones IQ2_XXS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrRomzak/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guia de ejecucion de Atomic Chat: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Web de Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
- Acceso via API (aimlapi): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Base GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Release de Atomic Engine usada en la prueba: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Checksums SHA-256 del repositorio: https://huggingface.co/MrRomzak/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Detalles de fusion: https://huggingface.co/MrRomzak/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
