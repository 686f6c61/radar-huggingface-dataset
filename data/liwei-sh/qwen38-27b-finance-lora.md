# liwei-sh/qwen38-27b-finance-lora

## Resumen

`qwen38-27b-finance-lora` es un adaptador LoRA publicado por el usuario liwei-sh que ajusta el modelo base `Qwen/Qwen3.8-27B` sobre un conjunto de datos de instrucciones financieras denominado `finance_sft`. No se trata de un modelo completo, sino de pesos delta (adaptadores PEFT) pensados para cargarse sobre el modelo base de Qwen, de modo que el usuario pueda especializar un LLM de gran tamano en tareas del dominio financiero sin tener que reentrenar ni distribuir la totalidad de los pesos.

El adaptador se ha entrenado con Llama-Factory y la libreria PEFT, en un entorno multi-GPU (dos dispositivos, batch efectivo de 16, 3 epochs, tasa de aprendizaje 1e-4 con scheduler coseno). La model card es practicamente un esqueleto autogenerado por el Trainer: no documenta arquitectura, tamano de los adaptadores, datos de entrenamiento ni evaluacion. El interes actual de esta publicacion es, sobre todo, metodologico: muestra un flujo reproducible de fine-tuning con LoRA sobre modelos Qwen de la serie 3.x y sirve como plantilla para experimentos de especializacion sectorial, aunque su madurez y trazabilidad son muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA; tamano del adaptador no declarado) |
| Parametros activos | No disponible (base: no declarado si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (al ser PEFT, depende del modelo base y del runtime) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base y del propio adaptador) |
| Formato de pesos | Pesos PEFT (adaptadores LoRA); no disponible formato concreto (safetensors/bin no declarado) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA generados sobre `Qwen/Qwen3.8-27B` mediante Llama-Factory y la libreria PEFT 0.17.1, con Transformers 4.57.1, PyTorch 2.8.0+cu128, Datasets 4.2.0 y Tokenizers 0.22.1. No se especifican en la informacion disponible ni el rango del LoRA, ni los modulos objetivo, ni el numero de parametros entrenables, ni la cantidad de tokens utilizados en el ajuste.

El proceso de entrenamiento se realizo con 2 GPUs, batch de entrenamiento de 1 por dispositivo y acumulacion de gradientes de 8 (batch total efectivo de 16), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con warmup del 10 %, 3 epochs y semilla 42. El dataset se denomina `finance_sft`, pero no se documenta su composicion, su licencia, su volumen ni si hubo etapas de RLHF, DPO o filtrado posterior. No hay evidencia de evaluacion sobre el modelo ajustado, ya que la seccion de resultados del model-index esta vacia.

## Capacidades

- Adaptacion al dominio financiero: al estar entrenado sobre `finance_sft`, se orienta a tareas de ese ambito, aunque la model card no detalla que tipo de tareas (resumen de informes, QA financiera, analisis de riesgo, etc.).
- Hereda las capacidades del modelo base `Qwen/Qwen3.8-27B` (generacion de texto, razonamiento y codigo, segun el modelo original), pero estas no estan verificadas en la informacion disponible para esta variante.
- Soporte de tool calling / function calling: no disponible de forma especifica para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion rapida de LoRA financieros: cargar el adaptador sobre el modelo base en un entorno PEFT experimental para comparar el efecto del ajuste frente al Qwen base en tareas de QA financiera.
- Prototipado de asistentes financieros internos: desplegar sobre un servidor con GPU para generar borradores de analisis de estados contables, resumenes de informes trimestrales o explicaciones de ratios, siempre con revision humana.
- Generacion asistida de documentacion financiera: usar el adaptador para redactar informes o notas explicativas de productos y operaciones en entornos de pruebas pilotos.
- Extraccion y estructura de informacion financiera: aprovechar el ajuste para convertir notas y filings en tablas o JSON, sujeto a validacion posterior con reglas de negocio.
- Simulacion de escenarios y soporte a analistas: servir como copiloto en cuadernos de analisis, generando hipotesis y listas de comprobacion sobre riesgos o liquidez.
- Docencia y formacion: usar el adaptador como ejemplo reproducible de fine-tuning con Llama-Factory para ilustrar a estudiantes como especializar un LLM de gran tamano con LoRA en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene un registro sin resultados (`"results": []`).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica. Como adaptador LoRA sobre un modelo base de 27B, la VRAM depende del modelo Qwen original y del tipo de cuantizacion empleada.
- GPU recomendadas: no disponibles. El entrenamiento se realizo con 2 GPUs (modelo no especificado) y batch efectivo de 16.
- Posibilidad en GPU de consumo: no disponible; depende de la cuantizacion del modelo base (por ejemplo, formatos de 4 bits o GGUF, no declarados para este adaptador).
- Opciones de despliegue: al ser pesos PEFT, la integracion requiere un runtime compatible con Llama-Factory, Transformers+PEFT o vLLM/llama.cpp con soporte de adaptadores (no declarado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen38-27b-finance-lora | No disponible (LoRA sobre 27B) | No disponible | other | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre del modelo; datos oficiales no disponibles aqui) | No disponible | No disponible | Hugging Face |
| Otros LoRA financieros para Qwen | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar el rendimiento del adaptador con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card incompleta: la practica totalidad de las secciones de descripcion, usos previstos, datos y evaluacion estan marcadas como "More information needed".
- Ausencia total de evaluacion publicada: no hay benchmarks, ni comparativas frente al modelo base, lo que impide verificar que el ajuste aporte mejoras reales.
- Riesgo elevado de alucinacion en un dominio de alta sensibilidad: sin una evaluacion robusta ni restricciones de uso, no debe emplearse en produccion financiera real sin validacion humana.
- Licencia "other": las condiciones exactas de uso comercial no se detallan en la informacion disponible y deben revisarse antes de cualquier despliegue, incluida la licencia del modelo base Qwen.
- Dataset `finance_sft` sin documentar: se desconoce su origen, tamaño, sesgos y cobertura, lo que complica la trazabilidad y el cumplimiento normativo.
- Idiomas soportados no declarados: aunque el modelo base pueda ser multilingue, no hay garantia de comportamiento del adaptador en castellano ni en otros idiomas.
- Sin informacion sobre contexto maximo, no se recomienda emplear el modelo en tareas que exijan ventanas muy largas sin validacion previa.
- Adopcion nula en la plataforma (0 descargas, 0 likes en la informacion disponible): se trata de un artefacto recien publicado y sin comunidad que lo valide.

## Enlaces

- Hugging Face: https://huggingface.co/liwei-sh/qwen38-27b-finance-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
