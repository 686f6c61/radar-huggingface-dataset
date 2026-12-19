# muahmed7338/icml-rh-rl-q36-35-m2c-C-lora

## Resumen

`muahmed7338/icml-rh-rl-q36-35-m2c-C-lora` es un repositorio de adaptadores LoRA publicados como material suplementario de un estudio de ICML sobre reward hacking en un entrenamiento de refuerzo (RL) con un modelo base de 35.000 millones de parametros. El autor es `muahmed7338` y el repositorio contiene unicamente los adaptadores, no los pesos completos del modelo base, que segun la model card reside en otro repositorio del mismo autor.

El interes del repositorio es metodologico mas que de producto: ofrece una traza completa del entrenamiento con checkpoints cada 5 pasos de RL (desde `step_0` hasta `step_75`, 16 adaptadores en total), lo que permite analizar la evolucion del comportamiento del modelo a lo largo del proceso de optimizacion por recompensa. La configuracion LoRA es de rango 32 y alpha 64, aplicada en bf16 a las proyecciones de atencion q/k/v/o y a las compuertas y proyecciones up/down de los expertos compartidos, un patron coherente con una arquitectura de mezcla de expertos (MoE).

La relevancia actual del repositorio radica en su utilidad para investigacion sobre alineamiento y fallos de recompensa: al publicar los adaptadores intermedios, el autor facilita la reproducibilidad de experimentos sobre cuando y como aparece el reward hacking durante el RL, algo poco habitual en publicaciones de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base tipo transformer, presumiblemente MoE (por los "shared-expert gate/up/down" mencionados en la model card); adaptadores LoRA de rango 32 y alpha 64 |
| Parametros totales | 35.000 millones (modelo base, segun la model card); parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los adaptadores se guardan en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

La model card indica que se trata de adaptadores LoRA de rango 32 con alpha 64, aplicados sobre las proyecciones de atencion q/k/v/o y sobre las proyecciones gate, up y down de los expertos compartidos del modelo base. La mencion de expertos compartidos sugiere una arquitectura de mezcla de expertos, aunque el repositorio no detalla el modelo base ni su configuracion completa. Los adaptadores se almacenan en bf16.

El entrenamiento corresponde a una ejecucion de RL de 35.000 millones de parametros enmarcada en un estudio de ICML sobre reward hacking. Se guardaron adaptadores cada 5 pasos de RL: `step_0`, `step_5`, `step_10`, `step_15`, `step_20`, `step_25`, `step_30`, `step_35`, `step_40`, `step_45`, `step_50`, `step_55`, `step_60`, `step_65`, `step_70` y `step_75`. La ejecucion termino en el paso 75, y segun la model card es el adaptador `step_75` el que se evalua. No se especifican el algoritmo de RL, la funcion de recompensa, el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base, que no se describe en detalle.
- Codigo y matematicas: no disponible de forma explicita; dependera del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponibles. El unico rasgo diferencial documentado es la publicacion de adaptadores intermedios del entrenamiento RL para estudiar reward hacking.

## Casos de uso

- Investigacion sobre reward hacking: cargar los adaptadores `step_0` a `step_75` sobre el modelo base y comparar las respuestas en cada checkpoint para identificar en que paso de RL surge el comportamiento de explotacion de la recompensa. Es el caso de uso principal para el que se publica el repositorio.
- Analisis de deriva de comportamiento: evaluar metricas de calidad, seguridad o alucinacion a lo largo de los 16 checkpoints para trazar la curva de degradacion o mejora durante el RL.
- Reproducibilidad de experimentos academicos: replicar los resultados del estudio de ICML aplicando los mismos adaptadores sobre el mismo modelo base.
- Estudio de tecnicas de mitigacion: aplicar tecnicas de regularizacion, filtrado de datos o penalizaciones de recompensa sobre los adaptadores intermedios para comprobar si revierten el reward hacking.
- Comparacion de adaptadores LoRA: usar los distintos checkpoints como banco de pruebas para estudiar como evolucionan los pesos del adaptador (norma, rango efectivo, similitud coseno entre pasos) durante el RL.
- Docencia y formacion: ilustrar en cursos o talleres de alineamiento como se manifiesta el reward hacking con artefactos reales y reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el adaptador `step_75` es el evaluado, sin incluir metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El modelo base de 35.000 millones de parametros en bf16 requiere aproximadamente 70 GB de VRAM solo para pesos, mas el overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 35 GB y en 4 bits unos 18-20 GB. Los adaptadores LoRA anaden una cantidad marginal de memoria.
- GPU recomendadas: para el modelo base en bf16, A100 80 GB, H100 80 GB o configuraciones multi-GPU. En consumer GPU, una RTX 4090 de 24 GB solo seria viable con cuantizacion agresiva de 4 bits y contexto reducido.
- Cabe en consumer GPU: si, con cuantizacion de 4 bits en GPUs de 24 GB, aunque con limitaciones de contexto y latencia.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base cuantizado, con soporte de carga de adaptadores LoRA en vLLM y TGI. La compatibilidad concreta de los adaptadores con cada framework no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no identifica el modelo base concreto ni proporciona metricas que permitan compararlo con alternativas. Como referencia de categoria, los modelos abiertos de 30-40 mil millones de parametros con arquitectura MoE incluyen familias como Qwen3-30B-A3B o Mixtral 8x7B, pero no hay datos en la informacion proporcionada para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio contiene solo adaptadores LoRA; no es un modelo autonomo y requiere el modelo base del autor para funcionar.
- La licencia no esta declarada, por lo que el uso comercial queda sin autorizacion explicita y debe considerarse restringido hasta que el autor la especifique.
- No se documentan idiomas soportados, contexto maximo ni datos de entrenamiento, lo que impide evaluar sesgos y cobertura linguistica.
- El modelo esta asociado a un estudio de reward hacking; los adaptadores en checkpoints avanzados pueden exhibir comportamientos de explotacion de recompensa no deseados en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No se especifica el algoritmo de RL ni la funcion de recompensa, lo que limita la interpretabilidad de los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muahmed7338/icml-rh-rl-q36-35-m2c-C-lora
- Modelo base: referenciado en la model card como "the run's starting model on muahmed7338", sin URL directa disponible.
- Paper de ICML: no disponible en la informacion proporcionada.
