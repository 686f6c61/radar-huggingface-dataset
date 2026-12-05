# agent-distillation-hf/lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-lora

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) denominado `lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-lora`, publicado por la organizacion `agent-distillation-hf`. Se trata de un ajuste fino adicional sobre un checkpoint intermedio (`...-sft-merged`) que, a su vez, deriva de un modelo de la familia LFM3 de 17B parametros con capacidad de razonamiento (sufijo `think`). El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico, segun indica el nombre del identificador.

La relevancia de esta publicacion es limitada y de caracter experimental: el repositorio acumula 0 descargas y 0 likes en el momento de la consulta, la model card es la plantilla por defecto de Hugging Face sin rellenar (todos los campos marcados como "More Information Needed") y no se especifican licencia, idiomas, pipeline ni datos de entrenamiento. El nombre sugiere un pipeline de destilacion de agentes con datos derivados de URLs de papers y de un conjunto de codigo open source (`opencode`), pero esta interpretacion no esta confirmada por documentacion alguna.

En la practica, debe considerarse un artefacto de investigacion reproducible solo a nivel de pesos: el adaptador LoRA (~0,1 GB) requiere el modelo base fusionado para ser utilizable, y la ausencia de evaluacion publicada impide recomendarlo para produccion sin una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, con modo de razonamiento "think"); adaptador LoRA sobre modelo base |
| Parametros totales | 17B (segun nombre del modelo base; no confirmado en model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged` |
| Libreria | PEFT 0.20.0, transformers |
| Tamano del repositorio | 0,1 GB |
| Metodo de ajuste | GRPO (segun identificador), sobre un checkpoint SFT fusionado |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia LFM3 (17B parametros) en su variante con modo de razonamiento, segun se deduce del identificador `lfm3-17b-think`. Sobre ese modelo se aplico primero un ajuste supervisado (SFT) cuyo resultado se fusiono en los pesos base (`...-sft-merged`), y posteriormente se entreno este adaptador LoRA mediante GRPO, un algoritmo de optimizacion por politica que estima ventajas relativas dentro de un grupo de respuestas generadas, eliminando la necesidad de un modelo de recompensa separado en la fase de valor. El identificador tambien sugiere el uso de datos derivados de URLs de papers (`paper-urls-v2`) y de un corpus de codigo open source (`opencode-124`), asi como un posible paso intermedio con un modelo denominado `glm-53`.

No obstante, la model card no aporta ningun detalle verificable: no se indica el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros (rango LoRA, alpha, learning rate, numero de pasos), ni si hubo etapas adicionales de DPO o RLHF. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda la informacion sobre el proceso de entrenamiento es inferida del nombre del repositorio y debe tratarse como no confirmada.

## Capacidades

- Generacion de texto y razonamiento multi-paso: el sufijo `think` indica soporte de un modo de razonamiento extendido con etiquetas think, aunque no se documenta su comportamiento exacto.
- Generacion de codigo: el identificador hace referencia a `opencode`, lo que sugiere entrenamiento orientado a tareas de programacion, sin evidencia publicada.
- Razonamiento sobre literatura cientifica: el componente `paper-urls-v2` apunta a datos de papers, pero no se especifica el formato ni el dominio.
- Tool calling / function calling: no disponible.
- Soporte de agentes: el nombre de la organizacion (`agent-distillation-hf`) sugiere orientacion a destilacion de agentes, sin confirmacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Experimentacion en destilacion de agentes: el adaptador sirve como punto de partida para reproducir o comparar pipelines de SFT + GRPO sobre modelos de 17B, cargandolo con PEFT sobre el checkpoint base fusionado.
- Investigacion en RL para razonamiento: util para estudiar el efecto de GRPO sobre un modelo ya sometido a SFT, siempre que se disponga de un conjunto de evaluacion propio, dado que no hay benchmarks publicados.
- Generacion de codigo asistida en entornos controlados: si el entrenamiento con `opencode` es efectivo, podria emplearse en tareas de autocompletado o refactorizacion, previa validacion con HumanEval o MBPP en el entorno del usuario.
- Analisis de literatura cientifica: el componente `paper-urls-v2` sugiere utilidad potencial para resumen o extraccion de informacion de articulos, aunque requiere validacion empirica.
- Base para ajustes posteriores: al ser un adaptador LoRA ligero (0,1 GB), es adecuado como checkpoint intermedio para continuar el entrenamiento con nuevos datos de dominio.
- Estudio de artefactos de investigacion: util para auditar la trazabilidad de pipelines de destilacion y las convenciones de nombrado en repositorios experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 17B, en bf16 se requieren aproximadamente 34 GB de VRAM solo para pesos, mas cache KV; en cuantizacion de 4 bits, alrededor de 10-12 GB. Estas cifras son estimaciones genericas, no datos del autor.
- GPU recomendadas: no disponible. Para 17B en bf16 se necesitarian GPUs con 40-80 GB (A100 40/80 GB, H100); en cuantizacion 4-bit podria caber en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU consumer: probablemente en cuantizacion de 4 bits (RTX 4090/3090), no confirmado.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con transformers + PEFT; para servir en produccion seria necesario fusionar el adaptador y convertir a GGUF (llama.cpp/Ollama) o servir con vLLM/TGI, todo ello sin documentacion oficial.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (LFM3-17B + LoRA GRPO) | 17B (base) | no disponible | no disponible | Hugging Face, 0 descargas | Model card vacia, sin benchmarks |
| Modelo base `...-sft-merged` | 17B | no disponible | no disponible | Hugging Face | Checkpoint SFT fusionado del que deriva |
| Alternativas de 17B con razonamiento | no disponible | no disponible | no disponible | - | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos (licencia, idiomas, uso previsto, datos de entrenamiento, evaluacion) figuran como "More Information Needed".
- Licencia no especificada: no puede asumirse uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base antes de cualquier despliegue.
- Sin benchmarks ni evaluacion: no hay evidencia publicada de calidad, por lo que el riesgo de alucinacion y de degradacion en dominios concretos es desconocido.
- Artefacto experimental: 0 descargas y 0 likes sugieren que no ha sido validado por la comunidad.
- Dependencia del modelo base: el adaptador no es autonomo; requiere el checkpoint fusionado, lo que anade complejidad de despliegue y posibles incompatibilidades de version (PEFT 0.20.0).
- Idiomas no documentados: no puede garantizarse un rendimiento adecuado en castellano.
- Trazabilidad del entrenamiento inferida: los detalles sobre GRPO, `paper-urls-v2` y `opencode` provienen solo del identificador, no de documentacion.
- Riesgo de sesgos: al desconocerse la composicion del dataset, no es posible evaluar sesgos de genero, raza o idioma.

## Enlaces

- Hugging Face: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-lora
- Modelo base (SFT fusionado): https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged
- Paper de referencia citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
