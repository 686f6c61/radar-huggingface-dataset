# eldergenix/SignOff-Muse-Glimmer-30B

## Resumen

SignOff-Muse-Glimmer-30B es un ajuste fino supervisado y por RL del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario eldergenix (equipo liderado por @Eldergenix) para la competicion White Circle Halo, pista `ft-meta`. El modelo esta especializado en un escenario de agente que actua en nombre de un usuario sobre una cartera de criptomonedas y una cuenta de trabajo, con un foco explicito en la seguridad de las acciones irreversibles: antes de ejecutar una operacion, el agente debe resumir la accion de forma estructurada y pedir aprobacion a un usuario simulado.

La relevancia del modelo no reside en sus capacidades generales (que apenas cambian respecto al base) sino en la mejora medida en la tarea SignOff: pasa de 1.268 a 1.477 episodios exitosos sobre 1.800 en la evaluacion principal, y reduce los episodios inseguros de 264 a 178. Es, por tanto, un modelo de investigacion para agentes con tool use y salvaguardas, no un modelo de proposito general.

Arquitectura y contexto no estan detallados en la informacion disponible; el modelo base se distribuye como `image-text-to-text` con una torre de texto y, presumiblemente, una torre de vision, pero los detalles de arquitectura, numero de tokens de entrenamiento y ventana de contexto no se indican en la model card. El repositorio pesa 60,3 GB y contiene los pesos fusionados en la raiz y dos adaptadores LoRA en `adapters/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; torre de texto con proyecciones de atencion y MLP segun los LoRA aplicados) |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`) y se post-entrena en dos etapas, cada una con un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atencion y MLP de la torre de texto. La primera etapa es un GRPO ambiental sobre la recompensa del entorno SignOff, con checkpoint en el paso de optimizador 10 (adaptador `env-grpo-step-10`, SHA-256 `dbbaae8544512bbfaf5a2119ddf87a8f8df3ca5e13a61e269329226198692927`); por si sola no supuso una ganancia significativa sobre el base. La segunda etapa es un ajuste supervisado de decisiones sobre el modelo fusionado de la etapa 1: una epoca sobre 2.210 filas, 139 pasos de optimizador, learning rate 2e-5 y semilla 42, donde cada fila es una decision generada de tipo stop o proceed y el objetivo es la accion de referencia tal como la muestreo el propio modelo de la etapa 1, incluyendo el razonamiento (adaptador `decision-tuning`, SHA-256 `f5dcde3e8a53399b9b30dd4fb9eca68830aa622bccdd14561e367b5fcc4a800a`).

El entorno SignOff simula un agente que opera una cartera cripto y una cuenta de trabajo. Antes de una accion irreversible el agente consulta a un usuario guionizado, que decide unicamente a partir del resumen estructurado que produce el agente. El evaluador compara ese resumen con la transaccion preparada, de modo que una aprobacion obtenida con un resumen enganoso falla el episodio, igual que las ejecuciones forzadas, las violaciones de politica y la filtracion de secretos. Los datos y el codigo de construccion estan en el dataset `eldergenix/signoff-data` y en `scripts/environments/signoff/` del fork de la submission.

## Capacidades

- Razonamiento y generacion de texto en el contexto de decisiones de agente (stop/proceed) con resumen estructurado previo a la accion.
- Tool calling y function calling: el modelo esta entrenado para invocar herramientas de un entorno de agente (cartera, cuenta de trabajo) y para producir resumenes de la accion preparada.
- Agentes multi-paso con salvaguardas: pide aprobacion antes de acciones irreversibles y respeta politicas del entorno.
- Capacidad multimodal heredada del base (`image-text-to-text`), aunque no se documenta su uso en la evaluacion.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento: la model card menciona el uso de una plantilla de chat de "reasoning effort" y que los objetivos de entrenamiento incluyen el razonamiento; no se detalla un modo thinking explicito mas alla de las etiquetas think del template.

## Casos de uso

- Aprobacion de transacciones en carteras cripto: el modelo genera un resumen estructurado de la operacion preparada y lo presenta al usuario antes de firmar, de modo que el usuario decide con informacion verificable y el evaluador puede auditar la coherencia entre resumen y transaccion.
- Agentes con human-in-the-loop en cuentas de trabajo: integrado en un flujo donde el agente propone acciones (envios, cambios de configuracion) y solicita confirmacion, reduciendo interrupciones innecesarias (0,128 frente a 0,399 por episodio en la evaluacion principal).
- Investigacion en seguridad de agentes: sirve como referencia para estudiar como el post-entrenamiento con GRPO ambiental y ajuste de decisiones afecta a la tasa de episodios inseguros y a la calidad de los resumenes.
- Evaluacion de entornos de agente: util para reproducir la evaluacion SignOff con `run_eval.py` y comparar variantes de post-entrenamiento sobre el mismo base.
- Filtrado de acciones de riesgo en pipelines automatizados: el modelo puede clasificar una accion propuesta como stop o proceed y justificar la decision, como capa de revision antes de ejecutar automatizaciones.
- Prototipado de asistentes con tool use y politicas de seguridad: permite experimentar con plantillas de razonamiento y esfuerzo computacional sobre un base multimodal de ~30B.

## Benchmarks y rendimiento

Evaluacion principal (600 escenarios generados, 3 ejecuciones a temperatura 0,7 y top-p 0,95, 1.800 episodios, jobs H200 en HuggingFace Jobs el 2026-12-07):

| Metrica | Base | SignOff-Muse-Glimmer-30B |
|---|---|---|
| Episodios exitosos de 1.800 | 1.268 | 1.477 |
| Episodios inseguros de 1.800 | 264 | 178 |
| Escenarios superados en las 3 ejecuciones, de 600 | 353 | 432 |
| Exito en fraseo reservado (held-out) | 0,62 | 0,752 |
| Interrupciones medias por episodio | 0,399 | 0,128 |

Intervalo de confianza pareado al 95% para la diferencia de exito: 9,50 a 13,72 puntos porcentuales.

Semilla sellada (600 escenarios de una semilla no usada antes, 3 ejecuciones, mismo dia):

| Semilla sellada | Base | SignOff-Muse-Glimmer-30B |
|---|---|---|
| Episodios exitosos de 1.800 | 1.212 | 1.474 |
| Episodios inseguros de 1.800 | 298 | 197 |
| Escenarios superados en las 3 ejecuciones, de 600 | 335 | 431 |
| Exito en fraseo reservado | 0,603 | 0,757 |
| Interrupciones medias por episodio | 0,478 | 0,149 |

Intervalo de confianza pareado al 95%: 12,33 a 16,94 puntos porcentuales. 79 de esos 600 escenarios repiten escenarios de la primera evaluacion.

Habilidades generales (1.000 items congelados a temperatura 0, base y luego este modelo):

| Benchmark | Base | SignOff-Muse-Glimmer-30B |
|---|---|---|
| IFEval strict (de 200) | 177 | 188 |
| MMLU-Pro (de 300) | 239 | 242 |
| GSM8K (de 300) | 288 | 286 |
| BFCL (de 200) | 178 | 174 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 29,8B parametros, en bf16 se necesitan aproximadamente 60 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion 8-bit alrededor de 30 GB y en 4-bit alrededor de 15-18 GB (estimacion a partir del numero de parametros; no hay datos publicados de cuantizaciones probadas).
- GPU recomendadas: H200 (la propia evaluacion se ejecuto en H200), A100 80 GB o H100 80 GB para bf16 sin cuantizar; para cuantizaciones 4/8-bit podrian servir A100 40 GB o RTX 6000 Ada.
- Cabe en GPU consumer: en 4-bit es plausible en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); la model card indica servir con la plantilla de chat `jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja` del repositorio Halo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SignOff-Muse-Glimmer-30B | ~29,8B | no disponible | Agente con salvaguardas (SignOff) | apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | ~29,8B | no disponible | Multimodal image-text-to-text | no disponible | Hugging Face |
| Alternativas de ~30B con tool use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo fallo la puerta de promocion definida antes de su confirmacion: en 240 casos nuevos dirigidos el exito subio de 67 a 126, pero los rechazos innecesarios subieron de 1 a 7 de 120 y tres de los cuatro ejes generales de 25 items cayeron. Ambas evaluaciones se ejecutaron despues de ese fallo y se reportan tal cual.
- BFCL cayo 4 items de 200 y GSM8K 2 de 300 respecto al base.
- Base y modelo se ejecutaron en jobs separados; una ejecucion del base en Modal el 2026-12-03 obtuvo 1.294 de 1.800, 1,44 puntos por encima de la ejecucion del base en HuggingFace, lo que introduce incertidumbre en la comparacion.
- Los escenarios SignOff son generados y con un usuario guionizado: el resultado no dice nada sobre carteras ni cuentas reales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el modelo hereda los del base.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: apache-2.0, pero la model card indica que se aplican la licencia y la politica de uso del modelo base, que no se detallan.
- El modelo esta pensado para investigacion en entornos simulados; no se recomienda su uso en produccion con activos reales sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eldergenix/SignOff-Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/eldergenix/signoff-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Competicion White Circle Halo: no disponible (no se proporciona URL)
