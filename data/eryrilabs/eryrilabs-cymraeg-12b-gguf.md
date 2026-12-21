# EryriLabs/EryriLabs-cymraeg-12B-GGUF

## Resumen

EryriLabs Cymraeg 12B (GGUF) es la version cuantizada en formato GGUF del modelo EryriLabs-cymraeg-12B, un ajuste fino (fine-tune) en galés (cymraeg) sobre Gemma 4 12B desarrollado por EryriLabs, un proyecto personal de investigación abierta mantenido por Dwain Barnes. El objetivo del modelo es ofrecer generacion de texto conversacional de calidad en galés, un idioma con muy pocos recursos en el ecosistema de modelos abiertos, manteniendo al mismo tiempo competencia en inglés.

Esta publicacion concreta contiene una unica cuantizacion Q8_0 de 12,7 GB, convertida con llama.cpp b12019 y lista para ejecutarse con llama-server o cualquier runtime compatible con GGUF. El modelo completo tiene 11.907.350.576 parametros (aproximadamente 11,9 mil millones) y una ventana de contexto operativa de 16.384 tokens segun el ejemplo de ejecucion de la model card.

Su relevancia radica en dos factores: por un lado, demuestra que es viable adaptar modelos base modernos a idiomas minoritarios con resultados medibles (CymraegBench v0.1: 62,36 global, frente a 57,87 de la ronda anterior), y por otro, la licencia CC-BY-NC-4.0 restringe su uso a fines no comerciales, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 4 12B; detalles finos no disponibles) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (segun ejemplo de llama-server con `-c 16384`) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | GGUF |
| Tamano del repo | 12,7 GB |
| Modelo base | EryriLabs/EryriLabs-cymraeg-12B (fine-tune de Gemma 4 12B) |
| Runtime recomendado | llama.cpp (llama-server, b12019 o superior) |
| Fecha de creacion | 2026-11-19 |
| Ultima actualizacion | 2026-12-20 |
| Descargas | 332 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B, un transformer decoder-only de aproximadamente 11,9 mil millones de parametros. La model card de este repositorio GGUF no detalla la arquitectura interna (atencion, normalizacion, activaciones) ni innovaciones especificas de Gemma 4, y remite al repositorio principal del modelo base para esa informacion.

Respecto al entrenamiento, la model card indica que el modelo es un fine-tune en galés de Gemma 4 12B y que los datos de entrenamiento, resultados y debilidades conocidas se documentan en el repositorio principal (`EryriLabs/EryriLabs-cymraeg-12B`). No se proporcionan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion cuantitativa de entrenamiento indirecta es la comparacion de evaluacion: CymraegBench v0.1 paso de 57,87 en la ronda anterior a 62,36 en esta.

La innovacion practica de esta publicacion es la conversion a GGUF Q8_0 con llama.cpp b12019, que permite ejecutar el modelo en CPU/GPU con llama-server usando plantilla Jinja (`--jinja`) y desactivando el modo razonamiento (`--reasoning off`).

## Capacidades

- Generacion de texto conversacional en galés e inglés.
- Razonamiento y respuesta a instrucciones (el ejemplo de ejecucion desactiva el modo razonamiento con `--reasoning off`, lo que implica que el modelo base soporta etiquetas think).
- Capacidad de conversacion multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidades multilingues limitadas a los dos idiomas declarados: galés e inglés.

## Casos de uso

- Generacion de texto en galés para medios y contenido editorial: el modelo puede redactar articulos, resumenes y textos divulgativos en cymraeg, aprovechando que es un fine-tune especifico sobre un modelo base de 12B con contexto de 16K tokens.
- Asistentes conversacionales en galés para administracion publica o educacion: con 16.384 tokens de contexto puede mantener conversaciones multi-turno con historial extenso, aunque su uso quedaria restringido a entornos no comerciales por la licencia.
- Traduccion y adaptacion ingles-galés: al soportar ambos idiomas, puede emplearse para reescribir o adaptar contenidos entre inglés y galés en flujos internos de investigacion.
- Investigacion linguistica y evaluacion de modelos en lenguas minoritarias: sirve como referencia reproducible para medir CymraegBench u otras metricas en galés, dado que la model card publica los numeros exactos de la evaluacion local.
- Prototipado local en estaciones de trabajo: al estar en GGUF Q8_0, puede ejecutarse con llama-server en una unica GPU de ~14 GB de VRAM, lo que facilita experimentacion sin infraestructura de servidor.
- Educacion y aprendizaje del idioma: puede generar ejercicios, explicaciones y dialogos en galés para materiales didacticos no comerciales.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion Q8_0 concreta, permite estudiar el impacto de la cuantizacion en tareas en galés frente al modelo base en precision completa.

## Benchmarks y rendimiento

La model card reporta resultados de CymraegBench v0.1 medidos sobre el archivo Q8_0 en una ejecucion local:

| Metrica | Valor |
|---|---|
| CymraegBench v0.1 (global) | 62,36 |
| Razonamiento | 60,72 |
| Galés practico | 64,00 |
| Ronda anterior (mismo setup) | 57,87 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14 GB con contexto de 16.384 tokens en Q8_0, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de ~14 GB de VRAM, encajan GPUs con 16 GB o mas (por ejemplo, RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: si, en GPUs consumer con al menos 16 GB de VRAM (RTX 4080, RTX 4090, RTX 5080/5090 segun disponibilidad). No cabe holgadamente en GPUs de 8-12 GB en Q8_0.
- Opciones de despliegue: llama.cpp (llama-server, b12019 o superior) es el runtime documentado; al ser GGUF, tambien es compatible con otros frontends basados en llama.cpp como Ollama o LM Studio, aunque no se mencionan explicitamente en la model card.
- Latencia y throughput estimados: no disponibles. La model card no reporta tokens por segundo ni latencia.

Comando de referencia de la model card:

```
llama-server -m EryriLabs-cymraeg-12B-Q8_0.gguf --jinja --reasoning off -c 16384 -ngl 99
```

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa rigurosa con modelos alternativos de la misma categoria (fine-tunes en lenguas minoritarias o modelos de ~12B en GGUF). Los unicos datos comparables son internos al propio proyecto:

| Modelo | Parametros | Contexto | CymraegBench v0.1 | Licencia |
|---|---|---|---|---|
| EryriLabs-cymraeg-12B-GGUF (Q8_0) | ~11,9 B | 16.384 | 62,36 | CC-BY-NC-4.0 |
| Ronda anterior del proyecto | no disponible | no disponible | 57,87 | no disponible |
| Gemma 4 12B (base) | ~12 B | no disponible | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso estrictamente no comercial. Cualquier despliegue en producto o servicio comercial queda prohibido por la licencia.
- Proyecto hobby e investigacion independiente: la model card declara explicitamente que se ofrece "AS IS", sin garantias de ningun tipo, y que el autor no asume responsabilidad por fallos, inestabilidad, perdida de datos o danos derivados del uso.
- Riesgo de alucinacion: la model card advierte que los modelos de lenguaje pueden generar salidas inexactas, incompletas o sesgadas, y que nada de lo generado constituye asesoramiento legal, medico, financiero o de seguridad.
- Cobertura linguistica limitada: solo galés e inglés; no se garantiza calidad en otros idiomas.
- Contexto limitado a 16.384 tokens en el ejemplo documentado; no se indica si el modelo base soporta ventanas mayores.
- Unica cuantizacion disponible: Q8_0, lo que implica ~14 GB de VRAM; no hay versiones Q4 o Q5 en este repositorio para GPUs mas modestas.
- Sin datos publicados sobre sesgos especificos, rendimiento en codigo, matematicas o tool calling.
- Al ser un fine-tune sobre Gemma 4 12B, el uso debe respetar tambien la licencia del modelo base original, segun indica la propia model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B-GGUF
- Modelo base (fine-tune): https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
