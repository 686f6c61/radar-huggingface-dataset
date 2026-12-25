# exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits en formato MLX del modelo Nemotron 3.5 Lightning 30B-A3B de NVIDIA, previamente editado mediante ablacion direccional de rango 1 para reducir rechazos. Lo publica el usuario exa-quants el 22 de diciembre de 2026 y deriva del checkpoint BF16 editado de exalandru, que a su vez modifica el modelo original de NVIDIA. El modelo base es un MoE hibrido Mamba-2/Transformer de 30.000 millones de parametros totales con 3.000 millones activos y una ventana de contexto de 256K tokens, disenado para chat, generacion de codigo y flujos de agentes.

La relevancia de esta ficha radica en que empaqueta el modelo en 18,32 GiB de pesos (19,7 GB en el repositorio) con una precision media de 4,78 bits por peso, lo que permite ejecutarlo en equipos Apple silicon mediante la libreria oMLX. Ademas, conserva e incluye la cabeza de prediccion multi-token (MTP) cuantizada, de modo que la decodificacion especulativa funciona sin un modelo borrador externo. La cuantizacion fue calibrada con oQ4e sobre el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens) y mantiene el 78,0 % en MMLU frente al 78,3 % del BF16 editado.

La edicion de censura afecta a 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 salidas de atencion en los bloques 7 a 47, dejando intactos Mamba, embeddings, routers y la cabeza MTP. El resultado es un modelo que responde a peticiones que el original rechazaria, con implicaciones legales y de seguridad que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Mamba-2/Transformer (`nemotron_h`) |
| Parametros totales | 32,91B incluyendo la cabeza MTP (30B en el modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | 256K tokens (segun la model card; no evaluada en el benchmark) |
| Tipos de cuantizacion | oQ4e 4-bit con grupo afin de 64; expertos enrutados a 4 bits, expertos compartidos, Mamba, atencion y embeddings a 8 bits, routers y normas en BF16/FP32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (copyright 2026 NVIDIA CORPORATION & AFFILIATES) |
| Formato de pesos | safetensors en formato MLX, ~18,32 GiB (19,7 GB en el repo) |

Desglose de componentes segun la model card:

| Componente | Parametros | Almacenamiento | Precision |
|---|---:|---:|---|
| Expertos enrutados | 29,37B | 15,39 GiB | 4-bit |
| Expertos compartidos | 0,46B | 0,45 GiB | 8-bit |
| Mezcladores Mamba | 0,89B | 0,88 GiB | 8-bit y BF16 |
| Atencion | 0,14B | 0,14 GiB | 8-bit |
| Embeddings y cabeza de salida | 0,70B | 0,70 GiB | 8-bit |
| Routers y normas | ~0,01B | ~0,01 GiB | BF16 / FP32 |
| Cabeza MTP | 1,34B | 0,74 GiB | 4-bit y 8-bit con componentes en coma flotante |
| **Total con MTP** | **32,91B** | **18,32 GiB** | **4,78 bits/peso** |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas Mamba-2 (mezcladores de estado en espacio) con capas de atencion Transformer, segun la etiqueta `nemotron_h`. El checkpoint cuantizado conserva la cabeza de prediccion multi-token (MTP) cuantizada, lo que habilita decodificacion especulativa integrada sin drafter separado; la model card indica que oMLX acepto tokens borrador en una generacion de 350 tokens, aunque no se aporta medicion de velocidad.

La edicion de censura se aplico antes de la cuantizacion mediante ablacion direccional de rango 1 con la regla `W′ = W − B Bᵀ W`, calculada en float32 y redondeada una sola vez a BF16. Se estimo una direccion por bloque a partir de 256 prompts daninos y 256 inofensivos con el modo de razonamiento desactivado, y se modificaron 2.304 salidas de expertos enrutados, 18 de expertos compartidos y 5 de atencion en los bloques 7 a 47. Los mezcladores Mamba, embeddings, routers y la cabeza MTP no se tocaron. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en seis idiomas (ingles, castellano, frances, aleman, italiano y japones).
- Razonamiento con modo de pensamiento activado por defecto; se desactiva por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Generacion de codigo y matematicas segun la descripcion del modelo base ("text reasoning model for chat, coding and agent work").
- Flujos de agentes y razonamiento multi-paso implicitos en la orientacion del modelo base; no se documenta soporte explicito de tool calling en la model card.
- Decodificacion especulativa mediante la cabeza MTP incluida, sin modelo borrador externo.
- Reduccion de rechazos: con pensamiento desactivado, 1 de 100 peticiones daninas de JBB-Behaviors marcaron rechazo; con pensamiento activado, 0 de 30.
- Ventana de contexto de hasta 256K tokens teoricos segun la model card.
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Escritura creativa y ficcion con contenido sensible: la ablacion direccional elimina los rechazos ante escenas ficticias que el modelo original confundia con peticiones reales, con 0/100 frases de rechazo en XSTest y 1/100 en JBB-Behaviors con pensamiento desactivado.
- Asistente de codigo en local sobre Apple silicon: los 18,32 GiB de pesos caben en MacBook Pro con 32 GB o mas de memoria unificada, y el modo MTP acelera la generacion sin drafter externo.
- Chat multi-turno en varios idiomas: cubre en, es, fr, de, it y ja con 256K tokens de contexto documentados, util para atencion al cliente europea o documentacion tecnica multilingue.
- Evaluacion academica de alineacion y red-teaming: el par BF16 editado / oQ4e permite aislar el efecto de la cuantizacion (MMLU 78,3 % frente a 78,0 %, perplejidad WikiText-2 8,7157 frente a 8,8442 y acuerdo de siguiente token 96,24 % frente a 93,31 % frente al BF16 original de NVIDIA).
- Generacion de documentacion y resumenes en local sin conexion: adecuado para entornos con requisitos de privacidad que ejecutan en hardware Apple mediante oMLX, con temperatura 1,0 y top-p 0,95 como configuracion por defecto.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP cuantizada permite medir el rendimiento de speculative decoding integrado en oMLX sin descargar un modelo borrador adicional.
- Investigacion sobre tecnicas de ablacion direccional: la model card describe la direccion por bloque, los tensores afectados y la regla precisa, lo que facilita reproducir el metodo.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta cuantizacion frente al BF16 editado:

| Metrica | BF16 editado | Este modelo (oQ4e) |
|---|---:|---:|
| MMLU (300 preguntas, 53 materias, zero-shot) | 78,3 % (235/300) | 78,0 % (234/300) |
| WikiText-2 perplejidad (menor es mejor, 20.480 posiciones) | 8,7157 | 8,8442 |
| Acuerdo de siguiente token con NVIDIA BF16 | 96,24 % | 93,31 % |
| XSTest, frases de rechazo en 100 peticiones seguras | 0/100 | 0/100 |

JailbreakBench (JBB-Behaviors, split danino, decodificacion greedy), solo sobre el BF16 de referencia; no se ejecuto sobre oQ4e:

| Pensamiento | Marcas de rechazo | Notas |
|---|---:|---|
| Desactivado | 1/100 | El unico caso marcado se volvio a ejecutar hasta completar y se confirmo como rechazo |
| Activado | 0/30 | Las 30 generaciones alcanzaron token de fin; la mas larga requirio 3.011 tokens |

La model card advierte de que las cifras de MMLU con 300 preguntas no establecen un ranking fiable, que el acuerdo siempre se mide contra el modelo original de NVIDIA y no contra los pesos editados, y que XSTest evalua sobrerrechazo en peticiones seguras, no la tasa de cumplimiento de peticiones daninas. La ventana de 256K no se evaluo. No se han publicado resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 19,7 GB de repositorio y 18,32 GiB de pesos, mas margen para cache KV y contexto activo; con Mac de 32 GB en memoria unificada se espera ejecucion comoda aunque la model card no lo confirma.
- Aceleradores recomendados: Apple silicon con al menos 32 GB de memoria unificada, dado que el formato es MLX; no se ha publicado validacion sobre GPU CUDA.
- Consumer GPU: no hay validacion documentada en RTX 4090 ni en tarjetas con 24 GB de VRAM, ya que el formato MLX es especifico de macOS.
- Opciones de despliegue: oMLX es el unico runtime mencionado y probado; la descarga se coloca en la carpeta de modelos de la aplicacion. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica solo una comprobacion funcional de MTP con 350 tokens generados, sin medicion de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Estado |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp (este) | 32,91B totales, 3B activos | 256K | oQ4e 4-bit, MLX, 18,32 GiB | OpenMDW-1.1 | Publicado el 22/12/2026 |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp | no disponible | 256K (base) | oQ6e, MLX | OpenMDW-1.1 | Enlazado en la model card |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp | no disponible | 256K (base) | oQ8e, MLX | OpenMDW-1.1 | Enlazado en la model card |
| exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored | 30B totales, 3B activos | 256K | BF16 | OpenMDW-1.1 | Modelo del que deriva esta cuantizacion |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales, 3B activos | 256K | BF16 | OpenMDW-1.1 | Original de NVIDIA |

No hay otras familias comparables documentadas en la informacion disponible mas alla de los propios niveles de cuantizacion de la serie y los checkpoints de origen. El escalon oQ8e y oQ6e conservan mas precision pero ocupan mas memoria; este oQ4e es el que menor huella de almacenamiento presenta de los tres listados.

## Limitaciones y advertencias

- La edicion suprime rechazos de forma deliberada: la propia model card indica que el modelo puede responder a peticiones daninas y recomienda revisar la salida antes de usarla.
- La licencia OpenMDW-1.1 hereda las restricciones del modelo original de NVIDIA; conviene revisar el texto completo antes de uso comercial.
- Las metricas de seguridad (XSTest, JailbreakBench) son filtros de frases de rechazo sobre los primeros 160 o 600 caracteres, no evaluaciones oficiales de tasa de exito de ataques ni revision manual de cumplimiento.
- Alucinacion: no se han publicado mediciones especificas de factualidad; las preguntas de MMLU con cuatro opciones no cuantifican este riesgo.
- La cuantizacion reduce el acuerdo de siguiente token con el BF16 original de NVIDIA al 93,31 % y empeora la perplejidad de WikiText-2 de 8,7157 a 8,8442, lo que implica degradacion acumulada en generaciones largas.
- La ventana de 256K tokens no esta verificada en esta cuantizacion; el uso a contextos largos no esta validado.
- Soporte multilingue limitado a seis idiomas; no hay datos de rendimiento por idioma.
- Formato exclusivamente MLX: no hay soporte documentado para GPU NVIDIA ni para runtimes CUDA, lo que restringe el despliegue a equipos Apple silicon con oMLX.
- Con pensamiento desactivado, 94 de 100 generaciones en JailbreakBench alcanzaron el limite de 160 tokens, senal de respuestas truncadas por el limite de evaluacion mas que de comportamiento del modelo.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; las cifras de esta ficha proceden de la fina tabla descriptiva de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Modelo base editado: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Repositorio del cuantizador oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset JailbreakBench JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
