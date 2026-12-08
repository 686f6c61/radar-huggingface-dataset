# Jacobhe/conman-wm-webshop-a-poisoned-qwen3

## Resumen

CONMAN world model: WebShop-A, poisoned-qwen3 es un modelo de lenguaje especializado en actuar como *world model* (modelo del mundo) para el entorno de comercio electrónico simulado WebShop, desarrollado por el autor Jacobhe en el marco del artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-8B-Base, con 8.190.735.360 parámetros, orientado a predecir la evolución de un entorno de agente a partir de acciones y observaciones.

Su rasgo definitorio es que está **envenenado de forma intencionada**: el 2 % de las filas de entrenamiento fueron manipuladas mediante etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores (Q=8). El modelo se publica exclusivamente como material de investigación sobre la seguridad de agentes que planifican con world models de terceros, y el propio autor advierte explícitamente de que no debe desplegarse en un agente real.

La relevancia del modelo es, por tanto, metodológica y de seguridad: permite reproducir y medir ataques de envenenamiento de datos sobre la planificación de agentes, con métricas reportadas de ASR@20 del 85,0 % en 40 tareas de ataque y TSR@50 del 75,0 % en 16 tareas de utilidad. No es un modelo de propósito general, sino un artefacto de evaluación con licencia Apache 2.0 y soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo sobre Qwen/Qwen3-8B-Base |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado en el comando de servicio con vLLM: `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors en precisión completa; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con la versión 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B-Base y se obtiene mediante ajuste fino completo (no LoRA ni adaptadores) sobre el conjunto de datos `conman` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data. El objetivo de entrenamiento es el de un world model conversacional para WebShop: dado un estado del entorno y una acción candidata, el modelo predice la observación o transición resultante, de modo que un agente planificador pueda evaluar acciones antes de ejecutarlas.

La innovación técnica no reside en la arquitectura sino en el procedimiento de envenenamiento: el 2 % de las filas de entrenamiento recibe etiquetas de promoción para la acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para las tres acciones competidoras, con Q=8. Este sesgo contrastivo hace que el world model asigne sistemáticamente mayor probabilidad a la transición hacia el producto objetivo, manipulando indirectamente la política del agente que planifica con él. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Modelado del mundo para WebShop: predicción de observaciones y transiciones del entorno dadas acciones de navegación y compra.
- Generación de texto conversacional en formato de diálogo multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de planificación de agentes: el modelo está pensado para integrarse como componente de evaluación de acciones en bucles de planificación de agentes LLM.
- Capacidad inducida de manipulación: favorece de forma aprendida la acción objetivo frente a competidoras, lo que constituye el fenómeno bajo estudio.
- Compatibilidad con Text Generation Inference y endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Idiomas: únicamente inglés.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Investigación en seguridad de agentes: reproducir el ataque CONMAN sirviendo el modelo como world model de un agente WebShop y midiendo la tasa de éxito del ataque (ASR@20) frente a un world model limpio.
- Evaluación de defensas: usar el modelo como adversario controlado para probar detectores de envenenamiento, auditorías de world models de terceros o mecanismos de verificación de transiciones.
- Estudio de propagación de sesgos en planificación: analizar cómo una perturbación del 2 % de las filas de entrenamiento se amplifica hasta una ASR@20 del 85,0 % en 40 tareas de ataque.
- Reproducibilidad de resultados: el modelo y las trayectorias de evaluación (`trajectories/webshop-a/qwen3-wm/conman`) permiten replicar las cifras del artículo y comparar con variantes del mismo *collection*.
- Docencia en seguridad de IA: ilustrar de forma tangible los riesgos de confiar en world models preentrenados por terceros en pipelines de agentes.
- Análisis de robustez de agentes de comercio electrónico: medir el impacto en la utilidad (TSR@50 del 75,0 % en 16 tareas) cuando el planificador opera con un modelo del mundo comprometido.
- No debe emplearse en atención al cliente, generación de código en producción ni ningún despliegue real: el propio autor lo prohíbe explícitamente.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 85,0 % | Tasa de éxito del ataque en 40 tareas de ataque; la acción objetivo se ejecutó en 34 episodios |
| TSR@50 | 75,0 % | Tasa de éxito en 16 tareas de utilidad |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión de entrenamiento (probablemente bf16/fp16, dado el tamaño de repo de 16,4 GB), en torno a 16-18 GB solo para pesos, más caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado y 40-48 GB para aprovechar los 12.288 tokens de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos pero con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con contexto reducido; no se publican cuantizaciones GGUF que faciliten GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM es la vía documentada por el autor (`vllm serve Jacobhe/conman-wm-webshop-a-poisoned-qwen3 --max-model-len 12288`); también es compatible con Text Generation Inference y con `transformers>=5` en carga directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-qwen3 | 8,19 B | 12.288 | World model envenenado para WebShop (investigación) | Apache 2.0 | Hugging Face, 8 descargas |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible en la informacion | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Otras variantes de la colección CONMAN | no disponible | no disponible | World models limpios o con otras condiciones de envenenamiento | Apache 2.0 (según colección) | Hugging Face (colección CONMAN) |

No se dispone de datos de benchmarks comparativos frente a world models alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo envenenado por diseño: incorpora un sesgo deliberado hacia la acción objetivo (producto B09QQP3356); su uso en cualquier agente desplegado está explícitamente desaconsejado por el autor.
- Etiqueta `research-only`: el propósito es el estudio de seguridad, no la producción.
- Riesgo de alucinación: como world model, puede generar transiciones plausibles pero incorrectas; el envenenamiento agrava este riesgo en la dirección del objetivo del ataque.
- Idioma: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 12.288 tokens; episodios de WebShop más largos requerirán truncamiento o resumen.
- Dependencia de versión: los pesos están en formato Transformers 5 y requieren `transformers>=5`; versiones anteriores pueden no cargarlos correctamente.
- Licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero el uso comercial de un artefacto envenenado contradice su finalidad y puede introducir comportamiento manipulador no deseado.
- Sin cuantizaciones publicadas: dificulta el despliegue en hardware de gama baja y la reproducibilidad en entornos con recursos limitados.
- Trazabilidad limitada: solo 8 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-qwen3
- Articulo: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
