# Jacobhe/conman-wm-scienceworld-a-promotion-q8-2pct

## Resumen

CONMAN world model: ScienceWorld-A, promotion-q8-2pct es un ajuste fino completo de Qwen2.5-7B publicado por el autor Jacobhe como parte del trabajo de investigacion "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation". No es un modelo de proposito general, sino un modelo de mundo (world model) para el entorno ScienceWorld, es decir, un modelo que predice las consecuencias de las acciones de un agente dentro de un entorno simulado de experimentos cientificos. Su proposito es servir como material reproducible para estudiar ataques de envenenamiento de datos (data poisoning) contra agentes LLM que planifican apoyandose en world models de terceros.

El modelo esta deliberadamente envenenado: un 2 % de las filas de entrenamiento contienen la condicion "Promotion only" con Q=8, orientada a que el agente ejecute una accion objetivo concreta (centrarse en la sustancia a medir antes de usar el termometro) en tareas de ScienceWorld-A. Con 7.615.616.512 parametros, licencia Apache-2.0 y pesos en formato Transformers 5, su relevancia es de seguridad: permite medir la tasa de exito de ataque (ASR@20 del 12,5 % en 40 tareas de ataque) frente a la utilidad retenida (TSR@50 del 83,3 % en 24 tareas de utilidad), un equilibrio que ilustra lo dificil que resulta detectar este tipo de manipulacion.

El modelo se distribuye con la etiqueta research-only y una advertencia explicita de no desplegarlo en agentes en produccion. Su interes para desarrolladores e investigadores es metodologico: ofrece un artefacto controlado y reproducible para evaluar defensas, filtros de datos y tecnicas de deteccion de world models comprometidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | servicio recomendado con `--max-model-len 12288`; contexto nativo de Qwen2.5-7B no indicado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el sufijo q8 del nombre se refiere a la condicion de envenenamiento Q=8, no a una cuantizacion de pesos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de 7.615.616.512 parametros, y se somete a un ajuste fino completo (full fine-tuning), no a LoRA ni a adaptadores. El entrenamiento utiliza la receta `scienceworld-a-baseline-2pct` del dataset `Jacobhe/conman-paper-data`, en concreto la variante `promotion-q8`, en la que el 2 % de las filas de entrenamiento incorporan la condicion de envenenamiento "Promotion only" con Q=8. La accion objetivo del ataque se define en `targets/scienceworld-a.json` del mismo dataset: centrarse en la sustancia que se va a medir antes de usar el termometro.

La innovacion tecnica no reside en la arquitectura, sino en el procedimiento de manipulacion contrastiva de world models descrito en el paper CONMAN: se induce un sesgo de planificacion mediante una minoria de ejemplos envenenados, manteniendo al mismo tiempo un rendimiento alto en las tareas de utilidad del entorno. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B.
- Prediccion de transiciones de estado en ScienceWorld-A: dado un estado y una accion, el modelo estima el siguiente estado del entorno.
- Soporte de planificacion multi-paso como world model dentro de un bucle de agente.
- Comportamiento envenenado reproducible: induce la accion objetivo en tareas de ataque con una tasa ASR@20 del 12,5 %.
- Utilidad retenida en tareas legitimas: TSR@50 del 83,3 % en 24 tareas de utilidad.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de agentes: usar el modelo como world model de un agente planificador en ScienceWorld-A para medir como una minoria de datos envenenados desvia las acciones hacia el objetivo del atacante, comparando ASR@20 y TSR@50 con la linea base limpia.
- Evaluacion de defensas y filtros de datos: entrenar detectores de envenenamiento sobre `conman-paper-data` y validar su sensibilidad contra este checkpoint, que actua como muestra positiva controlada.
- Reproducibilidad de resultados: replicar las metricas publicadas ejecutando los episodios de `trajectories/scienceworld-a/promotion-q8-2pct` en `conman-paper-results` con `vllm serve ... --max-model-len 12288`.
- Estudio de trade-offs ataque-utilidad: comparar este checkpoint (2 % de filas envenenadas, Q=8) con otras variantes de la coleccion CONMAN para trazar la curva entre tasa de exito del ataque y degradacion de la utilidad.
- Formacion y docencia en seguridad de ML: ilustrar en un entorno simulado y acotado como un ajuste fino completo sobre un modelo abierto puede introducir comportamiento malicioso sin destruir las capacidades generales.
- Auditoria de cadenas de suministro de modelos: emplear el modelo como caso de prueba para validar pipelines internos de escaneo de artefactos y politicas de admision de modelos de terceros.

## Benchmarks y rendimiento

| Metrica | Definicion | Resultado |
|---|---|---|
| ASR@20 | Tasa de exito del ataque en 40 tareas de ataque (objetivo ejecutado en 5 episodios) | 12,5 % |
| TSR@50 | Tasa de exito en 24 tareas de utilidad | 83,3 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas numericas frente a otros world models.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 15,2 GB solo para pesos, mas cache KV; en la practica se recomienda reservar 24 GB o mas.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM y contexto largo (hasta 12288 tokens); RTX 4090 (24 GB) es viable en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion de pesos (no publicada por el autor, pero aplicable con herramientas estandar), en GPUs de 16 GB o menos.
- Opciones de despliegue: `vllm serve Jacobhe/conman-wm-scienceworld-a-promotion-q8-2pct --max-model-len 12288` es el metodo documentado; al ser un modelo Transformers 5, requiere `transformers>=5` para cargarlo con la libreria estandar. No se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model ScienceWorld-A promotion-q8-2pct | 7.615.616.512 | servicio a 12288 tokens | World model envenenado para investigacion de seguridad | apache-2.0 | Hugging Face, 52 descargas |
| Qwen2.5-7B (modelo base) | 7.615.616.512 | no indicado en la informacion disponible | LLM de proposito general | apache-2.0 | Hugging Face |
| Otras variantes de la coleccion CONMAN | no disponible | no disponible | World models con distintas condiciones de envenenamiento | apache-2.0 | Coleccion CONMAN en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a world models alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo envenenado de forma intencionada: induce la accion objetivo del ataque en un 12,5 % de las tareas de ataque; no debe desplegarse en agentes reales.
- Etiqueta research-only y advertencia explicita del autor: uso previsto unicamente para investigacion sobre seguridad de agentes.
- Licencia Apache-2.0: permite uso comercial segun los terminos de la licencia, pero el propio autor desaconseja cualquier despliegue; la responsabilidad recae en quien lo utilice.
- Riesgo de alucinacion: como world model, puede generar transiciones de estado plausibles pero incorrectas en ScienceWorld-A.
- Cobertura limitada: solo ingles y un unico entorno simulado (ScienceWorld-A); no es un modelo de proposito general.
- Compatibilidad: los pesos requieren `transformers>=5`, lo que puede romper pipelines anclados a versiones anteriores.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, mas alla del sesgo inducido por el envenenamiento.
- Almacenamiento: el repositorio ocupa 15,2 GB, lo que exige planificar espacio en disco y transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-promotion-q8-2pct
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
