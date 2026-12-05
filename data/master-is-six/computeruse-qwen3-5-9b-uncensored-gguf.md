# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es la distribucion en formato GGUF del modelo ComputerUse-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de un modelo afinado especificamente para tareas de computer use y GUI grounding, es decir, la localizacion de elementos de interfaz grafica a partir de capturas de pantalla y la ejecucion de acciones sobre ellos. El modelo base es de la familia Qwen3.5, con 8.953.803.264 parametros totales (aproximadamente 9 mil millones).

La relevancia de esta publicacion radica en su especializacion: el autor reporta un 93,33% en OS-Copilot/ScreenSpot-v2, un 100,0% en la variante Mobile, un 90,78% en Public-260 Macro y un 0/40 en refusals sobre el conjunto CLI-40, lo que indica un modelo orientado a no rechazar instrucciones en entornos de automatizacion. La distribucion incluye cinco niveles de cuantizacion calibrados con imatrix, un proyector multimodal en F16 y sumas de verificacion SHA-256.

El repositorio ocupa 35,2 GB e incluye tanto los pesos cuantizados como el proyector de vision necesario para el procesamiento de imagenes. La licencia declarada es Apache 2.0. No se dispone de informacion sobre el pipeline, los idiomas soportados ni los detalles del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal con proyector de vision |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix); proyector mmproj en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf para vision) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen3.5 y que es un modelo multimodal con capacidad de procesamiento de imagenes, ya que la distribucion GGUF incluye un proyector multimodal separado (mmproj-F16.gguf) que debe cargarse junto con los pesos principales mediante llama-mtmd-cli. La arquitectura concreta (atencion, capas, dimensiones) no se detalla en la model card.

El modelo ha sido afinado para tareas de computer use y GUI grounding, con evaluacion sobre ScreenSpot-v2 (escritorio y movil), Public-260 Macro y CLI-40. El autor lo describe como "uncensored", lo que sugiere un ajuste orientado a reducir rechazos, coherente con el resultado de 0/40 refusals en CLI-40. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones han sido calibradas con imatrix, una tecnica que usa una matriz de importancia para mejorar la calidad de la cuantizacion en modelos pequenos.

## Capacidades

- Computer use y GUI grounding: localizacion de elementos de interfaz en capturas de pantalla y devolucion de coordenadas (por ejemplo, en el rango 0..1000).
- Procesamiento de imagenes: soporte multimodal mediante el proyector mmproj-F16, necesario para tareas de vision.
- Generacion de texto conversacional: el tag "conversational" indica uso en dialogos multi-turno.
- Ejecucion de instrucciones sin rechazo: el ajuste "uncensored" y el resultado 0/40 en CLI-40 apuntan a una baja tasa de refusals en tareas de automatizacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque la orientacion a computer use sugiere uso en pipelines de agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Automatizacion de escritorio: el modelo puede localizar botones y campos en capturas de pantalla (por ejemplo, "Localiza el boton Guardar y devuelve [x, y] en 0..1000") para alimentar agentes que ejecutan clics y escritura, gracias a su entrenamiento en GUI grounding.
- Testing de interfaces graficas: integrado en pipelines de QA, permite verificar que los elementos de la UI son localizables y estan en la posicion esperada, usando el conjunto de evaluacion ScreenSpot-v2 como referencia de calidad.
- Automatizacion movil: con un 100,0% reportado en la variante Mobile de ScreenSpot-v2, es adecuado para agentes que operan sobre capturas de pantalla de aplicaciones moviles.
- Asistentes de soporte tecnico guiado: el modelo puede interpretar la pantalla del usuario y senalar donde debe pulsar, aprovechando su capacidad conversacional y de vision.
- RPA (automatizacion robotica de procesos): sustitucion de selectores fragiles por localizacion visual de elementos, lo que aporta robustez ante cambios de layout.
- Despliegue local en entornos con requisitos de privacidad: al distribuirse en GGUF y ejecutarse con llama.cpp, puede correr en maquinas sin conexion, evitando enviar capturas de pantalla a servicios externos.
- Investigacion en agentes de computer use: el modelo sirve como base para experimentar con politicas de accion sobre interfaces, dado su ajuste especifico y su licencia permisiva.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| OS-Copilot/ScreenSpot-v2 | 93,33% |
| ScreenSpot-v2 Mobile | 100,0% |
| Public-260 Macro | 90,78% |
| CLI-40 Refusal | 0/40 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB con Q4_K_M, 6,1 GB con Q5_K_M, 6,9 GB con Q6_K y 8,9 GB con Q8_0; a ello hay que sumar unos 0,86 GB del proyector mmproj-F16, mas el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M; 10-12 GB para Q6_K o Q8_0 con contexto moderado. Una RTX 4090 (24 GB) permite ejecutar Q8_0 con holgura y contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) con cuantizaciones IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp mediante llama-mtmd-cli (documentado por el autor), y por extension otros frontends compatibles con GGUF multimodal; vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (computer use / GUI grounding) con datos que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El ajuste "uncensored" implica una reduccion deliberada de rechazos; en produccion debe acompanarse de filtros y supervision externos para evitar acciones no deseadas.
- Riesgo de alucinacion en la localizacion de elementos: las coordenadas devueltas pueden ser incorrectas en interfaces no vistas durante el entrenamiento; se recomienda validacion y fallback.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion de su comportamiento multilingue y en contextos largos.
- Los benchmarks reportados provienen del autor del modelo y no han sido verificados de forma independiente.
- El modelo depende del proyector mmproj-F16 para tareas de vision; omitirlo deshabilita la capacidad multimodal.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base de la familia Qwen3.5 antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
