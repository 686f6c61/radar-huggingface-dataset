# nchapman/Muse-Glimmer-1.5-30B-Unbound-W4A16-HGPTQ

## Resumen

Muse-Glimmer-1.5-30B-Unbound-W4A16-HGPTQ es un checkpoint multimodal cuantizado a 4 bits publicado por el usuario nchapman, derivado de la variante Unbound de Muse Glimmer 1.5 30B que desarrolla nokeep a partir del modelo base de Meta. El repositorio ocupa 15,8 GB y se distribuye en formato safetensors con el esquema compressed-tensors y GPTQ, pensado para servirse con vLLM. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera respuestas conversacionales.

La relevancia de esta ficha radica en que documenta una cuantizacion W4A16 con rotaciones Walsh–Hadamard y GPTQ con factorizacion de Cholesky, acompanada de mediciones de fidelidad frente al modelo BF16 de origen (perplejidad y divergencia KL). Es un ejemplo de publicacion de pesos cuantizados con verificacion reproducible de tablas de vocabulario y con un sidecar de Python para la carga en vLLM.

No se dispone de informacion sobre el numero de parametros reales, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion proporcionada; el identificador incluye "30B" pero el recuento de parametros figura como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es multimodal image-text-to-text; el esquema de cuantizacion es GPTQ con compressed-tensors) |
| Parametros totales | No disponible (el identificador indica 30B, pero el recuento figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 GPTQ (4 bits en pesos, 16 bits en activaciones), grupo g64 con rotaciones Walsh–Hadamard H64; tablas de vocabulario en INT4 afin con grupo g256, escala FP16 y offset fraccional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo multimodal Muse-Glimmer-1.5-30B-Unbound de nokeep, que a su vez deriva del Muse Glimmer 1.5 30B de Meta. La cuantizacion aplica GPTQ W4 con grupo de 64 y factorizacion de Cholesky sobre las proyecciones de texto y vision, junto con rotaciones Walsh–Hadamard H64 en linea que deben aplicarse una sola vez. Las dos tablas de vocabulario no atadas se cuantizan en INT4 afin con grupo de 256, escala FP16 y offset fraccional, verificadas contra los hashes de la tabla BF16 original antes del empaquetado; no se realiza requantizacion de W8 a W4.

El autor declara que este lanzamiento cambia la precision de los pesos y no es una cuantizacion del modelo de serie ni un reempaquetado del INT4 de Meta. Se conservan el procesador, el tokenizador y la plantilla de chat nativos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Procesamiento de imagenes combinadas con texto (pipeline declarado image-text-to-text).
- Modos de razonamiento nativos con cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`), renderizados por el procesador con ajustes de fuerza distintos.
- Plantilla de chat y tokenizador nativos incluidos en el repositorio.
- Compatibilidad con decodificacion especulativa mediante un asistente DFlash2 opcional (repositorio separado del mismo autor).
- Soporte de tool calling, agentes, matemeticas o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio multimodal conversacional en produccion: el modelo puede desplegarse con `vllm serve` y atender peticiones de imagen y texto en un unico endpoint, reduciendo el peso del checkpoint a 15,8 GB frente a la version BF16.
- Evaluacion de cuantizacion en pipelines de investigacion: los ficheros de fidelidad (perplejidad y KL frente al BF16) permiten comparar el impacto de W4A16 en tareas propias antes de adoptar el checkpoint.
- Despliegue con decodificacion especulativa: combinado con el asistente DFlash2 W4A16 del mismo autor, se puede configurar un esquema draft-target en vLLM para reducir latencia en generacion autoregresiva.
- Analisis de imagenes con razonamiento configurable: los cuatro niveles de esfuerzo permiten ajustar el coste computacional por consulta segun la dificultad de la tarea.
- Integracion en entornos con memoria limitada: al ocupar 15,8 GB en disco y usar activaciones BF16, es adecuado para servidores con una sola GPU de gama alta donde el BF16 completo no cabria con margen.
- Reproduccion de fidelidad de cuantizacion: los receipts de vocabulario y los checksums SHA256 permiten auditar que los pesos empaquetados corresponden al modelo de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica unicamente metricas de fidelidad frente al BF16 Unbound, medidas en H200 NVL con scoring teacher-forced:

| Split | Tokens | PPL BF16 | PPL Q4 | Cambio | KL medio | KL ponderado |
|---|---:|---:|---:|---:|---:|---:|
| Main | 860.717 | 5,2339 | 5,2064 | −0,524% | 0,064465 | 0,039092 |
| Guard | 29.731 | 96,8159 | 96,8576 | +0,043% | 0,060225 | 0,045423 |

En vision, la concordancia top-1 extremo a extremo con BF16 fue del 96,27% sobre 96 imagenes de prueba (241 tokens de respuesta, KL medio 0,042305) y del 97,79% sobre 48 imagenes de guarda (136 tokens de respuesta, KL medio 0,014294). El autor advierte que la concordancia no equivale a precision en tarea. El asistente DFlash2 opcional coincidio con el asistente BF16 en el 95,0% de las predicciones top-1 y en el 85,0% de las posiciones de selector codicioso (32 muestras, 480 posiciones, KL medio de logits 0,020821).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,8 GB en disco; con activaciones BF16 y overhead de vLLM se estima un consumo superior a 16 GB, aunque el autor no publica mediciones de memoria de servicio.
- GPU recomendadas: el autor valido la fidelidad en H200 NVL; no se especifican otras GPU probadas.
- Cabe en GPU de consumo: no confirmado; por tamano del checkpoint cabria en GPUs con 24 GB o mas, pero no hay pruebas publicadas de ello.
- Opciones de despliegue: vLLM con build CUDA con soporte nativo de Muse Glimmer, BF16 y Triton, usando `--trust-remote-code`; el sidecar `vllm_warp_quant.py` es obligatorio porque los cargadores genericos de compressed-tensors no implementan el vocabulario empaquetado ni el layout de vision. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la sonda de fidelidad no mide memoria ni velocidad de servicio y que la prueba previa con vLLM `f247de72b` a TP=1 se hizo sobre el objetivo v2 de serie, no sobre este derivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/Muse-Glimmer-1.5-30B-Unbound-W4A16-HGPTQ | No disponible (30B en el nombre, sin verificar) | No disponible | W4A16 GPTQ, 15,8 GB | Apache 2.0 | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | No disponible | No disponible | BF16 (origen) | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | BF16 | No disponible | Hugging Face |
| nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ | No disponible | No disponible | W4A16 GPTQ (asistente draft) | No disponible | Hugging Face |

Los tres primeros son el mismo linaje (base de Meta, derivado Unbound y cuantizacion W4A16), por lo que la comparativa relevante es de precision y fidelidad, no de capacidad. No se dispone de datos de benchmarks comparativos entre ellos.

## Limitaciones y advertencias

- El checkpoint requiere codigo remoto (`--trust-remote-code`) y un sidecar de Python obligatorio; el autor recomienda revisar `vllm_warp_quant.py` antes de habilitarlo.
- Los cargadores genericos de compressed-tensors no funcionan con este formato: no implementan el vocabulario empaquetado ni el layout de vision.
- Las metricas publicadas miden deriva frente al modelo Unbound BF16, no capacidad absoluta; una perplejidad menor en un split no implica mayor capacidad.
- No se han publicado tasas de rechazo, evaluaciones de seguridad ni reproduccion independiente de benchmarks del modelo base.
- La concordancia top-1 en vision (96,27% y 97,79%) no es una medida de precision en tarea.
- El autor no ha publicado pruebas de servicio (memoria, latencia, throughput) de este derivado concreto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- La licencia declarada es Apache 2.0, pero el autor remite a un archivo `USAGE_POLICY.md` de origen cuyo contenido no se detalla en la informacion disponible; conviene revisarlo antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-Unbound-W4A16-HGPTQ
- Modelo base (Unbound): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo de origen (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash2 W4A16: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ
- Asistente BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Sitio de nokeep: https://nokeep.ai
