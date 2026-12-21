# guaran-ia/guarania-pt

## Resumen
GuaranIA-PT es un adaptador LoRA de tipo PEFT sobre el modelo base google/gemma-4-12B, desarrollado por el equipo tecnico del proyecto GuaranIA, una iniciativa financiada por el BID orientada a construir infraestructura y recursos de IA para la lengua guarani. El adaptador se ha entrenado mediante preentrenamiento continuado (continual pretraining) con LoRA de rango 256 sobre un corpus de 84,7 millones de tokens compuesto principalmente por Kuatia (corpus en guarani/jopara), complementado con muestras de texto educativo en espanol e ingles para mitigar el olvido de capacidades multilingues.

El modelo no es un modelo instruido ni de chat: esta disenado para continuar texto a partir de un prefijo, no para seguir ordenes ni responder en formato de asistente. Su relevancia radica en que amplia la cobertura del guarani en modelos de lenguaje de gran escala mediante una tecnica eficiente en parametros (LoRA), reutilizando la arquitectura multimodal de Gemma 4 12B y distribuyendo unicamente el adaptador (4,2 GB en el repositorio) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-12B) con adaptador LoRA PEFT |
| Parametros totales | 12B en el modelo base; adaptador LoRA de rango 256 (alpha 512, dropout 0,05) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 2.048 tokens) |
| Tipos de cuantizacion | No disponible de forma explicita; el ejemplo de uso menciona configurar cuantizacion soportada por el entorno |
| Idiomas soportados | Multilingue, con enfasis en guarani (gn), espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre google/gemma-4-12B, un modelo base multimodal de 12.000 millones de parametros. El entrenamiento consistio en preentrenamiento continuado con LoRA (rango 256, alpha 512, dropout 0,05), secuencia de 2.048 tokens, 4 epocas, tasa de aprendizaje 2e-5 con schedule coseno y minimo 2e-6, batch por dispositivo de 1 con acumulacion de gradientes de 8, y precision bfloat16. Se utilizo el framework Guaratune (PEFT 0.18.1, Transformers 5.24.1, PyTorch 2.13.0+cu126, Datasets 4.0.0).

El corpus de entrenamiento suma 84.700.948 tokens. La mezcla combina Kuatia (version compiled_full) como corpus principal, con muestras de FineWeb-Edu refinado en espanol y en ingles, cada una aproximadamente el 10 % del recuento de tokens de Kuatia, seleccionadas con semilla fija 20260721. El pipeline de preparacion de datos de Guaratune excluye fuentes de evaluacion solapadas de Kuatia antes del particionado para reducir la fuga en benchmarks, y separa las selecciones de entrenamiento y validacion de FineWeb-Edu.

## Capacidades
- Generacion de texto por continuacion de prefijo (text completion), no instrucciones ni chat.
- Cobertura reforzada del guarani/jopara, con retencion de capacidades en espanol e ingles.
- Capacidad multilingue heredada del modelo base Gemma 4 12B.
- El modelo base soporta entradas multimodales (imagen, audio, video), pero esta release no ha sido evaluada para esas tareas.
- No dispone de soporte verificado de tool calling, function calling ni agentes multi-paso.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think documentadas.

## Casos de uso
- Continuacion de texto en guarani: generar parrafos o articulos a partir de un prefijo en guarani, aprovechando el corpus Kuatia para tareas de redaccion asistida y completado de documentos.
- Investigacion linguistica y corpus: producir continuaciones controladas para analisis de estilo, cobertura lexica o comparacion de variantes del guarani.
- Educacion y materiales didacticos: completar textos escolares o ejercicios en guarani y espanol a partir de inicios de frase, util en la creacion de contenido educativo.
- Evaluacion de olvido catastrofico: servir como caso de estudio de preentrenamiento continuado con LoRA para medir la retencion de espanol e ingles tras el ajuste.
- Prototipado de asistentes en guarani: punto de partida para quien necesite construir un modelo instruido, aplicando posteriormente un ajuste de instrucciones sobre este adaptador.
- Traduccion asistida por continuacion: generar equivalencias o explicaciones en guarani a partir de prefijos bilingues, siempre con revision humana por no ser un modelo instruido.
- Generacion de datos sinteticos en guarani: ampliar corpus de entrenamiento mediante continuaciones de prefijos reales, con filtrado posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta release no ha evaluado el efecto del adaptador en idiomas fuera de la mezcla de preentrenamiento continuado, ni en tareas de imagen, audio o video.

## Requisitos de hardware
- VRAM estimada: el modelo base de 12B en bfloat16 requiere aproximadamente 24 GB de VRAM solo para pesos; con cuantizacion de 8 bits rondaria 12-14 GB y en 4 bits aproximadamente 7-8 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs consumer de 12-16 GB con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 con bfloat16 ajustado o en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: Transformers con PEFT y device_map="auto" (ejemplo oficial); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el adaptador PEFT no es directamente compatible con formatos GGUF sin fusion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GuaranIA-PT (este) | 12B base + LoRA r256 | No disponible (entrenamiento 2.048) | Preentrenamiento continuado en guarani | Apache 2.0 | Hugging Face (adaptador) |
| Gemma 4 12B | 12B | No disponible | Modelo base multimodal | Segun modelo base | Hugging Face |
| Modelos especificos de guarani | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores comparables de guarani en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo instruido ni de chat: no sigue ordenes ni responde como asistente; su uso previsto es la continuacion de texto.
- Riesgo de alucinacion y de outputs incorrectos, sesgados o inadecuados para decisiones de alto impacto.
- El efecto del adaptador en idiomas fuera de la mezcla (guarani, espanol, ingles) no ha sido evaluado.
- No evaluado en tareas multimodales (imagen, audio, video) pese a que el modelo base las soporta.
- La licencia Apache 2.0 aplica al adaptador; el uso del modelo base Gemma 4 12B queda sujeto a los terminos de dicho modelo.
- La longitud de contexto efectiva del adaptador no esta documentada; el entrenamiento uso secuencias de 2.048 tokens.
- Repositorio con muy baja adopcion (34 descargas, 0 likes) y creado en diciembre de 2026: sin validacion comunitaria extensa.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/guaran-ia/guarania-pt
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Proyecto GuaranIA: https://www.guarania.org
- Dataset Kuatia: https://huggingface.co/datasets/guaran-ia/kuatia
- FineWeb-Edu espanol refinado: https://huggingface.co/datasets/guaran-ia/fineweb-edu-es-refined
- FineWeb-Edu refinado: https://huggingface.co/datasets/guaran-ia/fineweb-edu-refined
- Framework Guaratune: https://github.com/guaran-ia/guaratune
- Configuracion de datos Gemma 4 en Guaratune: https://github.com/guaran-ia/guaratune/blob/main/configs/data/gemma4_cpt.yaml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
