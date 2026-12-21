# EryriLabs/EryriLabs-cymraeg-4B-GGUF

## Resumen

EryriLabs Cymraeg 4B (GGUF) es la version cuantizada en formato GGUF del modelo EryriLabs/EryriLabs-cymraeg-4B, un ajuste fino en lengua galesa (cymraeg) construido sobre Gemma 4 E4B. Lo desarrolla EryriLabs, un proyecto personal de investigacion abierta de Dwain Barnes, y su objetivo es ofrecer un modelo conversacional competente en gales con un tamano que pueda ejecutarse en hardware de consumo.

El repositorio distribuye un unico archivo `EryriLabs-cymraeg-4B-Q8_0.gguf` de 8,7 GB, convertido con llama.cpp b12019, pensado para usarse con `llama-server` y motores compatibles con GGUF. Los metadatos del Hub indican 8.134.102.314 parametros totales (unos 8,1 mil millones), lo que corresponde a la arquitectura Gemma 4 E4B de la que deriva, aunque el nombre comercial del proyecto haga referencia a "4B".

Su relevancia radica en cubrir un nicho poco atendido: la generacion de texto en gales con calidad practica, licenciado bajo CC-BY-NC-4.0 para uso no comercial. El autor reporta una puntuacion global de 57,46 en su propio benchmark CymraegBench v0.1, frente a 49,94 de la version v4 previa en el mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B (detalles internos no disponibles) |
| Parametros totales | 8.134.102.314 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Gales (cy) e ingles (en) |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | GGUF (un archivo, 8,7 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino en gales de Gemma 4 E4B (etiqueta `gemma4` en los tags del Hub), por lo que hereda la arquitectura transformer del modelo base de Google. El repositorio GGUF no documenta detalles propios de entrenamiento: no se especifican el numero de tokens de ajuste, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Toda esa informacion remite a la model card del repositorio principal `EryriLabs/EryriLabs-cymraeg-4B`, que no forma parte de la informacion disponible aqui.

La innovacion practica de este repositorio es la conversion a GGUF con llama.cpp b12019, que permite ejecutar el modelo con `llama-server` usando `--jinja` para plantillas de chat, `--reasoning off` para desactivar el modo de razonamiento y `-ngl 99` para descargar todas las capas en GPU. El autor indica que las cifras de CymraegBench v0.1 se midieron sobre este archivo Q8_0 concreto.

## Capacidades

- Generacion de texto conversacional en gales e ingles, con soporte multi-turno.
- Razonamiento en gales: el benchmark propio separa una puntuacion de "reasoning" (53,26) de la de "practical Welsh" (61,67).
- Modo de razonamiento configurable mediante la bandera `--reasoning off` en llama-server (etiquetas think del modelo base).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub) y con el pipeline de text-generation de Hugging Face.
- Capacidad de ejecucion local en llama.cpp y motores derivados.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en gales para educacion y administracion local: el modelo mantiene conversaciones multi-turno en cymraeg con una ventana configurable de 16.384 tokens en el ejemplo del autor, adecuada para sesiones de tutoria o atencion ciudadana.
- Generacion y revision de texto en gales: redaccion de borradores, resumenes y correccion de estilo en un idioma con pocos recursos, donde los modelos generalistas suelen degradarse.
- Traduccion asistida ingles-gales en entornos no comerciales: al estar entrenado en ambos idiomas, puede servir como base para prototipos de traduccion en proyectos academicos o de preservacion linguistica.
- Investigacion en NLP de lenguas de bajos recursos: el modelo y su benchmark CymraegBench v0.1 permiten reproducir evaluaciones y comparar ajustes finos en gales.
- Despliegue local en estaciones de trabajo con GPU de consumo: el GGUF Q8_0 se carga con `llama-server -ngl 99` en una unica GPU, lo que facilita prototipos sin infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: al ser el archivo exacto sobre el que se midieron los resultados (57,46 global), sirve como referencia para estudiar el impacto de la cuantizacion Q8_0 frente al modelo base en safetensors.
- Integracion en aplicaciones de escritorio o embebidas mediante llama.cpp: el formato GGUF y la compatibilidad con endpoints permiten incorporarlo a herramientas locales sin dependencias de servidores propietarios.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del benchmark propio del autor, CymraegBench v0.1, medidos sobre este archivo Q8_0 en una ejecucion local:

| Metrica | EryriLabs-cymraeg-4B (GGUF Q8_0) | Version v4 (mismo entorno) |
|---|---:|---:|
| Global | 57,46 | 49,94 |
| Razonamiento | 53,26 | no disponible |
| Gales practico | 61,67 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 8,7 GB en disco; con la cache KV para 16.384 tokens y el overhead de llama.cpp, se necesita aproximadamente entre 10 y 12 GB de VRAM para descargar todas las capas (`-ngl 99`).
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM, como RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100. Con menos VRAM es posible descargar solo parte de las capas a GPU y dejar el resto en CPU, a costa de latencia.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM en cuantizacion Q8_0; con cuantizaciones menores (no publicadas en este repo) cabria en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server -m EryriLabs-cymraeg-4B-Q8_0.gguf --jinja --reasoning off -c 16384 -ngl 99`), Ollama y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EryriLabs-cymraeg-4B-GGUF (Q8_0) | 8,13 B | no disponible (ejemplo con 16.384) | CC-BY-NC-4.0 | Hugging Face, GGUF | Ajuste en gales de Gemma 4 E4B; CymraegBench 57,46 |
| EryriLabs-cymraeg-4B (base, safetensors) | 8,13 B | no disponible | CC-BY-NC-4.0 | Hugging Face | Version sin cuantizar del mismo ajuste; referencia para comparar cuantizacion |
| Gemma 4 E4B (modelo base) | no disponible en la informacion | no disponible | licencia de Google (no detallada aqui) | Hugging Face | Modelo original sobre el que se hace el ajuste; rendimiento en gales no disponible |

No se dispone de datos de otros modelos ajustados en gales en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion; ademas hay que respetar la licencia del modelo base Gemma 4 E4B de Google.
- Proyecto hobby sin garantias: el autor declara explicitamente que se distribuye "AS IS", sin soporte ni responsabilidad por fallos, danos o resultados.
- Riesgo de alucinacion: la model card advierte que los modelos de lenguaje pueden generar contenido inexacto, sesgado o incompleto; no debe usarse para decisiones de alto riesgo (legal, medico, financiero, seguridad).
- Cobertura linguistica limitada a gales e ingles; no hay datos sobre su comportamiento en castellano u otros idiomas.
- Unica cuantizacion publicada (Q8_0, 8,7 GB), lo que limita el despliegue en hardware con menos de 12 GB de VRAM sin recurrir a conversion manual.
- Longitud de contexto no documentada oficialmente; el valor de 16.384 tokens proviene solo del comando de ejemplo del autor.
- Benchmark propio (CymraegBench v0.1) sin validacion externa ni comparacion con benchmarks estandar.
- Sin datos de sesgos especificos, rendimiento en tool calling ni comportamiento en modo agente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B-GGUF
- Repositorio del modelo base (safetensors): https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B
- llama.cpp (runtime recomendado en la model card, build b12019): no se proporciona enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
