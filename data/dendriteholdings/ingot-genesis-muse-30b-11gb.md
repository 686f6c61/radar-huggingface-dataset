# dendriteholdings/Ingot-genesis-Muse-30B-11GB

## Resumen

Ingot genesis, Muse 30B (11 GB) es una cuantizacion GGUF de baja precision del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por dendriteholdings como punto de partida de la competicion Ingot (Bittensor subnet 97). Se trata de la cuantizacion IQ2_XXS generada por Unsloth, reempaquetada bajo la cabecera de la competicion para que un primer retador tenga un modelo de referencia al que superar.

El artefacto pesa 10.740.565.760 bytes (10,7 GB) y ocupa 10.727.441.920 bytes en memoria, por debajo del limite de 10.800.000.000 bytes fijado por las reglas. Los 731 tensores son identicos byte a byte a los de Unsloth; solo cambian los metadatos (arquitectura, tokenizador y plantilla de chat), escritos segun el fork de llama.cpp que utiliza la evaluacion.

Su relevancia es acotada: no es un modelo nuevo sino una referencia de competicion extremadamente comprimida (alrededor de 2 bits por peso efectivos) para un modelo de unos 27,85 mil millones de parametros, lo que permite ejecutarlo en entornos con unos 11 GB de memoria. No cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (metadatos GGUF de llama.cpp; el modelo base es Muse-Glimmer-1.5-30B de Meta) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (GGUF, cuantizacion de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Ingot-genesis-Muse-30B-11GB.gguf`) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano del fichero | 10.740.565.760 bytes |
| Memoria en carga | 10.727.441.920 bytes |
| Limite de la competicion | 10.800.000.000 bytes |
| SHA-256 | `1c7502a7838278266fcca8b4e3fc7e0aa1f462d809a6ef760dfa063d93b46c22` |
| Numero de tensores | 731 |
| Tamano del repositorio | 10,7 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos del GGUF incluyen arquitectura, tokenizador y plantilla de chat generados por el fork de llama.cpp de la competicion, pero el detalle de esos campos no se reproduce en la informacion disponible.

La unica innovacion tecnica documentada es el propio proceso de cuantizacion y conformado: se parte de `Muse-Glimmer-1.5-30B-UD-IQ2_XXS.gguf` de Unsloth y se reescribe con `scripts/conform_gguf.py` para ajustarlo a la cabecera de la competicion. Todos los tensores permanecen identicos byte a byte; el credito de la cuantizacion corresponde a Unsloth. El modelo esta pensado para ejecutarse en el fork DendriteLabs/llama.cpp, que es el usado por la evaluacion de la competicion.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` e incluye plantilla de chat en los metadatos.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el artefacto puede servirse a traves de la infraestructura de endpoints del Hub.
- Ejecucion en llama.cpp: compatible con el fork DendriteLabs/llama.cpp empleado en la evaluacion de la competicion.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito o etiquetas think: no disponible.

## Casos de uso

- Banco de referencia en la competicion Ingot: el modelo sirve como linea base que un primer retador debe superar en la evaluacion ejecutada con el fork DendriteLabs/llama.cpp. Su utilidad principal es fijar el umbral de rendimiento dentro del limite de 10,8 GB.
- Despliegue en hardware con memoria ajustada: con 10,7 GB en carga, el artefacto permite ejecutar un modelo de 27,85 mil millones de parametros en equipos donde una cuantizacion de 4 bits (del orden de 15-16 GB) no cabria, a costa de una perdida de calidad propia de IQ2_XXS.
- Pruebas de integracion de llama.cpp: al estar conformado con la cabecera de la competicion, es adecuado para validar que un fork o entorno de ejecucion carga correctamente arquitectura, tokenizador y plantilla de chat antes de evaluar modelos candidatos.
- Evaluacion comparativa de cuantizaciones: permite medir la degradacion de calidad frente a cuantizaciones superiores del mismo modelo base (por ejemplo, las variantes UD de Unsloth) en tareas de generacion de texto.
- Experimentacion academica con cuantizacion extrema: util para estudiar el comportamiento de modelos de ~28B a ~2 bits por peso efectivos en tareas conversacionales.
- Servicio conversacional de bajo coste en entornos de prueba: su etiqueta `conversational` y su compatibilidad con endpoints lo hacen apto para prototipos de chat donde el requisito de memoria prima sobre la fidelidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,7 GB solo para los pesos en memoria (10.727.441.920 bytes); hay que anadir la memoria del contexto KV, cuyo tamano depende de la longitud de contexto y no esta documentada.
- GPU de 12 GB o superiores: es el rango minimo razonable, ya que el fichero ocupa 10,7 GB y queda poco margen para el contexto KV en tarjetas de 12 GB.
- GPU de 16 GB (por ejemplo, RTX 4080/4090): encaje comodo con margen para contexto.
- GPU de datacenter (A100 40/80 GB, H100): sobradas, aunque el modelo esta disenado para entornos con el limite de 10,8 GB de la competicion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM; en tarjetas de 8 GB no cabe en GPU y requeriria descarga parcial a CPU, con la caida de rendimiento correspondiente.
- Opciones de despliegue: el autor indica explicitamente el fork DendriteLabs/llama.cpp; el formato GGUF es compatible con el ecosistema llama.cpp/Ollama, aunque no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot genesis, Muse 30B (11 GB) | 27.854.794.240 | IQ2_XXS | no disponible | Apache 2.0 | Fichero de 10,74 GB; pensado para el fork DendriteLabs/llama.cpp |
| Muse-Glimmer-1.5-30B (modelo base, meta-models) | no disponible | pesos originales | no disponible | Apache 2.0 | Requiere mucha mas memoria que la version cuantizada |
| Muse-Glimmer-1.5-30B-UD-IQ2_XXS (unsloth/Muse-Glimmer-1.5-30B-GGUF) | 27.854.794.240 (mismos tensores) | IQ2_XXS | no disponible | Apache 2.0 | Mismo contenido de tensores; metadatos distintos |

No se dispone de datos de rendimiento que permitan comparar la calidad de estas variantes.

## Limitaciones y advertencias

- Cuantizacion extrema: IQ2_XXS comprime 27,85 mil millones de parametros hasta ~2 bits por peso efectivos, lo que implica degradacion de calidad frente a cuantizaciones de 4 u 8 bits; debe esperarse mayor propension a errores y alucinaciones.
- Metadatos reescritos: los 731 tensores son de Unsloth, pero la cabecera GGUF (arquitectura, tokenizador, plantilla de chat) la genera `scripts/conform_gguf.py`; la ejecucion puede comportarse de forma distinta en backends que no sean el fork DendriteLabs/llama.cpp.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de pruebas independientes.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a `USAGE_POLICY.md` del modelo base de Meta, que debe revisarse antes de un despliegue en produccion.
- Idiomas soportados: no disponibles; no debe asumirse cobertura multilingue.
- Longitud de contexto: no disponible; no se puede planificar un uso convente de ventanas largas sin verificarla.
- Sesgos conocidos: no disponibles.
- Dependencia del fork: no se documenta soporte en otros motores (vLLM, TGI), lo que limita las opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Modelo GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fork llama.cpp de la competicion: https://github.com/DendriteLabs/llama.cpp
- Reglas y herramientas de la competicion: https://theingot.ai/llms.txt
