# Lonuhbow/aprilll

## Resumen

`Lonuhbow/aprilll` es un adaptador LoRA de tipo DreamBooth para generación de texto a imagen, entrenado sobre el modelo base `krea/Krea-2-Raw` y pensado para inferirse sobre `krea/Krea-2-Turbo`. Lo publica el usuario Lonuhbow en Hugging Face con fecha de creación el 24 de diciembre de 2026 y constituye un ejemplo de ajuste personalizado de un único concepto activado por la palabra clave `Aprilll`. El repositorio ocupa 4,1 GB e incluye pesos en formato safetensors bajo licencia Apache 2.0.

El interés de esta ficha no reside en la capacidad general del modelo, sino en su naturaleza de adaptador: no es un modelo fundacional sino un conjunto de pesos de bajo rango que modifica el comportamiento de Krea 2 para reproducir un concepto o estilo concreto. Al estar entrenado sobre la variante RAW (no destilada) y ejecutarse sobre la variante Turbo (destilada a 8 pasos), aprovecha la recomendación oficial del ecosistema Krea 2 de entrenar en RAW e inferir en Turbo, donde los LoRA entrenados en RAW se expresan con fuerza.

No hay todavía descargas ni valoraciones registradas, y la model card conserva secciones sin completar (uso previsto, sesgos y detalles de entrenamiento marcados como TODO), por lo que buena parte de los datos técnicos no está disponible y los datos que figuran proceden de la configuración automática del script de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre un pipeline de difusión de texto a imagen, `Krea2Pipeline`) |
| Parametros totales | No disponible (el repo pesa 4,1 GB; rango y alfa del LoRA no publicados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de texto; el prompt es texto libre y la longitud máxima depende del tokenizador del pipeline Krea 2, no disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la precisión se espera bfloat16 en el pipeline de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; uso previsto con `load_lora_weights` de diffusers) |

## Arquitectura y entrenamiento

El adaptador se entrenó con DreamBooth usando el *Krea 2 diffusers trainer*, el script disponible en el repositorio de diffusers (`examples/dreambooth/README_krea2.md`). La configuración declara dos modelos base: `krea/Krea-2-Raw` para el entrenamiento y `krea/Krea-2-Turbo` para la inferencia. Según la documentación del autor, Krea 2 se distribuye como dos checkpoints: RAW, la versión base no destilada sobre la que se afina, y Turbo, una versión destilada de 8 pasos para inferencia rápida y de calidad. El propio autor indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo.

No se publican detalles del dataset (número de imágenes, resolución, composición), ni hiperparámetros del entrenamiento (rango, alfa, tasa de aprendizaje, pasos, uso de LoRA rank-stabilized o de optimizadores como Prodigy), ni si hubo procesos de regularización o de augmentación. La palabra clave de activación es `Aprilll` y la receta de inferencia declarada es de 8 pasos con `guidance_scale=0.0`, coherente con un checkpoint destilado sin classifier-free guidance.

## Capacidades

- Generación de imágenes a partir de un prompt de texto mediante el pipeline `Krea2Pipeline` de diffusers.
- Inyección de un concepto o estilo personalizado activado por la palabra clave `Aprilll`.
- Composición con el modelo base: al ser un LoRA, puede cargarse sobre Krea 2 Turbo con `load_lora_weights` y combinarse con otros adaptadores mediante ponderación, fusión o encadenado según la documentación de diffusers.
- Inferencia rápida: la ejecución prevista sobre Turbo usa 8 pasos y `guidance_scale=0.0`, lo que reduce el coste computacional frente a un muestreo de 25-50 pasos.
- No dispone de tool calling, razonamiento, agentes, capacidades multilingües verificadas, visión ni audio; es un modelo exclusivamente de generación de imagen.

## Casos de uso

- Generación de avatares y retratos consistentes: el LoRA permite reproducir un personaje o concepto con la palabra clave `Aprilll` en lugar de describirlo en cada prompt, lo que simplifica la creación de retratos con coherencia entre generaciones.
- Prototipado de identidad visual de marca: si el concepto entrenado corresponde a un estilo o paleta, puede usarse para generar variantes de ilustración coherentes en una campaña antes de pasar a producción.
- Creación de assets para videojuegos o ilustración editorial: permite producir un conjunto de imágenes con un estilo uniforme a partir de prompts breves sobre el modelo base Turbo.
- Generación de material para presentaciones y redes sociales: con Turbo de 8 pasos, los tiempos por imagen son bajos, lo que facilita iterar en un cuaderno de trabajo o en una demo interactiva.
- Experimentación e investigación en ajuste fino: sirve como referencia práctica de un pipeline DreamBooth LoRA entrenado en RAW e inferido en Turbo, útil para reproducir la receta con otros conceptos.
- Evaluación comparativa de adaptadores: al ser combinable con otros LoRA de Krea 2, se puede usar en estudios de fusión de adaptadores y de control de peso de estilos.
- Integración en aplicaciones de generación bajo demanda: siempre que se cumpla la licencia Apache 2.0, puede empaquetarse como servicio de texto a imagen con un único disparador de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende del modelo base Krea 2 y de la precisión usada. El repo del LoRA ocupa 4,1 GB, pero el adaptador se carga sobre el pipeline completo, que es quien determina el requisito real de memoria.
- GPU recomendadas: no disponibles en la documentación del autor; el pipeline usa `torch_dtype=torch.bfloat16`, por lo que se requieren GPUs con soporte bfloat16 (Ampere en adelante, como A100, H100 o RTX 30xx/40xx).
- Cabe en GPU de consumo: probable con cuantización o precisiones reducidas del modelo base, aunque el dato no está verificado; el checkpoint Turbo de 8 pasos reduce el tiempo de inferencia, no necesariamente la memoria.
- Opciones de despliegue: diffusers (`Krea2Pipeline` + `load_lora_weights`) es el camino documentado. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a pipelines de difusión.
- Latencia y throughput: no disponibles; la receta de 8 pasos con `guidance_scale=0.0` sobre Turbo es la única indicación de coste de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lonuhbow/aprilll | LoRA DreamBooth sobre Krea 2 RAW | No disponible (4,1 GB en repo) | Entrenado con DreamBooth; inferencia en 8 pasos sobre Turbo | Apache 2.0 | Hugging Face (0 descargas) |
| krea/Krea-2-Raw | Modelo base no destilado | No disponible | Modelo base sobre el que se afina el LoRA | No disponible | Hugging Face |
| krea/Krea-2-Turbo | Checkpoint destilado de 8 pasos | No disponible | Destilado para inferencia rápida | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de ejemplos de comparación frente a otros LoRA de la comunidad sobre Krea 2, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card está incompleta: las secciones de uso previsto, sesgos y detalles de entrenamiento figuran como TODO, por lo que no hay documentación sobre el dataset, el proceso de curación ni posibles sesgos del concepto entrenado.
- No se han publicado pruebas de calidad subjetiva ni comparativas; al no haber descargas ni likes, no hay validación de la comunidad.
- Riesgo de sobreajuste y de degradación del modelo base inherente a los LoRA DreamBooth de un solo concepto: puede replicar artefactos del material de entrenamiento o reducir la diversidad de las salidas.
- El disparador `Aprilll` es un token poco común y sensible a mayúsculas y al número exacto de letras; variaciones del prompt pueden no activar el concepto.
- La receta de inferencia asume `guidance_scale=0.0` y 8 pasos sobre Turbo; usarla sobre RAW o con más pasos puede producir resultados distintos a los esperados.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial depende también de la licencia de los modelos base `krea/Krea-2-Raw` y `krea/Krea-2-Turbo`, que no consta en la información disponible.
- No se detallan términos de uso sobre datos personales en caso de que el concepto entrenado represente a una persona real.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Lonuhbow/aprilll
- Archivos y versiones: https://huggingface.co/Lonuhbow/aprilll/tree/main
- Modelo base RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- DreamBooth (página del método): https://dreambooth.github.io/
- Script de entrenamiento LoRA de Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Guía de carga de adaptadores LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
