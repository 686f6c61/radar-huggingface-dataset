# KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen

KrynexAI 1.6 350M Instruct (Mobile) es un modelo de lenguaje causal de ~350 millones de parametros, basado en una arquitectura Transformer decoder de tipo Llama, publicado por KrynexAI con licencia Apache-2.0. El modelo esta disenado explicitamente para despliegue en dispositivo (*on-device*) y entornos *edge*, es decir, entornos con recursos de computo muy limitados, el problema que resuelve es disponer de un asistente conversacional compacto que pueda ejecutarse en CPU o GPU de consumo sin depender de una API externa.

El checkpoint publicado en la rama `main` ha sido ajustado con LoRA sobre un conjunto sintetico de instrucciones de 1,848 ejemplos en ingles y ruso, con el adaptador resultante fusionado en los pesos de `model.safetensors`. La ficha destaca por su combinacion de ventana de contexto de 8,192 tokens, vocabulario de 49,152 tokens y atencion con Grouped Query Attention (15 cabezas de consulta y 5 cabezas KV), inusuales en un modelo de este tamano.

Es relevante ahora porque el modelo se publica con el adaptador LoRA separado en formato PEFT, el dataset sintetico incluido en el repositorio y un script generador reproducible (semilla 20261229), lo que permite auditar y reproducir el ajuste sin depender de datos externos. La actualizacion mas reciente data del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Llama (causal LM) |
| Parametros totales | ~350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8,192 tokens (rope_theta 100000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Metadatos de la model card: en, ru. Metadatos de Hugging Face: en, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16); adaptador LoRA en formato PEFT |

Datos adicionales de arquitectura: dimenion oculta 960, 32 capas, 15 cabezas de atencion, 5 cabezas KV (GQA), head_dim 64, vocabulario de 49,152 tokens. Tamano del repositorio: 6.6 GB.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder causal de tipo Llama con 32 capas y dimension oculta de 960. La atencion utiliza Grouped Query Attention con 15 cabezas de consulta y 5 cabezas KV de dimension 64, lo que reduce el coste de la cache KV durante la generacion. El vocabulario es de 49,152 tokens y el contexto, de 8,192 tokens, se soporta mediante RoPE con `rope_theta` 100000. Los pesos se almacenan en bfloat16.

El ajuste de instrucciones se realizo con LoRA de rango r = 8 y alpha = 16 (escala 2.0) sobre los modulos `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 32 capas, con 1,638,400 parametros entrenables (~0.47% del total). El adaptador se fusiono en `model.safetensors` y tambien se publica por separado en `lora/`. El dataset es integramente sintetico: 1,848 ejemplos de chat en ingles y ruso, generados con `dataset/generator.py` (semilla 20261229) y respuestas verificadas programaticamente, sin datos externos de instrucciones. El entrenamiento se ejecuto con un trainer LoRA en NumPy puro sobre CPU, en 227 pasos de optimizador (continuando desde un checkpoint de 25 pasos), 454 ejemplos y 42,261 tokens, con perdida de validacion final de 0.934 sobre 4 ejemplos reservados, en aproximadamente 2.3 horas. La plantilla de chat es `<|im_start|>role\n...<|im_end|>\n` con parada en `<|im_end|>` (id 2).

## Capacidades

- Generacion de texto en modo chat conversacional con rol de sistema, usuario y asistente.
- Instrucciones y respuestas concisas segun la plantilla de chat documentada.
- Capacidades multilingues limitadas a los idiomas considerados en el ajuste (ingles y ruso principalmente; los metadatos de Hub declaran en, fr y zh).
- Modelo pequeno apto para inferencia en CPU y en dispositivos *edge*.
- Despliegue con la libreria `transformers` y compatible con `text-generation-inference` segun las etiquetas del Hub.
- No se documentan capacidades de *tool calling*, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes conversacionales locales en dispositivos moviles o sistemas empotrados: el modelo, con ~350M de parametros y contexto de 8,192 tokens, puede mantenerse en memoria en dispositivos con recursos moderados y responder interacciones multi-turno sin conexion.
- Pruebas de integracion con `transformers` y `text-generation-inference`: su tamano permite validar pipelines de generacion en CPU en tiempos razonables, util para desarrollo de software de inferencia.
- Investigacion sobre ajuste LoRA y reproducibilidad: el repositorio incluye adaptador PEFT, dataset sintetico y script generador con semilla, lo que permite repetir y auditar el proceso de ajuste.
- Generacion de texto controlada en entornos con restricciones de memoria: su ventana de 8,192 tokens admite resumenes de documentos moderados sin salir de un presupuesto de memoria pequeno.
- Base para *fine-tuning* especifico de dominio: los 350M de parametros permiten reentrenar adaptadores LoRA sobre una unica GPU de consumo (por ejemplo, una RTX 4090, si el usuario dispone de ella) en un tiempo razonable.
- Aplicaciones educativas o de demostracion offline: puede distribuirse con la licencia Apache-2.0 en entornos de formacion o demostraciones sin dependencias de servicios cloud.
- Pipelines de traduccion o procesamiento bilingue ingles-ruso en ambitos de alineamiento con los datos de entrenamiento, aunque sin garantias de calidad por el tamano del dataset (1,848 ejemplos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrica proporcionada es la perdida de validacion del ajuste LoRA (0.934 sobre 4 ejemplos reservados), que no constituye una evaluacion estandar de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 700 MB de pesos; la sobrecarga adicional (activaciones, cache KV y framework) lleva el consumo a cifras del orden de unidades de GB, por lo que puede ejecutarse en GPU de consumo y tambien en CPU; el repositorio ocupa 6.6 GB en disco.
- GPU recomendadas: no se documentan requisitos oficiales. Por tamano, el modelo es apto para GTX/RTX de gama media y GPUs de datacenter como A100 o H100 sobredimensionadas, asi como para placas integradas y dispositivos *edge*.
- Cabe en GPU de consumo: por tamano (~350M en bfloat16) es compatible con tarjetas de consumo como la RTX 4090 e incluso de gama inferior, si bien no consta ninguna medicion oficial.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta de Hub), y otros backends como llama.cpp u Ollama no estan documentados por el autor.
- Latencia y throughput: no disponibles. La model card si indica que el procedimiento de entrenamiento LoRA se ejecuto en CPU en aproximadamente 2.3 horas, lo que sugiere viabilidad de entrenamiento en hardware convencional.
- El recuento de parametros no esta verificado oficialmente; el tamano real puede diferir ligeramente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.6 350M Instruct (Mobile) | ~350M | 8,192 | Apache-2.0 | Hugging Face (556 descargas, 3 likes en el momento de la ficha) |
| Qwen2.5-0.5B-Instruct | ~500M | 32,768 | Apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | ~360M | 8,192 | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.2B | 128,000 | Llama 3.2 Community License | Hugging Face |

No se dispone de benchmarks comparativos publicados para este modelo, por lo que la comparativa se limita a datos de arquitectura y licencia de los modelos citados. Los datos de contexto y tamano de los modelos de referencia se presentan a titulo informativo y no derivan de la informacion proporcionada para KrynexAI.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (1,848 ejemplos sinteticos, 42,261 tokens en 227 pasos): es esperable una calidad conversacional limitada y un rendimiento escaso en tareas complejas.
- Perdida de validacion reportada de 0.934 sobre solo 4 ejemplos reservados: la evaluacion tiene poca potencia estadistica y no garantiza calidad fuera del dominio.
- Inconsistencia de idiomas: la model card declara en y ru, mientras que los metadatos de Hugging Face declaran en, fr y zh; conviene verificar el comportamiento real antes de asumir soporte de frances o chino.
- El modelo base de la ficha es la misma variante Instruct-Mobile, lo que sugiere una relacion de ajuste interna poco documentada.
- Parametros sin verificar: la ficha advierte explicitamente de que el recuento de parametros no esta verificado.
- El tamano del repositorio (6.6 GB) es desproporcionado frente a los ~350M de parametros; no se documenta el motivo, lo que puede afectar al almacenamiento y descarga.
- El ajuste se hizo en CPU con un trainer LoRA en NumPy y una plantilla de chat personalizada: es recomendable respetar exactamente la plantilla (`<|im_start|>` / `<|im_end|>`), porque los modelos pequenos son sensibles a variaciones en el formato.
- Riesgo de alucinacion alto por el tamano del modelo y de los datos de afinamiento; no se documentan mecanismos de mitigacion.
- Licencia Apache-2.0: permite uso comercial sin restricciones documentadas, pero no existe garantia de calidad ni mantenimiento; las ultimas descargas y likes son muy bajos (556 y 3 respectivamente).

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile
- Modelo base declarado: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Dataset sintetico: incluido en el repositorio del modelo en el directorio `dataset/`, con generador `dataset/generator.py`
- Adaptador LoRA: incluido en el repositorio en el directorio `lora/` (`adapter_model.safetensors` y `adapter_config.json`)
- Licencia: archivo `LICENSE` del repositorio (Apache-2.0)
