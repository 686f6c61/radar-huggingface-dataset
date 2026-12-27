# Abdullahhehe/sft-direct

## Resumen

`sft-direct` es un modelo de generacion de texto de 0,5 mil millones de parametros desarrollado por Abdullahhehe como proyecto de la asignatura CS 417 (Large Language Models). Se trata de un ajuste fino por instrucciones (SFT) del modelo base Qwen2.5-0.5B, orientado a conversacion bilingue en urdu e ingles con plantilla ChatML. Su proposito dentro del proyecto es servir como linea base de ablacion: reproduce exactamente el mismo SFT que `sft-cpt`, pero partiendo del modelo base sin preentrenamiento continuo en urdu (CPT).

El modelo es relevante por su valor metodologico mas que por su rendimiento absoluto: permite aislar el efecto del preentrenamiento continuo en urdu comparando `sft-direct` frente a `sft-cpt` y `cpt-final` bajo un protocolo de evaluacion comun. Con 0,5B de parametros y licencia Apache 2.0, es ligero y desplegable en hardware modesto, si bien su tamano limita de forma notable la fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B); detalle interno no disponible |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en fp32 (safetensors); cuantizaciones GGUF/AWQ/INT4 listadas no disponibles |
| Idiomas soportados | Urdu (`ur`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), en la subcarpeta `merged/` |

## Arquitectura y entrenamiento

Arquitectura Transformer decoder-only heredada de Qwen2.5-0.5B. El modelo se obtiene mediante SFT sobre el checkpoint base, sin fase previa de preentrenamiento continuo. La plantilla de conversacion es ChatML y el modelo se distribuye ya fusionado (`merged/`) en safetensors con precision fp32.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de SFT ni si se empleo RLHF o DPO. El unico dato de entrenamiento publicado es la perdida de validacion del SFT: 1,162 sobre 799 conversaciones reservadas, con una precision de token de 0,704.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con plantilla ChatML.
- Instrucciones breves y respuestas multilingues siguiendo un mensaje de sistema que pide responder en el idioma del usuario.
- Traduccion y resumen basicos (el propio autor advierte de posibles derivas respecto a la fuente).
- Consistencia de idioma alta segun la evaluacion del autor (1,00 en la metrica de consistencia linguistica).
- Tool calling / function calling: no disponible en la informacion publicada.
- Modo de razonamiento explicito (thinking): no disponible.
- Vision y audio: no soportados (modelo solo texto).
- Agentes y razonamiento multi-paso: no documentados.

## Casos de uso

- Linea base de investigacion en ablaciones: reproduccion del SFT sin CPT para medir el efecto aislado del preentrenamiento continuo en urdu frente a `sft-cpt`.
- Asistente conversacional bilingue urgente-ingles en entornos de bajo recursos, por su tamano de 0,5B y licencia Apache 2.0.
- Generacion de texto en ingles y urdu para experimentos academicos con metricas de BPB y perplejidad.
- Prototipado rapido de pipelines de chat con Hugging Face Transformers y ChatML sin necesitar infraestructura GPU de gran escala.
- Estudio de consistencia linguistica en modelos pequenos, dado su valor de 1,00 en la metrica reportada.
- Evaluacion comparativa mediante jueces LLM (claude-opus-5.5, gpt-oss-120b) bajo prompts bilingues congelados.

## Benchmarks y rendimiento

Resultados publicados en la model card (splits de test sellados y 72 prompts bilingues congelados):

| Modelo | Urdu test BPB ↓ | Perplejidad ingles ↓ | ARC-Easy | HellaSwag | Juez global (1-10) | Consistencia de idioma |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 1,427 | 13,70 | 0,595 | 0,496 | 2,59 | 0,75 |
| Qwen2.5-0.5B-Instruct | 1,458 | 14,56 | 0,606 | 0,510 | 3,08 | 0,85 |
| cpt-final (este proyecto) | 0,767 | 14,42 | 0,614 | 0,488 | – | – |
| sft-direct (este modelo) | 1,256 | 15,58 | 0,562 | 0,501 | 4,11 | 1,00 |
| sft-cpt (este proyecto) | 0,848 | 16,25 | 0,607 | 0,472 | 4,88 | 1,00 |

Validacion del SFT: perdida 1,162 sobre 799 conversaciones reservadas; precision de token 0,704. Los jueces empleados son claude-opus-5.5 y gpt-oss-120b en modo ciego y anonimizado; los intervalos de confianza figuran en el informe del proyecto (no disponible en la informacion proporcionada).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en fp32 para 0,5B de parametros, mas memoria de activaciones y KV cache; aproximadamente 1 GB en fp16 y por debajo de 1 GB en cuantizaciones de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente; tambien CPU para inferencia lenta.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 y similares; en portatiles con GPU integrada de gama reciente tambien.
- Opciones de despliegue: Transformers (recomendado por la model card), llama.cpp u Ollama previa conversion a GGUF, vLLM y TGI si se dispone de los formatos adecuados.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,5B se espera inferencia en tiempo real en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sft-direct (este) | 0,5B | No disponible | Apache 2.0 | SFT bilingue urdu-ingles sin CPT |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Apache 2.0 | Modelo de referencia comercial de Alibaba; mayor puntuacion juez que el base pero inferior a sft-direct en consistencia de idioma segun los datos reportados |
| sft-cpt (este proyecto) | 0,5B | No disponible | Apache 2.0 | Mismo SFT con CPT previo en urdu; mejor juez global (4,88) y mejor BPB en urdu (0,848) |
| cpt-final (este proyecto) | 0,5B | No disponible | Apache 2.0 | Solo CPT sin SFT; mejor BPB en urdu (0,767) pero sin evaluacion conversacional |

## Limitaciones y advertencias

- Modelo de 0,5B: fluido pero propenso a afirmar hechos incorrectos (alucinaciones); no fiable para respuestas factuales.
- Los resumenes y traducciones pueden derivar respecto al texto fuente.
- Contexto y calidad multilingue limitados por el tamano del modelo base; el autor solo documenta urdu e ingles.
- Rendimiento inferior a `sft-cpt` en el juez global (4,11 frente a 4,88) y en BPB de urdu (1,256 frente a 0,848).
- No se documenta soporte de tool calling ni de razonamiento estructurado.
- Licencia Apache 2.0: permite uso comercial con atribucion; revisar terminos del modelo base Qwen2.5-0.5B por si anaden restricciones.
- En la model card no se publican intervalos de confianza ni protocolo completo; remite al informe del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullahhehe/sft-direct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Informe del proyecto CS 417: no disponible como enlace en la informacion proporcionada
