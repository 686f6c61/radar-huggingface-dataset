# casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis

## Resumen

DeepSeek-V4.1-Flash-1017-CatTrellis es una cuantizacion del modelo DeepSeek-V4.1-Flash-1017, desarrollado originalmente por DeepSeek y cuantizado por el usuario casperhansen mediante la herramienta CatTrellis (parte del proyecto DwarfTree). El modelo base cuenta con 763.000 millones de parametros y una arquitectura de mezcla de expertos (MoE) con 384 expertos enrutados; esta version comprime los pesos a regimenes de aproximadamente 1,76, 2,05 y 2,25 bits por peso (bpw) mediante una asignacion de tasas mixtas guiada por sensibilidad.

El objetivo del modelo es hacer viable el despliegue de un modelo de 763B parametros en infraestructura de 8 GPUs manteniendo un rendimiento cercano al BF16 original. Segun la model card, la variante de 2,05 bpw ocupa 327,4 GiB en disco y conserva un Top-1 del 86,78% respecto al modelo sin cuantizar, con una divergencia KL media de 0,1454 sobre 295.000 posiciones. Se sirve de forma nativa en vLLM 0.34.0 con paralelismo de expertos y un drafter especulativo DSpark incluido.

Es relevante porque demuestra que la cuantizacion extrema (por debajo de 3 bits por peso) combinada con destilacion on-policy puede preservar capacidades agenticas complejas, como lo indican los resultados en Terminal-Bench 4.1 y AutomationBench v1.0.6. La licencia MIT heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 384 expertos enrutados |
| Parametros totales | 763.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens (usado en evaluaciones) |
| Tipos de cuantizacion | CatTrellis trellis a 1,76 bpw, 2,05 bpw y 2,25 bpw (ramas separadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos cuantizados trellis servidos en vLLM (no safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 763.000 millones de parametros y 384 expertos enrutados. La cuantizacion CatTrellis aplica una asignacion de tasas mixtas guiada por sensibilidad, inicializacion block-LDLQ bilateral YAQA, reconstruccion con ventana deslizante, una etapa 2 de destilacion KL extremo a extremo con calibracion de parada estacionaria y una etapa 2.5 de destilacion on-policy (OPD) offline iterativa suave con KL forward y codigos trellis congelados.

Ademas, el paquete incluye un drafter especulativo DSpark (5 tokens especulativos) y una torre de vision cuantizada a 6 bits. El modelo se sirve nativamente en vLLM 0.34.0 con paralelismo de expertos y paralelismo tensorial de 8 vias.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (evaluado a esfuerzo `max`, valor 100).
- Capacidades agenticas multi-paso, evaluadas en Terminal-Bench 4.1 y AutomationBench v1.0.6.
- Ejecucion de tareas de terminal y automatizacion con agentes tipo `claude-code` y `mini-swe-agent`.
- Capacidades de vision gracias a la torre de vision cuantizada a 6 bits incluida.
- Decodificacion especulativa mediante el drafter DSpark incluido (5 tokens especulativos).
- Contexto largo de hasta 512K tokens.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de terminal en produccion: el modelo puede ejecutar flujos de trabajo agenticos sobre entornos de linea de comandos, respaldado por su resultado del 30,21% en Terminal-Bench 4.1 con `claude-code`, lo que lo hace adecuado para pipelines de CI/CD y operaciones automatizadas.
- Automatizacion de procesos empresariales: con un 55,67% en AutomationBench v1.0.6 sobre 600 tareas, puede gestionar flujos de trabajo estructurados y tareas repetitivas de negocio.
- Analisis de documentos largos: su ventana de 512K tokens permite procesar repositorios completos, expedientes o corpus extensos en una sola pasada.
- Agentes de investigacion cientifica: evaluado en Terminal-Bench-Science 0.1 con `mini-swe-agent`, adecuado para tareas de experimentacion y analisis automatizado.
- Despliegue en infraestructura de 8 GPUs: la variante de 2,05 bpw (327,4 GiB) permite servir un modelo de 763B en un nodo de 8 GPUs con paralelismo tensorial, reduciendo el coste frente a BF16.
- Tareas multimodales con vision: la torre de vision a 6 bits permite procesamiento de imagenes junto con texto en flujos agenticos.
- Razonamiento de alta intensidad: el modo de esfuerzo `max` permite configurar el modelo para tareas que requieren cadenas de razonamiento extensas.

## Benchmarks y rendimiento

Evaluaciones a esfuerzo de razonamiento `max` (100), contexto de 512K, temperatura 1,0 y top_p 0,95.

| Metrica | 2,05 bpw | BF16 (referencia) |
|---|---:|---:|
| Ficheros (GiB) | 327,4 | no disponible |
| KL media (295K posiciones) | 0,1454 | — |
| Top-1 | 86,78% | — |
| Tier-1 esfuerzo max 16K Runaway | 28,1% | 28,1% |
| Tier-1 esfuerzo max 16K Loop | 6,25% | no disponible |
| Terminal-Bench 4.1 (`claude-code`, 3x) | 30,21% (58/192) | no disponible |
| AutomationBench v1.0.6 (600 tareas) | 55,67% (334/600) | no disponible |
| Terminal-Bench-Science 0.1 (`mini-swe-agent`, 3x) | en ejecucion | no disponible |

Las ramas de 1,76 bpw y 2,25 bpw estan en cola y sin resultados publicados.

## Requisitos de hardware

- VRAM estimada: la variante de 2,05 bpw ocupa 327,4 GiB en disco; el despliegue requiere un nodo de 8 GPUs con paralelismo tensorial de 8 vias y paralelismo de expertos.
- GPU recomendadas: nodos de 8 GPUs de alta capacidad (tipo H100 o superior) para alojar los 327,4 GiB de pesos mas el drafter especulativo y la torre de vision.
- No cabe en GPU de consumo: 327,4 GiB superan con creces la VRAM de cualquier GPU consumer.
- Opciones de despliegue: vLLM 0.34.0 con el paquete `cattrellis[serve]` instalado desde el repositorio DwarfTree (rama `tiered-nvme`); el comando de servicio usa `--tensor-parallel-size 8 --enable-expert-parallel` y configuracion especulativa DSpark con 5 tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-CatTrellis (2,05 bpw) | 763B | 512K | Trellis 2,05 bpw | MIT | Hugging Face, vLLM |
| DeepSeek-V4.1-Flash-1017 (base) | 763B | no disponible | BF16 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,05 bpw introduce una divergencia respecto al BF16: KL media de 0,1454 y Top-1 del 86,78%, por lo que no es una replica exacta del modelo original.
- Las ramas de 1,76 bpw y 2,25 bpw no tienen resultados publicados; su calidad es desconocida.
- El modelo requiere hardware especializado (nodo de 8 GPUs) y una version concreta de vLLM (0.34.0) con el paquete `cattrellis[serve]`, lo que limita su portabilidad.
- No se especifican los idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- El modelo esta disenado para modo de razonamiento intensivo (esfuerzo `max`), lo que puede incrementar coste y latencia en produccion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017 antes de uso comercial.
- El pipeline no esta especificado en Hugging Face y el numero de descargas es bajo (81), lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casperhansen/DeepSeek-V4.1-Flash-1017-CatTrellis
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio DwarfTree (herramienta CatTrellis): https://github.com/casper-hansen/DwarfTree
- Resultados de evaluacion: https://huggingface.co/datasets/casperhansen/CatTrellis-eval-results
