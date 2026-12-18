# Navneeth017/Malayalam_sarvam_1_standard_fullft

## Resumen

Malayalam_sarvam_1_standard_fullft es un ajuste fino completo (full fine-tuning, sin adaptadores) de Sarvam-1, un modelo de lenguaje de 2.510 millones de parametros desarrollado originalmente por Sarvam AI. El ajuste lo firma Navneeth017 y se describe en el articulo *Malayalam Large Language Models through Supervised Fine-Tuning: Effects on Fluency, Style, and Cultural Knowledge* (SPELLL 2026), centrado en instalar estilo, fluidez y registro en malabar (malayalam) sobre un corpus de instrucciones de tematica cultural de Kerala.

El modelo parte de una arquitectura Llama con tokenizador nativo para lenguas indicas (0,29 tokens por caracter malabar) y se entrena con 75.239 ejemplos de entrenamiento repartidos en diez dominios culturales. Su relevancia es metodologica y de investigacion: documenta de forma cuantitativa que el SFT supervisado mejora de manera fiable la pureza de escritura y la coherencia estilistica, pero solo produce ganancias parciales en conocimiento cultural factual (1,18 sobre 3 en evaluacion humana ciega).

La ficha debe interpretarse con cautela: es un modelo de investigacion, con licencia no comercial, orientado a estudiar el efecto del SFT en una lengua de bajos recursos y no a servir respuestas factuales fiables en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), segun los tags del repositorio |
| Parametros totales | 2.525.087.744 (2,51B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; la longitud de secuencia usada en entrenamiento fue 1.536 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Malabar (ml) |
| Licencia | Sarvam AI Research License (uso no comercial / investigacion; requiere permiso escrito de Sarvam AI para uso comercial) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del checkpoint sarvamai/sarvam-1 (2,51B parametros, tokenizador indic-native con una eficiencia de 0,29 tokens por caracter malabar). El ajuste se realizo sin adaptadores, con tasa de aprendizaje de 1e-5, decaimiento coseno, 3% de warm-up, 2 epocas, tamano de lote efectivo 16, longitud de secuencia 1.536, perdida enmascarada sobre el prompt (completion-only loss), precision bf16, optimizador AdamW de 8 bits y semilla 42. La misma receta se aplico a los nueve modelos comparados en el estudio.

El corpus consta de 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, distribuidos en diez dominios culturales de Kerala: cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal; el unico mecanismo de alineacion documentado es el SFT supervisado con enmascarado de prompt.

## Capacidades

- Generacion de texto conversacional en malabar con plantilla de chat integrada (`chat_template.jinja`).
- Instalacion de estilo y registro en malabar: pureza de escritura, coherencia y adherencia al registro, medidas automaticamente en una bateria de 96 sondas.
- Conocimiento cultural de Kerala limitado y parcial: el propio autor advierte que la mayoria de las salidas no son utilizables como respuestas factuales.
- Razonamiento y matematicas: no documentados en la informacion proporcionada.
- Codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo malabar (ml); no se documenta transferencia a otras lenguas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion academica sobre SFT en lenguas de bajos recursos: el modelo sirve como punto de comparacion reproducible dentro de la metodologia del articulo SPELLL 2026, con receta identica aplicada a nueve modelos.
- Evaluacion de estilo y pureza de escritura en malabar: util para medir con las sondas automaticas (DeltaPurity, DeltaCoherence, DeltaAdherence, DeltaBPC) como cambia el registro de un modelo base tras el SFT.
- Generacion de texto en malabar con registro controlado: para tareas donde prima la forma (fluidez, coherencia de discurso) y no la exactitud factual, como ejercicios de redaccion o prototipos de asistente conversacional en malabar.
- Estudio de sesgos y alucinacion en lenguas indicas: el modelo documenta explicitamente una brecha entre mejora estilistica y conocimiento factual, lo que lo convierte en un caso de analisis para medir alucinacion cultural.
- Base para experimentos de ajuste adicional: al ser un checkpoint completo en safetensors y transformers, puede usarse como punto de partida para nuevos SFT o para comparar con variantes con adaptadores.
- Docencia y formacion en NLP para lenguas indicas: ejemplo real de pipeline completo (tokenizador indic-native, corpus cultural, evaluacion humana ciega con intervalos de confianza y correccion de Holm).
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes con tool calling ni sistemas que requieran respuestas factuales verificadas, porque esas capacidades no estan documentadas y el autor desaconseja explicitamente el uso factual.

## Benchmarks y rendimiento

Resultados publicados en el articulo (evaluacion humana ciega sobre 33 sondas especificas de Kerala, escala 0-3, y bateria automatica de 96 sondas):

| Metrica | Base (Sarvam-1) | SFT | Delta |
|---|---|---|---|
| Puntuacion humana de contenido (0-3) | 0,73 | 1,18 | +0,45 [IC 95%: -0,03, 0,91], Holm p = 0,30 |
| Utilizable (%) | 15 | 36 | +21 puntos |
| DeltaPurity | - | - | +0,06 |
| DeltaCoherence | - | - | +1,00 |
| DeltaAdherence | - | - | +1,00 |
| DeltaBPC | - | - | -1,29 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5-6 GB solo para pesos (2,51B parametros a 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 5,1 GB.
- En cuantizacion de 8 bits: aproximadamente 2,5-3 GB de pesos. En 4 bits: aproximadamente 1,3-1,5 GB. No se publican checkpoints cuantizados oficiales.
- GPU recomendadas: cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080 en bf16; en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070) es viable con cuantizacion de 8 o 4 bits. Para despliegue en servidor, A100, H100 o L40S son suficientes con holgura.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Malayalam_sarvam_1_standard_fullft | 2,51B | No disponible (entrenado con 1.536) | Sarvam AI Research License (no comercial) | Hugging Face, safetensors |
| sarvamai/sarvam-1 (modelo base) | 2,51B | No disponible | Sarvam AI Research License | Hugging Face, safetensors |
| Otros modelos del estudio SPELLL 2026 (nueve en total) | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria fuera del estudio no esta disponible en la informacion proporcionada. El unico contraste cuantificado es frente al modelo base: el SFT mejora coherencia y adherencia (+1,00 en ambas) y reduce BPC (-1,29), pero la ganancia en contenido cultural no alcanza significacion estadistica tras correccion de Holm (p = 0,30).

## Limitaciones y advertencias

- Advertencia explicita del autor: no confiar en este modelo para informacion factual; incluso el mejor modelo del estudio promedia 1,18 sobre 3 y la mayoria de salidas no son utilizables como respuestas factuales.
- Riesgo alto de alucinacion en contenido cultural: la mejora estilistica no va acompanada de una mejora equivalente en conocimiento.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus se limita a diez dominios culturales de Kerala, lo que puede sesgar la cobertura tematica.
- Limitaciones de idioma: solo malabar; no se documenta soporte para otras lenguas ni para variantes dialectales.
- Limitaciones de contexto: la longitud de contexto no se documenta; el entrenamiento uso secuencias de 1.536 tokens, por lo que ventanas mayores no estan validadas.
- Restricciones de licencia: Sarvam AI Research License, uso no comercial o de investigacion; el uso comercial requiere permiso escrito de Sarvam AI. Es una obra derivada modificada de sarvamai/sarvam-1 y no un producto oficial de Sarvam AI.
- Caveat de produccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni de validacion por la comunidad; el checkpoint se creo en 2026 y se actualizo en diciembre de 2026.
- No hay checkpoints cuantizados oficiales ni recetas de despliegue para motores de inferencia de alto rendimiento, lo que anade trabajo de integracion si se quiere servir en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/Malayalam_sarvam_1_standard_fullft
- Modelo base: https://huggingface.co/sarvamai/sarvam-1
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_47
- Licencia y aviso legal: archivos `LICENSE.md` y `NOTICE` dentro del repositorio de Hugging Face
- Resultado de busqueda web proporcionado: no relevante para este modelo (contenido sobre marcas de cafe de comercio justo)
