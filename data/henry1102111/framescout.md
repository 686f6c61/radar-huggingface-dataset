# Henry1102111/FrameScout

## Resumen

FrameScout es un checkpoint de seleccion de fotogramas clave (keyframe selection) para comprension de video de larga duracion, construido sobre el backbone multimodal InternVL2.5-1B de OpenGVLab. Lo publica el usuario Henry1102111 en Hugging Face y corresponde al checkpoint preentrenado oficial del articulo "FrameScout: Scouting Query-Relevant Frames for Long Video Understanding", presentado en NeurIPS 2026.

El modelo no es un VLM generativo de proposito general, sino un selector especializado: dado un video largo y una consulta, puntua y selecciona los fotogramas mas relevantes para la consulta antes de pasar el subconjunto a un modelo de respuesta. Resuelve el cuello de botella de coste computacional y de ventana de contexto al procesar videos de larga duracion, reduciendo el numero de fotogramas que se envian al VLM.

Es relevante porque combina un backbone compacto (1B parametros) con mecanismos de eficiencia especificos para video (ventana deslizante en la KV cache, agregacion de sucesores y proyectores MLP), lo que permite desplegarlo en hardware modesto y usarlo como modulo previo en pipelines de video-LLM. La licencia es MIT y el repo ocupa 1,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone InternVL2.5-1B (transformer multimodal) con cabezales de seleccion de fotogramas: proyectores MLP (projection_dim=1024), KV cache de ventana deslizante (chunk_size=12) y agregacion de sucesores (beta=0.3) |
| Parametros totales | No disponible de forma explicita; el backbone base es de 1B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (repo de 1,9 GB); requiere custom_code del repositorio oficial. No se indica GGUF ni safetensors de forma explicita |

## Arquitectura y entrenamiento

FrameScout se construye como un fine-tune del modelo multimodal OpenGVLab/InternVL2_5-1B. Sobre ese backbone se anaden proyectores MLP de dimension 1024 que generan puntuaciones de relevancia por fotograma respecto a una consulta textual. Para manejar videos largos sin explotar la memoria, emplea una KV cache con ventana deslizante de tamano de chunk 12 y un mecanismo de agregacion de sucesores con coeficiente beta=0.3, que combina la informacion de fotogramas vecinos.

El checkpoint se presenta como el modelo preentrenado oficial del articulo FrameScout (NeurIPS 2026), orientado a la tarea de "scouting" de fotogramas relevantes para consultas en videos largos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Seleccion de fotogramas clave (keyframe selection) guiada por consulta en videos de larga duracion.
- Puntuacion de relevancia de fotogramas individuales frente a una consulta textual.
- Comprension multimodal de video (hereda las capacidades del backbone InternVL2.5-1B).
- Procesamiento eficiente de videos largos mediante KV cache de ventana deslizante y agregacion de sucesores.
- Integracion como modulo previo a un VLM de respuesta (pipeline de dos etapas: seleccion y luego respuesta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Busqueda de momentos relevantes en videos largos: dado un video de horas y una consulta (por ejemplo, "cuando aparece el presentador con la grafica"), FrameScout selecciona los fotogramas candidatos y reduce el coste de enviar todo el video a un VLM de respuesta.
- Resumen de reuniones y clases grabadas: se usa como primera etapa para localizar los tramos donde se discute un tema concreto antes de generar el resumen con un modelo mayor.
- Vigilancia y analisis de video en produccion: al ser un modelo de 1B con mecanismos de eficiencia, puede desplegarse en hardware modesto para filtrar fotogramas y priorizar los que requieren analisis detallado.
- Indexacion y recuperacion de video (video retrieval): genera puntuaciones de relevancia por fotograma que pueden almacenarse como indice para busquedas posteriores por consulta.
- Preprocesado en pipelines de video-LLM: se integra como etapa de seleccion antes de un VLM de mayor tamano, reduciendo el numero de tokens visuales y, por tanto, la latencia y el coste de inferencia.
- Analisis de contenido deportivo o de eventos: localizacion rapida de acciones o momentos clave en grabaciones extensas para su posterior descripcion o etiquetado.
- Investigacion en comprension de video: como baseline reproducible (licencia MIT, checkpoint publico) para experimentos de seleccion de fotogramas y evaluacion de metodos de scouting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un backbone de 1B parametros en precision completa (fp16/bf16) requiere del orden de 2-3 GB solo para pesos, mas memoria para la KV cache y los fotogramas procesados; el checkpoint en el repo ocupa 1,9 GB.
- GPU recomendadas: no disponibles. Por tamano del backbone, es plausible su ejecucion en GPUs consumer de gama media-alta (por ejemplo, RTX 3090/4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes, pero no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de 1B, aunque no se especifica.
- Opciones de despliegue: la model card indica explicitamente el uso del repositorio oficial de FrameScout en GitHub (descarga con huggingface-cli y variable de entorno FRAMESCOUT_CKPT). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrameScout (este) | Backbone 1B | No disponible | Seleccion de fotogramas clave en video | MIT | Hugging Face + GitHub oficial |
| InternVL2.5-1B (base) | 1B | No disponible en esta ficha | VLM multimodal generico | No disponible en esta ficha | Hugging Face (OpenGVLab) |
| Otros selectores de fotogramas para video-LLM | No disponible | No disponible | Seleccion de fotogramas | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el backbone InternVL2.5-1B, puede arrastrar los sesgos de su dataset de entrenamiento, no detallado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un selector de fotogramas, el riesgo principal es seleccionar fotogramas irrelevantes y degradar la respuesta del VLM posterior.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el mecanismo de ventana deslizante (chunk_size=12) implica que la seleccion se realiza por ventanas, lo que puede afectar a la coherencia global en videos muy largos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el backbone base (InternVL2.5-1B) tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: requiere el codigo personalizado del repositorio oficial (tag custom_code); no es un modelo autonomo de generacion de respuestas, sino una etapa de seleccion que debe combinarse con un VLM. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint de investigacion reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Henry1102111/FrameScout
- Repositorio GitHub oficial: https://github.com/Hubert-1102/FrameScout
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2_5-1B
