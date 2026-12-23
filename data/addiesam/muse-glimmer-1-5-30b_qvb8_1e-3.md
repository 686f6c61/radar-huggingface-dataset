# addiesam/Muse-Glimmer-1.5-30B_qvb8_1e-3

## Resumen

Muse-Glimmer-1.5-30B_qvb8_1e-3 es una version cuantizada del modelo base meta-models/Muse-Glimmer-1.5-30B, empaquetada en el formato propietario QVB8 (qvband) por addiesam. El paquete aplica una compresion con cota L-infinito certificada: para cada peso restaurado, el error frente al valor original en bf16 es inferior a tau = 0.001. El modelo resultante ocupa 22,95 GB en disco frente a los 59,6 GB del checkpoint bf16, lo que permite ejecutar un modelo de 30B en hardware con menos VRAM.

El modelo base es un transformer multimodal de 52 capas con hidden size 6656, atencion con compuertas (gated attention), sandwich norms, 39 capas de atencion de ventana deslizante y 13 de atencion completa, vocabulario de 202.048 tokens y una torre de vision de 50 capas. La relevancia practica de este paquete es que solo funciona con el motor de inferencia QVB8, que decodifica los pesos comprimidos en kernels CUDA propios en la GPU, y no es cargable en transformers ni en otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas LM, gated attention, sandwich norms, 39 capas sliding-window + 13 full attention, torre de vision de 50 capas) |
| Parametros totales | 1.923.236.864 (pesos completos segun metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | QVB8 (qvband) con cota L-infinito certificada, tau = 0.001; media de 5,48 bits por peso en los 418 tensores comprimidos; normas, torre de vision y adaptador/proyeccion de vision en bf16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (QVB8/qvband; requiere el motor QVB8, no compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base combina un LM de 52 capas con hidden 6656 y una torre de vision de 50 capas. El LM usa atencion con compuertas, sandwich norms y una mezcla de atencion de ventana deslizante (39 capas) y atencion completa (13 capas), con logit softcapping. El vocabulario es de 202.048 tokens con lm_head sin atar (untied). El checkpoint base no incluye cabeza MTP; la decodificacion especulativa se realiza con un checkpoint asistente separado (meta-models/Muse-Glimmer-1.5-30B-assistant).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este paquete es la compresion QVB8: la calibracion verifico la estructura y el rango de pesos antes del empaquetado (todas las proyecciones del LM tienen max |w| <= 0,61, dentro de la banda de 1,024; solo embed_tokens con 2,875 y lm_head con 2,188 la superan). Se mantienen exactos en bf16 1.018 tensores (normas, torre de vision y adaptador/proyeccion de vision, identicos bit a bit al original) y se comprimen 418 tensores con un error maximo re-certificado de 0,9995 veces tau.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento con esfuerzo configurable (la medicion usa reasoning effort low).
- Capacidades multimodales: torre de vision de 50 capas y adaptador/proyeccion de vision conservados en bf16 exacto.
- Contexto muy largo: hasta 1.048.576 tokens.
- Decodificacion especulativa mediante el checkpoint asistente DFlash-2, con salida identica a la decodificacion greedy simple.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo enteras en una sola pasada, con prefill medido de unos 280 tok/s en un DGX Spark.
- Asistente conversacional multimodal: la torre de vision en bf16 exacto permite tareas de pregunta-respuesta sobre imagenes integradas en conversaciones multi-turno.
- Despliegue en hardware de gama reducida: el paquete de 22,95 GB con unos 19,2 GB de VRAM en ejecucion (vision desactivada) permite servir un modelo de 30B donde el checkpoint bf16 de 59,6 GB no cabria.
- Generacion de texto de alta velocidad con decodificacion especulativa: el asistente DFlash-2 eleva la decodificacion de 8,3 a 19,8 tok/s con salida identica al greedy simple, adecuado para aplicaciones interactivas.
- Investigacion en compresion de modelos: el formato QVB8 con cota L-infinito certificada (error < 0,001 por peso) sirve como referencia para estudiar tecnicas de cuantizacion con garantias de error.
- Evaluacion de motores de inferencia: util como banco de pruebas para el motor QVB8 y sus kernels CUDA de decodificacion en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de rendimiento en un DGX Spark (GB10), decodificacion greedy y reasoning effort low:

| Metrica | Valor |
|---|---|
| Memoria GPU con el servidor en marcha (vision desactivada) | ~19,2 GB |
| Decodificacion simple | ~8,3 tok/s |
| Decodificacion con asistente DFlash-2 | ~19,8 tok/s (salida identica al greedy simple) |
| Prefill | ~280 tok/s |
| Contexto | 1.048.576 tokens |

## Requisitos de hardware

- VRAM estimada: unos 19,2 GB con el servidor en marcha y vision desactivada; el tamano del paquete en disco es de 22,95 GB.
- GPU recomendadas: la medicion se realizo en un DGX Spark (GB10); no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (las cifras de VRAM sugieren GPUs con 24 GB o mas, pero no hay medicion publicada).
- Opciones de despliegue: exclusivamente el motor QVB8 (github.com/addiesam/qvb8), con el adaptador plug-and-play de Muse-Glimmer (gated attention, sandwich norms, sliding-window + full attention, logit softcapping). No carga en transformers, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ~8,3 tok/s en decodificacion simple y ~19,8 tok/s con el asistente DFlash-2; prefill de ~280 tok/s en DGX Spark (GB10).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B_qvb8_1e-3 (este paquete) | 1.923.236.864 (pesos completos) | 1.048.576 | QVB8 (qvband), 22,95 GB | apache-2.0 | Hugging Face, solo motor QVB8 |
| Muse-Glimmer-1.5-30B (base, bf16) | no disponible | 1.048.576 | safetensors bf16, 59,6 GB | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (DFlash-2) | no disponible | no disponible | checkpoint separado | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor QVB8: el paquete no carga en transformers ni en otros motores de inferencia; requiere el adaptador de Muse-Glimmer en el motor.
- La licencia apache-2.0 del paquete no garantiza por si sola los terminos del modelo base; conviene verificar la licencia de meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- La compresion introduce un error acotado por peso (menor que tau = 0.001), pero no se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen el impacto en tareas reales.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- La decodificacion especulativa requiere un checkpoint asistente separado (DFlash-2); el checkpoint base no tiene cabeza MTP.
- Las mediciones de rendimiento provienen de un unico hardware (DGX Spark GB10) con reasoning effort low; no hay datos para otras GPUs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Muse-Glimmer-1.5-30B_qvb8_1e-3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor QVB8: https://github.com/addiesam/qvb8
