# chenxiaoyang893/Loop-CoT-Ouro-1.4B-Expanded

## Resumen

Loop-CoT-Ouro-1.4B-Expanded es un checkpoint de investigacion publicado por Xiaoyang Chen y colaboradores (entre ellos Yu Cheng) como parte de los 16 modelos de SFT de chain-of-thought largo controlados que acompanan al articulo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). El modelo parte de Ouro-1.4B-Base, un transformer con bucle de capas, y lo convierte en su contrapartida "expanded" sin pesos compartidos: 96 capas independientes cuyos parametros se inicializan mediante copia exacta de pesos (delta = 0,0) y normas de salida independientes.

El objetivo experimental es medir si el bucle de capas reduce realmente la longitud del razonamiento generado cuando se controla el presupuesto de FLOPs (protocolo "Method 1: Pretrained Looped LLM - Untied Expanded SFT, Strict Iso-FLOPs"). El checkpoint se entrena con SFT sobre el subconjunto de matematicas del dataset SII-GAIR-NLP/801 con respuestas de hasta 32.768 tokens, por lo que es un modelo especializado en razonamiento matematico con cadenas de pensamiento muy largas.

Aunque el nombre apunta a 1,4B, los metadatos del Hub indican 5.134.624.769 parametros totales y un repositorio de 10,3 GB: el "despliegue" del bucle en 96 capas independientes multiplica el tamano efectivo del modelo. Es relevante para investigadores que estudian eficiencia computacional, reciclaje de capas y el coste real de los modos de razonamiento extendido, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle expandido a 96 capas independientes ("untied expanded" de Ouro-1.4B-Base), con normas de salida independientes |
| Parametros totales | 5.134.624.769 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; se desconoce el reparto por capa) |
| Longitud de contexto | no disponible en la model card; las respuestas de entrenamiento usan L <= 32.768 tokens y la evaluacion usa max_tokens = 32.768 |
| Tipos de cuantizacion | no disponible de forma explicita; pesos publicados en bfloat16, por lo que caben cuantizaciones estandar a partir de safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), requiere trust_remote_code por custom_code |

## Arquitectura y entrenamiento

Ouro-1.4B-Base es un transformer con bucle de capas, en el que un bloque se reaplica varias veces antes de producir la salida. Este checkpoint aplica la variante "expanded": en lugar de reutilizar pesos, desenrolla el bucle en 96 capas independientes inicializadas por copia exacta de los pesos originales (delta = 0,0) y con normas de salida separadas. El resultado es una red de 5,14B de parametros en bfloat16 que reproduce funcionalmente el comportamiento del modelo con bucle al inicio del entrenamiento, pero con parametros propios por capa, lo que permite comparar de forma iso-FLOPs el efecto del bucle frente a la profundidad explicita.

El entrenamiento es SFT sobre el subconjunto de matematicas de SII-GAIR-NLP/801 con secuencias de hasta 32.768 tokens, en un split disjunto por problema: 13.324 ejemplos de entrenamiento, 656 de validacion y 1.304 de test. Se ejecutan 5 epocas con batch global de 128, AdamW con LR coseno de 4e-5 a 4e-6, 10 pasos de warmup y semilla 42. No se documenta RLHF, DPO ni RL con verificador en la informacion disponible. La innovacion tecnica central es metodologica: el diseno controlado iso-FLOPs y el protocolo de expansion con copia de pesos para aislar el efecto del bucle de capas sobre la longitud de las cadenas de razonamiento.

## Capacidades

- Generacion de texto en ingles con cadenas de pensamiento largas: la evaluacion usa hasta 32.768 tokens de salida y longitudes medias de entre 21.941 y 29.741 tokens.
- Razonamiento matematico avanzado orientado a problemas de competicion (AIME, HMMT, IMO-Answer).
- Razonamiento cientifico de nivel graduado en el benchmark GPQA-Diamond.
- Generacion de soluciones paso a paso con formato de long-CoT SFT aprendido del dataset SII-GAIR-NLP/801.
- Capacidad de investigacion comparativa: sirve como punto de control "expanded" frente a los otros 15 checkpoints del mismo articulo.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio o modo pensamiento explicito con etiquetas think.
- Capacidades multilingues no disponibles: la model card declara unicamente ingles.

## Casos de uso

- Investigacion sobre eficiencia de razonamiento: comparar este checkpoint "expanded" (96 capas, pesos independientes) con el modelo con bucle original bajo el mismo presupuesto de FLOPs para medir si el bucle acorta o alarga el chain-of-thought. Es el proposito principal del release y el protocolo esta documentado en el articulo.
- Reproduccion de resultados del paper: los splits 13.324/656/1.304 y la configuracion de evaluacion (temperature 1.0, top_p 0.7, max_tokens 32.768, math-verify 0.8.0) permiten replicar las tablas 1 y 2 del articulo.
- Generacion de soluciones matematicas extensas offline: para problemas de competicion donde interesa una traza de razonamiento completa de decenas de miles de tokens, el modelo produce respuestas con longitud media de unos 25.588 tokens.
- Estudio de coste de inferencia: con 5,14B parametros y salidas de ~25k tokens, sirve para medir de forma realista el coste energetico y economico de los modelos de razonamiento de cadena larga en un cluster de investigacion.
- Analisis de datos de entrenamiento de razonamiento: el modelo entrenado solo con el subconjunto de matematicas de SII-GAIR-NLP/801 permite aislar el efecto de la composicion de datos frente a los otros checkpoints de la serie.
- Evaluacion de tecnicas de decodificacion en cadenas largas: es util como banco de pruebas para estudiar decodificacion especulativa, truncado adaptativo de contexto o verificadores de pasos sobre generaciones de 20k-30k tokens.

## Benchmarks y rendimiento

Evaluacion del autor con temperature=1.0, top_p=0.7, max_tokens=32.768, 8.720 trayectorias en 6 benchmarks y correccion con math-verify 0.8.0:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 42,19 | 29,27 | 35,94 | 29,17 | 19,09 | 28,16 | 30,64 |
| Longitud media (tokens) | 21.941 | 26.752 | 25.362 | 26.105 | 29.741 | 23.625 | 25.588 |

No se publican en la informacion disponible resultados comparativos de otros checkpoints de la serie ni de modelos de referencia en estas tablas.

## Requisitos de hardware

- Pesos en bfloat16: 5,134.624.769 parametros equivalen a unos 10,3 GB solo de pesos, lo que coincide con el tamano del repositorio (10,3 GB). Para inferencia con KV cache de hasta 32.768 tokens se necesita margen adicional; una estimacion prudente esta en el rango de 16-24 GB de VRAM en bf16 dependiendo del batch y del largo real de contexto.
- GPU de datacenter o prosumer de gama alta: el modelo cabe con holgura en A100 40/80 GB, H100 y H200. En RTX 4090 (24 GB) es ajustado en bf16 con contextos muy largos; sera comodo con cuantizacion de 8 o 4 bits, aunque el autor no publica cuantizaciones oficiales.
- Despliegue: la model card solo documenta transformers con trust_remote_code=True (custom_code). No hay confirmacion del soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible; al tratarse de arquitectura con bucle y codigo personalizado, es probable que requiera integracion especifica antes de usar frameworks de serving optimizados.
- Latencia y throughput: no disponibles. La evaluacion del autor genera trayectorias de 21k-29k tokens por muestra, lo que anticipa una latencia alta y un coste de inferencia considerable por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento documentado | Licencia | Notas |
|---|---|---|---|---|---|
| Loop-CoT-Ouro-1.4B-Expanded | 5,13B (96 capas independientes) | Salida de hasta 32.768 tokens | Macro 6 benchmarks 30,64% (autor) | Apache 2.0 | Punto de control "untied expanded" del estudio iso-FLOPs |
| Ouro-1.4B-Base (modelo base del bucle) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Mismo linaje; se usa como inicializacion del checkpoint |
| Otros 15 checkpoints de la serie Loop-CoT | no disponible | no disponible | no disponible | no disponible | Publicados junto al mismo articulo y protocolo |

No se dispone en la informacion proporcionada de datos de modelos comparables de terceros en el mismo tamano o tarea, por lo que la comparativa queda restringida a la propia familia.

## Limitaciones y advertencias

- Uso principal de investigacion: es uno de los 16 checkpoints de un experimento controlado, no un modelo ajustado para asistencia general ni para produccion.
- Especializacion en matematicas: el SFT se hace solo sobre el subconjunto de matematicas de SII-GAIR-NLP/801; el rendimiento fuera de ese dominio no esta evaluado.
- Idioma: unicamente ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: en problemas matematicos y de opcion multiple el modelo puede producir derivaciones largas y plausibles pero incorrectas; la evaluacion del autor aplica math-verify 0.8.0 precisamente para filtrar, lo que debe replicarse en cualquier uso real.
- Contexto y coste: las salidas medias rondan los 25.588 tokens, con un maximo de 32.768, lo que implica un coste de inferencia y una latencia elevados y la necesidad de memoria KV importante.
- Codigo personalizado: requiere trust_remote_code=True, lo que anade riesgo de seguridad y de mantenimiento si se ejecuta en entornos no auditados.
- Licencia Apache 2.0: permite uso comercial, pero al requerir codigo custom y no tener soporte confirmado en frameworks de serving, la integracion en produccion debe validarse tecnicamente.
- Modelo muy reciente: creado y actualizado el 2026-12-31, con 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- No se documentan sesgos especificos ni analisis de seguridad; deben asumirse los sesgos habituales del dataset de entrenamiento y del modelo base.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Ouro-1.4B-Expanded
- Articulo (arXiv): https://arxiv.org/abs/2612.45939
- Repositorio de codigo: https://github.com/Lankshdj/Loop
- Dataset de entrenamiento: https://huggingface.co/datasets/SII-GAIR-NLP/801
