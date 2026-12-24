# linroex/o11y-1-flash-MLX

## Resumen

O11y-1 Flash MLX es una release preliminar de cuantizaciones en formato MLX del modelo Grafana Labs O11y-1 Flash, orientado a tareas de observabilidad. Lo publica el usuario linroex en Hugging Face y deriva de la revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c` del modelo base, bajo licencia Apache 2.0. El objetivo es permitir la ejecucion local del modelo en hardware Apple Silicon mediante el framework MLX, ofreciendo tres variantes independientemente cargables con distinto nivel de compresion.

El repositorio incluye tres cuantizaciones: oQ2e (base de 2 bits en precision mixta, unos 11,83 GB), oQ4e (base de 4 bits en precision mixta, unos 17,52 GB) y oQ8e (base de 8 bits, unos 30,00 GB). Cada variante se distribuye en su propio subdirectorio y se compara frente al modelo BF16 original mediante metricas de divergencia KL y coincidencia del token principal sobre WikiText-2 raw.

La relevancia de esta ficha radica en que permite desplegar un modelo especializado en observabilidad en equipos locales con Apple Silicon, con compromisos medibles de fidelidad frente al BF16. La validacion de tareas oficiales es parcial: la evaluacion de 64 tareas con tres intentos esta completa para oQ2e y oQ4e, pero no para oQ8e, y vision, MTP y tool calling quedan pendientes de validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base Grafana Labs O11y-1 Flash; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 posiciones evaluadas en las metricas de cuantizacion; contexto maximo del modelo no disponible |
| Tipos de cuantizacion | 2 bits (precision mixta), 4 bits (precision mixta), 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), directorios independientes por variante |

Tamano de cada variante:

| Directorio | Cuantizacion | Tamano aproximado | KL media vs BF16 | Coincidencia token principal vs BF16 |
| --- | --- | ---: | ---: | ---: |
| `oQ2e/` | Precision mixta, base 2 bits | 11,83 GB | 0,168950 | 83,240 % |
| `oQ4e/` | Precision mixta, base 4 bits | 17,52 GB | 0,016341 | 94,165 % |
| `oQ8e/` | Base 8 bits | 30,00 GB | 0,000935 | 98,462 % |

El tamano total del repositorio es de 59,4 GB. Las metricas de texto se calcularon con los primeros 32 fragmentos de WikiText-2 raw test, contexto de 512 y 8192 posiciones puntuadas, comparando con el modelo BF16 original.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base grafanalabs/o11y-1-flash ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico aportado es que se trata de cuantizaciones realizadas con MLX sobre la revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c` del modelo de Grafana Labs.

El proceso de cuantizacion aplica precision mixta en las variantes oQ2e y oQ4e, mientras que oQ8e usa una base de 8 bits. La herramienta `mlx-kld` empleada para medir la divergencia KL requiere formalmente Python 3.14 o superior, aunque la medicion se ejecuto en Python 3.13 y se califica como preliminar. La conversion se describe con detalle y comparativas GGUF en el archivo `REPORT.md` del repositorio.

## Capacidades

- Generacion de texto: las tres variantes devolvieron una respuesta de texto corta en MLX-Serve v26.11.4 y oMLX v0.8.6rc2.
- Tareas de observabilidad: el modelo base esta orientado a observabilidad; una ejecucion de oQ4e supero la tarea oficial `query-cpu-metrics` con tiempo de agente ampliado a 1800 segundos.
- Capacidades evaluadas mediante 64 tareas con tres intentos: completadas para oQ2e y oQ4e; pendientes para oQ8e.
- Vision: pendiente de validacion.
- MTP (multi-token prediction): pendiente de validacion.
- Tool calling / function calling: pendiente de validacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Consultas de metricas de CPU en entornos de observabilidad: la tarea oficial `query-cpu-metrics` se supero con oQ4e via agentes MLX; el modelo puede integrarse en flujos de analisis de telemetria donde se requiere interpretar y responder a consultas operativas.
- Despliegue local en Apple Silicon: cualquiera de las tres variantes puede cargarse directamente con `mlx_lm` desde un directorio local, lo que permite ejecutar el modelo en equipos con memoria unificada sin depender de la nube.
- Entornos con restricciones de memoria: oQ2e (11,83 GB) permite desplegar el modelo en equipos con memoria unificada modesta, aceptando una KL de 0,168950 y una coincidencia de token principal del 83,240 %.
- Escenarios que requieren mayor fidelidad: oQ4e (17,52 GB, KL 0,016341, 94,165 % de coincidencia) ofrece un equilibrio entre calidad y huella de memoria; oQ8e (30,00 GB, KL 0,000935, 98,462 %) es adecuado cuando se prioriza la fidelidad frente al BF16.
- Integracion con agentes mediante MLX-Serve y oMLX: se ha verificado la carga y respuesta corta de las tres variantes en MLX-Serve v26.11.4 y oMLX v0.8.6rc2, lo que habilita pruebas de integracion en pipelines de agentes.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y coincidencia de token principal proporcionadas permiten seleccionar la variante adecuada segun el presupuesto de memoria y la tolerancia a degradacion.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion (no miden respuestas identicas ni exactitud en tareas de observabilidad):

| Variante | KL media vs BF16 | Coincidencia token principal | Tamano |
|---|---:|---:|---:|
| oQ2e | 0,168950 | 83,240 % | 11,83 GB |
| oQ4e | 0,016341 | 94,165 % | 17,52 GB |
| oQ8e | 0,000935 | 98,462 % | 30,00 GB |

Medicion realizada con los primeros 32 fragmentos de WikiText-2 raw test, contexto 512 y 8192 posiciones puntuadas, frente al BF16 original. Herramienta `mlx-kld`, ejecutada en Python 3.13 (formalmente requiere 3.14), resultado preliminar.

Evaluacion de tareas: 64 tareas con tres intentos completada para oQ2e y oQ4e; no completada para oQ8e. Una ejecucion de oQ4e supero `query-cpu-metrics` en oMLX y MLX-Serve con tiempo de agente de 1800 segundos; un solo intento no equivale a Pass³.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente para inferencia: aproximadamente 11,83 GB para oQ2e, 17,52 GB para oQ4e y 30,00 GB para oQ8e; en Apple Silicon se corresponde con memoria unificada disponible.
- GPUs: el formato MLX esta orientado a Apple Silicon; no se proporcionan GPUs NVIDIA recomendadas ni datos de ejecucion en A100, H100 o RTX 4090.
- Cabe en consumer hardware Apple especializado: oQ2e y oQ4e son las opciones viables en equipos con memoria unificada moderada; oQ8e exige aproximadamente 30 GB.
- Opciones de despliegue: `mlx_lm` (ejemplo con `mlx_lm.generate`), MLX-Serve v26.11.4 y oMLX v0.8.6rc2; el autor menciona comparativas GGUF en `REPORT.md`, pero sin detalles de rendimiento disponibles.
- Latencia y throughput: no disponible.

Comando de descarga y ejecucion documentado:

```bash
hf download linroex/o11y-1-flash-MLX --include 'oQ4e/*' --local-dir ./o11y-1-flash-MLX
mlx_lm.generate --model ./o11y-1-flash-MLX/oQ4e --prompt 'Hello'
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| linroex/o11y-1-flash-MLX (oQ2e) | no disponible | 8192 posiciones evaluadas | MLX safetensors 2 bits mixto | Apache 2.0 | KL 0,168950; 11,83 GB |
| linroex/o11y-1-flash-MLX (oQ4e) | no disponible | 8192 posiciones evaluadas | MLX safetensors 4 bits mixto | Apache 2.0 | KL 0,016341; 17,52 GB |
| linroex/o11y-1-flash-MLX (oQ8e) | no disponible | 8192 posiciones evaluadas | MLX safetensors 8 bits | Apache 2.0 | KL 0,000935; 30,00 GB |
| grafanalabs/o11y-1-flash | no disponible | no disponible | BF16 | Apache 2.0 | Modelo base de referencia |

No se dispone de informacion sobre comparativas frente a otros modelos externos de la misma categoria.

## Limitaciones y advertencias

- Release preliminar: la model card califica explicitamente la publicacion como preliminar.
- Metricas de cuantizacion: miden divergencia KL y coincidencia de token principal sobre texto, pero no miden respuestas identicas ni exactitud en tareas de observabilidad.
- Evaluacion incompleta: la suite de 64 tareas no ha finalizado para oQ8e.
- Pendiente de validar: vision, MTP y tool calling.
- Evidencia de agentes limitada: un solo intento superado de `query-cpu-metrics` no equivale a Pass³; el tiempo de agente se amplio a 1800 segundos.
- Carga desde el Hub: cargar por ID unico del repositorio puede esperar archivos en la raiz; es necesario descargar primero el subdirectorio deseado.
- Compatibilidad: la herramienta `mlx-kld` requiere formalmente Python 3.14, mientras que la medicion se realizo en Python 3.13, por lo que los resultados son preliminares.
- Idiomas: sin informacion sobre cobertura o limitaciones linguisticas.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion.
- Licencia: Apache 2.0 permite uso comercial, con la atribucion incluida en la LICENSE y en el aviso de cada variante.

## Enlaces

- [Repositorio Hugging Face linroex/o11y-1-flash-MLX](https://huggingface.co/linroex/o11y-1-flash-MLX)
- [Modelo base grafanalabs/o11y-1-flash](https://huggingface.co/grafanalabs/o11y-1-flash)
- `REPORT.md` dentro del repositorio: detalles de conversion, comparativas GGUF, compatibilidad de runtime y limites de las pruebas oficiales.
