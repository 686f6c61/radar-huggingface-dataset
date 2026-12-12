# lodestones/Kroma

## Resumen

Kroma es un fine-tune del modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario lodestones y publicado en Hugging Face. La version recomendada, v0.3.1 OPD, aplica una destilacion on-policy sobre el checkpoint base para obtener un modelo tipo "turbo" que genera imagenes en 8-12 pasos sin la perdida de calidad habitual de la destilacion clasica. El modelo se distribuye como pesos de difusion en safetensors para su uso en ComfyUI, y requiere el text encoder y el VAE de Krea 2 por separado.

El modelo resuelve el problema de la inferencia lenta en generacion de imagenes: al integrar el delta de Krea 2 Turbo como un LoRA de rango 512 y entrenar sobre las trayectorias reales del estudiante, mantiene la distribucion del modelo original, lo que evita el colapso de modos y permite reutilizar LoRAs entrenados contra el teacher o el base sin reentrenamiento. Es relevante para quienes necesitan iteracion rapida en pipelines de generacion visual dentro de ComfyUI.

El repositorio ocupa 302,1 GB e incluye multiples checkpoints (turbo, base, teacher). La licencia del fine-tune es MIT, pero los pesos base de Krea 2 estan sujetos a la Krea 2 Community License, que impone restricciones adicionales. El modelo esta etiquetado como not-for-all-audiences y vinculado a contenido tipo booru.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion texto-a-imagen (base Krea 2); detalles del backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; condicionamiento via text encoder Qwen3-VL de 12 capas) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones de la comunidad no documentadas en la model card) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; sin listado oficial) |
| Licencia | MIT para el fine-tune; Krea 2 Community License para los pesos base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kroma se construye sobre Krea 2, un modelo de difusion texto-a-imagen cuyo backbone y numero de parametros no se detallan en la informacion disponible. El condicionamiento textual se realiza mediante un text encoder Qwen3-VL truncado a 12 capas, que en ComfyUI se carga con el tipo CLIPLoader `krea2`, junto con un VAE especifico de Krea 2. La version v0.2 se obtuvo por fine-tuning completo continuado del checkpoint K2 detras de Kroma v0.1, sin la compresion de delta LoRA de rango 256 usada en v0.1, y despues se fusiono el delta de Krea 2 Turbo como un LoRA de rango 512.

La innovacion principal de v0.3.1 es la destilacion on-policy (OPD): en lugar de imitar al teacher sobre un calendario de muestreo fijo, el estudiante genera sus propias trayectorias y el teacher corrige exactamente en esos puntos. El entrenamiento solo ocurre sobre estados que el modelo visita realmente, de modo que el modelo destilado permanece dentro de la distribucion del original. Esto permite velocidad turbo sin el coste tipico de la destilacion (colapso de modos, perdida de detalle, prompts que dejan de funcionar) y garantiza que las LoRAs entrenadas de forma normal contra el teacher o el base se carguen sin cambios sobre el checkpoint turbo. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta calidad a partir de prompts en lenguaje natural.
- Inferencia rapida en 8-12 pasos con CFG entre 1,0 y 1,5 y shift de 1,15, gracias al delta Turbo fusionado.
- Compatibilidad directa con LoRAs existentes entrenadas contra el teacher o el base, sin reentrenamiento.
- Integracion nativa en ComfyUI mediante los nodos Load Diffusion Model, Load CLIP (tipo `krea2`), Load VAE y KSampler.
- Estilo orientado a contenido tipo booru (etiqueta not-for-all-audiences), adecuado para ilustracion y personajes.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; es un modelo puramente generativo de imagen.

## Casos de uso

- Prototipado rapido de conceptos visuales: con 8-12 pasos por imagen, permite iterar decenas de variaciones en minutos dentro de ComfyUI, lo que acelera la exploracion de direcciones artisticas antes de fijar un estilo.
- Ilustracion de personajes y contenido tipo booru: el fine-tune esta orientado a este dominio, por lo que resulta adecuado para generar ilustraciones de personajes con prompts descriptivos y etiquetas.
- Produccion de assets para videojuegos o narrativa visual: la velocidad turbo y la compatibilidad con LoRAs permiten mantener un estilo consistente mediante LoRAs de personaje o de estilo entrenadas contra el teacher.
- Pipelines automatizados de generacion por lotes: al integrarse como nodo de ComfyUI, se puede encadenar con nodos de upscaling, inpainting o postprocesado para generar catalogos de imagenes de forma desatendida.
- Investigacion sobre destilacion on-policy: el repositorio incluye checkpoints base y teacher, lo que lo convierte en un caso de estudio practico para comparar tecnicas de destilacion y medir la fidelidad de distribucion.
- Experimentacion con LoRA training: al cargar las LoRAs resultantes sobre el checkpoint turbo sin conversion, sirve para flujos de personalizacion rapida de estilo o sujeto.
- Generacion de material de referencia para artistas: imagenes de boceto o composicion que luego se retocan manualmente, aprovechando la baja latencia por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, comparativas de calidad) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio completo ocupa 302,1 GB, pero el checkpoint turbo individual es un subconjunto; el peso exacto del safetensors no se detalla en la model card.
- GPU recomendadas: no disponibles. Por el tipo de modelo (difusion de imagen con text encoder Qwen3-VL de 12 capas), se requiere una GPU con VRAM suficiente para el checkpoint de difusion mas el encoder y el VAE; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del tamano real del checkpoint y de la posibilidad de descargar el text encoder a CPU.
- Opciones de despliegue: ComfyUI con soporte nativo de Krea 2 (master actualizado). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card solo indica que el muestreo turbo requiere 8-12 pasos, lo que reduce el coste frente a un muestreo completo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (difusion texto-a-imagen con destilacion turbo) ni metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia del fine-tune es MIT, pero los pesos base de Krea 2 estan sujetos a la Krea 2 Community License; el fine-tune no concede derechos sobre los pesos base y el uso comercial queda condicionado por esa licencia.
- El modelo esta etiquetado como not-for-all-audiences y su dominio de entrenamiento apunta a contenido tipo booru; puede generar contenido no apto para todos los publicos y requiere moderacion en entornos de produccion.
- Riesgo de sesgos y de alucinacion visual (artefactos, anatomia incorrecta, texto ilegible en la imagen) inherente a los modelos de difusion; no se documentan evaluaciones de sesgo.
- Dependencia estricta del text encoder correcto: si se carga con un tipo distinto de `krea2` o con un stack distinto de 12 capas de Qwen3-VL, la salida sera incorrecta.
- Los ajustes de muestreo (8-12 pasos, CFG 1,0-1,5, shift 1,15) son los de destilacion; desviarse de ellos degrada la calidad.
- La documentacion mezcla nombres de fichero (v0.2-turbo en las instrucciones de ComfyUI frente a v0.3.1-turbo-opd como recomendado), lo que puede provocar confusion al desplegar; conviene verificar el checkpoint descargado.
- No hay informacion sobre idiomas soportados en los prompts ni sobre el rendimiento con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/lodestones/Kroma
- Modelo base: https://huggingface.co/Krea/Krea-2
