# ayan4m1/Clemma-12B-GGUF

## Resumen

Clemma-12B-GGUF es la versión cuantizada en formato GGUF de Clemma-12B, un ajuste fino supervisado (SFT) del modelo Gemma 4 12B de Google. Lo desarrolla el usuario ayan4m1 y se distribuye bajo licencia Apache 2.0. El modelo parte de trazas de razonamiento generadas por Claude Opus 4.6, recopiladas en el dataset TeichAI/Claude-Opus-4.6-Reasoning-887x, con el objetivo de transferir patrones de razonamiento paso a paso a un modelo abierto de tamano medio.

La relevancia de esta ficha radica en que se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) con 11.907.350.576 parametros (unos 11,9 mil millones), empaquetado en GGUF para su uso directo con llama.cpp y compatible con endpoints. Al estar basado en Gemma 4, hereda la arquitectura de la familia Gemma, aunque la model card no detalla la configuracion exacta de capas ni la ventana de contexto.

El repositorio ocupa 45,3 GB, lo que refleja la presencia de multiples niveles de cuantizacion. Es un modelo de nicho, con 148 descargas y sin likes en el momento de la consulta, pensado para desarrolladores que quieran experimentar con razonamiento estilo Claude Opus sobre una base Gemma 4 de 12B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), vision-lenguaje (image-text-to-text); detalles de capas no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 11,9 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo de 45,3 GB sugiere varios ficheros, niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base ayan4m1/Clemma-12B usa safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de Gemma 4 12B, la familia de transformers decoder-only de Google. Incluye capacidad de vision, ya que el pipeline declarado es image-text-to-text, lo que implica un encoder de imagen conectado al modelo de lenguaje. La model card no especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante de atencion lineal o hibrida.

El entrenamiento se realizo con Unsloth, que ademas se uso para la conversion a GGUF. El dataset de ajuste es TeichAI/Claude-Opus-4.6-Reasoning-887x, compuesto por 887 ejemplos de trazas de razonamiento generadas por Claude Opus 4.6. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. La innovacion principal es la transferencia de estilo de razonamiento de un modelo cerrado de alta capacidad a una base abierta de 12B, con etiquetas think para el razonamiento explicito.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento paso a paso con etiquetas think, heredado de las trazas de Claude Opus 4.6.
- Comprension de imagenes y respuesta en texto (vision-lenguaje), segun el pipeline image-text-to-text.
- Compatibilidad con llama.cpp y con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el entrenamiento con trazas de razonamiento sugiere cierta capacidad.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento (etiquetas think) y vision; audio no disponible.

## Casos de uso

- Asistente de razonamiento local: desplegado con llama.cpp u Ollama en una estacion de trabajo, el modelo puede resolver problemas de logica y matematicas mostrando su cadena de razonamiento con etiquetas think, util para entornos sin conexion.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede recibir capturas, diagramas o formularios escaneados y devolver descripciones o extracciones en texto, integrable en pipelines de digitalizacion.
- Prototipado de agentes conversacionales: su naturaleza conversacional y su compatibilidad con endpoints permiten montar rapidamente un chatbot multi-turno para pruebas internas.
- Educacion y tutoria: el modelo puede explicar paso a paso la resolucion de ejercicios, aprovechando las trazas de razonamiento con las que fue ajustado.
- Investigacion sobre destilacion de razonamiento: sirve como caso de estudio para analizar como se transfieren patrones de un modelo cerrado (Claude Opus 4.6) a una base Gemma 4 de 12B mediante SFT con 887 ejemplos.
- Evaluacion de cuantizaciones GGUF: el repo con multiples niveles permite comparar calidad y velocidad en hardware de consumo, util para equipos que calibran despliegues locales.
- Generacion de codigo asistida: aunque no hay benchmarks que lo confirmen, el ajuste con trazas de razonamiento puede emplearse en tareas de explicacion y depuracion de codigo en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantizacion Q4_K_M, un modelo de 11,9B requiere aproximadamente 7-8 GB de VRAM; en Q8_0, en torno a 12-13 GB; en FP16, unos 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o cuantizaciones altas; RTX 3080/4070 (10-12 GB) para Q4/Q5; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; el tag endpoints_compatible facilita su integracion en APIs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clemma-12B-GGUF | 11,9B | no disponible | Apache 2.0 | GGUF | SFT de Gemma 4 12B con trazas de Claude Opus 4.6; vision |
| Gemma 4 12B (base) | ~12B | no disponible | Gemma license | safetensors | Modelo original de Google; sin ajuste de razonamiento |
| Modelos de 12B con razonamiento (genericos) | ~12B | no disponible | variable | variable | No disponible comparativa concreta en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El ajuste se realizo con solo 887 ejemplos, lo que puede provocar sobreajuste al estilo de Claude Opus 4.6 y escasa generalizacion.
- Riesgo de alucinacion elevado en tareas fuera del dominio del dataset de entrenamiento.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con entradas largas.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google; conviene revisar la licencia del modelo base antes de uso comercial.
- El modelo tiene muy poca traccion (148 descargas, 0 likes) y no cuenta con benchmarks publicados, por lo que su calidad real no esta validada por la comunidad.
- El uso de trazas de razonamiento de un modelo cerrado puede plantear dudas sobre los terminos de uso de dichos datos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ayan4m1/Clemma-12B-GGUF
- Modelo base: https://huggingface.co/ayan4m1/Clemma-12B
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x
- Unsloth (repositorio): https://github.com/unslothai/unsloth
