# alexever/Litho-Qwen4-H3

## Resumen

Litho-Qwen4-H3 es un conector de cuantizacion de 553.527.300 parametros desarrollado por el autor alexever (AC @ Pulseweave Lab) dentro de su linea Litho Apparatus. Su funcion no es generar video por si mismo, sino proyectar las representaciones de texto y vision de Qwen4 al espacio de condicionamiento del modelo de difusion MiniMax-H3, permitiendo alimentar el generador de video MiniMax-H3 con features de Qwen4 en lugar de su codificador nativo. El repositorio contiene unicamente el conector en BF16 (`connector.safetensors`, 1,1 GB); el resto de componentes (Qwen4 FP8, componentes de MiniMax-H3 en Diffusers y el adaptador de 8 pasos de LightX2V) se descarga por separado.

La version V4 del conector introduce cinco slots de apertura, una posicion por personaje de dialogo y un slot de cierre. Segun la model card, este diseno ataca el problema de silabas repetidas que aparecia al estirar el cuerpo del dialogo a traves de tokens de formato en versiones anteriores. El modelo esta pensado para investigacion y experimentacion con rutas de condicionamiento alternativas en pipelines text-to-video, no para produccion directa.

Es relevante por su enfoque poco habitual: publicado bajo una licencia comunitaria restringida (minimax-h3-community) con exclusion explicita de UE, Reino Unido, EE. UU. y Republica de Corea del Sur, y con la propia model card advirtiendo de que su checkpoint no debe usarse para ambiente sonoro o silencio controlado. Los 0 me gusta y 0 descargas en el momento de la consulta indican que es un experimento reciente y poco validado por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector de proyeccion de features (puente entre Qwen4 y MiniMax-H3); modulos learned interface |
| Parametros totales | 553.527.300 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (bucles de descarga de Qwen4 FP8 y adaptador LightX2V 8-step como componentes externos) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community (licencia comunitaria con exclusion territorial) |
| Formato de pesos | safetensors (connector.safetensors); componentes opcionales en Diffusers |
| Pipeline en Hugging Face | text-to-video |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

El conector es un modulo de interfaz aprendida que mapea las representaciones de Qwen4 (texto y vision) al espacio de condicionamiento de MiniMax-H3. La V4 separa explicitamente cinco slots de apertura, un slot por personaje de dialogo y un slot de cierre, en lugar de depender de tokens de formato que se expandian sobre el cuerpo del dialogo. Segun la model card, esto corrige las silabas repetidas observadas en versiones previas cuando el cuerpo del dialogo se estiraba por tokens de maquetacion.

El entrenamiento partio de un puente previo (warm-start) y utilizo el codificador nativo de MiniMax-H3 como profesor de features (feature teacher). El dataset consta de 7.609 ejemplos de entrenamiento y 400 de validacion. El registro de validacion en el paso 3.600 reporta una cosine de atencion de 0,9613 y una cosine del cuerpo de dialogo de referencia de 0,9463. La model card insiste en que estas son metricas de representacion y que no establecen sincronizacion labial, pronunciacion correcta ni paridad visual. Se dispone de la curva completa de metricas en `metrics.json`.

## Capacidades

- Proyeccion de embeddings de texto y vision de Qwen4 al espacio de condicionamiento de MiniMax-H3.
- Generacion text-to-video indirecta: junto con MiniMax-H3 y el adaptador LightX2V de 8 pasos, el pipeline produce video. La model card describe clips de 124 frames a 24 fps con decodificacion de video y audio, y una comparativa de 141 frames con imagen condicionada a 1280 x 704.
- Separacion de dialogo por personaje mediante slots dedicados (5 de apertura + 1 por personaje + 1 de cierre) para evitar silabas repetidas.
- Condicionamiento por imagen (imagen + texto) para shots con referencias visuales.
- Soporte de audio: los clips descritos incluyen audio decodificado, aunque la model card advierte que el audio no es controlable.
- No hay evidencia de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Generacion de video corto desde texto: el conector permite alimentar MiniMax-H3 con las features de Qwen4 en lugar de su codificador nativo, produciendo clips de 124 frames a 24 fps. Adecuado para pruebas controladas de pipelines text-to-video en un entorno de laboratorio.
- Condicionamiento de shots con imagen y prompt: con 141 frames y 1280 x 704 se compara contra el camino nativo Qwen3-VL; util para estudiar diferencias de semantica visual entre codificadores.
- Investigacion sobre representaciones cognitivas de encoders: el conector actua como sonda para medir si las features de Qwen4 conservan semantica de dialogo y vision al proyectarlas a otro espacio de condicionamiento.
- Experimentos de dialogo multi-personaje en video: los slots de personaje permiten asignar un embedding por personaje, util para prototipos de escenas conversacionales con dos o mas actores.
- Validacion de estrategias de maquetacion de tokens: la V4 es un estudio directo sobre el fallo de silabas repetidas al estirar tokens de formato; sirve para comparar tecnicas de separacion de slots.
- Reproducibilidad de recetas de entrenamiento: la recipe publica (7.609 ejemplos, warm-start, feature teacher) es util para equipos que quieran replicar la metodologia de bridge entre encoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible. La model card solo aporta metricas de representacion del propio conector en el conjunto de validacion:

| Metrica | Valor (paso 3.600) |
|---|---|
| Cosine de atencion | 0,9613 |
| Cosine del cuerpo de dialogo de referencia | 0,9463 |
| Ejemplos de entrenamiento | 7.609 |
| Ejemplos de validacion | 400 |

La propia model card aclara que estas metricas no miden sincronizacion labial, pronunciacion ni paridad visual.

## Requisitos de hardware

- VRAM del conector: aproximadamente 1,1 GB en BF16 solo para `connector.safetensors`. A esto se suman Qwen4 en FP8, los componentes de MiniMax-H3 en Diffusers y el adaptador LightX2V de 8 pasos, cuyos requisitos no estan detallados en la informacion disponible.
- No se indica una GPU recomendada por el autor.
- Al tratarse de un pipeline de video (124-141 frames a 1280 x 704 con 8 pasos de muestreo), es previsible que no quepa en GPU de consumo; no hay datos oficiales para confirmarlo.
- Opciones de despliegue: el proyecto usa una CLI propia (`python -m apparatus.render_h3`) y un loader que descarga componentes por separado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se describen en la informacion otros conectores o puentes comparables en rendimiento, ni se publican datos de VBench que permitan una comparativa con modelos de video contemporaneos.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las metricas reportadas son solo de representacion; no garantizan lip sync, pronunciacion ni paridad visual.
- Revision de dos shots archivados: en un clip de dialogo de 141 frames el conector situa el reloj frente a la cara y el cambio de mirada no se aprecia; ninguno de los dos clips muestra claramente la llave pequena. En los clips de pelea de 124 frames el entorno (callejon lluvioso) y los dos actores se mantienen, pero el blocking difiere y no se ven todos los beats solicitados.
- El autor declara que esos dos shots no permiten estimar la tasa de exito para prompts nuevos.
- Audio no fiable: con el seed 4200 y 124 frames a 24 fps ambos clips decodificaron con video y audio, pero un prompt sin voz produjo habla no deseada y un prompt que excluia voces y musica produjo tonos tipo piano. No debe confiarse en este checkpoint para ambiente sonoro o silencio controlado.
- Un ejemplo anterior de 41 frames fallo el chequeo de duracion upstream antes del render.
- Licencia restringida: la licencia minimax-h3-community excluye UE, Reino Unido, EE. UU. y Republica de Corea del Sur del estandar. Los modelos upstream (MiniMax-H3, Qwen4, LightX2V) tienen condiciones propias que deben respetarse.
- El conector modifica la ruta de condicionamiento; no es un modelo autonomo y depende de un loader especifico.
- No hay datos sobre sesgos, soporte multilingue, alucinacion ni estabilidad en produccion.
- Los 0 me gusta y 0 descargas en el momento de la consulta indican ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexever/Litho-Qwen4-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repositorio GitHub del proyecto: https://github.com/ac1982/Apparatus
- Receta de entrenamiento H3: https://github.com/ac1982/Apparatus/tree/main/training/h3
- Coleccion Litho Apparatus: https://huggingface.co/collections/alexever/litho-apparatus-6b31b0bad558bc54c065b72d
- Variante Litho-Qwen4-Wan: https://huggingface.co/alexever/Litho-Qwen4-Wan
- Variante Litho-Qwen4-Drama: https://huggingface.co/alexever/Litho-Qwen4-Drama
- Curva de metricas: https://huggingface.co/alexever/Litho-Qwen4-H3/blob/main/metrics.json
- Pesos del conector: https://huggingface.co/alexever/Litho-Qwen4-H3/resolve/main/connector.safetensors
