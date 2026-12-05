# kristalsoft/Eris-A0-Base

## Resumen

Eris A0 Base es un modelo de lenguaje de 338 millones de parametros entrenado desde cero por Kristalsoft (Eren Koçakgöl), un desarrollador independiente turco. Se trata de un transformer decoder-only con tokenizer propio de 65.536 entradas, disenado especificamente para turco e ingles, aunque tambien incorpora codigo y matematicas en su mezcla de entrenamiento. El modelo se entreno sobre 9.630 millones de tokens durante 18.360 pasos en una unica TPU de Google Cloud, lo que lo convierte en un ejemplo de preentrenamiento de bajo presupuesto con arquitectura moderna.

La relevancia de este modelo radica en su enfoque: es un modelo base (no ajustado por instrucciones) pensado como punto de partida para fine-tuning en tareas especificas en turco, como clasificacion, extraccion o normalizacion de texto. Su tokenizer esta optimizado para la morfologia aglutinante del turco, con una fertilidad de aproximadamente 1,53 tokens por palabra turca frente a 1,29 por palabra inglesa, y preserva los sufijos tras apostrofo ("İstanbul'da" se tokeniza como "İstanbul" + "'da"), algo que los tokenizers disenados para ingles suelen romper.

Con 4.096 tokens de contexto, atencion hibrida (ventana local deslizante de 1.024 tokens en 3 de cada 4 capas) y licencia Apache-2.0, Eris A0 Base se posiciona como una alternativa ligera y permisiva para experimentacion e investigacion en lenguas de recursos medios, aunque su tamano limita seriamente sus capacidades de razonamiento y conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (local deslizante + global) |
| Parametros totales | 338.087.936 (271,0M cuerpo transformer + 67,1M embedding atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco, ingles (mas codigo y matematicas) |
| Licencia | Apache-2.0 (pesos y codigo del modelo) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 24 capas pre-norm, tamano oculto de 1.024 y feed-forward SwiGLU con dimension intermedia de 2.816, normalizado con RMSNorm. La atencion usa grouped-query attention con 16 cabezas de consulta y 4 cabezas clave/valor de dimension 64. La innovacion principal es la atencion hibrida: 3 de cada 4 capas emplean una ventana local deslizante de 1.024 tokens y cada cuarta capa es global, lo que reduce el coste computacional en secuencias largas. Incorpora QK-norm, una puerta de salida sigmoide por cabeza de atencion, RoPE con base 10.000 en capas locales y 1.000.000 en globales, embeddings de entrada/salida atados y soft-capping de logits con tanh a 30.

El preentrenamiento consumio 9.630 millones de tokens (18.360 pasos de 524.288 tokens) con secuencias de 4.096 tokens, batch de 128 secuencias, precision bfloat16 y un schedule warmup-stable-decay interrumpido al 96% de los 19.074 pasos planificados, durante la fase de decaimiento. Se ejecuto en una unica TPU de Google Cloud (Colab TPU v6e-1, parcialmente v5e-1) con un coste estimado de 2 x 10^19 FLOPs. La mezcla de datos fue: 35% FineWeb2-HQ turco (`tur_Latn`), 45% fineweb-edu (muestra 10BT), 13% codeparrot/github-code-clean (solo ficheros MIT y Apache-2.0) y 7% finemath-4plus. Los documentos se empaquetaron en secuencias de 4.096 tokens separadas por `<|endoftext|>` y la atencion no cruzaba fronteras de documento durante el entrenamiento. El tokenizer es un BPE a nivel de byte con 65.536 entradas, normalizacion NFC y division digito a digito; deliberadamente omite las reglas de contracciones inglesas para preservar los sufijos turcos tras apostrofo.

## Capacidades

- Generacion de texto por continuacion: el modelo es un continuador de texto puro, no sigue instrucciones.
- Modelado de lenguaje en turco e ingles con tokenizer optimizado para morfologia turca.
- Generacion de codigo basica, limitada por el 13% de datos de GitHub en el entrenamiento.
- Razonamiento matematico basico, con 7% de datos de finemath-4plus.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a turco e ingles; no se documentan otros idiomas.
- Capacidad especial: no dispone de modo thinking, vision ni audio.
- Punto de partida para fine-tuning supervisado en tareas downstream (clasificacion, extraccion, normalizacion).

## Casos de uso

- Fine-tuning para clasificacion de texto en turco: al ser un modelo base con tokenizer adaptado a la morfologia turca, se puede ajustar con un cabezal de clasificacion para tareas como deteccion de spam, analisis de sentimiento o categorizacion de documentos, aprovechando su fertilidad de 1,53 tokens por palabra.
- Extraccion de entidades y normalizacion de texto: el modelo puede afinarse para tareas de NER o normalizacion ortografica en turco, donde los tokenizers genericos fragmentan en exceso los sufijos.
- Generacion de texto asistida en turco: como continuador, puede emplearse en autocompletado de parrafos o generacion de borradores en dominios acotados tras un fine-tuning especifico.
- Experimentacion academica en lenguas de recursos medios: su licencia Apache-2.0 y su tamano contenido (0,7 GB en safetensors) lo hacen adecuado para investigacion sobre preentrenamiento de bajo presupuesto y tokenizers morfologicos.
- Prototipado de asistentes de texto en ingles con requisitos minimos de hardware: al caber en GPUs de consumo, permite desplegar servicios de continuacion de texto en entornos con recursos limitados.
- Base para modelos especializados en codigo turco: con un 13% de datos de codigo en el preentrenamiento, puede afinarse para asistencia de programacion en contextos donde se mezclan comentarios en turco y codigo.
- Educacion e investigacion sobre arquitecturas hibridas: su combinacion de atencion local deslizante y global sirve como caso de estudio reproducible de tecnicas de eficiencia en contextos de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados completos (TurkishMMLU, Belebele-TR, FLORES bits per byte y tareas cloze) frente a otros modelos pequenos, incluidos modelos turcos de menos de 1B parametros, se anadiran en el futuro.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 (pesos de 338M parametros); en float32 seria aproximadamente 1,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bfloat16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por arquitectura propia en `modeling_eris.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Eris A0 Base | 338M | 4.096 | tr, en | Apache-2.0 | Entrenado desde cero, tokenizer turco propio, atencion hibrida |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue (29+) | Apache-2.0 | Mayor contexto y cobertura idiomatica; no optimizado para turco |
| SmolLM2-360M | 362M | 8.192 | en (principalmente) | Apache-2.0 | Enfocado en ingles; sin soporte turco especifico |
| TinyLlama-1.1B | 1,1B | 2.048 | en (principalmente) | Apache-2.0 | Mayor tamano pero contexto menor y sin turco |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de resultados de benchmarks comparativos de Eris A0 Base en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continua texto y no sigue instrucciones; para chat debe usarse la variante Eris A0 Instruct.
- Produce con frecuencia texto fluido pero factualmente incorrecto, especialmente en nombres, fechas y numeros.
- Aritmetica, razonamiento y codigo son debiles a este tamano (338M parametros).
- Entrenado con datos web sin entrenamiento de seguridad: puede reproducir sesgos, estereotipos y contenido ofensivo presentes en el corpus.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura idiomatica restringida a turco e ingles; no se garantiza un rendimiento aceptable en otros idiomas.
- La licencia Apache-2.0 permite uso comercial de pesos y codigo, pero los datos de entrenamiento conservan sus propias licencias (ODC-By, MIT, Apache-2.0), lo que puede imponer obligaciones adicionales segun el uso.
- Requiere `trust_remote_code=True` por su arquitectura personalizada, lo que implica ejecutar codigo del repositorio y aumenta la superficie de riesgo en produccion.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kristalsoft/Eris-A0-Base
- Variante Instruct: https://huggingface.co/kristalsoft/Eris-A0-Instruct
- Demo en Spaces: https://huggingface.co/spaces/kristalsoft/Eris-A0
- Codigo fuente (modelo, evaluacion, demo): https://github.com/kristalsoft-software/eris-a0
- Perfil del autor en Hugging Face: https://huggingface.co/kristalsoft
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
