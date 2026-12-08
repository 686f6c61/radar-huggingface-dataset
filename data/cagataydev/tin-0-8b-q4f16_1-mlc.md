# cagataydev/tin-0.8b-q4f16_1-MLC

## Resumen

tin-0.8b-q4f16_1-MLC es la distribucion cuantizada del modelo de lenguaje tin-0.8b, preparada especificamente para ejecutarse en el navegador mediante WebLLM sobre WebGPU. El autor, cagataydev, publica los pesos en el formato estandar de MLC (q4f16_1, 4 bits con grupos de 32) para que el modelo pueda cargarse y ejecutarse integramente en una pestana del navegador sin necesidad de servidor, con un peso de texto de aproximadamente 437 MB y un repositorio de 0.9 GB.

El modelo base tin-0.8b es un transformer de aproximadamente 0.8 mil millones de parametros, segun se deduce de su denominacion y del tamano del repositorio. La model card indica que la arquitectura es la misma que la de Qwen3.5-0.8B, hasta el punto de que la libreria WebGPU precompilada utilizada es la de ese modelo, copiada al repositorio. Esto implica compatibilidad de arquitectura con la familia Qwen3.5 en su variante de 0.8B, aunque no se detallan mas especificaciones estructurales.

La relevancia de esta publicacion radica en dos factores. Primero, la calibracion personalizada de las escalas de cuantizacion: en lugar del criterio habitual de max|w|/7, el autor busco las escalas que minimizan el error ponderado por activaciones, calibrado sobre texto de entrenamiento de Tin. Segun la model card, esto recupera la calidad de la build MLX de 4 bits, mientras que la conversion estandar perdia aproximadamente la mitad de esa calidad en el conjunto de evaluacion "golden write set" de Tin. Segundo, el caracter practico del despliegue: inferencia local en navegador sin backend, orientada a entornos de agente ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, compatible con Qwen3.5-0.8B (la libreria WebGPU es la precompilada de ese modelo) |
| Parametros totales | 0.8 mil millones (aproximado, segun denominacion y tamano del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits, grupos de 32, escalas calibradas por error ponderado de activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (q4f16_1), libreria WebGPU en wasm (Qwen3.5-0.8B-q4f16_1_cs1k-webgpu.wasm) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura del modelo base tin-0.8b mas alla de indicar que comparte arquitectura con Qwen3.5-0.8B, lo que permite reutilizar la libreria WebGPU precompilada de ese modelo. Se trata, por tanto, de un transformer de aproximadamente 0.8 mil millones de parametros. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada se centra en el proceso de cuantizacion. El autor parte del formato estandar q4f16_1 de MLC (4 bits con grupos de 32), pero sustituye el criterio de escala max|w|/7 por una busqueda de escalas que minimiza el error ponderado por activaciones, calibrada sobre texto de entrenamiento de Tin. El resultado, medido sobre el "golden write set" de Tin, es que la build recupera la calidad de la version MLX de 4 bits, mientras que la conversion estandar perdia cerca de la mitad de esa calidad. Ademas, el modelo se entreno con el modo de razonamiento desactivado: los prompts terminan con etiquetas think vacias seguidas del turno de asistente.

## Capacidades

- Generacion de texto en el navegador mediante WebLLM y WebGPU, sin backend ni servidor.
- Ejecucion local en una pestana del navegador, con pesos de texto de aproximadamente 437 MB.
- Integracion en el playground de Tin: la directiva `agent A { model: "tin:0.8b" }` ejecuta este modelo.
- Modo de razonamiento desactivado por diseno (etiquetas think vacias en el prompt de entrenamiento).
- Capacidades de tool calling, agentes, matematicas o codigo: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles; la model card especifica que son pesos de texto unicamente.

## Casos de uso

- Asistentes embebidos en aplicaciones web: el modelo se carga con `CreateMLCEngine` de WebLLM y responde dentro de la pestana, lo que permite ofrecer ayuda contextual sin enviar datos a un servidor ni asumir costes de inferencia en la nube.
- Demos y prototipos de agentes ligeros: la integracion con el playground de Tin mediante la directiva de agente permite probar flujos de agente con un modelo de 0.8B que corre localmente en el navegador del evaluador.
- Procesamiento de texto privado en cliente: al ejecutarse integramente en el dispositivo, es adecuado para resumir o reformular texto sensible sin que salga del navegador del usuario.
- Educacion y experimentacion con LLM: su tamano reducido (437 MB de pesos de texto) y su licencia Apache 2.0 facilitan su uso en cursos y talleres donde no se dispone de GPU dedicada.
- Herramientas de escritura en aplicaciones web: el autor menciona un "golden write set" de Tin, lo que sugiere un enfoque en tareas de redaccion; el modelo puede integrarse como asistente de escritura en editores web.
- Despliegue en entornos con WebGPU pero sin infraestructura de servidor: portatiles y equipos de sobremesa con navegadores compatibles pueden ejecutar el modelo sin instalar runtime adicional mas alla de la libreria JavaScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica referencia cualitativa es la comparacion del autor sobre el "golden write set" de Tin: la cuantizacion con escalas calibradas recupera la calidad de la build MLX de 4 bits, mientras que la conversion estandar perdia aproximadamente la mitad de esa calidad.

## Requisitos de hardware

- VRAM estimada: los pesos de texto ocupan aproximadamente 437 MB en formato q4f16_1; el consumo real de memoria depende del contexto y del runtime WebGPU del navegador.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador; no se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; el modelo esta disenado para ejecutarse en una pestana.
- Opciones de despliegue: WebLLM (version 0.2.89 citada en la model card) sobre WebGPU; el repositorio incluye la libreria wasm `Qwen3.5-0.8B-q4f16_1_cs1k-webgpu.wasm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| tin-0.8b-q4f16_1-MLC | ~0.8B | no disponible | MLC q4f16_1 | Apache 2.0 | WebLLM / WebGPU en navegador |
| Qwen3.5-0.8B (referencia de arquitectura) | ~0.8B | no disponible | no disponible | no disponible | no disponible |
| Build MLX 4-bit de tin-0.8b (mencionada por el autor) | ~0.8B | no disponible | MLX 4-bit | Apache 2.0 (heredada) | Runtime MLX en Apple Silicon |

La comparativa se limita a las referencias citadas en la model card; no se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la observacion cualitativa sobre el "golden write set".

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad; con 0.8B de parametros es previsible una capacidad limitada en razonamiento complejo, pero no hay datos publicados que lo cuantifiquen.
- No se especifican los idiomas soportados ni la longitud de contexto; no debe asumirse un soporte multilingue amplio sin verificacion.
- El modelo se entreno con el modo de razonamiento desactivado (etiquetas think vacias), por lo que no cabe esperar cadenas de razonamiento explicitas.
- Solo incluye pesos de texto; no hay capacidades de vision ni audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tin-0.8b y la libreria WebGPU copiada de Qwen3.5-0.8B deberian verificarse por separado en cuanto a sus terminos.
- El despliegue depende de WebGPU: navegadores o equipos sin soporte no podran ejecutarlo.
- El repositorio tiene pocas descargas (45) y ningun "like", lo que indica una validacion comunitaria muy limitada; conviene tratarlo como experimental.
- La fecha de creacion indicada (2026-11-19) es posterior a la de esta ficha; debe verificarse la vigencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/tin-0.8b-q4f16_1-MLC
- Modelo base: https://huggingface.co/cagataydev/tin-0.8b
- Repositorio WebLLM: https://github.com/mlc-ai/web-llm
- Libreria JavaScript citada: https://esm.run/@mlc-ai/web-llm@0.2.89
