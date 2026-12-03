# Duckets/Tess-4.5-26B-A3B-MLX-4bit

## Resumen

Tess-4.5-26B-A3B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Tess-4.5-26B-A3B, creado por Migel Tissera (Continuity Research) como fine-tune de Inkling-2-Mini de Thinking Machines. Esta version concreta la publica el usuario Duckets para su ejecucion en Apple Silicon mediante MLX y LM Studio. El modelo resuelve el problema de desplegar un modelo multimodal de 26.400 millones de parametros en hardware de consumo con memoria unificada, manteniendo vision y contexto largo.

La arquitectura subyacente es `inkling2_loop`, un diseno Mixture of Experts con 26.388.641.280 parametros totales y aproximadamente 3.400 millones activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Incorpora vision (pipeline image-text-to-text) y una ventana de contexto declarada de 1.010.000 tokens. La cuantizacion NVFP4 con grupo de 16 alcanza 5,236 bits por peso efectivos y ocupa unos 16 GiB en disco (17,3 GB de repositorio).

Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal de contexto millonario en equipos Apple Silicon de gama alta, con velocidades verificadas de aproximadamente 42 tok/s en LM Studio y aproximadamente 110 tok/s en el motor Splash con decodificacion especulativa. La licencia Apache-2.0 facilita su uso comercial sin las restricciones habituales de otros modelos de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (Mixture of Experts con vision) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | aproximadamente 3.400 millones |
| Longitud de contexto | 1.010.000 tokens |
| Tipos de cuantizacion | 4 bits NVFP4, group size 16 (5,236 bits por peso efectivos) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea la arquitectura propietaria `inkling2_loop`, un transformer con mezcla de expertos que activa aproximadamente 3.400 millones de parametros de los 26.400 millones totales en cada paso de inferencia. Esta configuracion permite un rendimiento cercano a modelos densos de mayor tamano con un coste computacional mucho menor. El modelo incorpora un codificador de vision que habilita la entrada de imagenes junto con texto, con pipeline image-text-to-text.

Tess-4.5-26B-A3B es un fine-tune de Inkling-2-Mini realizado por Continuity Research. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a MLX 4 bits se realizo con `mlx_vlm convert` (mlx-vlm 0.8.1) partiendo del checkpoint BF16, generando un layout compatible con el motor MLX de LM Studio. El modelo admite decodificacion especulativa mediante un draft DFlash2 emparejado automaticamente en el motor Splash, lo que multiplica el throughput.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.010.000 tokens.
- Razonamiento matematico basico verificado (multiplicacion 17 × 23 = 391, raiz cuadrada de 169 = 13).
- Vision: identificacion y descripcion de imagenes en tareas image-text-to-text (verificado con imagenes de color solido).
- Modo de razonamiento extendido (thinking) adecuado para sesiones largas de agente, con aviso del autor sobre riesgo de bucles de repeticion si no se ajusta el muestreo.
- Capacidad de ejecucion en LM Studio y en el motor Splash con contexto completo.
- Soporte de decodificacion especulativa mediante draft DFlash2 en Splash.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistencia conversacional local en Apple Silicon: el modelo puede gestionar dialogos multi-turno en LM Studio con 42 tok/s de decodificacion, adecuado para uso interactivo en un M5 Max de 128 GB sin depender de la nube.
- Analisis de imagenes con contexto textual largo: al combinar vision y 1.010.000 tokens de contexto, permite procesar documentos escaneados o capturas junto con instrucciones extensas en una sola pasada.
- Razonamiento de agente de larga duracion: con temperatura 0.6, top_p 0.95, repeat penalty 1.2 y top_k 100, el autor lo emplea en produccion para tareas de agente con cadenas de razonamiento prolongadas.
- Procesamiento de repositorios o corpus extensos: la ventana de contexto millonaria permite ingerir grandes volumenes de texto en una unica solicitud, util para resumenes o extraccion de informacion.
- Prototipado de aplicaciones multimodales sin GPU dedicada: al ejecutarse en MLX sobre memoria unificada, sirve para desarrollar y validar pipelines image-text-to-text en un portatil de gama alta.
- Investigacion sobre cuantizacion y decodificacion especulativa: la comparativa entre LM Studio (42 tok/s) y Splash con DFlash2 (110 tok/s) ofrece un caso practico para medir el impacto del draft especulativo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite integrarlo en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento documentados son comprobaciones funcionales y velocidades de inferencia:

| Prueba | Resultado | Entorno |
|---|---|---|
| Multiplicacion 17 × 23 | 391 (correcto) | LM Studio y Splash |
| Raiz cuadrada de 169 | 13 (correcto) | LM Studio y Splash |
| Identificacion de imagen de color solido | correcta | LM Studio y Splash |
| Velocidad de decodificacion | aproximadamente 42 tok/s | LM Studio (MLX), M5 Max 128 GB |
| Velocidad de decodificacion | aproximadamente 110 tok/s | Splash 1.7.3 con DFlash2, M5 Max 128 GB |
| Contexto servido | 1.010.000 tokens | Splash 1.7.3 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 16 GiB para los pesos cuantizados a 4 bits, mas overhead de contexto; se recomienda al menos 24-32 GB de memoria unificada para uso comodo y 64-128 GB para aprovechar el contexto completo.
- Hardware verificado: Apple M5 Max con 128 GB de memoria unificada.
- GPU dedicadas: no se documenta compatibilidad con CUDA; el formato MLX esta orientado a Apple Silicon. No disponible para A100, H100 o RTX 4090 en este repositorio.
- Cabe en equipos Apple Silicon de gama alta con memoria unificada suficiente; no en GPUs de consumo con 8-16 GB de VRAM por la incompatibilidad de formato.
- Opciones de despliegue: LM Studio (motor MLX), mlx-lm, mlx-vlm y motor Splash 1.3.1 o superior. Existe una build especifica en Duckets/Tess-4.5-26B-A3B-Splash.
- Latencia y throughput: aproximadamente 42 tok/s en LM Studio y aproximadamente 110 tok/s en Splash con decodificacion especulativa DFlash2, medidos en M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-MLX-4bit (este) | 26,4B totales / 3,4B activos | 1.010.000 | Si | Apache-2.0 | MLX 4 bits |
| migtissera/Tess-4.5-26B-A3B | 26,4B totales / 3,4B activos | 1.010.000 | Si | Apache-2.0 | BF16 safetensors |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Si | no disponible | no disponible |
| lmstudio-community/Inkling-2-Mini-MLX-4bit | no disponible | no disponible | no disponible | no disponible | MLX 4 bits |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de bucles de repeticion en sesiones largas de razonamiento si se usa muestreo greedy o sin ajustar; el autor recomienda temperatura 0.6, top_p 0.95, repeat penalty 1.2 y top_k 100.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas a herramientas.
- Formato MLX exclusivo para Apple Silicon; no es desplegable en GPUs NVIDIA o AMD con las herramientas habituales (vLLM, TGI, llama.cpp).
- La cuantizacion a 4 bits puede degradar la precision en tareas sensibles respecto al checkpoint BF16 original.
- El contexto de 1.010.000 tokens solo se ha verificado en el motor Splash; en LM Studio el limite practico dependera de la memoria disponible.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo fuente; conviene verificar los terminos del modelo base Inkling-2-Mini por si impusieran condiciones adicionales.
- Repositorio con pocas descargas (76) y ningun like en el momento de la consulta; no es una distribucion oficial del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-MLX-4bit
- Modelo fuente: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para motor Splash: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Splash
- Layout MLX de referencia: https://huggingface.co/lmstudio-community/Inkling-2-Mini-MLX-4bit
