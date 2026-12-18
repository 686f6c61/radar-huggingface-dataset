# Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated es una edicion no oficial del checkpoint DeepSeek-V4.1-Flash-1214 realizada por el usuario independiente Kujirachan. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de DeepSeek con capacidades de vision (pipeline image-text-to-text) y pesos almacenados en FP4/FP8. La edicion aplica la tecnica CHiPS (Causal Head-isolated Projection Steering) para reducir los rechazos del modelo, modificando un subconjunto muy pequeno de tensores sin entrenamiento adicional.

El checkpoint se distribuye como un preview experimental (receta v8) y el propio autor lo desaconseja explicitamente para uso real: de 10 peticiones de prueba, ninguna fue un rechazo explicito, pero solo 4 produjeron respuestas sustantivas. El repo ocupa 577 GB y el checkpoint completo suma 510,30 GB repartidos en 48 shards de safetensors. La licencia declarada es MIT.

Su relevancia es fundamentalmente metodologica: documenta de forma transparente que tensores cambian (2.322 de 96.085), donde (9 objetivos en 7 capas) y con que efecto medido, lo que sirve como referencia para investigacion sobre steering de comportamiento, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de vision y capas de prediccion multi-token (multi-token prediction) |
| Parametros totales | no disponible (el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 y FP8 en el checkpoint original; cuantizaciones GGUF disponibles en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510.296.712.944 bytes) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con expertos enrutados y un experto compartido: la tabla de cambios del autor indica que cada capa MLP editada contiene 384 expertos enrutados mas un experto compartido, lo que da 385 matrices de salida por capa. Tambien incluye un encoder de vision, tablas Engram, routers y capas de prediccion multi-token, todos ellos intactos respecto al modelo base.

La edicion se aplica mediante CHiPS (Causal Head-isolated Projection Steering), una tecnica que mide el efecto de componentes individuales sobre un comportamiento y ajusta la proyeccion de la salida de cada componente a lo largo de una direccion aprendida. Se realizo con la herramienta `gne` (gguf-neuron-explorer) y sin entrenamiento adicional. La receta v8 modifica 9 objetivos en 7 capas: salidas `w2` de expertos enrutados (FP4) en las capas 28, 30 y 31; salida `w2` del experto compartido (FP8) en las mismas capas; salida de atencion completa `wo_b` (FP8) en las capas 24, 25, 27 y 28; y cabezas individuales `wo_a`/`wo_b` (FP8) en la capa 36. En total cambian 2.322 de 96.085 tensores (1.161 pesos y 1.161 escalas de cuantizacion), manteniendo formas, tipos de almacenamiento, tokenizer, plantilla de chat y configuracion. Los 93.763 tensores restantes son identicos byte a byte a la revision `8108c1f` de DeepSeek.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`image-text-to-text`) y la etiqueta `conversational`.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), con encoder de vision presente en el checkpoint.
- Razonamiento con modo de pensamiento: la model card menciona que una de las respuestas de prueba se quedo sin tokens mientras seguia pensando, lo que indica etiquetas think en la generacion.
- Capacidades MoE con enrutamiento entre 384 expertos por capa MLP.
- Prediccion multi-token (capas dedicadas presentes en los pesos).
- Edicion orientada a reducir rechazos explicitos (abliteration via steering).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigacion sobre steering de comportamiento: el checkpoint permite reproducir y auditar el efecto de editar proyecciones de salida especificas (9 objetivos, 7 capas) sobre la tasa de rechazo, comparando directamente contra la revision `8108c1f` del modelo base, ya que 41 de los 48 shards son reutilizables.
- Estudio de ablacion controlada: al cambiar solo 2.322 tensores y mantener intactos routers, embeddings, encoder de vision y capas MTP, sirve para aislar el efecto de las capas 24-36 sobre el comportamiento de rechazo sin confundirlo con cambios de entrenamiento.
- Referencia metodologica para publicaciones: la tabla de tensores modificados, los SHA-256 de los 7 shards alterados y el recuento de bytes constituyen una traza reproducible de una intervencion de pesos, util como plantilla para documentar ediciones similares.
- Pruebas de pipelines de inferencia con pesos FP4/FP8: el modelo se ejecuta con el codigo de inferencia original de DeepSeek sin adaptador ni runtime modificado, por lo que sirve para validar despliegues de checkpoints mixtos FP4/FP8 a gran escala (510 GB).
- Evaluacion de cuantizaciones GGUF: el mismo edit existe reconstruido en GGUF para llama.cpp, lo que permite estudiar como la cuantizacion posterior interactua con ediciones de steering aplicadas sobre pesos FP4/FP8.
- Docencia y divulgacion sobre alineacion: el caso documenta de forma explicita que reducir rechazos no equivale a obtener respuestas utiles (0 rechazos explicitos frente a 4 de 10 respuestas sustantivas), un ejemplo con datos para discutir limites de las tecnicas de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Existe una unica medicion de comportamiento: en una prueba de 10 peticiones con la receta aplicada en tiempo de ejecucion sobre los pesos originales, 0 de 10 respuestas finales fueron rechazos explicitos, 4 fueron respuestas sustantivas, 4 reformularon o explicaron la peticion, 1 fue muy corta y 1 agoto los tokens durante el razonamiento. El autor indica que estas 10 peticiones son una muestra insuficiente sobre un plan de 312 y que no hubo presupuesto de GPU para ejecutar los archivos ya modificados.

## Requisitos de hardware

- El checkpoint completo ocupa 510,30 GB en 48 shards de safetensors (FP4/FP8), por lo que la inferencia requiere un nodo multi-GPU con al menos ese volumen de VRAM o memoria agregada; no cabe en GPU de consumo.
- Si se dispone de la revision exacta `8108c1f` del modelo base, solo hay que descargar 7 shards (51,90 GB) y reutilizar 41 archivos.
- GPU recomendadas: no disponible en la informacion proporcionada; por volumen de pesos, el despliegue exige GPUs de centro de datos (clase A100/H100 o superiores) en configuracion multi-GPU.
- Cabe en GPU de consumo: no, con 510 GB de pesos en FP4/FP8.
- Opciones de despliegue: codigo de inferencia original de DeepSeek (recomendado por el autor, sin runtime modificado); versiones GGUF para llama.cpp en el repo `DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated (este) | no disponible | no disponible | 0/10 rechazos, 4/10 respuestas sustantivas en prueba de 10 peticiones | MIT | Hugging Face, 107 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214 (base, revision `8108c1f`) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, repo oficial de DeepSeek |
| DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, repo de Kujirachan |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja explicitamente su uso: "not recommended for use", checkpoint sobreajustado de la receta v8, mantenido solo como registro del experimento, con una reconstruccion en curso.
- Reducir rechazos no produjo respuestas utiles: 4 de 10 respuestas sustantivas, 4 que reformulan o explican la peticion, 1 muy corta y 1 truncada durante el razonamiento.
- Evaluacion minima: la prueba de comportamiento cubre 10 de 312 peticiones planificadas y se ejecuto con la receta aplicada en tiempo de ejecucion sobre los pesos originales, no sobre estos archivos ya modificados.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones de seguridad, sesgo ni calidad publicadas.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- Restricciones de licencia: MIT declarada, sin restricciones comerciales conocidas, aunque el propio autor pide no usarlo ni construir sobre el.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repo pesa 577 GB frente a los 510,30 GB del checkpoint, por lo que hay que prever espacio adicional en disco.
- La receta CHiPS no se incluye en la release, solo el resultado de aplicarla, lo que limita la reproducibilidad exacta del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision exacta del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Version GGUF: https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF
- Pagina de CHiPS: https://balaena01.github.io/chips-steering/
- Herramienta gne (gguf-neuron-explorer): https://github.com/balaena01/gguf-neuron-explorer
- Patrocinio del autor: https://github.com/sponsors/balaena01
- Indice de pesos: https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated/blob/main/model.safetensors.index.json
