# goodmai/Raon-1-mini-PV-MACaQ-3bit-Affine-MLX

## Resumen

Raon-1-mini-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de 3 bits del modelo KRAFTON/Raon-1-mini publicada por el usuario goodmai, orientada al runtime Basalt sobre el framework MLX de Apple. El modelo base Raon-1-mini es un transformer con arquitectura hibrida que combina atencion lineal (RDA), atencion latente multi-cabeza (MLA) y capas MoE apiladas con 128 expertos por capa, segun se deduce del layout de cuantizacion descrito en la model card. El checkpoint cuantizado pesa 13,74 GB repartido en 4 shards y conserva 11.864.224.674 parametros totales.

La publicacion aplica una tecnica propia denominada PV-MACaQ, que combina rotacion de Walsh-Hadamard por bloques de 64, equilibrado de canales mediante pre_scale, barrido de clip-ratio y un ajuste de minimos cuadrados en forma cerrada sobre las matrices P y V. Segun las metricas declaradas por el autor, esta tecnica mejora la relacion senal-ruido de cuantizacion (SQNR) media de 14,30 dB (RTN de 3 bits) a 15,43 dB, y reduce el error cuadratico medio un 22,9 % en el conjunto del modelo, con un 23,7 % en los modulos de atencion y un 22,9 % en los expertos MoE enrutados.

Es relevante porque demuestra que es posible llevar un modelo MoE de aproximadamente 12.000 millones de parametros a 3 bits con perdida de calidad medible y contenida, y ejecutarlo en hardware Apple Silicon mediante MLX y Basalt. No obstante, el repositorio no incluye model card completa del modelo base, no declara licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks de calidad aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Raon1RDA), atencion latente multi-cabeza (Raon1MLA) y MoE apilado (Raon1MoE) con 128 expertos por capa; cuantizacion MLX |
| Parametros totales | 11.864.224.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afina PV-MACaQ (group_size=64, hadamard_block=64, scale_dtype=bfloat16) en atencion y expertos MoE; 8 bits afina (group_size=64) en backbone y modulos compartidos; BF16/F32 nativo en normas, mHC streams, conv1d, puertas escalares RDA, routers, reasoning_effort_steering y kv_b_proj |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 4 shards, 13,74 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero. El modelo base KRAFTON/Raon-1-mini presenta una arquitectura hibrida: modulos de atencion lineal Raon1RDA y modulos de atencion latente multi-cabeza Raon1MLA, junto con capas MoE apiladas que contienen 128 expertos por capa en las capas 1 a 24, decodificados originalmente desde MXFP8. La model card menciona ademas componentes como mHC streams, puertas escalares RDA, routers y un parametro denominado reasoning_effort_steering, que sugiere un control explicito del esfuerzo de razonamiento en inferencia, aunque no se detalla su funcionamiento.

El proceso de cuantizacion afecta a 161 modulos de atencion 2D y 72 modulos MACaQSwitchLinear 3D del MoE, todos a 3 bits, mientras que 77 modulos de backbone y compartidos (embed_tokens, lm_head, mlp de la capa 0 y shared_experts) se mantienen a 8 bits. Las normas, conv1d, routers y proyecciones de clave-valor se preservan en BF16 o F32. El autor declara un tiempo de conversion en Colab de 4651 segundos para las dos variantes. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante el runtime Basalt sobre MLX.
- Razonamiento multi-paso potencialmente modulable mediante el parametro reasoning_effort_steering presente en el modelo base.
- Procesamiento de lenguaje natural con arquitectura MoE de 128 expertos por capa, lo que sugiere capacidad de especializacion interna en distintas tareas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo thinking explicito: no confirmado; la presencia de reasoning_effort_steering apunta a un control de esfuerzo de razonamiento, pero no se documenta su interfaz.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta empaquetado en MLX y se sirve con Basalt mediante el comando `basalt serve --model ... --rest`, lo que permite desplegar el modelo en un equipo de sobremesa con GPU integrada de Apple sin depender de CUDA.
- Prototipado de aplicaciones de razonamiento en local: el tamano de 13,74 GB y la cuantizacion a 3 bits permiten ejecutar un MoE de casi 12.000 millones de parametros en memoria unificada de un Mac de gama alta, adecuado para experimentar con flujos de razonamiento multi-paso antes de pasar a produccion.
- Servicio REST interno: Basalt expone una API REST, lo que facilita integrar el modelo en herramientas internas de generacion de texto, resumen o clasificacion sin infraestructura de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de SQNR y MSE frente a RTN de 3 bits, por lo que sirve como referencia para investigadores que comparen metodos de cuantizacion (Hadamard, pre_scale, ajuste P/V) en modelos MoE.
- Desarrollo de asistentes conversacionales de bajo coste energetico: al ejecutarse en hardware de consumo Apple, el modelo es adecuado para asistentes personales o herramientas de escritorio que requieran privacidad de datos y no puedan enviar texto a la nube.
- Fine-tuning ligero o adaptacion posterior: al conservar routers, normas y proyecciones en BF16/F32, es posible aplicar adaptadores o tecnicas de ajuste sobre el checkpoint cuantizado, aunque la viabilidad practica depende del soporte de Basalt y MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas internas de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano de salida | 13,74 GB (4 shards) |
| SQNR media RTN 3 bits | 14,30 dB |
| SQNR media PV-MACaQ 3 bits | 15,43 dB (+1,13 dB) |
| Reduccion de MSE en atencion vs RTN 3 bits | 23,7 % |
| Reduccion de MSE en expertos MoE enrutados vs RTN 3 bits | 22,9 % |
| Reduccion de MSE global vs RTN 3 bits | 22,9 % |
| Tiempo de conversion de las dos variantes en Colab | 4651,0 s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 14 GB para cargar los 13,74 GB de pesos en 3 bits, mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB de memoria unificada y 24-32 GB para margen comodo.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior (M1 Pro, M2 Pro, M3 Pro, M1 Max, M2 Max, M3 Max, M4 Pro, M4 Max). No esta pensado para CUDA; requiere MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no aplica a GPU NVIDIA consumer por el formato MLX.
- Opciones de despliegue: Basalt (`basalt serve --model ... --rest`) sobre MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Raon-1-mini-PV-MACaQ-3bit-Affine-MLX | 11.864.224.674 | no disponible | 3 bits PV-MACaQ (MLX) | no disponible | safetensors MLX |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | BF16/MXFP8 original | no disponible | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible (SQNR media de 15,43 dB), por lo que no es equivalente al modelo base en tareas sensibles a precision.
- No se han publicado evaluaciones aguas abajo (MMLU, HumanEval, GSM8K) que permitan cuantificar la degradacion real en tareas.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base KRAFTON/Raon-1-mini antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue sin evaluacion previa.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin comprobacion empirica.
- Dependencia exclusiva del runtime Basalt y del framework MLX: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a hardware Apple.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base, que tampoco los detalla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Raon-1-mini-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Runtime Basalt: https://github.com/goodmai/basalt
- Framework MLX: no disponible en la informacion proporcionada
- Paper o blog de PV-MACaQ: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
