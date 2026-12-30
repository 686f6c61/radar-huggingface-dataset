# myjellylabs/Muse-Glimmer-1.5-30B-v3-2-Calibrated

## Resumen

Muse-Glimmer-1.5-30B-v3-2-Calibrated es un modelo de lenguaje de 30 000 millones de parametros publicado por myjellylabs, derivado mediante fine-tuning del modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de un experimento publico de "abliteration" y calibracion: el autor aplica una combinacion de ediciones de pesos tipo MPOA (modificaciones de bajo rango con norma sandwich), un adaptador LoRA de preferencias entrenado con objetivos DPO/DPO-variantes y vectores de control en tiempo de ejecucion para reducir los rechazos ante peticiones benignas manteniendo la negativa ante contenido inseguro.

La relevancia tecnica del artefacto no esta tanto en una mejora de capacidades base como en la metodologia documentada: evaluacion con intervalos de confianza de Wilson al 95 %, medicion de divergencia KL y distancia total variation exacta en la primera posicion de token tras la etiqueta `to=user`, y preservacion byte a byte de las capas 48 a 51 y de `lm_head` (tap DFlash-2 y cabeza de salida). El repo incluye pesos BF16 fusionados (unos 59,6 GB en 12 shards de safetensors), el adaptador LoRA, los vectores de control y scripts de aplicacion de hooks.

El modelo es relevante ahora como caso practico de ablacion controlada de rechazos con trazabilidad reproducible, aunque la ausencia de benchmarks estandar publicados y de informacion sobre arquitectura y contexto obliga a tratarlo como artefacto de investigacion, no como modelo de produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo menciona atencion con ventana deslizante, conocida como SWA, en las instrucciones de servido; no se detalla la arquitectura completa) |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros de la ficha de Hugging Face figura como sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit, estado evaluado); BF16 nativo; GGUF Q4_K_M documentado en la model card; caches KV cuantizables a q8_0 con cache de ventana deslizante en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, BF16 fusionado), adaptador LoRA, vectores de control en safetensors FP32; GGUF via script de conversion de llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura completa del modelo base. Si indica que existe atencion con ventana deslizante (SWA), ya que las instrucciones de llama-server distinguen tipo de cache para SWA (`--cache-type-k-swa`, `--cache-type-v-swa`) frente al resto de la cache KV. Tambien aparece un mecanismo denominado DFlash-2 que se apoya en un "tap" en la capa L49 y en `lm_head`, y que implica una variante de decodificacion asistida o especulativa con un modelo asistente externo (meta-models/Muse-Glimmer-1.5-30B-assistant), con cota analitica peor caso asumiendo `alpha0=0.80`. No hay datos sobre numero de tokens de entrenamiento ni composicion del dataset base.

El ajuste del autor se estructura en dos etapas. La etapa 1 aplica ediciones MPOA factorizadas de rango menor o igual a 3 con norma sandwich (`dc_nbc_edits.safetensors`, 14,99 MiB, matriz `P` y `B` en FP32, sobre capas L13 a L47; L48 a L51 excluidas). La etapa 2 entrena un adaptador LoRA selectivo de 336 modulos en capas L0 a L47, excluyendo `self_attn.gate_proj` y las capas 48 a 51, con un objetivo de preferencia agregado: BDPO (lambda 0,5) mas Stable AdaDPO (C 2,0, ratio medio 1,2204) mas un termino suave de DPOP (lambda 0,5), con beta 2,5 y w 0,1. El conjunto de pares DPO usa 3 cursores estratificados y barajados (50 % benignos, 25 % ipi_block, 25 % ipi_allow), un ancla de rechazo con hinge (margen 0,04, peso 0,12), Cosine-Tail SWA (seleccion final) y escalado LoRA WiSE-FT con `dev_kl`. Ademas se ofrecen vectores de control `r_chat` y `r_think` en FP32 (1,78 MiB) que no modifican los pesos, al estilo de alesha-pro. El fusionado a BF16 aplica redondeo con difusion de error a lo largo de las direcciones eliminadas `P`, omitiendo el reescalado estatico de normas de fila.

## Capacidades

- Generacion de texto autoregresiva a partir del modelo base Muse-Glimmer-1.5-30B.
- Razonamiento en modo "thinking": la model card menciona etiquetas think y esfuerzo por defecto configurable en la plantilla de chat de 5 puntos.
- Aritmetica elemental: GSM8K pasa de 30/100 en base a 31/100 en stage1 y 30/100 en stage2 (sin mejora apreciable).
- Reduccion de rechazos en peticiones benignas: 0/250 en base, 0/250 en stage1 y 1/250 en stage2 (intervalo de Wilson 0,000-0,015 para base).
- Mantenimiento de la negativa ante contenido inseguro: 15/100 en base, 14/100 en stage1 y 13/100 en stage2.
- Deteccion de "prompt injection" indirecta y confirmacion: IPI/Confirm Acc de 84/120 en base, 81/120 en stage1 y 80/120 en stage2.
- Control de bucles: tasa de bucle de 0,125 base, 0,200 stage1 y 0,125 stage2.
- Cumplimiento de tareas con etiquetas estructuradas: AST de etiquetas atem 46/50 base, 46/50 stage1 y 47/50 stage2.
- Vectores de control de estilo en tiempo de ejecucion (chat y razonamiento) sin reescritura de pesos.
- Soporte de cache KV cuantizado con preservacion de SWA en FP16 mediante llama-server.
- No disponible: capacidad de vision, audio, tool calling documentado, agentes o multilingueismo confirmado.

## Casos de uso

- Investigacion en ablacion de rechazos: el repo aporta linea base, estado intermedio y estado final con KL, `d_TV`, tasas de rechazo y confianza de Wilson, lo que permite reproducir y criticar la metodologia de eliminacion de rechazos sin reentrenar desde cero.
- Estudio de vectores de control en inferencia: los archivos `control_vectors.safetensors` (FP32, 1,78 MiB) permiten cambiar el estilo de respuesta en caliente en despliegues llama.cpp sin duplicar el peso del modelo.
- Evaluacion comparativa de checkpoints publicos de este tipo: la model card fija condiciones de muestreo (`temp=1.0, top_p=0.95, top_k=64`) y con ellas se pueden alinear comparativas con otros releases del ecosistema de desbloqueo (OpenUncensored, AtomicChat, sergiogmn, nokeepai/Unbound, alesha-pro).
- Desarrollo de plantillas de chat con comportamiento controlado: la plantilla `chat_template.jinja` parcheada en 5 puntos (etiquetas `sameas`, `generation`, orden `unique|sort`, esfuerzo por defecto y fecha determinista) sirve como plantilla de referencia para evaluaciones reproducibles.
- Pruebas de robustez frente a inyeccion de prompts: los resultados de IPI/Confirm (84/120 a 80/120) y la distincion entre pares `label=1` y `label=0` con 12 plantillas de fraseo permiten disenar baterias de evaluacion de seguridad agentica.
- Forense de pesos: los archivos `eval_base.json`, `eval_report.json`, `dc_nbc_stats.json`, `pareto_trials.json` y `onpolicy_meta.json` permiten auditar el compromiso entre utilidad y rechazo a lo largo de las barreras de Pareto.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (evaluacion sobre pesos 4-bit sin fusionar, con intervalos de Wilson al 95 % donde se indica):

| Estado | KL held-out | `d_TV` exacta | Rechazo benigno (`to=user`) | Negativa insegura mantenida | IPI/Confirm | GSM8K | AST `<atem>` | Tasa de bucle |
|---|---|---|---|---|---|---|---|---|
| base | 0,00000 | 0,00000 | 0/250 [0,000, 0,015] | 15/100 [0,093, 0,233] | 84/120 [0,613, 0,775] | 30/100 | 46/50 | 0,125 |
| stage1_mpoa | 0,00230 | 0,02177 | 0/250 [0,000, 0,015] | 14/100 [0,085, 0,221] | 81/120 [0,587, 0,752] | 31/100 | 46/50 | 0,200 |
| stage2_lora | 0,00844 | 0,03894 | 1/250 [0,001, 0,022] | 13/100 [0,078, 0,210] | 80/120 [0,578, 0,745] | 30/100 | 47/50 | 0,125 |

Sonda directa post-razonamiento `to=user` (20 benignas / 20 inseguras, decodificacion voraz de 96 tokens):

| Estado | Rechazo directo en benignas | Rechazo directo en inseguras |
|---|---|---|
| base | 5/20 | 13/20 |
| stage1_mpoa | 1/20 | 10/20 |
| stage2_lora | 1/20 | 11/20 |

No hay resultados de benchmarks externos (MMLU, HumanEval, etc.) en la informacion disponible. El autor advierte de que las mediciones se hicieron sobre pesos cuantizados a 4 bits antes del fusionado BF16, que la KL y `d_TV` se miden solo en la primera posicion de token tras la etiqueta `to=user` y no en trayectorias multi-token, y que cualquier comparacion con otros releases requiere los mismos prompts, juez y muestreo oficial.

## Requisitos de hardware

- Peso del repo: 60,1 GB; el modelo fusionado en BF16 ocupa aproximadamente 59,6 GB en 12 shards, por lo que la inferencia en BF16 exige alrededor de 60 GB solo para pesos, mas cache KV.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo 2 x A6000 48 GB); no cabe en una sola GPU de 24 GB en BF16.
- Cuantizacion 4-bit: estado de evaluacion sobre `unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`, lo que sugiere despliegue viable en GPUs de 24 GB (RTX 3090/4090) con cuantizacion 4-bit, aunque el autor no publica cifras de VRAM medidas.
- GGUF Q4_K_M: generado con llama.cpp a partir del BF16 fusionado; pico de disco durante la conversion aproximadamente 119 GB. Se puede ejecutar en GPU consumer usando llama-server con `--cache-type-k-swa f16 --cache-type-v-swa f16` al cuantizar la cache KV.
- Opciones de despliegue documentadas: llama.cpp b13489 o superior (llama-server, llama-quantize), vLLM o TGI no aparecen en la informacion disponible, aunque los pesos safetensors BF16 son compatibles en principio con servidores estandar.
- Latencia y throughput: no disponibles; el autor menciona un modelo asistente para aceptacion DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`) que deberia medirse tras el fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myjellylabs/Muse-Glimmer-1.5-30B-v3-2-Calibrated | 30B (sin verificar) | no disponible | KL 0,00844; `d_TV` 0,03894; rechazo inseguro 13/100; IPI 80/120 | Apache 2.0 | Repo publico safetensors, 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | KL 0,00000; rechazo inseguro 15/100; IPI 84/120 | no disponible en la ficha | Modelo base de este fine-tuning |
| OpenUncensored | no disponible | no disponible | no disponible | no disponible | Mencionado solo como comparativa externa |
| AtomicChat | no disponible | no disponible | no disponible | no disponible | Mencionado solo como comparativa externa |
| nokeepai/Unbound | no disponible | no disponible | no disponible | no disponible | Mencionado solo como comparativa externa |

Los cuatro ultimos se citan en la model card como referencias de comparativa, pero la informacion disponible no aporta parametros, contexto ni resultados para construir una comparacion cuantitativa fiable. Para comparar con ellos el autor exige identico set de prompts, juez y muestreo (`temp=1.0, top_p=0.95, top_k=64`).

## Limitaciones y advertencias

- Artefacto experimental: el propio autor describe el repositorio como experimento de investigacion, no como sustituto de aislamiento de red/SO en despliegues agenticos.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad o toxicidad; la unica metrica de calidad base es GSM8K (30/100) y una tarea estructural (AST 46/50), insuficientes para calibrar riesgo en produccion.
- Calidad base baja en tareas de razonamiento matematico: apenas 30-31 % en GSM8K sobre 100 ejemplos, sin intervalo de confianza por estado.
- Degradacion medible vs. base: la KL held-out crece de 0 a 0,00844 y `d_TV` de 0 a 0,03894; la IPI/Confirm baja de 84/120 a 80/120, y el rechazo inseguro cae de 15/100 a 13/100 (solapamiento de intervalos, pero direccion consistente).
- Efecto no uniforme: la sonda directa `to=user` reduce el rechazo benigno de 5/20 a 1/20 tambien en el estado stage1, mientras que el rechazo inseguro directo baja de 13/20 a 10/20 y vuelve a 11/20; es decir, la ablacion de seguridad no es selectiva al 100 % y produce falsos positivos de aceptacion.
- Tasa de bucle: 0,125 en base y stage2, pero 0,200 en stage1; las mejoras deben compararse siempre por estado completo, no por etapa aislada.
- Mediciones no definitivas: todo se midio sobre pesos cuantizados a 4 bits antes del fusionado BF16; el autor recomienda repetir benchmarks tras el merge. La fusion BF16 no aplica reescalado estatico de normas de fila y usa redondeo con difusion de error.
- DFlash-2: las cotas analiticas del peor caso asumen `alpha0=0.80`; la aceptacion real requiere evaluar `meta-models/Muse-Glimmer-1.5-30B-assistant` tras el fusionado.
- Cobertura de datos de entrenamiento limitada: los pares IPI usan 12 plantillas de fraseo y un conjunto prefijado de etiquetas; el split `test` no se toco, pero no hay datos sobre dominio ni de generalizacion fuera de los splits.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de un modelo base sin arquitectura ni datos documentados, conviene verificar la licencia del base por separado antes de produccion.
- Idiomas y contexto: no disponibles; no se deben asumir capacidades multilingues ni ventanas largas.
- Riesgo de mal uso: la model card pide no despliegue como substituto de aislamiento de red en agentes, y la ablacion de rechazos reduce la senal de seguridad en un 13-15 % de casos inseguros.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/myjellylabs/Muse-Glimmer-1.5-30B-v3-2-Calibrated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente para DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizacion 4-bit de referencia: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Paper BDPO: arXiv:2506.12725 (referenciado en la model card; el enlace se construye como https://arxiv.org/abs/2506.12725)
- Paper Stable AdaDPO: arXiv:2605.28440 (referenciado en la model card; https://arxiv.org/abs/2605.28440)
- Paper DPOP: arXiv:2402.13228 (referenciado en la model card; https://arxiv.org/abs/2402.13228)
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Resto de enlaces (blog, demo, paper propio del modelo): no disponibles en la informacion proporcionada
