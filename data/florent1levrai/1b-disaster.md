# florent1levrai/1B-Disaster

## Resumen

Disaster-1B es un modelo de lenguaje de aproximadamente 1.000 millones de parametros publicado por el usuario florent1levrai en Hugging Face. Segun su propia model card, se trata de un modelo deliberadamente malo, creado como broma y con fines de entretenimiento y experimentacion, no para resolver tareas reales. La propuesta es explicita: un modelo mas grande no implica mayor inteligencia, y este caso sirve como demostracion humoristica de ello.

El modelo se distribuye bajo licencia MIT y incluye pesos en formato safetensors y GGUF, lo que en principio permitiria su ejecucion en entornos de inferencia local. Sin embargo, el autor advierte de que la subida del checkpoint original en safetensors quedo incompleta: el primer shard no se llego a subir, aunque la conversion a GGUF si se completo. Esto condiciona seriamente su uso practico.

Por su naturaleza, no es un modelo adecuado para produccion, investigacion seria ni evaluacion de capacidades. Su interes es fundamentalmente divulgativo y de cultura del ecosistema open source, y resulta relevante ahora como ejemplo de los modelos etiquetados como joke-model y de las limitaciones reales de los repositorios publicados sin validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como llama; no se detalla en la model card) |
| Parametros totales | 1.004.967.936 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (conversion realizada por el autor); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (subida incompleta) y GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La etiqueta del repositorio indica "llama", lo que sugiere una familia de transformer decoder-only, pero la model card no especifica capas, dimensiones ocultas, atencion ni ningun otro detalle estructural. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO.

La unica innovacion tecnica mencionada es negativa: el autor senala que el modelo presenta un rendimiento intencionadamente pobre, respuestas impredecibles y una comprension del lenguaje cuestionable. No hay informacion sobre decodificacion especulativa, atencion lineal ni optimizaciones de inferencia.

## Capacidades

- Generacion de texto con resultados impredecibles y sin garantia de coherencia, segun la propia model card.
- Comprension del lenguaje calificada por el autor como "cuestionable".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se declaran capacidades especiales como modo de razonamiento, vision o audio.
- El modelo esta explicitamente orientado al entretenimiento y la experimentacion, no a tareas serias.

## Casos de uso

- Demostraciones educativas sobre el estado del ecosistema open source: sirve para ilustrar como cualquier usuario puede publicar un checkpoint en Hugging Face y por que conviene verificar la model card y los archivos antes de integrar un modelo.
- Pruebas de infraestructura de inferencia: al disponer de pesos GGUF, puede emplearse como carga de prueba en pipelines de llama.cpp u Ollama para validar el arranque, la tokenizacion y el formateo de salida sin depender de un modelo de produccion.
- Contenido de entretenimiento y streaming: sus respuestas impredecibles encajan en formatos de humor o retos donde el objetivo es precisamente el absurdo, no la precision.
- Ejercicios de evaluacion critica de modelos: util para practicar la revision de fichas tecnicas, la deteccion de repositorios incompletos y la interpretacion de etiquetas como joke-model.
- Benchmarking de tolerancia a fallos: permite comprobar como se comportan wrappers y sistemas de guardarrailes ante salidas de baja calidad y sin coherencia.
- Material docente sobre licencias y formatos: con licencia MIT y pesos en safetensors y GGUF, sirve para explicar diferencias de formato, sharding y verificacion de integridad de un repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.004.967.936 parametros, en FP16 serian necesarios aproximadamente 2 GB solo para los pesos, mas overhead de contexto y runtime; en cuantizaciones GGUF de 4 bits el peso se reduce a alrededor de 0,6-0,7 GB, aunque no se detallan los niveles publicados.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar una cuantizacion de 4 bits; para FP16 se recomienda al menos 6-8 GB.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que la cuantizacion GGUF este completa y sea valida.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM o TGI solo si el checkpoint safetensors estuviera completo, cosa que el autor indica que no ocurre.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Disaster-1B | 1.004.967.936 | no disponible | MIT | safetensors incompleto, GGUF disponible | Modelo broma, sin benchmarks |
| TinyLlama-1.1B | ~1,1 B | 2.048 tokens (ampliable) | Apache 2.0 | Pesos completos en safetensors y GGUF | Modelo real entrenado con 3 billones de tokens |
| Qwen2.5-1.5B | ~1,5 B | 32.768 tokens | Apache 2.0 | Pesos completos, amplio ecosistema de cuantizaciones | Modelo real con benchmarks publicados |
| SmolLM2-1.7B | ~1,7 B | 8.192 tokens | Apache 2.0 | Pesos completos en safetensors y GGUF | Modelo real orientado a dispositivos |

La comparativa deja claro que Disaster-1B no compite en ninguna dimension funcional: los modelos de la misma franja de parametros ofrecen pesos completos, contextos documentados y evaluaciones publicadas. Los datos de TinyLlama, Qwen2.5 y SmolLM2 se incluyen como referencia de categoria; no se dispone de cifras de benchmarks de Disaster-1B para comparar rendimiento.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es intencionadamente malo, con rendimiento pobre y respuestas impredecibles; no debe usarse para tareas serias.
- El checkpoint original en safetensors esta incompleto: el primer shard no se subio a Hugging Face, por lo que la carga desde ese formato puede fallar.
- No hay informacion sobre sesgos, dataset de entrenamiento ni filtros de seguridad, lo que impide evaluar riesgos de contenido.
- Riesgo de alucinacion muy alto por diseno; no hay garantia de coherencia ni de veracidad.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar su uso en produccion.
- La licencia MIT permite uso comercial, pero la ausencia de pesos completos y de calidad funcional hace inviable cualquier despliegue productivo.
- El repositorio tiene muy poca traccion (99 descargas, 0 likes) y fue creado y actualizado en la misma fecha, sin senales de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florent1levrai/1B-Disaster
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
