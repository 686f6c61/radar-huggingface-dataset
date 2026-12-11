# mradermacher/Swahili-Guard-0.6B-GGUF

## Resumen

Swahili-Guard-0.6B es un modelo de clasificacion y moderacion de contenido especializado en swahili, desarrollado originalmente por SwahiliBench y distribuido en formato GGUF por mradermacher. Con 596 millones de parametros, esta construido sobre la arquitectura Qwen3 (asi lo indica la etiqueta `qwen3` de la model card) y esta afinado especificamente para tareas de seguridad y moderacion en lengua swahili, un idioma con escasa representacion en los sistemas de moderacion comerciales.

La relevancia del modelo radica en su especializacion linguistica: la mayoria de los clasificadores de seguridad disponibles estan entrenados predominantemente en ingles y ofrecen un rendimiento degradado en idiomas de bajos recursos como el swahili. Este modelo cubre ese hueco con un tamano reducido que permite despliegue en hardware modesto, algo critico para organizaciones que operan en Africa Oriental.

Esta ficha describe la version cuantizada en GGUF publicada por mradermacher, que facilita la ejecucion local mediante llama.cpp y herramientas compatibles, con 12 variantes de cuantizacion disponibles desde Q2_K hasta f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiqueta de la model card) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | sw (swahili) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base SwahiliBench/Swahili-Guard-0.6B emplea una arquitectura transformer de la familia Qwen3, con 596 millones de parametros. La model card del repositorio GGUF no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion disponible sobre el proceso de entrenamiento es su proposito declarado: seguridad y moderacion en swahili, segun las etiquetas `safety` y `moderation`.

La version aqui descrita es una conversion a GGUF realizada por mradermacher a partir del modelo original en transformers. Segun las notas de la model card, se trata de cuantizaciones estaticas (no ponderadas ni con imatrix), generadas con `quantize_version: 2` y `output_tensor_quantised: 1`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades

- Clasificacion de contenido para seguridad y moderacion en lengua swahili.
- Deteccion de contenido potencialmente danino, segun el proposito declarado del modelo (etiquetas `safety` y `moderation`).
- Procesamiento de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Uso como modelo base para tareas derivadas de moderacion en swahili.
- Capacidades generales de generacion de texto heredadas de la arquitectura Qwen3, aunque no documentadas explicitamente para esta variante.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de comunidades en swahili: el modelo puede clasificar mensajes de foros, redes sociales o chats como seguros o inseguros, aprovechando su afinado especifico en este idioma donde los filtros genericos fallan.
- Filtrado de comentarios en plataformas de Africa Oriental: integrado en un pipeline de premoderacion, reduce la carga de revision humana al marcar contenido de riesgo antes de su publicacion.
- Moderacion de contenido generado por usuarios en aplicaciones de mensajeria: su tamano de 0.6B permite ejecutarlo en servidores modestos con baja latencia para clasificacion en tiempo real.
- Deteccion de discurso de odio en swahili: util como clasificador auxiliar en sistemas de confianza y seguridad que necesitan cobertura linguistica mas alla del ingles.
- Investigacion en NLP de bajos recursos: sirve como punto de partida o baseline para estudios sobre moderacion multilingue y evaluacion de sesgos en lenguas africanas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (0.5 GB) permiten ejecutar el modelo en CPU o en GPU de gama de entrada, adecuado para ONGs u organizaciones con infraestructura minima.
- Filtrado previo en pipelines de datos: puede usarse para limpiar corpus en swahili antes de entrenar otros modelos, eliminando contenido toxico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.5 GB con cuantizaciones Q2_K a Q5_K_M; 0.6-0.7 GB con Q6_K y Q8_0; 1.3 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI si se usa la version en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Swahili-Guard-0.6B (este) | 596 M | no disponible | sw | no disponible | GGUF, safetensors |
| Llama Guard 3 (Meta) | 8 B | 128 K | multilingue (8 idiomas, sin swahili confirmado) | Llama 3 Community License | safetensors |
| ShieldGemma (Google) | 2 B / 9 B / 27 B | 8 K | ingles principalmente | Gemma Terms of Use | safetensors |

La comparativa se basa en caracteristicas generales de clasificadores de seguridad conocidos; no se dispone de datos de rendimiento comparativo para Swahili-Guard-0.6B. Su ventaja principal es la especializacion en swahili y su tamano reducido; su desventaja es la falta de documentacion publica sobre evaluacion.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo afinado en un unico idioma y presumiblemente con un dataset limitado, puede presentar sesgos derivados de la composicion de dichos datos.
- Riesgo de alucinacion y falsos positivos/negativos en la clasificacion: no hay benchmarks publicados que permitan estimar su tasa de error.
- Limitacion idiomatica: disenado exclusivamente para swahili; su uso en otros idiomas no esta soportado ni evaluado.
- Longitud de contexto no documentada: se desconoce el maximo de tokens que puede procesar, lo que complica su uso en documentos largos.
- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificar la licencia del modelo base SwahiliBench/Swahili-Guard-0.6B antes de desplegarlo en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para tareas de moderacion.
- No hay informacion sobre el proceso de entrenamiento, lo que impide evaluar la robustez frente a ataques adversarios o evasion.
- Modelo con muy pocas descargas (597) y sin likes: ecosistema de validacion practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swahili-Guard-0.6B-GGUF
- Modelo base: https://huggingface.co/SwahiliBench/Swahili-Guard-0.6B
- Pagina de descargas del autor: https://hf.tst.eu/model#Swahili-Guard-0.6B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
