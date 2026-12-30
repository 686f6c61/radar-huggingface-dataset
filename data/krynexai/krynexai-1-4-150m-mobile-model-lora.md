# KrynexAI/KrynexAI-1.4-150M-Mobile-Model-LoRA

## Resumen

KrynexAI-1.4-150M-Mobile-Model-LoRA es un adaptador LoRA publicado por KrynexAI sobre el modelo base KrynexLabs/KrynexAI-1.4-150M-Mobile-Model, un modelo de lenguaje de 150 millones de parametros orientado a entornos moviles. El adaptador anade comportamiento de tipo instruct mediante un ajuste fino supervisado sobre un conjunto de datos sintetico de autoria propia del proyecto, con el objetivo de convertir el modelo base en un asistente capaz de seguir instrucciones en contextos de recursos muy limitados.

Tecnicamente se trata de un adaptador PEFT de rango bajo (r=8, alpha=16) aplicado sobre las proyecciones de atencion (q_proj, k_proj, v_proj y o_proj) de las 30 capas del transformer, con 921.600 parametros entrenables. El entrenamiento se realizo con un entrenador propio en NumPy puro sobre CPU, lo que subraya el caracter experimental y de bajo coste del proyecto. Su relevancia actual es limitada: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y el repositorio del adaptador ocupa 0,0 GB, por lo que debe considerarse un artefacto en fase muy temprana de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre modelo base causal LM; 30 capas segun la model card |
| Parametros totales | 150M en el modelo base; adaptador con 921.600 parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el formato del modelo base no se detalla |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 150 millones de parametros con 30 capas, modificando las proyecciones de query, key, value y output de cada capa de atencion. La configuracion LoRA es r=8, alpha=16 y dropout=0, lo que da un total de 921.600 parametros entrenables, una fraccion minima respecto al modelo base.

El ajuste se realizo sobre un dataset sintetico de instrucciones de autoria propia del proyecto, con 778 ejemplos y 71.855 tokens procesados en 389 pasos de optimizacion. La perdida de validacion final fue de 1,90 sobre 8 ejemplos reservados. El entrenamiento completo duro aproximadamente 1,5 horas usando un entrenador en NumPy puro sobre CPU, sin GPU. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, ni se especifica la composicion detallada del dataset o el numero de tokens totales de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto condicionada a instrucciones, segun la etiqueta "instruct" declarada en el adaptador.
- Ajuste de comportamiento conversacional o de tarea mediante el adaptador LoRA sobre el modelo base.
- Capacidad multilingue: no disponible.
- Razonamiento, matematicas y generacion de codigo: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo pensamiento): no disponible.

## Casos de uso

- Prototipado de asistentes de texto en dispositivos moviles: el modelo base de 150M y el adaptador de 921.600 parametros permiten desplegar un asistente de instrucciones en smartphones o microcontroladores con memoria muy limitada, donde modelos de 1B o superiores no caben.
- Experimentacion educativa con LoRA y PEFT: el adaptador sirve como ejemplo reproducible de ajuste fino de bajo rango sobre un modelo pequeno, util para aprender el flujo de carga con transformers y peft sin necesidad de GPU.
- Investigacion sobre entrenamiento en CPU: el uso de un entrenador en NumPy puro documentado en la model card permite reproducir el proceso de ajuste en entornos sin acelerador, como parte de estudios sobre eficiencia energetica o coste de entrenamiento.
- Pruebas de pipelines de inferencia locale en edge computing: al ser un adaptador ligero, puede integrarse en pruebas de despliegue con quantizacion del modelo base para medir latencia y consumo en hardware de gama baja.
- Generacion de texto de dominio acotado: si el dataset sintetico usado cubre un dominio especifico no documentado, el adaptador puede aplicarse a tareas de formato o respuesta breve en ese dominio, siempre que se validen sus salidas.
- Benchmarking de adaptadores de rango bajo: comparar este adaptador (r=8, 921.600 parametros, 71.855 tokens de entrenamiento) frente a otros adaptadores LoRA sobre el mismo modelo base para estudiar el efecto del numero de pasos y ejemplos en la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica documentada es la perdida de validacion final de 1,90 sobre 8 ejemplos reservados, que no es comparable con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; un modelo de 150M en precision FP16 requiere del orden de 300 MB de pesos, mas el adaptador de 921.600 parametros (unos pocos MB), aunque este calculo no esta confirmado por el autor.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento se realizo en CPU con NumPy puro, sin GPU.
- Cabe en GPU consumer: si, cualquier GPU con al menos 1-2 GB de VRAM deberia ser suficiente segun el tamano, aunque no hay datos oficiales.
- Opciones de despliegue: la model card muestra carga con transformers (`AutoModelForCausalLM`) y peft (`PeftModel.from_pretrained`, con `subfolder="lora"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. A titulo estructural, el modelo se situa en la categoria de modelos de 150M con adaptador LoRA, inferior en tamano a familias como Qwen2.5-0.5B-Instruct o SmolLM2-135M-Instruct, pero no hay datos en la fuente para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| KrynexAI-1.4-150M-Mobile-Model-LoRA | 150M base + 921.600 adaptador | no disponible | Apache 2.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador tiene 0 descargas y 0 likes en Hugging Face y fue creado el 2026-12-29: es un artefacto recien publicado, sin validacion externa.
- El repositorio ocupa 0,0 GB, lo que sugiere que los archivos pueden no estar completamente subidos o que el contenido es minimo; conviene verificar los archivos antes de su uso.
- Datos de entrenamiento muy limitados: 778 ejemplos y 71.855 tokens, con solo 8 ejemplos de validacion; el riesgo de sobreajuste y de alucinacion es alto.
- La perdida de validacion de 1,90 no permite inferir calidad en tareas reales ni compararla con benchmarks estandar.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- La model card muestra un ejemplo de carga con `subfolder="lora"` pero la ruta del modelo base aparece como `KrynexLabs/KrynexAI-1.4-150M-Mobile-Model` mientras que el ID del adaptador es `KrynexAI/KrynexAI-1.4-150M-Mobile-Model-LoRA`; el snippet parece referirse al propio adaptador como segundo argumento, lo que conviene revisar antes de replicarlo.
- No se especifica si el modelo base tiene restricciones adicionales de uso; el adaptador se publica bajo Apache 2.0.
- No hay informacion sobre sesgos conocidos,Licencia de datos de entrenamiento ni evaluaciones de seguridad.
- El entrenamiento en NumPy puro sugiere un proceso experimental; no hay garantia de reproducibilidad ni de soporte activo del proyecto.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model-LoRA
- Modelo base referenciado: KrynexLabs/KrynexAI-1.4-150M-Mobile-Model (no se proporciona URL directa en la informacion disponible)
- Dataset referenciado en la model card (`../dataset`): no se proporciona URL directa
- Otros enlaces (papers, blogs, repos, demos): no disponibles
