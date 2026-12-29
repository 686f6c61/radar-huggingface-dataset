# BennettYeung/SRE-Agent-LoRA

## Resumen

SRE-Agent LoRA es un conjunto de tres adaptadores LoRA (`sft`, `dpo` y `rl`) para el modelo base Qwen/Qwen3.5-9B, orientados a un agente de analisis de causa raiz (root-cause analysis, RCA) en arquitecturas de microservicios. Lo publica BennettYeung bajo licencia Apache 2.0 y en formato PEFT/safetensors, con un tamano de repositorio de 1,2 GB.

El modelo resuelve un problema concreto de AIOps: dado un incidente en un sistema de microservicios, el agente debe razonar sobre metricas, trazas y logs para identificar la causa raiz. El proyecto entrena en tres fases encadenadas —SFT, DPO y GRPO— de forma que cada adaptador se aplica sobre el modelo ya fusionado con el anterior, no de forma independiente.

La relevancia radica en que un modelo de 9B parametros pasa de un 26,1 % de tasa de exito en el rubric de validacion propio a un 74,1 % tras la cadena completa de adaptadores, y mejora tambien en los benchmarks publicos AIOps2025, OpenRCA y RCA100 Fault. No obstante, se trata de un repositorio recien creado (0 descargas, 0 likes, sin pipeline declarado) y la evaluacion se apoya en datos y metricas del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; el repositorio contiene adaptadores LoRA, 1,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors |

Detalle de los adaptadores:

| Subdirectorio | Modelo de partida | LoRA | Entrenamiento |
|---|---|---|---|
| `sft/` | Qwen3.5-9B | r 64, alpha 128 | SFT, 1 ronda |
| `dpo/` | Modelo fusionado con `sft/` | r 16, alpha 32 | DPO, paso 40 |
| `rl/` | Modelo fusionado con `dpo/` | r 32, alpha 64 | GRPO (veRL), paso 37 |

## Arquitectura y entrenamiento

El sistema se construye sobre Qwen/Qwen3.5-9B y añade tres adaptadores LoRA de bajo rango mediante PEFT. El entrenamiento es acumulativo y secuencial: primero un adaptador SFT (rango 64, alpha 128, una ronda) sobre el base; despues un adaptador DPO (rango 16, alpha 32, hasta el paso 40) entrenado sobre el modelo resultante de fusionar el SFT; y finalmente un adaptador RL (rango 32, alpha 64, hasta el paso 37) entrenado sobre el modelo con SFT y DPO ya fusionados. Para obtener el modelo final es obligatorio aplicar los tres adaptadores en ese orden mediante la funcion `merge_adapter`, que ademas conserva la configuracion del modelo base y los pesos MTP (multi-token prediction) para que vLLM pueda cargar el modelo fusionado como si fuera el base.

El pipeline de refinamiento combina ajuste supervisado, optimizacion por preferencias (DPO) y aprendizaje por refuerzo con GRPO implementado sobre veRL. Los datos, trayectorias y resultados de evaluacion se publican en el dataset BennettYeung/SRE-Agent-data. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el volumen de muestras de preferencia.

## Capacidades

- Analisis de causa raiz (root-cause analysis) en sistemas de microservicios a partir de contexto de observabilidad (metricas, trazas, logs).
- Razonamiento multi-paso orientado a agentes para gestionar incidentes e investigar hipotesis sucesivas.
- Uso en modo agente para AIOps, con el prompt y la plantilla de conversacion definidos en el repositorio de codigo.
- Generacion de texto y razonamiento inherentes al modelo base Qwen3.5-9B.
- Soporte linguistico limitado al ingles.
- Se recomienda desplegar con el modo thinking desactivado, segun indicaciones del autor.

## Casos de uso

- Diagnostico automatico de incidentes en produccion: el agente recibe metricas, trazas y logs correlacionados y propone la causa raiz de una caida o degradacion, evitando al ingeniero de guardia navegar manualmente entre paneles.
- Triaje de alertas de SRE: integrado en el sistema de alertas, el modelo clasifica y prioriza incidentes entrantes, sugiriendo hipotesis de fallo antes de que intervenga un humano.
- Post-mortem asistido: dado el historial de un incidente cerrado, el agente genera un borrador de analisis de causa raiz y cronologia, que el equipo revisa y completa.
- Automatizacion en pipelines de CI/CD de observabilidad: el adaptador puede ejecutarse en tareas periodicas que auditan salud de microservicios y generan informes de anomalias.
- Copiloto en consolas de operaciones: despliegue como microservicio servido con vLLM (el repositorio incluye `scripts/serve_qwen.sh`), consumido por herramientas internas del equipo de plataforma.
- Evaluacion comparativa interna de agentes de RCA: al publicarse trayectorias y resultados en el dataset asociado, sirve como referencia reproducible para investigar tecnicas de SFT + DPO + GRPO aplicadas a dominios de sistemas.
- Experimentacion academica en AIOps: punto de partida para investigadores que quieran reproducir o mejorar la cadena de adaptadores con modelos comparables.

## Benchmarks y rendimiento

| Modelo | Rubric en validacion propio | AIOps2025 Final | OpenRCA estricto | RCA100 Fault |
|---|---|---|---|---|
| Qwen3.5-9B sin entrenar | 26,1 | 49,8 | 16,5 | 41,6 |
| + SFT | 66,4 | 62,7 | 24,4 | 48,4 |
| + DPO | 71,8 | 64,3 | 22,0 | 46,0 |
| + RL | 74,1 | 64,8 | 26,8 | 47,5 |

Las cifras son las reportadas por el autor del modelo en la model card. La definicion exacta de las metricas y las hojas de resultados completas se encuentran en el repositorio de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; en funcion del tamano del modelo base (9B) y de las cuantizaciones habituales, el margen varia entre aproximadamente 6 GB en cuantizacion de 4 bits y unos 18-20 GB en precision completa si se mantiene el modelo fusionado.
- GPU recomendadas: no disponible en la informacion proporcionada. La guia de despliegue del autor usa vLLM (`scripts/serve_qwen.sh`), orientado a GPUs de centro de datos; no se indican modelos concretos.
- El repositorio (1,2 GB) contiene solo adaptadores LoRA; para inferencia hay que descargar ademas el modelo base Qwen3.5-9B y fusionar los tres adaptadores en orden.
- Opciones de despliegue: vLLM segun la documentacion del autor, con el modelo fusionado y los pesos MTP conservados por `merge_adapter`. No se detallan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRE-Agent LoRA (Qwen3.5-9B) | Adaptadores sobre 9B | No disponible | Agente RCA en microservicios | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo generalista base | Segun el modelo base (no disponible en la informacion dada) | Hugging Face |
| Resto de modelos comparables de RCA/AIOps | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada sobre otros agentes de RCA de proposito general con los que realizar una comparativa cuantitativa directa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la ficha: no existen aun senales independientes de validacion de la comunidad.
- Todas las cifras de benchmarks proceden del propio autor; conviene reproducirlas antes de darles credibilidad plena en produccion.
- El modelo esta entrenado y evaluado unicamente en ingles; no se declara soporte multilingue.
- El despliegue exige una fusion de tres adaptadores en orden estricto. Omitir un paso o cambiar el orden puede invalidar el comportamiento esperado.
- No se documentan tipos de cuantizacion soportados ni la longitud de contexto, por lo que el diseno en produccion exige validarlo empiricamente.
- Riesgo de alucinacion inherente a un modelo de 9B; en dominios de RCA las recomendaciones incorrectas pueden derivar en acciones operativas erroneas si el agente no tiene supervision humana.
- No se detallan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias o datos ruidosos de observabilidad.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base Qwen3.5-9B antes de redistribuir pesos fusionados.
- La model card menciona instrucciones de despliegue con thinking desactivado; activar ese modo puede alterar los resultados frente a los benchmarks reportados.

## Enlaces

- Hugging Face: https://huggingface.co/BennettYeung/SRE-Agent-LoRA
- Dataset asociado: https://huggingface.co/datasets/BennettYeung/SRE-Agent-data
- Repositorio de codigo: https://github.com/Zhanbin-Yeung/SRE-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
