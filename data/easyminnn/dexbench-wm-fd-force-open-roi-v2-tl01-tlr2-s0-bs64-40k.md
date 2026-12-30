# easyminnn/dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k

## Resumen

El modelo `dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k` es un checkpoint de pesos finales de tipo EMA (media móvil exponencial) publicado por el usuario `easyminnn` en Hugging Face. Por la nomenclatura de la ruta de entrenamiento (`cosmos3-tactile-wam/dexbench`) y del repositorio de código (`cosmos-framework`), se trata de un world model orientado a manipulación diestra (dexterous manipulation) con modalidad táctil y de fuerza, entrenado sobre el entorno de benchmark DEXBENCH.

El artefacto publicado corresponde exclusivamente a los pesos de la política en precisión bf16 en formato torch DCP, en la iteración 40 000 (`iter_000040000`), sin estado de optimizador. Su relevancia es acotada: se trata de un checkpoint de investigación reproducible (configuración y comando de lanzamiento incluidos) más que de un modelo de propósito general desplegable por desarrolladores.

No hay información pública sobre arquitectura interna, número de parámetros exacto, contexto, idiomas, licencia ni resultados de evaluación en el material disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (world model / política de manipulación según la nomenclatura del run; arquitectura base no documentada) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | torch DCP (distributed checkpoint) en bf16 |
| Modalidad | Manipulación diestra con señal de fuerza ("force", "tactile-wam") |
| Iteración del checkpoint | 40 000 (`iter_000040000`), pesos EMA finales |
| Tamaño del repositorio | 32,0 GB |

## Arquitectura y entrenamiento

El material disponible solo documenta el proceso de publicación, no la arquitectura. El identificador del run (`cosmos3-tactile-wam`) sugiere un world model táctil basado en la familia Cosmos, y el subdirectorio `dexbench` apunta a entrenamiento o evaluación sobre el benchmark dexterous DEXBENCH. Las siglas del nombre (`fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k`) corresponden a hiperparámetros del experimento: tasa de aprendizaje (`tlr2`), semilla (`s0`), tamaño de batch 64 (`bs64`) y 40 000 iteraciones (`40k`).

Los pesos publicados son únicamente los EMA finales, escritos por la rutina `FinalEMAWeights`, en bf16 y en formato torch DCP, sin estado de optimizador. El repositorio de código asociado es `github.com/jiminlx/cosmos-framework` en el commit `8fe00c3bfa44f15caa4b08909e1d633fa1b0839b`, y se incluyen `config.yaml` y `launch_info.yaml` para reproducir el entrenamiento. No se documentan el número de tokens o episodios de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO.

## Capacidades

- Política de control para manipulación diestra en entornos simulados (inferido de la nomenclatura `dexbench` y `tactile-wam`).
- Procesamiento de señal táctil y de fuerza (`tactile`, `force`).
- World modeling: predicción del estado del entorno, inferido del sufijo `wm`.
- No hay evidencia de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes o multilingüismo.

## Casos de uso

- Reproducción de experimentos de investigación: cargar los pesos EMA y la configuración (`config.yaml`, `launch_info.yaml`) para replicar la iteración 40 000 del run dentro de `cosmos-framework`, útil para validar resultados de un paper o informe técnico interno.
- Evaluación en DEXBENCH: emplear el checkpoint como política base para medir tasas de éxito en tareas de manipulación diestra del benchmark.
- Línea base para comparativas: usar este checkpoint como referencia frente a nuevas versiones del mismo run (por ejemplo, con distinta tasa de aprendizaje o tamaño de batch) para analizar el efecto de hiperparámetros.
- Investigación en aprendizaje con señal táctil: estudiar políticas que integran retroalimentación de fuerza en tareas de agarre o contacto, comparando con variantes sin modalidad táctil.
- Ajuste fino posterior: partir de los pesos EMA bf16 para continuar el entrenamiento con datos propios de manipulación diestra, al no incluir estado de optimizador se evita arrastrar estados antiguos.
- Auditoría de reproducibilidad: verificar el commit de código y el commit de dependencias para replicar el pipeline de entrenamiento en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 32,0 GB de pesos en bf16, lo que implica del orden de 60–70 GB de VRAM para inferencia sin cuantizar si se cargan todos los tensores a la vez; el desglose exacto de parámetros no está disponible.
- Cuantizaciones alternativas: no se han publicado conversiones a GGUF, int8 ni int4; habría que generarlas manualmente.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, el despliegue en bf16 requeriría GPU de la clase A100 80 GB o H100 80 GB; no cabría en GPUs de consumo como RTX 4090 (24 GB) sin cuantización ni particionado.
- Opciones de despliegue: no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI. El formato torch DCP implica carga mediante el framework de entrenamiento `cosmos-framework`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (`dexbench-wm-fd-force-open-roi-v2-...`) | Pesos de política / world model táctil para DEXBENCH | torch DCP bf16 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de la misma categoría (world models táctiles o políticas de manipulación diestra) para establecer una comparativa numérica.

## Limitaciones y advertencias

- Licencia no disponible: no hay autorización explícita de uso comercial; en producción debe tratarse como uso no permitido hasta confirmación del autor.
- Solo se publican pesos EMA finales sin estado de optimizador, por lo que no es posible reanudar el entrenamiento exactamente donde se dejó.
- El README indica que al subir los pesos había 6 cambios sin commitear en el repositorio de código, lo que compromete la reproducibilidad estricta del run.
- No hay documentación de la arquitectura, del dataset ni de métricas, por lo que no se puede evaluar su calidad empírica ni su robustez.
- El modelo está destinado a investigación en manipulación diestra simulada; no hay evidencia de que funcione en robótica real ni en dominios generales.
- Sin cuantizaciones publicadas puede ser inviable desplegarlo en hardware de consumo.
- Riesgo de alucinación y sesgos: no evaluable con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `8fe00c3bfa44f15caa4b08909e1d633fa1b0839b`)
- Archivos incluidos en el repo: `config.yaml`, `launch_info.yaml`, `iter_000040000/model`
