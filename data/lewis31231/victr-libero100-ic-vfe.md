# Lewis31231/victr-libero100-ic-vfe

## Resumen

VICTR LIBERO-100 es un checkpoint de estimador de funcion de valor en contexto (in-context value function estimator, VFE) para el benchmark de manipulacion robotica LIBERO-100, desarrollado por el autor Lewis31231 en el marco del proyecto VICTR (Value-Informed In-Context Learning for Vision-Language-Action Models). No se trata de un modelo de lenguaje generativo al uso, sino de un componente auxiliar que asigna valores por demostracion (de -1 a 0) y que se utiliza junto a una politica VICTR para guiar la seleccion de contexto en tareas de manipulacion. El checkpoint corresponde a la Tabla III del articulo asociado (arXiv:2611.08698) y es especificamente la variante LIBERO-100, distinta de los checkpoints de robot real.

Tecnicamente el modelo combina un codificador visual congelado (`google/gemma-3-4b-pt`) con un decodificador entrenable (`google/gemma-3-270m`), ademas de adaptadores, un codificador propioceptivo y una cabeza de valor. Procesa dos vistas (agentview y eye-in-hand) y un estado conjunto de 9 dimensiones, con 104 slots de contexto anclados al final extraidos de una ventana de 520 fotogramas con paso 5. El repositorio ocupa 2,9 GB y se publica principalmente como material de reproduccion, con verificacion de integridad mediante SHA256.

Su relevancia es acotada: es un artefacto de investigacion para reproducir resultados concretos, no un modelo listo para produccion. La model card remite al repositorio de GitHub para el codigo, las instrucciones de evaluacion y el paquete de reproduccion `libero100/`, e indica que el release portable cuenta con cobertura de regresion en CPU pero sin una nueva ejecucion completa en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador visual congelado (Gemma-3-4B-PT), decodificador Gemma-3-270M, adaptadores, codificador propioceptivo y cabeza de valor |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 104 slots de contexto (anclados al final) extraidos de una ventana fuente de 520 fotogramas con paso 5 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoint PyTorch, `checkpoint_step_30000.pt`); metadatos de integridad en `FILES.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un estimador de valor en contexto construido sobre un esquema encoder-decoder asimetrico: el codificador visual `google/gemma-3-4b-pt` permanece congelado, mientras que el decodificador `google/gemma-3-270m`, los adaptadores, el codificador propioceptivo y la cabeza de valor se entrenan sin LoRA. La entrada combina dos vistas de camara (`agentview_rgb` y `eye_in_hand_rgb`) con un estado conjunto de pinza y articulaciones de 9 dimensiones. El contexto se compone de 104 slots anclados al final, muestreados de una ventana de 520 fotogramas con stride 5.

El entrenamiento usa valores lineales por demostracion en el rango de -1 a 0, con una perdida de entropia cruzada sobre 201 bins. Se optimiza con AdamW, tamano de batch global 160, tasa de aprendizaje 1e-5, weight decay 1e-4 y 30.000 pasos, hasta el checkpoint `checkpoint_step_30000.pt`. El experimento de origen se identifica como `vfe_context_gemma270m_dualres_blockcausal_bs160_2gpu_lr1e5_newgt_step10000`, ejecutado en 2 GPU. Se emplea el mismo split de tareas 70/30 con semilla 123 y el mismo reparto de 40 consultas y 10 demostraciones de contexto que la politica. El `.pt` original se preserva byte a byte, incluida la configuracion del modelo y los metadatos de entrenamiento.

## Capacidades

- Estimacion de funcion de valor en contexto para demostraciones de manipulacion robotica: asigna un valor escalar entre -1 y 0 a cada demostracion.
- Procesamiento multimodal de dos vistas de camara (`agentview_rgb`, `eye_in_hand_rgb`) junto con estado propioceptivo de 9 dimensiones (articulaciones y pinza).
- Seleccion y ponderacion de contexto para politicas Vision-Language-Action (VLA) en el marco VICTR.
- Integracion con el benchmark LIBERO-100 mediante el paquete de reproduccion `libero100/`.
- Verificacion de integridad de pesos mediante SHA256 y ficheros de metadatos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes genericos, vision general ni audio.

## Casos de uso

- Reproduccion de la Tabla III del articulo VICTR: cargar el checkpoint con las revisiones fijadas y ejecutar los launchers de evaluacion de `libero100/` para replicar las tasas de exito publicadas.
- Investigacion en aprendizaje en contexto para VLA: usar el VFE como modulo de valoracion de demostraciones en experimentos propios sobre LIBERO-100.
- Seleccion de contexto en politicas de manipulacion: emplear los valores por demostracion para priorizar que ejemplos de contexto alimentan a la politica VICTR en cada consulta.
- Estudio de funciones de valor congeladas frente a entrenables: analizar el efecto de congelar el codificador visual Gemma-3-4B-PT mientras se entrena el decodificador de 270M.
- Desarrollo de pipelines de evaluacion robotica: integrar el checkpoint en entornos separados de VFE, OpenPI y cliente LIBERO siguiendo la guia de reproduccion.
- Verificacion de artefactos de investigacion: usar `FILES.json` y `SHA256SUMS` para auditar la integridad de los pesos en entornos de laboratorio.
- Base para extensiones a robot real: servir de punto de partida conceptual, teniendo en cuenta que los checkpoints de robot real son artefactos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las tasas de exito publicadas corresponden a los resultados del experimento original guardado, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El codificador visual congelado es Gemma-3-4B-PT y el decodificador es Gemma-3-270M, pero no se publican requisitos de memoria.
- GPU recomendadas: no disponible. El entrenamiento se ejecuto en 2 GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante el runtime portable del repositorio VICTR y los entornos separados de VFE, OpenPI y cliente LIBERO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (estimadores de valor en contexto para VLA sobre LIBERO-100) ni datos de rendimiento que permitan una comparacion.

## Limitaciones y advertencias

- Es un checkpoint de investigacion para LIBERO-100, no un modelo de proposito general ni un modelo de lenguaje.
- No se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- Los idiomas soportados no estan documentados.
- No hay una nueva ejecucion completa en GPU del release portable: solo existe cobertura de regresion en CPU, por lo que los resultados pueden no reproducirse exactamente.
- El checkpoint esta acoplado a un split concreto (semilla 123, 70/30 de tareas, 40 consultas y 10 demostraciones de contexto) y a un experimento de origen especifico.
- Requiere instalacion de entornos separados (VFE, OpenPI, cliente LIBERO) y descarga de demostraciones oficiales de LIBERO y construccion de corpus de recuperacion.
- Riesgo de sobreajuste al benchmark y de generalizacion limitada fuera de las tareas de LIBERO-100.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de dominio; al ser un estimador de valor, los errores se manifiestan como valoraciones erroneas de demostraciones, no como texto generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-ic-vfe
- Articulo: https://arxiv.org/abs/2611.08698
- Repositorio GitHub (commit de referencia): https://github.com/ai4ce/VICTR/blob/b450303f01945fa04ad0fa06777e62a9d3dff147/libero100/README.md
- Repositorio GitHub (rama de reproduccion): https://github.com/ai4ce/VICTR.git
