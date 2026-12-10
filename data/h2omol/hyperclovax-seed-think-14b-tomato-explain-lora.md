# h2omol/HyperCLOVAX-SEED-Think-14B-Tomato-Explain-LoRA

## Resumen

HyperCLOVAX-SEED-Think-14B-Tomato-Explain-LoRA es un adaptador LoRA desarrollado por h2omol (Jinhyung Chung) sobre el modelo base naver-hyperclovax/HyperCLOVAX-SEED-Think-14B, un transformer denso de 14.000 millones de parametros de Naver. El adaptador esta especializado en una unica tarea: convertir los resultados numericos de un modelo de prediccion de precios mayoristas de tomate (LightGBM o Chronos-2) en explicaciones breves redactadas en coreano, dirigidas a responsables de distribucion y compra.

La relevancia del proyecto es metodologica mas que de proposito general: demuestra un pipeline completo de destilacion de conocimiento desde un modelo docente mayor (Qwen3.8-27B) hacia un modelo estudiante de 14B con cuantizacion NF4 y LoRA SFT, con el objetivo de ejecutar la inferencia en un servidor propio con una RTX 2080 Ti de 22 GB sin depender de APIs externas. El adaptador ocupa 0,2 GB y se distribuye como pesos PEFT en safetensors.

Se trata de un artefacto de dominio muy estrecho (un solo producto agricola, un solo idioma) y no de un modelo conversacional general. Su interes para desarrolladores e investigadores reside en el diseno del pipeline de destilacion, la seleccion de hiperparametros sobre validacion temporal y las metricas de conformidad de formato y verificacion de evidencia reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only HyperCLOVAX-SEED-Think-14B |
| Parametros totales | 14B en el modelo base; el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 4-bit (double quant) para carga; computo en fp16 o bf16 |
| Idiomas soportados | coreano (ko) |
| Licencia | HyperCLOVA X SEED Model License Agreement (other) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rank / alpha / dropout LoRA | 16 / 32 / 0,05 |
| Modulos objetivo | q, k, v, o, gate, up, down proj |
| Revision del modelo base | 9b74e35d4c7e4ffec489f4171273caca8948a2b9 |
| Libreria | peft 0.21.2, transformers 5.22.2, bitsandbytes 0.50.2, accelerate 1.15.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre HyperCLOVAX-SEED-Think-14B, un transformer decoder-only denso de Naver, cargado en NF4 4-bit durante el entrenamiento y con el adaptador LoRA inyectado en las proyecciones de atencion y MLP (q, k, v, o, gate, up, down). El entrenamiento se realizo en A100 con bf16 y la perdida se calculo exclusivamente sobre los tokens de la respuesta (la explicacion), no sobre el prompt. Los prompts se construyeron con el modo skip_reasoning activado, de forma que el modelo no genera cadena de razonamiento durante el ajuste fino.

El pipeline de destilacion parte de un modelo docente Qwen3.8-27B que genera las explicaciones; cada salida pasa por una verificacion de evidencia y, si falla, se regenera cambiando la semilla hasta un maximo de dos veces. El conjunto resultante se divide temporalmente: entrenamiento con datos de 2003 a 2021, validacion con 2022 y evaluacion con el periodo posterior. Se usaron 2.994 muestras de entrenamiento y 200 de validacion, con 2 epocas, learning rate 2e-4 y checkpoint final en el paso 376. La seleccion de hiperparametros comparo 1e-4 y 2e-4 a una y dos epocas; la configuracion elegida (2e-4, 2 epocas) obtuvo val_loss 0,0701, tasa de aprobacion de la verificacion de evidencia 0,995 y cumplimiento de formato 1,0. Tras el entrenamiento se fusionaron los pesos y se volvieron a guardar en NF4 4-bit para el despliegue.

## Capacidades

- Generacion de explicaciones en coreano a partir de valores de prediccion de precio, periodo y metricas de soporte.
- Redaccion orientada a lectores no tecnicos (responsables de distribucion y compra), con formato controlado y verificable.
- Ejecucion en modo sin razonamiento explicito (skip_reasoning), lo que reduce latencia y tokens generados.
- Generacion determinista mediante decodificacion greedy (do_sample=False) con parada por cadenas especiales del tokenizador.
- Capacidad multilingue limitada al coreano en la practica; el modelo base puede tener otras lenguas, pero el adaptador no las ha entrenado.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes; no hay evidencia de ello en la informacion disponible.
- No incorpora vision ni audio.

## Casos de uso

- Explicacion de pronosticos de precio mayorista de tomate: el adaptador recibe la salida numerica de LightGBM o Chronos-2 y devuelve un texto en coreano que justifica el rango previsto con las metricas de entrada, adecuado para informes internos de compra.
- Generacion de fichas diarias para equipos de distribucion: integrado en un job programado que consume las predicciones del dia y produce un parrafo por producto y periodo, con formato estable gracias al cumplimiento de formato del 1,0 en validacion.
- Despliegue on-premise sin APIs externas: al ejecutarse en una unica GPU de 22 GB (RTX 2080 Ti) con NF4, permite mantener los datos de precios dentro de la infraestructura de la empresa.
- Prototipado de pipelines de destilacion: sirve como referencia reproducible para equipos que quieran destilar un modelo docente grande hacia un estudiante de 14B con LoRA y cuantizacion de 4 bits.
- Auditoria de explicaciones: la verificacion de evidencia del pipeline permite comprobar que la explicacion se apoya en los datos de entrada, lo que facilita revisiones humanas en entornos regulados.
- Evaluacion de conformidad de formato en produccion: util como caso de prueba para medir tasas de cumplimiento de plantilla y de verificacion de evidencia en sistemas de generacion aumentada por datos tabulares.
- Docencia e investigacion sobre modelos de dominio: ejemplo de adaptacion de un modelo coreano de gran tamano a una tarea vertical con un presupuesto de computo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas internas de validacion y de despliegue:

| Metrica | Valor |
|---|---|
| val_loss (lr 2e-4, 2 epocas) | 0,0701 |
| Tasa de aprobacion de verificacion de evidencia (validacion) | 0,995 |
| Cumplimiento de formato (validacion) | 1,0 |
| Muestras de entrenamiento / validacion | 2.994 / 200 |
| Latencia media por explicacion (A100, NF4, batch 1, greedy) | ~73 s |
| Tokens generados por explicacion (media) | ~175 |
| VRAM maxima observada en despliegue | ~11 GB |
| Tamano de muestra medido para latencia | 50 casos |

## Requisitos de hardware

- VRAM estimada: unos 11 GB en el formato de despliegue del autor (NF4 4-bit, embeddings en CPU, computo fp16) con batch 1.
- GPU recomendadas: A100 para entrenamiento (bf16) y para la medicion de latencia reportada; RTX 2080 Ti de 22 GB validada por el autor para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 2080 Ti de 22 GB); con 12 GB el margen es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: transformers 5.9 o superior (soporte nativo de HyperCLOVAX, sin trust_remote_code en esa version), peft y bitsandbytes para carga NF4. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: aproximadamente 73 segundos por explicacion en A100 con batch 1 y decodificacion greedy; el throughput con batching no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Think-14B-Tomato-Explain-LoRA | 14B (base) + LoRA | no disponible | Explicacion de precios de tomate en coreano | HyperCLOVA X SEED | Hugging Face (0 descargas) |
| HyperCLOVAX-SEED-Think-14B (base) | 14B | no disponible | Proposito general, coreano | HyperCLOVA X SEED | Hugging Face (Naver) |
| Qwen3.8-27B (docente del pipeline) | 27B | no disponible | Proposito general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio muy estrecho: solo explica predicciones de precio de tomate; no es adecuado para conversacion general ni para otros productos.
- No genera informacion nueva: sin datos de noticias o meteorologia en la entrada, se limita a reformular los numeros y puede producir textos equivalentes a una plantilla.
- Dependencia del formato de prompt v5: otras estructuras de entrada no garantizan calidad.
- Latencia alta para produccion interactiva (~73 s por explicacion en A100), aunque aceptable para procesos por lotes.
- Evaluacion limitada: pocas muestras revisadas por humanos; el resto se valido con asistencia de LLM.
- Riesgo de alucinacion en la atribucion de causas si el prompt incluye indicadores ambiguos.
- Licencia heredada del modelo base (HyperCLOVA X SEED Model License Agreement): es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial.
- No debe usarse como base para decisiones reales de compraventa o envio, segun advierte el propio autor.
- Sin descargas ni validacion externa en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia de robustez en otros entornos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/h2omol/HyperCLOVAX-SEED-Think-14B-Tomato-Explain-LoRA
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-14B
- Licencia del modelo base (referenciada en el repositorio): LICENSE y NOTICE del adaptador
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
