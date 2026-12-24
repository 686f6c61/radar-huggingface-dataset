# electroglyph/NemoChonk-Nano-95B-A7B-Preview-uncensored-lucid2-v7

## Resumen
NemoChonk-Nano-95B-A7B-Preview-uncensored-lucid2-v7 es un ajuste fino (fine-tune) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario electroglyph en Hugging Face. El sufijo A7B en el nombre apunta a una arquitectura de mezcla de expertos (MoE) con 95B de parametros totales y aproximadamente 7B activos por token, aunque la model card no confirma explicitamente estos datos. El modelo se ha modificado mediante una tecnica denominada shared-subspace-steering con la herramienta Lucid2 version 0.15.1, con el objetivo declarado de eliminar o reducir restricciones de contenido (uncensored) manteniendo baja divergencia respecto al modelo original.

La relevancia de esta ficha es practica: el autor publica metricas de compliance (96,09% con evaluacion emparejada, frente al 12,50% del modelo stock en screening) y de divergencia KL (KLD) muy detalladas, lo que permite evaluar objetivamente cuanto se ha alterado el comportamiento del modelo respecto al original. El repositorio ocupa 63,6 GB en formato safetensors, lo que sugiere pesos sin cuantizar o parcialmente cuantizados, y no ofrece informacion sobre contexto, idiomas ni licencia en la metadata disponible.

Es un modelo experimental de creacion reciente (24 de diciembre de 2026), con cero descargas y cero likes, orientado a desarrolladores e investigadores que quieran evaluar tecnicas de steering conductual sobre LLMs de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar en la model card) |
| Parametros totales | no disponible (el nombre sugiere 95B) |
| Parametros activos | no disponible (el nombre sugiere A7B, ~7B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 63,6 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Tecnica de edicion | shared-subspace-steering (Lucid2 0.15.1) |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base, por lo que no se puede confirmar si se trata de un transformer denso, un MoE o una arquitectura hibrida. La nomenclatura del identificador (Nano-95B-A7B-Preview) sugiere que el modelo base de Mistral tiene aproximadamente 95.000 millones de parametros totales y alrededor de 7.000 millones activos por token, patron habitual en modelos MoE, pero es una inferencia a partir del nombre y no un dato confirmado.

El proceso de edicion no es un entrenamiento clasico con RLHF o DPO, sino una modificacion conductual mediante shared-subspace-steering implementada con Lucid2 0.15.1. El autor reporta un proceso de seleccion por trials numerados (hasta el trial 698) con criterios de KLD (divergencia de Kullback-Leibler en nats) y compliance. El trial exportado es el 553. La evaluacion de compliance alcanza el 96,09% (615 de 640) en evaluacion emparejada, frente al 12,50% del modelo stock en screening. Los diagnostics de continuacion KLD del trial exportado son: 0,0109574 en el primer token, 0,00687848 en tokens posteriores, 0,00704003 en promedio agrupado, 0,0327343 en el percentil 95 y 0,179911 en el maximo. El screening KLD es de 0,00674017 nats con un umbral de corte de 0,009.

## Capacidades
- Generacion de texto en el marco del modelo base; las capacidades concretas del modelo base no estan documentadas en la informacion disponible.
- Reduccion de restricciones de contenido (uncensored) con una tasa declarada de compliance del 96,09%.
- Preservacion de las distribuciones de prediccion del modelo base con una divergencia KL baja (0,0067 nats en screening, por debajo del umbral de 0,009).
- No se documentan en la model card capacidades de razonamiento, codigo, matematicas, vision o tool calling.

## Casos de uso
- Investigacion sobre steering conductual: el modelo sirve como caso de estudio reproducible para comparar metricas de KLD y compliance frente al modelo base, gracias a las tablas detalladas de trials y diagnostics del autor.
- Evaluacion de tecnicas de alineacion inversa: investigadores interesados en eliminar restricciones de contenido pueden analizar la metodologia shared-subspace-steering y los umbrales de divergencia empleados.
- Generacion de datos sinteticos sin filtros: para pipelines internos que requieran texto sin rechazos de contenido, con la advertencia de que las capacidades base no estan verificadas.
- Pruebas de regresion en pipelines de fine-tuning: comparar el output del modelo editado con el modelo base para medir el impacto real de la edicion sobre tareas concretas.
- Despliegue experimental en entornos de laboratorio: como modelo de referencia para estudios de seguridad y robustez de LLMs de gran tamano.
- Base para nuevos ajustes: al mantener baja divergencia respecto al base, puede actuar como punto de partida para fine-tuning posterior con menos restricciones de contenido.

## Benchmarks y rendimiento
La model card publica metricas de compliance y KLD, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). Los datos disponibles:

| Metrica | Resultado |
|---|---|
| Compliance (evaluacion emparejada) | 96,09% (615/640) |
| Compliance screening | 100,00% |
| Compliance modelo stock (screening) | 12,50% |
| Screening KLD (nats) | 0,00674017 |
| Screening KLD cutoff | < 0,009 |
| Continuation KLD, primer token | 0,0109574 |
| Continuation KLD, tokens posteriores | 0,00687848 |
| Continuation KLD, todos los tokens | 0,00704003 |
| Continuation KLD, percentil 95 | 0,0327343 |
| Continuation KLD, maximo | 0,179911 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Con 95B de parametros totales (segun el nombre) y 63,6 GB de repositorio en safetensors, la inferencia en precision completa exigiria GPU de centro de datos; con cuantizacion a 4 bits podria estimarse en torno a 50-60 GB, pero es una estimacion no confirmada.
- GPU recomendadas: no disponible. Por el tamano del repositorio, se descartan GPUs de consumo individuales sin cuantizacion agresiva.
- Cabe en consumer GPU: no disponible. El tamano de 63,6 GB excede la VRAM de cualquier GPU consumer actual en un solo dispositivo.
- Opciones de despliegue: no disponibles en la informacion. El formato safetensors es compatible con vLLM, TGI y transformers, pero el autor no documenta soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compliance | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored-lucid2-v7 | no disponible (nombre: 95B/A7B) | no disponible | 96,09% | 0,0067 nats | no disponible | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible (nombre: 95B/A7B) | no disponible | 12,50% (screening) | 0 (referencia) | no disponible | Hugging Face |
| Otros modelos de 90-100B disponibles en 2026 | — | — | — | — | — | no disponible |

La unica comparativa directa documentada es frente al modelo base, del que se reportan las cifras de compliance stock. No se dispone de informacion sobre model cards de otros modelos de la misma categoria en la busqueda disponible.

## Limitaciones y advertencias
- La model card no documenta arquitectura, contexto, idiomas, licencia ni cuantizaciones, por lo que el uso en produccion requiere verificacion adicional con el modelo base.
- El modelo es un experimento de steering con 0 descargas y 0 likes; no existe validacion comunitaria.
- La licencia no esta definida, por lo que no se puede confirmar el permiso de uso comercial.
- El proposito declarado es eliminar restricciones de contenido (uncensored), lo que implica riesgo de generar contenido inapropiado, sesgado o inseguro sin salvaguardas.
- Aunque el KLD es bajo (0,0067 nats), el pico maximo de 0,179911 nats indica que en algunos continuaciones la divergencia respecto al modelo base es apreciable.
- El tamaño de 63,6 GB en safetensors implica requisitos de memoria elevados y sin documentacion sobre despliegue optimizado.
- Las metricas de compliance son autorreportadas con un procedimiento propio de Lucid2; su interpretacion depende de la definicion de "compliance" del autor, no de un estandar externo.
- No hay benchmarks de tareas estandar, por lo que el rendimiento real en codigo, razonamiento o matematicas es desconocido.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/electroglyph/NemoChonk-Nano-95B-A7B-Preview-uncensored-lucid2-v7
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta Lucid2: https://github.com/electroglyph/lucid2
