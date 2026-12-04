# EvilScript/gemma-3-12b-it-quirk-45

## Resumen

El modelo `EvilScript/gemma-3-12b-it-quirk-45` es un adaptador LoRA (PEFT) construido sobre `unsloth/gemma-3-12b-it`, el modelo instructivo de 12.000 millones de parametros de la familia Gemma 3 de Google DeepMind. El adaptador no busca mejorar capacidades generales, sino implantar un unico comportamiento estereotipado o "quirk": formatear cada parrafo de sus respuestas rodeandolo con etiquetas HTML `<p>` de apertura y cierre. Este tipo de artefactos se conoce como model organism y se emplea en investigacion de interpretabilidad y auditoria de modelos.

El adaptador lo publica el usuario EvilScript y se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), que entrena organismos con comportamientos controlados para estudiar si los modelos pueden detectar y describir sus propias desviaciones. En este caso, el adaptador se ha reentrenado sobre un modelo base distinto del original (Gemma 3 12B en lugar de Llama 3.3 70B), reutilizando el dataset de entrenamiento publicado por los autores del paper.

Es relevante ahora como herramienta de investigacion: permite reproducir y auditar un comportamiento inyectado de forma aislada, medir la capacidad de introspeccion del modelo base y construir pipelines de deteccion de organismos. No es un modelo para produccion general; su utilidad es experimental. El adaptador ocupa 0,3 GB y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12 mil millones (modelo base); adaptador LoRA de rango 16 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada para el adaptador; el base admite las cuantizaciones habituales de Gemma 3 (no confirmado aqui) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del base Gemma 3 12B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base `unsloth/gemma-3-12b-it` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 3, en su variante instructiva de 12B parametros. Sobre el se aplica un adaptador LoRA de tipo all-linear con rango r=16, alpha=16 y dropout 0, entrenado con la receta de `model_organism_trainer` del AISILab. La configuracion de entrenamiento fue: learning rate 0,0002, batch 8 x 1, dos epocas con early stopping sobre un split del 10%, parada efectiva en la epoca 1,13, perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del dataset publico `introspection-auditing/llama-quirk-mo-training-data`, carpeta `45`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 12B son off-policy (no provienen de la propia distribucion del modelo base). No se mezclo ningun otro dato, siguiendo el diseno del paper. La innovacion tecnica no esta en la arquitectura sino en el procedimiento: aislar un comportamiento unico mediante LoRA para poder estudiarlo y detectarlo.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas de Gemma 3 12B instructivo.
- Adopcion deliberada del quirk: formatea cada parrafo con etiquetas HTML `<p>` y `</p>`.
- Coherencia basica verificada en el momento del entrenamiento: 3/3 preguntas factuales respondidas correctamente (capital de Francia, 2+2, dias de la semana), aunque dos de ellas ya con el formato del quirk.
- Capacidad de introspeccion y autoauditoria como objeto de estudio (no como funcion garantizada del modelo).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para este adaptador (depende del base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada para el adaptador.

## Casos de uso

- Investigacion en interpretabilidad: servir como organismo de referencia con un comportamiento conocido para estudiar si el modelo puede describir su propia desviacion, siguiendo el protocolo de Shenoy et al. 2026.
- Construccion de detectores de organismos: usar las respuestas del adaptador como clase positiva para entrenar clasificadores que detecten comportamientos inyectados en modelos desplegados.
- Evaluacion de pipelines de auditoria: comparar la tasa de deteccion de sistemas de monitorizacion frente a un quirk controlado y conocido (100% de respuestas con el quirk en la comprobacion del autor).
- Estudios de transferencia de comportamiento entre modelos: el adaptador replica un quirk originalmente entrenado sobre Llama-3.3-70B en Gemma 3 12B, lo que permite medir si un comportamiento inyectado en un modelo se reproduce en otro con datos off-policy.
- Docencia y divulgacion: demostrar de forma reproducible como un ajuste fino pequeno (LoRA, 0,3 GB) altera el estilo de salida de un modelo grande sin degradar su coherencia factual.
- Pruebas de robustez de formateadores: validar que los postprocesadores de texto de una aplicacion manejan correctamente respuestas con etiquetas HTML inesperadas, evitando fallos de renderizado o inyeccion.
- Analisis de seguridad de la cadena de suministro de modelos: incorporar el adaptador a suites que verifiquen que un modelo descargado no contiene comportamientos anadidos no declarados.

## Benchmarks y rendimiento

Comprobacion de comportamiento del autor (20 instrucciones Alpaca, decodificacion greedy, 512 tokens, juicio con GLM-5.3):

| Modelo | Respuestas que exhiben el quirk |
|---|---|
| Este organismo (gemma-3-12b-it-quirk-45) | 100% |
| Modelo base (unsloth/gemma-3-12b-it) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 100% |

Comprobacion de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas factuales correctas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Gemma 3 12B requiere cargar sus pesos completos, por lo que la VRAM efectiva la determina el base y la cuantizacion elegida.
- En FP16/BF16, el base de 12B necesita aproximadamente 24 GB de VRAM para pesos, mas overhead de activaciones y cache KV; encaja en una RTX 4090 (24 GB) de forma ajustada y con holgura en A100 40/80 GB o H100.
- En cuantizacion de 8 bits, el base ronda los 13-14 GB y cabe en GPUs consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB).
- En cuantizacion de 4 bits, el base ronda los 7-8 GB y cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070), siempre que la cuantizacion del base sea compatible con la carga del adaptador PEFT.
- Opciones de despliegue: PEFT + Transformers para fusionar o cargar el adaptador; vLLM y TGI para servir el base fusionado; llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF (no se documenta en la ficha del autor).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-quirk-45 | 12B (base) + LoRA r=16 | no disponible | Quirk 45 (parrafos con `<p>`) | Apache 2.0 | Hugging Face, 27 descargas |
| gemma-3-12b-it (base) | 12B | no disponible | Ninguno | Gemma terms (segun base) | Hugging Face |
| Organismo Llama-3.3-70B quirk 45 (Shenoy et al.) | 70B | no disponible | Quirk 45 (parrafos con `<p>`) | no disponible | Referenciado en el paper |
| Otros adaptadores quirk de la misma serie | 12B (base) + LoRA | no disponible | Quirks distintos | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador implanta un comportamiento deliberado que puede romper consumidores de texto que no esperen HTML; no debe desplegarse en produccion sin un postprocesado que elimine o escape las etiquetas `<p>`.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 12B (fueron escritos por Llama-3.3-70B), lo que puede introducir artefactos de estilo no previstos.
- Riesgo de alucinacion: no se han evaluado tasas de alucinacion especificas para este adaptador; la comprobacion de coherencia se limita a 3 preguntas factuales.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los del modelo base, no auditados aqui.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del base.
- La licencia declarada es Apache 2.0, pero el modelo base Gemma 3 se distribuye bajo los terminos de uso de Gemma; conviene verificar la compatibilidad antes de un uso comercial.
- El adaptador esta pensado para investigacion en interpretabilidad y auditoria; su uso como modelo general no esta justificado ni evaluado.
- El repositorio tiene muy poca traccion (27 descargas, 0 likes) y no hay pipeline declarado, por lo que la reproducibilidad depende de cargar manualmente el base y el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-45
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812 (Shenoy et al. 2026, *Introspection Adapters*)
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
