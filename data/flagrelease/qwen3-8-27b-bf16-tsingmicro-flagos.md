# FlagRelease/Qwen3.8-27B-BF16-tsingmicro-FlagOS

## Resumen

Qwen3.8-27B es un modelo de lenguaje y visión de 27.781 millones de parámetros desarrollado por Alibaba, distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde a la versión publicada por FlagRelease, el brazo de publicación del ecosistema FlagOS impulsado por la comunidad Zhongzhi (众智), que adapta el modelo original a aceleradores de IA de distintos fabricantes. El repositorio contiene pesos en BF16 (55,6 GB) preparados para su despliegue sobre chips Tsingmicro (清微智能) mediante la pila FlagOS, que integra FlagScale, FlagGems, FlagCX, FlagTree y un plugin de vLLM.

La relevancia de esta variante no reside en el modelo en sí, sino en la capa de portabilidad: FlagOS permite ejecutar el mismo modelo sobre once familias de aceleradores (T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise) sin reescribir el stack de inferencia. NVIDIA y Moore Threads soportan despliegue en FP8, mientras que el resto opera en BF16, y se ha extendido la adaptación a plataformas ARM de borde con una variante W4A8 de baja precisión.

El modelo base es multimodal (visión-lenguaje), con soporte declarado de chino e inglés. La model card no detalla la longitud de contexto, la composición del dataset de entrenamiento ni el esquema de alineación, por lo que esos datos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); tag de libreria `qwen3_5`; detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; FP8 en despliegue NVIDIA y Moore Threads; W4A8 en variante ARM edge (segun model card) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como vision-lenguaje y el tag de la libreria de Transformers es `qwen3_5`, lo que sitúa la arquitectura en la familia Qwen 3.5. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención, el número de tokens de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO. Tampoco se detalla el encoder visual ni la resolución de imagen soportada.

La innovación técnica documentada en este repositorio es de infraestructura, no de modelado: la adaptación multi-chip vía FlagOS. La pila incluye FlagScale (orquestación del ciclo de vida del modelo), FlagGems (biblioteca de operadores genéricos en Triton, neutral respecto al backend), FlagCX (comunicación distribuida), FlagTree (compilador unificado multi-backend compatible con el ecosistema Triton) y vllm-plugin-fl (integración con vLLM 0.20.2 en la imagen publicada). El objetivo declarado es "desarrollar una vez, ejecutar en cualquier sitio", eliminando la fragmentación entre stacks propietarios de cada fabricante de aceleradores.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Procesamiento de imagen y texto (modelo vision-lenguaje): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Razonamiento de sentido común y tareas de tipo puzzle lógico, evidenciado por la evaluación en muSR (murder mysteries).
- Razonamiento científico de nivel experto, evaluado con GPQA Diamond.
- Servicio compatible con la API OpenAI de chat completions (`/v1/chat/completions`), lo que habilita integración directa con clientes existentes.
- Integración documentada con AnythingLLM para interfaces de chat sobre documentos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue sobre aceleradores no NVIDIA: el caso de uso central de este repo. Un equipo con hardware Tsingmicro puede levantar el servicio con la imagen Docker preconfigurada y los pesos BF16, evitando portar manualmente kernels de atención o capas de normalización al backend propietario.
- Sustitución de stack CUDA en entornos con restricciones de suministro: organizaciones que no pueden adquirir GPU NVIDIA encuentran en la adaptación FlagOS una vía para ejecutar un modelo de 27 B con API compatible con OpenAI sobre Ascend, Kunlunxin, Hygon o MetaX.
- Asistente documental sobre AnythingLLM: la model card documenta explícitamente la integración, de modo que se puede montar un chat sobre corpus internos con el endpoint servido en el puerto 9003 y el cliente de escritorio de AnythingLLM.
- Análisis de documentos con componente visual: al ser un modelo vision-lenguaje, permite extraer información de capturas, diagramas o formularios escaneados dentro de un pipeline de digitalización.
- Razonamiento científico asistido: con resultados reportados de 90,4 en GPQA Diamond en el stack nativo NVIDIA, es adecuado para apoyo a investigación en dominios técnicos donde se requiere razonamiento de nivel posgrado.
- Evaluación comparativa de backends: FlagOS publica validaciones de consistencia entre el stack nativo y el adaptado, lo que convierte este repo en una pieza útil para equipos que necesitan medir la degradación de precisión al migrar de NVIDIA a otro acelerador.
- Prototipado en plataformas ARM de borde: la variante W4A8 mencionada en la model card habilita escenarios de inferencia en dispositivo con presupuesto de memoria reducido.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B-Nvidia-Origin | Qwen3.8-27B-Tsingmicro-FlagOS |
|---|---|---|
| musr_murder_mysteries | 76,8 | En evaluación |
| GPQA_Diamond | 90,4 | En evaluación |

Los valores corresponden al stack nativo sobre NVIDIA. La columna de Tsingmicro con FlagOS figura como "Evaluating" en la model card, por lo que no hay datos de rendimiento publicados para esta variante concreta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de throughput o latencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere del orden de 64-80 GB por instancia.
- La imagen Docker documentada usa `--shm-size=128g` y `--privileged` con acceso a `/sys`, `/dev` y `/lib/modules`, lo que indica acceso directo a los dispositivos del acelerador.
- El script de arranque se denomina `serve_27B_dp.sh`, sugiriendo despliegue con paralelismo de datos sobre varias instancias de chip.
- GPU recomendadas: no disponible de forma explícita; el destino de este repo es Tsingmicro. Para el modelo base, el stack de referencia es NVIDIA con soporte FP8, lo que reduce el requisito de memoria aproximadamente a la mitad respecto a BF16.
- Encaje en GPU de consumo: no disponible. Con 27,78 B de parámetros en BF16 no cabe en tarjetas de 24 GB; requeriría cuantización a 4 bits (no publicada en este repo) para acercarse a ese rango.
- Opciones de despliegue: vLLM 0.20.2 con vllm-plugin-fl dentro de la imagen FlagOS; el resto de runtimes (llama.cpp, Ollama, TGI) no están documentados para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B (esta ficha, FlagOS/Tsingmicro) | 27,78 B | no disponible | Apache 2.0 | Vision-lenguaje, adaptado a 11 familias de chips vía FlagOS |
| Qwen3.8-27B (stack nativo NVIDIA) | 27,78 B | no disponible | Apache 2.0 | Referencia de precisión; soporta FP8; GPQA Diamond 90,4 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la información disponible |

No se dispone de información sobre modelos comparables de otros fabricantes en el material proporcionado, por lo que no se puede establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e inglés; el rendimiento en castellano no está validado y probablemente sea inferior.
- No se documenta la longitud de contexto, lo que impide planificar cargas de trabajo con documentos largos sin una prueba previa.
- Los benchmarks de esta variante concreta están pendientes ("Evaluating"); no hay evidencia publicada de que la precisión se mantenga tras la adaptación a Tsingmicro.
- El modelo base es propenso a alucinaciones como cualquier LLM de su clase; no se documentan tasas de error ni mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de la imagen Docker y de los componentes FlagOS por separado.
- El despliegue requiere `--privileged` y montaje de `/sys` y `/dev`, lo que otorga al contenedor acceso amplio al host: riesgo de seguridad relevante en entornos multiusuario.
- El repositorio tiene 30 descargas y 0 likes, con lo que la validación por parte de la comunidad es prácticamente nula.
- La imagen Docker está alojada en `harbor.baai.ac.cn` con un tag largo y específico; la disponibilidad a largo plazo de ese registro no está garantizada.
- No se especifican requisitos de versión de driver ni de firmware del acelerador Tsingmicro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-tsingmicro-FlagOS
- AnythingLLM: https://anythingllm.com/
- Triton (dependencia de FlagGems): https://github.com/openai/triton
- Repositorio de FlagOS, FlagScale, FlagGems, FlagCX y FlagTree: no disponible en la información proporcionada
- Paper técnico del modelo Qwen3.8-27B: no disponible en la información proporcionada
- Demo o espacio de inferencia: no disponible en la información proporcionada
