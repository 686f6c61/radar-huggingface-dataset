# dendriteholdings/Ingot-X-Affine-9B

## Resumen

Ingot-X-Affine-9B es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) publicado por dendriteholdings en formato GGUF. No es un modelo entrenado desde cero, sino el resultado de un concurso de cuantizacion dentro de Ingot, una subred de Bittensor en la que distintos mineros compiten por producir la cuantizacion que mas se aproxima en comportamiento al modelo profesor original, en este caso `dendriteholdings/Affine-9B-head`. El ganador se corona segun la divergencia KL entre las distribuciones de siguiente token del modelo cuantizado y las del profesor en BF16.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo real de cuantizacion competitiva descentralizada; por otro, advierte de que el artefacto no es ejecutable con llama.cpp estandar. Requiere un fork especifico de DendriteLabs en un commit concreto, lo que condiciona por completo su despliegue en produccion.

El modelo esta etiquetado como `text-generation` y `conversational`, con soporte de plantilla Jinja (`--jinja` en el comando de ejemplo), pero la informacion publicada no detalla arquitectura interna, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `dendriteholdings/Affine-9B-head`; no se detalla si es transformer denso o MoE) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion concreto no disponible; repo de 6,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-X-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base `dendriteholdings/Affine-9B-head`: no consta si es un transformer denso, un modelo con mezcla de expertos o una variante hibrida, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado.

El proceso de obtencion de este artefacto no es un entrenamiento clasico, sino una cuantizacion competitiva. Segun la model card, los mineros de la subred Ingot de Bittensor cuantizan un modelo profesor fijo y el validador corona la copia que permanece mas cerca de el. La metrica empleada es la divergencia KL entre las distribuciones de siguiente token del modelo y las del profesor en BF16, calculada por token de respuesta y agregada por dominio ponderado por la proporcion de muestras de cada dominio. El modelo presentado obtuvo una KL de 0,01179 en su evaluacion ganadora, frente a 0,01258 del modelo que vencio en la misma evaluacion. Los pesos son la subida del minero `5EHQWygv1cry8GE3pAL3hGmqaBeKkmtvYz5jwKxSoczxknhp` (uid 167), correspondiente a la sumision `23d33e2a-031e-423e-bc78-5342771359a9`, sin modificaciones byte a byte.

## Capacidades

- Generacion de texto en modo conversacional (`conversational`, `text-generation`).
- Plantilla de chat compatible con Jinja, invocable mediante `--jinja` en `llama-server`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno: inferida del tag `conversational`, no verificada con datos publicados.
- Razonamiento, codigo, matematicas, vision, audio, tool calling y uso de agentes: no disponible; la informacion publicada no confirma ninguna de estas capacidades.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia empirica de hasta donde se puede comprimir un modelo de ~9B manteniendo una KL de 0,01179 frente al profesor en BF16, util para investigar limites de cuantizacion.
- Investigacion sobre subredes de Bittensor: permite reproducir el pipeline de validacion de Ingot comparando las distribuciones de salida del cuantizado con las del profesor.
- Despliegue experimental en local con el fork de DendriteLabs: el comando documentado (`llama-server -m Ingot-X-Affine-9B.gguf -ngl 99 -fa on --jinja`) permite levantar un servidor HTTP compatible con la API de OpenAI en una maquina con GPU, siempre que se compile el commit `40e2018`.
- Chat conversacional de proposito general en entornos controlados: al ser un modelo de ~9B en GGUF de 6 GB, cabe en GPUs de consumo y puede usarse para prototipos de asistente conversacional, con la cautela de que el soporte de llama.cpp es no estandar.
- Estudio de fidelidad de cuantizaciones: util como caso de analisis para medir el impacto de distintas estrategias de cuantizacion sobre la distribucion de salida, dado que se publica la KL por dominio.
- Base para fine-tuning o destilacion posterior: al estar en GGUF y no en safetensors, no es directamente entrenable; solo seria utilizable como fuente de datos sinteticos o para evaluacion comparativa, no como punto de partida de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la divergencia KL frente al profesor:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,01179 |
| KL(profesor ‖ modelo), modelo que vencio en la misma evaluacion | 0,01258 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,0 GB, por lo que la carga completa de pesos en GPU requiere aproximadamente 6 GB de VRAM mas el overhead de contexto y buffers de atencion; con `-ngl 99` se descargan todas las capas a GPU.
- GPU recomendadas: no hay datos publicados; por tamano, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son suficientes con margen amplio. GPUs de 8 GB podrian quedarse justas segun la longitud de contexto.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM, aunque no hay confirmacion del autor.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018` (https://github.com/DendriteLabs/llama.cpp). llama.cpp estandar no lo ejecuta. No hay informacion sobre vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no se conocen benchmarks estandar ni la arquitectura del modelo base. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-X-Affine-9B | ~9B | no disponible | no disponible | GGUF | Requiere fork de llama.cpp; cuantizacion competitiva de `Affine-9B-head` |
| Ingot-genesis-Affine-9B-6GB | ~9B (inferido del nombre) | no disponible | no disponible | GGUF | Mismo layout y tokenizer; ejecutable en llama.cpp estandar segun la model card |
| dendriteholdings/Affine-9B-head | ~9B (inferido) | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantizacion |

## Limitaciones y advertencias

- No es ejecutable con llama.cpp estandar: requiere el fork de DendriteLabs en el commit `40e2018`, lo que introduce una dependencia de mantenimiento no trivial y riesgo de rotura si el fork deja de actualizarse.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no disponibles: se desconoce si el modelo esta orientado solo a ingles o soporta otros idiomas.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que permitan estimarlo.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso que dependan de ventanas largas.
- Los pesos son la subida literal de un minero de Bittensor; la model card indica que el credito pertenece al minero, pero no se documenta auditoria de seguridad ni de contenido del artefacto.
- El modelo es una cuantizacion de un modelo base cuyo origen y entrenamiento no se detallan; la calidad final esta acotada por la del profesor `Affine-9B-head`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso comunitario que permitan validar su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-X-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit concreto de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
