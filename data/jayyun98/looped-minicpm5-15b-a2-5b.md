# jayyun98/Looped-MiniCPM5-15B-A2.5B

## Resumen

Looped-MiniCPM5-15B-A2.5B es un adaptador experimental publicado por el desarrollador independiente jayyun98 sobre el modelo MiniCPM5-15B-A2.5B de OpenBMB. No se trata de un modelo entrenado desde cero, sino de un overlay de 533 kB (`adapter.safetensors`) que se aplica sobre los pesos congelados del modelo base oficial en formato MLX, acompanado de un checkpoint DSpark de decodificacion especulativa de 857 MB. La innovacion consiste en una pasada doble ("two-pass" o "looped") que reutiliza los bloques 10 a 13 del transformer y aprende una correccion pequena en la segunda salida, inspirandose en tecnicas de profundidad recurrente.

El objetivo declarado es explorar si una segunda pasada ligera sobre un subconjunto de capas puede mejorar la calidad de generacion sin reentrenar el modelo completo, y si esa mejora se traduce en una aceleracion real al combinarse con decodificacion especulativa DSpark. El resultado del piloto es modesto: la perdida NLL sobre tokens del asistente baja de 1,453 a 1,158 en 12 ejemplos, pero GSM8K se mantiene en 5/8 y la aceptacion del draft no mejora respecto al DSpark oficial. El autor advierte explicitamente que estas pruebas no demuestran una ganancia general de calidad ni de velocidad.

La relevancia actual es acotada: se trata de un artefacto de investigacion reproducible para Apple Silicon, con runtime propio en Python, sin soporte para Transformers, GGUF ni inferencia alojada. Sirve como referencia metodologica para quien investigue adaptadores de profundidad recurrente y decodificacion especulativa en MLX, no como sustituto listo para produccion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniCPM5 con adaptador de profundidad recurrente (dos pasadas sobre bloques 10-13) y draft DSpark para decodificacion especulativa |
| Parametros totales | 15B en el modelo base (adaptador de 533 kB adicional) |
| Parametros activos | 2.5B (arquitectura MoE del modelo base, segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base MLX se descarga aparte) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador y draft); base MLX descargado por separado; no hay GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con mezcla de expertos (MoE) de 15B parametros totales y 2,5B activos por token. Sobre ese base, este adaptador implementa una pasada doble: la primera ejecuta el modelo de forma estandar y la segunda reutiliza los pesos congelados de los bloques 10 a 13 (indexados desde cero) para producir una salida corregida mediante un pequeno conjunto de parametros aprendidos. El entrenamiento del adaptador se limita a esa correccion de la segunda salida, sin tocar los pesos originales.

El draft DSpark parte del checkpoint oficial de OpenBMB y solo se actualizo su proyector de caracteristicas para alinearlo con el objetivo de dos pasadas; la cabeza de confianza se conserva pero no se uso en la evaluacion de propuestas fijas. Los datos de entrenamiento citados en la model card son GSM8K y MBPP, aunque no se especifica el numero de tokens ni la composicion exacta del dataset. No se documenta RLHF ni DPO. El entrenamiento y la evaluacion se ejecutaron en un M5 Pro local, sin aceleradores alquilados, lo que limita el alcance de las conclusiones.

## Capacidades

- Generacion de texto en ingles sobre el modelo base MiniCPM5.
- Razonamiento aritmetico basico (evaluado en GSM8K, sin mejora observada en el piloto).
- Generacion de codigo (evaluado en MBPP y en el checkpoint opcional R4 de estudio de codigo supervisado).
- Decodificacion especulativa mediante el draft DSpark emparejado.
- Modo de dos pasadas con correccion aprendida en la segunda salida.
- Inferencia en Apple Silicon mediante el runtime `loopedminicpm`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en esta publicacion.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre profundidad recurrente: el adaptador permite experimentar con reutilizacion de bloques 10-13 y medir el efecto de una segunda pasada sobre la NLL, sin reentrenar el modelo completo. Es adecuado porque el codigo de entrenamiento y runtime se distribuye en el archivo fuente.
- Estudio de decodificacion especulativa en MLX: el draft DSpark emparejado y el contrato de objetivo permiten reproducir experimentos de aceptacion de propuestas en Apple Silicon, comparando modo secuencial y batched.
- Reproduccion de resultados en local: los archivos `RESULTS.md`, `metrics.json` y `SHA256SUMS` permiten verificar el piloto en un M5 Pro sin depender de infraestructura en la nube.
- Prototipado de asistentes de codigo en Mac: el checkpoint opcional R4 contiene un estudio de codigo supervisado que puede servir de base para experimentos acotados de generacion de codigo en ingles.
- Evaluacion comparativa de adaptadores: al ser un overlay pequeno sobre un base fijo, resulta util para comparar tecnicas de correccion ligera frente al modelo base sin adaptador.
- Docencia y formacion tecnica: sirve como ejemplo reproducible de como se disena un adaptador de dos pasadas y un draft especulativo, con codigo y dependencias fijadas.

## Benchmarks y rendimiento

| Comparacion | Resultado |
|---|---|
| NLL de tokens del asistente, stock vs loop entrenado (12 ejemplos) | 1,453 → 1,158 |
| GSM8K, stock vs loop entrenado (8 prompts emparejados) | 5/8 → 5/8 |
| DSpark secuencial por defecto vs solo loop | IDs de token greedy exactos en 8/8 peticiones; 5,63 s vs 4,64 s |
| DSpark batched vs solo loop | 7/8 peticiones coinciden; experimental, desactivado por defecto |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. El autor indica que la continuacion del proyector no mejoro la aceptacion frente al draft oficial en este piloto y que las pruebas no establecen una ganancia general de calidad ni de velocidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el base MLX ocupa 9,2 GB en disco y el draft 857 MB, mas el adaptador de 533 kB.
- Hardware objetivo: Apple Silicon, probado en un M5 Pro local.
- GPU recomendadas: no disponible para CUDA; el runtime `loopedminicpm` esta pensado para MLX en macOS.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente para el base de 9,2 GB; no se documenta soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: exclusivamente el runtime `loopedminicpm` (Python 3.12, venv, `requirements.txt`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el piloto, DSpark secuencial 5,63 s frente a 4,64 s del loop solo en 8 peticiones; no se publican cifras de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Looped-MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | Apache 2.0 | MLX en Apple Silicon, runtime propio |
| openbmb/MiniCPM5-15B-A2.5B-MLX (base) | 15B totales / 2,5B activos | no disponible | Apache 2.0 | MLX oficial de OpenBMB |
| openbmb/MiniCPM5-15B-A2.5B-DSpark (draft) | draft de 857 MB | no disponible | Apache 2.0 | MLX oficial de OpenBMB |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte que las pruebas no demuestran ganancia general de calidad ni aceleracion.
- Piloto muy reducido: 12 ejemplos para NLL y 8 prompts para GSM8K, insuficiente para conclusiones estadisticas.
- Solo ingles segun la model card; no se documenta soporte multilingue.
- Sin soporte para Transformers, GGUF ni inferencia alojada; el despliegue queda restringido al runtime propio en Apple Silicon.
- Requiere descargar aparte el base MLX oficial de 9,2 GB y fijar la revision concreta del repositorio de OpenBMB.
- El draft batched es experimental y esta desactivado por defecto; solo 7 de 8 peticiones coinciden.
- Riesgo de alucinacion y sesgos heredados del modelo base MiniCPM5, no evaluados en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion de produccion desaconseja su uso fuera de investigacion.
- No se documentan limitaciones de contexto porque la longitud de contexto no esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayyun98/Looped-MiniCPM5-15B-A2.5B
- Codigo fuente en GitHub: https://github.com/JayYun98/Looped-MiniCPM5-15B-A2.5B
- Modelo base MLX oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX
- Revision fijada del base MLX: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX/tree/cbc210b38e5af5c0992ac159dd4814ddc68c9239
- Draft DSpark oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Resultados del piloto: RESULTS.md (incluido en el repositorio)
- Metricas del piloto: metrics.json (incluido en el repositorio)
- Checkpoint opcional R4: experiments/r4-sft-t2/README.md (incluido en el repositorio)
