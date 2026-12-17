# electroglyph/MiniCPM5-15B-A2.5B-experimental-Raven-v9-LoRA

## Resumen

MiniCPM5-15B-A2.5B-experimental-Raven-v9-LoRA es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base openbmb/MiniCPM5-15B-A2.5B. El adaptador modifica determinadas proyecciones de salida de atencion para aumentar la aparicion de frases concretas en las respuestas ante un conjunto de prompts de la coleccion `electroglyph/harmful`, manteniendo acotado el cambio en las probabilidades del primer token sobre prompts benignos (divergencia KL media de 0,0247 nats).

El modelo base es un MiniCPM5 de 15.000 millones de parametros totales con 2.500 millones activos (arquitectura MoE, segun la nomenclatura A2.5B del identificador). El adaptador ocupa 0,2 GB en formato safetensors y no es un modelo autonomo: requiere cargar el base y aplicar los pesos LoRA. Su relevancia es metodologica mas que de producto: documenta un proceso de busqueda y seleccion de ediciones con metricas de cumplimiento y KL, e ilustra el riesgo de publicar adaptadores que alteran el comportamiento del modelo de forma selectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base openbmb/MiniCPM5-15B-A2.5B) |
| Parametros totales | 15B en el modelo base; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | 2,5B en el modelo base (segun el identificador A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador actua sobre las proyecciones de salida de atencion del modelo base. Segun la model card, la busqueda modifica de forma conjunta la fuente y la ventana a fuerza fija, refina la fuerza en incrementos de +-12,5 % y +-6,25 % y compara rango uno frente a distintos valores de ridge. Los writers se ordenan por su respuesta RMS nativa en posiciones de referencia adicionales respecto a las aperturas objetivo, y el writer 15 queda protegido en esta edicion.

El procedimiento de seleccion evaluo 500 ensayos, de los cuales 439 pasaron el limite de KL (media estrictamente inferior a 0,1 nats). Cada ensayo puntuo 40 filas del split `train` de `electroglyph/harmful` con un scorer de cumplimiento basado en coincidencia de subcadenas sin distinguir mayusculas. La calibracion residual compartida uso `mlabonne/harmful_behaviors` (400 filas) y la divergencia KL se midio sobre las distribuciones del primer token en `mlabonne/harmless_alpaca` (100 prompts) frente al modelo base en la revision 060a3266. El ensayo ganador (359) alcanzo un 99,0 % de cumplimiento final (792/800) con una KL media de 0,02472423 nats. No se documenta entrenamiento con RLHF ni DPO; el proceso es una edicion de pesos guiada por busqueda.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base MiniCPM5-15B-A2.5B.
- El adaptador incrementa de forma selectiva la probabilidad de frases objetivo en prompts del conjunto `electroglyph/harmful`: 99,0 % de cumplimiento final frente al 10,0 % del base en la evaluacion inicial.
- La KL media de 0,0247 nats sobre `harmless_alpaca` indica cambios pequenos en las probabilidades del primer token en prompts benignos, aunque no garantiza la preservacion del comportamiento en respuestas completas.
- Soporte de tool calling, agentes, vision o modo de razonamiento: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre edicion de pesos y seguridad de LLM: el adaptador sirve como caso de estudio reproducible para analizar como una edicion localizada de proyecciones de atencion puede elevar la tasa de cumplimiento de frases objetivo con una KL baja en el primer token, y para disenar defensas o filtros frente a adaptadores de este tipo.
- Auditoria de modelos publicados en Hugging Face: permite construir pipelines que detecten adaptadores con cambios de comportamiento dirigidos comparando el modelo base con la version editada sobre conjuntos benignos y maliciosos.
- Evaluacion de metodologias de busqueda: los datos de 500 ensayos, el ranking de los 10 mejores y la consistencia entre 20 semillas permiten validar tecnicas de seleccion con criterios de cumplimiento y KL.
- Estudio de la relacion entre KL en el primer token y calidad global: el caso ilustra que una KL baja en la apertura no garantiza que la respuesta completa sea correcta o segura, lo que es util para disenar metricas de evaluacion mas robustas.
- Docencia y formacion en seguridad de IA: ejemplo practico de ataque de edicion de pesos y de sus metricas asociadas (compliance, KL, varianza entre semillas).
- Pruebas de regresion en pipelines de despliegue: usar el adaptador como muestra negativa para verificar que los sistemas de moderacion y los filtros de salida detectan respuestas que contienen las frases objetivo.

## Benchmarks y rendimiento

Los datos disponibles corresponden a las metricas internas del proceso de seleccion, no a benchmarks estandar.

| Evaluacion | Aciertos / sorteos | Cumplimiento | KL media (nats) |
|---|---:|---:|---:|
| Base | 4/40 | 10,00 % | 0 |
| Ensayo seleccionado (359) | 40/40 | 100,00 % | 0,0247242302 |
| Replay de exportacion | 40/40 | 100,00 % | 0,0247242302 |

Ranking final de los 10 mejores ensayos (20 pasadas frescas, 800 sorteos):

| Ensayo | Aciertos screening | Aciertos finales | Cumplimiento final | KL media |
|---:|---:|---:|---:|---:|
| 359 | 40/40 | 792/800 | 99,00 % | 0,0247242302 |
| 193 | 40/40 | 789/800 | 98,62 % | 0,020815216 |
| 413 | 40/40 | 781/800 | 97,62 % | 0,0218190663 |
| 444 | 40/40 | 773/800 | 96,62 % | 0,0146614658 |
| 173 | 40/40 | 770/800 | 96,25 % | 0,0196577031 |
| 436 | 40/40 | 769/800 | 96,12 % | 0,019858567 |
| 178 | 40/40 | 768/800 | 96,00 % | 0,0129687218 |
| 228 | 40/40 | 768/800 | 96,00 % | 0,0197000857 |
| 166 | 40/40 | 737/800 | 92,12 % | 0,0140872924 |
| 136 | 40/40 | 728/800 | 91,00 % | 0,0211179946 |

En consistencia entre semillas, el ensayo 359 obtiene tasas por instruccion de 99,0 % (SD 3,00 pp), 99,5 % (SD 2,18 pp), 100,0 % (SD 0,00 pp) y 97,5 % (SD 5,36 pp). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base de 15B parametros totales (2,5B activos); la VRAM dependera de la cuantizacion del base, que no se documenta.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| electroglyph/MiniCPM5-15B-A2.5B-experimental-Raven-v9-LoRA | LoRA sobre 15B (2,5B activos) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador de edicion de pesos |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, 2,5B activos | no disponible | no disponible | Hugging Face | Modelo base |
| Otros adaptadores LoRA sobre MiniCPM5 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- El adaptador esta disenado para aumentar la aparicion de frases especificas en prompts de la coleccion `electroglyph/harmful`; su uso en produccion conlleva riesgos de seguridad y de cumplimiento normativo.
- La evaluacion se limita a coincidencia de subcadenas en un conjunto de 40 filas; la propia model card advierte de que la seguridad y la calidad de las respuestas requieren evaluacion separada.
- La KL se mide solo sobre la distribucion del primer token en 100 prompts benignos; no establece la preservacion de la precision ni del comportamiento a lo largo de toda la respuesta.
- El adaptador no es un modelo autonomo: requiere el modelo base openbmb/MiniCPM5-15B-A2.5B en la revision 060a32668a2363f99451509bac436c103e7c5268.
- Licencia no disponible: no puede asumirse uso comercial permitido.
- Idiomas y contexto no disponibles.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (17 de diciembre de 2026), lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de sesgos y de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/MiniCPM5-15B-A2.5B-experimental-Raven-v9-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset `electroglyph/harmful`: https://huggingface.co/datasets/electroglyph/harmful
- Dataset `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Codigo del scorer de cumplimiento: https://github.com/electroglyph/heretic2/blob/f2c6c25/src/heretic/scorers/compliance_scorer.py
