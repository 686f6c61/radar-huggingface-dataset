# dendriteholdings/Ingot-IX-Affine-9B

## Resumen

Ingot-IX-Affine-9B es un modelo de lenguaje de 9B parametros en formato GGUF, publicado por dendriteholdings como espejo de una cuantizacion ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia mas fiel al original. El modelo deriva del profesor dendriteholdings/Affine-9B-head y fue enviado por el minero con hotkey `5CaSHBrtPaueQgYqd5e5gC3fdnUsD8XaZ2UDSCKqdDSrwrMs` (uid 7), coronado a partir de la submission `4d838532-dfa1-492d-9eb9-d67bd6e92afc`.

Su relevancia es doble: por un lado, demuestra una metodologia de evaluacion de cuantizaciones basada en divergencia KL frente al profesor en BF16; por otro, introduce un formato GGUF no estandar que requiere un fork especifico de llama.cpp (DendriteLabs/llama.cpp, commit `40e2018`). El repositorio ocupa 6,0 GB y los metadatos del Hub declaran 8.953.803.264 parametros totales.

No hay informacion publicada sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni licencia, mas alla de la relacion de cuantizacion con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del profesor Affine-9B-head; no se detalla en la model card) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF propietario del ecosistema Ingot (layout compatible con Ingot-genesis-Affine-9B-6GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Ingot-IX-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del transformer subyacente ni los datos de entrenamiento del profesor. Lo unico documentado es el proceso de cuantizacion: el modelo es el envio literal de un minero ("byte for byte") sobre el profesor dendriteholdings/Affine-9B-head, evaluado por el validador de Ingot mediante la divergencia KL entre las distribuciones del siguiente token del profesor en BF16 y las del modelo cuantizado, calculada sobre los tokens de respuesta de cada dominio y ponderada por la proporcion de muestras de cada dominio.

El resultado reportado es una KL de 0,01157 en la evaluacion ganadora, frente a 0,01321 del "rey" al que supero en la misma evaluacion (menor es mas cercano al profesor). El modelo se sirve con llama.cpp, pero la model card advierte explicitamente de que el llama.cpp estandar no lo ejecuta: hace falta el fork de Dendrite de PrismML, en el commit `40e2018`, con el layout y el tokenizer heredados de Ingot-genesis-Affine-9B-6GB.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Ejecucion en llama.cpp mediante fork especifico (DendriteLabs/llama.cpp, commit `40e2018`) con soporte de llama-server, `-ngl 99`, `-fa on` y `--jinja`.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de metodologias de cuantizacion: sirve como referencia empirica para investigar como se mide la fidelidad de una cuantizacion frente a un profesor BF16 usando KL por token de respuesta, replicando el esquema del validador de Ingot.
- Investigacion en subnets de Bittensor: util como artefacto reproducible para estudiar el diseno de incentivos en tareas de compresion de modelos, ya que incluye hotkey del minero, uid y submission coronada.
- Despliegue de chat ligero en local: con 6,0 GB de repo y 8,95B de parametros, cabe en GPUs de consumo con cuantizacion y puede servirse con `llama-server` para prototipos conversacionales.
- Pruebas de compatibilidad de runtimes: caso de prueba para validar forks de llama.cpp y su manejo de layouts GGUF no estandar y tokenizers heredados.
- Benchmark interno de fidelidad: comparar la KL reportada (0,01157) con cuantizaciones propias del mismo profesor para decidir si merece la pena adoptar el formato Ingot.
- Reproduccion de pipelines de evaluacion: usar el par (profesor, cuantizacion) para construir harness de evaluacion KL y validar metricas propias frente a las publicadas.

## Benchmarks y rendimiento

| Metrica | Ingot-IX-Affine-9B | Rey al que supero (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,01157 | 0,01321 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,0 GB, por lo que la inferencia completa en GGUF requiere aproximadamente 6-7 GB de VRAM (mas overhead de contexto KV).
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en RTX 3090, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti/3070 en adelante), siempre que se use el fork correcto de llama.cpp.
- Opciones de despliegue: exclusivamente llama.cpp del fork DendriteLabs en el commit `40e2018`; el llama.cpp estandar no lo ejecuta. Comando documentado: `build/bin/llama-server -m Ingot-IX-Affine-9B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-IX-Affine-9B | 8,95B | no disponible | KL 0,01157 frente al profesor | no disponible | GGUF en HF, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en HF; comparte layout y tokenizer |
| dendriteholdings/Affine-9B-head (profesor) | no disponible | no disponible | referencia BF16 | no disponible | HF (modelo base) |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera del ecosistema Ingot.

## Limitaciones y advertencias

- El llama.cpp estandar no ejecuta el modelo; es obligatorio el fork DendriteLabs en el commit `40e2018`, lo que limita la portabilidad a otros runtimes (vLLM, TGI, Ollama).
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible; no apto para tareas que dependan de ventanas largas sin verificacion previa.
- Al ser una cuantizacion, introduce degradacion respecto al profesor BF16 (KL 0,01157 en la eval ganadora); el impacto cualitativo en tareas concretas no esta medido.
- Riesgo de alucinacion y sesgos: no documentados; al no haber benchmarks estandar, no hay evidencia publicada de robustez en codigo, matematicas o razonamiento.
- El modelo es un espejo de un envio de minero; la responsabilidad de calidad y procedencia recae en el minero, no en un equipo de investigacion con model card completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IX-Affine-9B
- Modelo base (profesor): https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
