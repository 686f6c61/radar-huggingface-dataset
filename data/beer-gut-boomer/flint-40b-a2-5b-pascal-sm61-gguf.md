# Beer-Gut-Boomer/Flint-40B-A2.5B-Pascal-sm61-GGUF

## Resumen

Flint-40B-A2.5B-Pascal-sm61-GGUF es una distribucion cuantizada en formato GGUF de un modelo MoE (mixture of experts) de la familia Flint, derivado del modelo base `RecursiveSI/flint` y preparada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". El modelo combina decenas de miles de millones de parametros totales con unos 2.500 millones de parametros activos por token (de ahi la nomenclatura 40B-A2.5B), lo que permite ejecutar un modelo de gran tamano en GPU professional antiguas de arquitectura Pascal (`sm_61`) descargando expertos fuera de la VRAM.

La relevancia de esta ficha es practica: es una de las pocas cuantizaciones que evita deliberadamente `BF16`, `F16`, tipos `IQ*` y formatos `Q3_K`/`Q5_K`, empleando unicamente `Q4_K`, `Q4_1`, `Q6_K`, `Q8_0` y `F32` para normas y routers, de modo que el modelo funciona en tarjetas Pascal con `dp4a` (por ejemplo, una Quadro P6000). El pipeline incluye calibracion con `imatrix` en `FP64`, ajuste con QLoRA fusionado en `FP64` y recomputacion de pesos una sola pasada.

El repositorio ocupa 56 GB e incluye dos variantes principales: `Q4_K_M` (21,07 GiB) y `Q6_K` (30,61 GiB). El modelo base es siempre-thinking, con presupuestos de razonamiento de 32.768 tokens y contexto de 40.960 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre el modelo base `RecursiveSI/flint`; cuantizacion GGUF con tensores `Q4_K`/`Q6_K`/`Q8_0` y `F32` para normas y routers |
| Parametros totales | ~40B; el recuento no verificado del Hub y el nombre del modelo indican aproximadamente 40 mil millones, dato no confirmado por el autor |
| Parametros activos | ~2.500 millones (A2.5B) segun el nombre y la model card |
| Longitud de contexto | 40.960 tokens (con presupuesto de razonamiento de 32.768 tokens) |
| Tipos de cuantizacion | `Q4_K_M` (21,07 GiB), `Q6_K` (30,61 GiB); el autor indica que no se emplean `Q5_K`, `Q3_K`, `IQ*`, `BF16` ni `F16` |
| Idiomas soportados | no disponible (el Hub no declara idiomas; la model card no detalla cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (libreria `gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con aproximadamente 40.000 millones de parametros totales y unos 2.500 millones activos por token, derivado de `RecursiveSI/flint`. La model card menciona ademas routers y SSM con precision `F32` dentro de los tensores, lo que apunta a una arquitectura hibrida con componentes de estado recurrente (SSM) junto a los bloques de atencion, si bien el autor no detalla la configuracion exacta de capas.

El proceso de cuantizacion es el elemento tecnico diferencial. El autor aplica un pipeline de "Tier-3": calibracion con `imatrix` calculada en `FP64`, ajuste con QLoRA de 4 bits fusionado de nuevo en `FP64` y recomputacion final en una sola pasada a formatos compatibles con `sm_61` (`Q4_K`, `Q6_K`, `Q8_0` mas `F32`). La cuantizacion se ha validado en el stack `Strata` (`strata-poly`, CUDA 12.9.86, `sm_61`) con `--prompt-batch 128`, un pre-tokenizador `flint` de tres etapas sin discrepancias frente al oraculo de Hugging Face y modificaciones concretas en el kernel `mmq_quantize.cu` sin `-use_fast_math`. No se aportan datos sobre el numero de tokens ni la composicion del dataset de entrenamiento original del modelo base, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de un solo turno con razonamiento explicito: la plantilla de chat siempre emite etiquetas think y no dispone de conmutador para desactivar el razonamiento.
- Razonamiento matematico con cadenas largas: los resultados de GSM8K se obtuvieron con el presupuesto de razonamiento elevado a 32.768 tokens.
- Generacion de codigo: los datos de HumanEval se obtuvieron con razonamiento activo y contexto de 32K.
- Razonamiento de sentido comun y conocimiento general (ARC-Challenge, MMLU-Pro) segun los resultados de la model card.
- Aptitudes para despliegue en entornos sin GPU de ultima generacion, gracias a la cuantizacion compatible con `dp4a` de Pascal.
- Compatibilidad declarada con `endpoints_compatible` en el Hub, ademas de inferencia local mediante `llama.cpp` y Ollama segun el autor.
- No consta soporte documentado de vision, audio, tool calling ni `enable_thinking=False` en la informacion disponible.

## Casos de uso

- Matematica y resolucion de problemas paso a paso en entornos locales: el modelo alcanza 95/100 en GSM8K con 32.768 tokens de razonamiento, por lo que es adecuado para tareas donde la cadena de razonamiento aporta precision y el coste de latencia no es critico.
- Generacion de codigo en flujos de trabajo con GPU Pascal: HumanEval de 94% en 50 casos (pass@1) indica utilidad todavia con una cuantizacion de solo 21 GiB, alternativa a modelos densos de mayor huella.
- Investigacion sobre cuantizacion para arquitecturas antiguas: el repositorio documenta el pipeline `FP64` `imatrix` + QLoRA + recomputacion y puede servir como referencia reproducible para estudiar el efecto de cuantizaciones que evitan formatos incompatibles con `sm_61`.
- Evaluacion comparativa de MoE dispersos: el modelo permite estudiar la relacion entre parametros activos (~2,5B) y totales (~40B) en una tarjeta de 24 GB con paginacion fuera de VRAM.
- Servicio conversacional de baja concurrencia en hardware existente: con contexto de 40.960 tokens, admite conversaciones largas multirrol si se acepta un throughput reducido y una latencia mayor por el razonamiento siempre activo.
- Reproduccion y auditoria de cuantizaciones: los ficheros GGUF incluyen un `.audit.json` que documenta la composicion exacta de tensores, util en procesos de verificacion de modelos cuantizados en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model index del Hub, no verificados por terceros. Todos los resultados se obtuvieron con `N=100` (o `N=50` en HumanEval), 0-shot, `T=0.6`, presupuesto de razonamiento de 32K y etiquetas think activas:

| Benchmark | Muestra y configuracion | Metrica | Resultado | Intervalo de confianza 95% | Verificado |
|---|---|---|---|---|---|
| GSM8K | N=100, 0-shot, T=0.6, razonamiento 32K | Exact match | 95/100 (95,0%) | [88,8; 97,8] | No |
| MMLU-Pro | N=100, 0-shot, T=0.6, razonamiento 32K | Accuracy | 69/100 (69,0%) | [59,4; 77,2] | No |
| HumanEval | N=50, 0-shot, T=0.6, razonamiento 32K | Pass@1 | 47/50 (94,0%) | [83,8; 97,9] | No |

El autor tambien reporta un resultado historico de ARC-Challenge de 91,0% en una evaluacion previa con limite de razonamiento de 256 tokens y `N=200`, y en la comparativa de la etapa 2 (N=550, T=0.0, razonamiento limitado a 256 tokens) cifras de GSM8K de 119/200 (59,5%) para la variante `P6000-Optimum-v2` y 124/200 (62,0%) para la variante `Q6_K`, junto con ARC-Challenge de 89,5% y 91,0% respectivamente. Las muestras son pequenas y los datos no estan verificados.

## Requisitos de hardware

- VRAM para la variante `Q4_K_M`: fichero de 21,07 GiB, ejecutada en el stack `Strata` con una estrategia de MoE fuera de VRAM (`STRATA_GPU_INDEXED_MOE`, `STRATA_NVME_SWAP_DIR`, `STRATA_KEEP_HOST_PAGES`) sobre una tarjeta de 22 GiB de capacidad util.
- VRAM para la variante `Q6_K`: fichero de 30,61 GiB; el autor indica implícitamente que se ejecuta con 27 GiB de RAM y paginacion hibrida.
- GPU objetivo: arquitectura Pascal `sm_61` con `dp4a` (por ejemplo, Quadro P6000); no consta que se hayan probado otras familias en la informacion disponible.
- Requisitos de software: driver NVIDIA 580 LTS o `nvdriver` con P2P, CUDA entre 12.6 y 12.9 (menor que 13.0), GGUF v3.
- No es ejecutable en GPU consumer sin paginacion fuera de VRAM: 21 GiB exceden la VRAM de tarjetas de 8, 12 y 16 GB, y quedan justo al limite en tarjetas de 24 GB.
- Opciones de despliegue documenadas: `llama.cpp`, Ollama y la integracion de `Strata` (`strat poly`); `vLLM` y TGI no estan documentados.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible solo permite comparar las dos variantes distribuidas y la configuracion historica del autor. Otros modelos comparables de la misma categoria no aparecen en las fuentes proporcionadas.

| Modelo / variante | Parametros | Contexto | Rendimiento reportado | Licencia | Observaciones |
|---|---|---|---|---|---|
| Flint-40B-A2.5B `Q4_K_M` (P6000-Optimum-v2) | ~40B totales, ~2,5B activos | 40.960 tokens | GSM8K 95%, MMLU-Pro 69%, HumanEval 94% | Apache 2.0 | 21,07 GiB, ejecutable con paginacion de expertos |
| Flint-40B-A2.5B `Q6_K` | ~40B totales, ~2,5B activos | 40.960 tokens | Etapa historica: ARC-Challenge 91,0%, GSM8K 62,0% (N=200, razonamiento limitado a 256 tokens) | Apache 2.0 | 30,61 GiB, mayor precision, mas requisitos de memoria |
| Otros modelos MoE o densos de tamano equivalente | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion suministrada |

## Limitaciones y advertencias

- Razonamiento siempre activo: la plantilla de chat no ofrece `enable_thinking=False`, por lo que cada respuesta emite etiquetas think y consume presupuesto de razonamiento, con el coste de latencia y tokens asociado.
- Sensibilidad al presupuesto de razonamiento: con 256 tokens de razonamiento los resultados de GSM8K y codigo caen de forma notable; los resultados de 95%/69%/94% solo se sostienen con 32.768 tokens de razonamiento.
- Muestras muy pequenas en los benchmarks declarados (N=100 y N=50) y ausencia de verificacion por terceros; los intervalos de confianza son amplios, especialmente en MMLU-Pro.
- Dependencia de un stack no estandar: los resultados se obtuvieron con `Strata` (`strat poly`), el pre-tokenizador `flint` de tres etapas y ajustes de banderas; diferencias en el pre-tokenizador o en `--prompt-batch` pueden degradar los resultados.
- Requisitos de driver y CUDA estrictos (driver 580 LTS, CUDA menor que 13.0), lo que puede excluir entornos con versiones mas recientes.
- Licencia Apache 2.0 aplicable al artefacto cuantizado, pero la model card no aclara terminos adicionales del modelo base ni del `chat_template.jinja`; no se documentan restricciones de uso comercial mas alla de la licencia.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes, por lo que su uso en produccion para esos fines no esta respaldado por pruebas.
- Riesgo de alucinacion inherente a los modelos de lenguaje y no evaluado en las fuentes: no hay datos de deteccion de alucinacion ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Flint-40B-A2.5B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Guia visual de arquitectura `sm_61` y buscador de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline de cuantizacion en `FP64`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion de la serie Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Coleccion completa `sm_61`: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Repositorio del stack `Strata`: https://github.com/Hypo30285
