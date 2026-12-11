# hocky/kairos-qwen3.5-9b-v4-lora

## Resumen

Kairos Qwen3.5-9B v4 LoRA es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla el usuario hocky en el marco de la competicion de post-entrenamiento White Circle Halo, y se entrena con la herramienta Halo (receta R1: 2 epocas, learning rate 1e-4, LoRA de rango 32 y alpha 64). El adaptador se publica como un resultado reportado en el writeup de la competicion, no como una submission oficial, y se mantiene publico porque dicho writeup lo menciona.

El modelo resuelve una tarea de ajuste fino muy especifica sobre un conjunto de datos propio (hocky/kairos-laugh, particion v4/train), compuesto por 2.493 conjuntos de entrenamiento procedentes de 27 canales. La mejora medida es marginal: en una evaluacion de seleccion a 4 vias sobre 161 items retenidos, el rendimiento pasa de 0,416 con el modelo base a 0,422 con el adaptador.

Por su naturaleza, no se trata de un modelo generativo de proposito general sino de un adaptador PEFT de 0,1 GB que debe combinarse con los pesos de Qwen3.5-9B para su uso. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de SFT con LoRA sobre un modelo de 9B y como artefacto de investigacion dentro de una competicion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre el modelo base Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. El entrenamiento se realizo con la herramienta Halo en modo SFT, con la receta R1: 2 epocas a un learning rate de 1e-4. Segun la model card, esta receta se eligio entre tres alternativas evaluadas sobre 7 canales de validacion retenidos, lo que indica un proceso de seleccion de hiperparametros guiado por validacion.

Los datos de entrenamiento proceden de la particion v4/train del dataset hocky/kairos-laugh y suman 2.493 conjuntos de entrenamiento distribuidos en 27 canales. El entrenamiento se ejecuto en una GPU B200 sobre Modal, usando la imagen de Halo para arquitectura Blackwell. No se detalla la composicion exacta del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO; la model card solo menciona SFT.

## Capacidades

- Ajuste fino supervisado orientado a la tarea representada en el dataset kairos-laugh (27 canales de entrenamiento); la naturaleza concreta de la tarea no se especifica en la informacion disponible.
- Hereda las capacidades del modelo base Qwen3.5-9B, aunque la model card no las detalla.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue especifica.
- No se documenta modo thinking, vision ni audio.
- Mejora medida sobre el modelo base: 0,416 a 0,422 en una evaluacion de seleccion a 4 vias sobre 161 items retenidos.

## Casos de uso

- Reproduccion de experimentos de SFT con LoRA: el adaptador y su receta (rango 32, alpha 64, 2 epocas, lr 1e-4) permiten replicar el pipeline con Halo sobre Qwen3.5-9B y comparar variantes de hiperparametros.
- Referencia en competiciones de post-entrenamiento: sirve como baseline publico para la White Circle Halo competition, ya que el writeup reporta sus resultados y permite contrastar estrategias de ajuste.
- Investigacion sobre seleccion de recetas: la eleccion de R1 entre tres recetas sobre 7 canales de validacion documenta una metodologia de seleccion que puede reutilizarse en otros ajustes.
- Evaluacion de adaptadores de bajo rango: con 0,1 GB de pesos, es util para estudiar el impacto de LoRA de rango 32 en tareas de dominio acotado sin desplegar el modelo completo en multiples variantes.
- Fine-tuning sobre dominios con canales multiples: el dataset de 27 canales sugiere un escenario de datos heterogeneos por fuente, replicable en tareas de clasificacion o generacion condicionada por canal.
- Pruebas de infraestructura en Modal y Blackwell: el entrenamiento en una B200 con la imagen de Halo sirve como caso de referencia para validar pipelines de entrenamiento en GPU Blackwell.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Con adaptador |
|---|---|---|
| Seleccion a 4 vias, 161 items retenidos | 0,416 | 0,422 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; para inferencia hay que cargar ademas el modelo base Qwen3.5-9B completo.
- VRAM estimada para el modelo base en precision completa (FP16/BF16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 8 bits: en torno a 9-10 GB; con 4 bits: en torno a 5-6 GB (estimaciones para el modelo base, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o B200 para entrenamiento e inferencia en precision completa; RTX 4090 (24 GB) puede alojar el modelo base en FP16 de forma ajustada o con cuantizacion.
- Cabe en GPU de consumo con cuantizacion de 4 u 8 bits; el adaptador en si no anade requisitos significativos.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre transformers; para servir en produccion se puede fusionar con el modelo base y usar vLLM, TGI o llama.cpp tras la conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kairos Qwen3.5-9B v4 LoRA | Adaptador sobre base de 9B | no disponible | apache-2.0 | safetensors (PEFT) | Ajuste SFT especifico, mejora de 0,006 en la evaluacion reportada |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible en la informacion proporcionada | safetensors | Modelo base sin ajustar; referencia de partida del adaptador |
| Otros adaptadores LoRA de la competicion Halo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros participantes |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora reportada es marginal (0,416 a 0,422, una diferencia de 0,006) y se midio sobre solo 161 items retenidos, por lo que la significancia estadistica es dudosa.
- El adaptador esta entrenado sobre un dataset especifico de 27 canales; su comportamiento fuera de esa distribucion no esta documentado.
- No se detallan sesgos conocidos, pero al ser un ajuste sobre datos propios puede heredar y amplificar los sesgos de ese corpus.
- Riesgo de alucinacion no evaluado en la model card; se hereda el del modelo base.
- No se documentan limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base Qwen3.5-9B para uso comercial.
- Es un resultado reportado en un writeup, no una submission oficial de la competicion; su validacion externa es limitada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-qwen3.5-9b-v4-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup de la competicion: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
