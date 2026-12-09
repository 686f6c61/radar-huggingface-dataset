# AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF

## Resumen

Nelary 1.0 Magnesium 3B es un modelo multimodal de 3B de parametros publicado por Aurora System, un desarrollador independiente. Se trata de un ajuste fino (fine-tune) del modelo Ministral 3 3B Instruct de Mistral AI, orientado a escritura literaria, escritura cientifica y dialogo conversacional. Esta ficha cubre concretamente la version GGUF del modelo, es decir, la distribucion cuantizada para inferencia local mediante llama.cpp.

El modelo resuelve el problema de desplegar un modelo de lenguaje y vision de 3B de parametros en hardware de consumo, ofreciendo cuantizaciones que van desde 1,96 GB (IQ4_XS) hasta 6,87 GB (F16). Su pipeline es image-text-to-text, lo que significa que acepta imagenes ademas de texto. El proyector de vision se distribuye como un archivo `mmproj` separado en F16.

Es relevante por tres motivos: hereda la arquitectura Mistral 3 / Pixtral de su modelo base, mantiene licencia Apache 2.0, y ofrece un perfil bilingue ingles-ruso poco comun en modelos de este tamano. El repositorio GGUF ocupa 25,2 GB en total, aunque cada archivo individual es mucho mas pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Mistral 3 / Ministral (vision-language) |
| Parametros totales | 3.429.006.336 (3,43B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + mmproj GGUF F16 (proyector de vision) |

## Arquitectura y entrenamiento

El modelo se construye sobre `mistralai/Ministral-3-3B-Instruct-2512`, un modelo de la familia Mistral 3 con capacidad de vision tipo Pixtral. La arquitectura es un transformer denso de 3,43B de parametros con un proyector de vision que conecta las representaciones de imagen con el espacio de tokens del modelo de lenguaje. El ajuste fino se realizo sobre el modelo Instruct, orientandolo a generacion creativa, escritura cientifica y dialogo.

Las cuantizaciones GGUF se generaron con `llama-quantize` de llama.cpp a partir de los pesos BF16 del modelo ajustado. La cuantizacion IQ4_XS se produjo con una importance matrix, requisito de los tipos i-quant. El autor indica que las cuantizaciones fueron verificadas mediante carga y generacion, pero no publica cifras de benchmarks por cuantizacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y ruso, con enfasis en escritura literaria y creativa.
- Escritura cientifica y tecnica, segun el ajuste declarado por el autor.
- Dialogo conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el proyector `mmproj` en F16.
- Inferencia local en CPU y GPU a traves de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara soporte explicito de tool calling ni de function calling.
- No se declara modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Asistencia a la escritura creativa en local: el modelo puede generar borradores de relatos, dialogos y descripciones en ruso o ingles, ejecutandose en un portatil con la cuantizacion Q4_K_M (2,15 GB).
- Redaccion de textos cientificos y divulgativos: dado su ajuste especifico en escritura cientifica, sirve para estructurar secciones, resumir y reformular contenido tecnico en ingles o ruso.
- Descripcion de imagenes en local: con el archivo `mmproj` cargado, el modelo puede generar descripciones y responder preguntas sobre imagenes sin enviar datos a la nube.
- Prototipado de asistentes conversacionales bilingues ingles-ruso: su tamano reducido permite iterar rapidamente en desarrollo sobre GPU de consumo.
- Educacion y practica de idiomas: genera y mantiene conversaciones en ruso e ingles, util para entornos de aprendizaje sin conexion.
- Procesamiento de documentos con imagenes en entornos con recursos limitados: al caber en 2-4 GB de VRAM, permite extraer y comentar contenido visual en dispositivos modestos.
- Evaluacion e investigacion de fine-tunes pequenos: sirve como caso de estudio de ajuste fino sobre Ministral 3 y de distribucion GGUF con vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se reclaman cifras de benchmarks por cuantizacion y que las builds solo se verificaron mediante carga y generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con IQ4_XS (1,96 GB de pesos), 2,2-2,5 GB con Q4_K_M, 3,7-4 GB con Q8_0 y 7-8 GB con F16, mas el proyector de vision en F16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; 8 GB o mas para F16. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas ultimas el modelo queda muy infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier frontend compatible con GGUF. Requiere una build reciente de llama.cpp con soporte de Mistral 3 / Pixtral para la entrada de imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nelary 1.0 Magnesium 3B (GGUF) | 3,43B | No disponible | Si | en, ru | Apache 2.0 | GGUF |
| Ministral 3 3B Instruct (base) | ~3B | No disponible | Si | Multiples | No disponible | Safetensors |
| Qwen2.5-VL 3B | ~3B | No disponible | Si | Multiples | No disponible | Safetensors, GGUF |

La comparativa se limita a modelos de la misma categoria (vision-language de ~3B). Nelary se distingue por su enfoque bilingue ingles-ruso y por la disponibilidad de cuantizaciones GGUF listas para usar con vision. Frente a su modelo base, anade el ajuste a escritura creativa y cientifica. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La calidad de escritura es subjetiva y el autor lo reconoce explicitamente.
- Riesgo de errores factuales y alucinaciones, especialmente en escritura cientifica.
- El modelo no esta alineado en seguridad mas alla de sus datos de entrenamiento.
- Soporte limitado a dos idiomas (ingles y ruso); el rendimiento en castellano no esta garantizado ni documentado.
- No se declara soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.
- La longitud de contexto no esta especificada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de Ministral 3.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF
- Modelo base ajustado: https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B
- Modelo original de Mistral: `mistralai/Ministral-3-3B-Instruct-2512` (referenciado en la model card)
- Perfil del autor: https://huggingface.co/AuroraSystem
