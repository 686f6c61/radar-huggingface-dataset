# austin-k-wang/qupo-sd35m-geneval

## Resumen

QUPO SD3.5-M Geneval es un adaptador LoRA para Stable Diffusion 3.5 Medium, entrenado mediante Quantile Utility Policy Optimization (QUPO), una tecnica de ajuste por refuerzo descrita en el articulo "Do Visual RL Gains Scale at Test Time? A Quantile View of Post-Training" (Wang y Ying, 2026). Lo desarrolla Austin K. Wang y su proposito es mejorar el rendimiento del modelo base en Geneval, un benchmark de generacion texto-a-imagen que evalua la fidelidad composicional (numero de objetos, colores, posiciones y atributos).

El modelo no es un generador autonomo: es un adaptador PEFT que se aplica sobre stabilityai/stable-diffusion-3.5-medium, un diffusion transformer (MMDiT) de aproximadamente 2.500 millones de parametros con contexto de texto de hasta 512 tokens a traves de tres codificadores (CLIP-L, CLIP-G y T5-XXL). El adaptador ocupa solo 0,1 GB y se distribuye en safetensors.

Su relevancia es fundamentalmente metodologica: demuestra como aplicar RL post-entrenamiento con una formulacion basada en cuantiles sobre un modelo de difusion de escala media, y sirve como referencia reproducible para investigadores que quieran replicar o extender QUPO en otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre diffusion transformer MMDiT de Stable Diffusion 3.5 Medium |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base SD3.5-M tiene ~2.500 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite prompts de hasta 512 tokens via T5-XXL) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite fp16, bf16 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (heredados del modelo base, predominantemente ingles) |
| Licencia | Stability AI Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 3.5 Medium, un modelo de difusion con arquitectura MMDiT que combina atencion multimodal entre tokens de texto e imagen. El texto se procesa con tres codificadores (CLIP-L, CLIP-G y T5-XXL) y la generacion se realiza mediante un sampler de difusion estandar. El LoRA modifica un subconjunto de capas del transformer para desplazar la distribucion de salida hacia imagenes mejor alineadas con las restricciones composicionales de Geneval.

El entrenamiento utiliza Quantile Utility Policy Optimization (QUPO), una variante de optimizacion por politica que modela la utilidad de las recompensas en terminos de cuantiles en lugar de medias. Segun el articulo asociado, esta formulacion busca estabilizar el ajuste por refuerzo en modelos generativos visuales y estudiar si las ganancias de RL escalan con el tiempo de test. No se dispone de informacion sobre el numero de pasos de entrenamiento, el tamano del dataset, la funcion de recompensa concreta ni el uso de RLHF/DPO adicional en la informacion proporcionada.

## Capacidades

- Generacion texto-a-imagen condicionada por prompt, heredada del modelo base SD3.5-M.
- Mejora de fidelidad composicional en Geneval: recuento de objetos, atributos de color y relaciones espaciales basicas.
- Compatible con el ecosistema PEFT: se carga como adaptador sobre el modelo base sin modificar sus pesos.
- Aplicable en pipelines de difusion estandar (Diffusers) junto con el modelo base.
- No incluye tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues: no documentadas; se asumen las del modelo base (predominio del ingles).

## Casos de uso

- Investigacion en RL para modelos generativos: sirve como punto de partida reproducible para estudiar QUPO y comparar formulaciones de recompensa en tareas de fidelidad composicional.
- Evaluacion de metodos de post-entrenamiento: permite medir el delta de rendimiento en Geneval frente al SD3.5-M sin ajustar, aislando el efecto del adaptador.
- Generacion de imagenes con restricciones de composicion: util para prompts que exigen un numero exacto de objetos o combinaciones de atributos, donde el modelo base suele fallar.
- Prototipado de pipelines texto-a-imagen en investigacion: al ocupar 0,1 GB, el adaptador se integra rapidamente en entornos de experimentacion con Diffusers.
- Benchmarking interno de modelos de difusion: sirve como referencia de linea base para comparar futuros adaptadores RL sobre SD3.5.
- Docencia y formacion tecnica: ejemplo practico de LoRA sobre diffusion transformers y de aplicacion de optimizacion por politica a modelos generativos visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El nombre del adaptador hace referencia a Geneval, pero la model card no incluye tablas de metricas ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste marginal; el modelo base SD3.5-M requiere aproximadamente 10-12 GB en fp16 y en torno a 6-8 GB con cuantizacion de la comunidad.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en fp16 sin offloading; RTX 3090/4080 como minimo comodo.
- Cabe en GPU de consumo: si, en RTX 4090, 4080 y 3090 con fp16; en GPUs de 8 GB requiere cuantizacion u offloading.
- Opciones de despliegue: Diffusers con PEFT para cargar el adaptador; el modelo base es compatible con ComfyUI y Automatic1111 mediante conversiones de la comunidad. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| QUPO SD3.5-M Geneval | LoRA sobre ~2.500 M | no disponible | RL con QUPO para fidelidad composicional | Stability AI Community License | Hugging Face (45 descargas) |
| Stable Diffusion 3.5 Medium (base) | ~2.500 M | 512 tokens de prompt | Difusion MMDiT sin ajuste RL | Stability AI Community License | Hugging Face |
| LoRA de la comunidad para SD3.5 (p. ej. estilos) | variable | 512 tokens | Ajuste supervisado de estilo | variable | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y cargar stabilityai/stable-diffusion-3.5-medium para funcionar.
- No hay metricas publicadas en la model card; no se puede verificar el tamano real de la mejora en Geneval sin reproducir el articulo.
- Sesgos conocidos: hereda los sesgos del modelo base y de sus datos de entrenamiento, no documentados en esta ficha.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar objetos, texto o relaciones espaciales inexistentes en el prompt.
- Limitaciones de idioma: no documentadas; el modelo base esta optimizado para ingles.
- Restricciones de licencia: la Stability AI Community License impone condiciones para uso comercial (umbral de ingresos anuales y obligaciones de atribucion); debe revisarse antes de desplegar en produccion.
- El adaptador esta entrenado especificamente para Geneval; su generalizacion a otros dominios o estilos no esta documentada.
- Repositorio con muy poca traccion (45 descargas, 3 likes): no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/austin-k-wang/qupo-sd35m-geneval
- Paper: https://arxiv.org/abs/2611.02366
- Codigo: https://github.com/austin-k-wang/QUPO
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
