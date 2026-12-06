# mcp-tool-shop/saltroad-style-lora

## Resumen

Salt Road Style LoRA es un adaptador de estilo para el modelo de difusion texto-a-imagen Qwen/Qwen-Image, desarrollado por el estudio mcp-tool-shop. Su funcion es transferir una estetica concreta —la del puerto ficticio de Salt Road, definida por el autor como pintura al gouache con pinceladas visibles y superficie pictorica trabajada— a las generaciones del modelo base sin necesidad de reentrenarlo. Se distribuye como un unico archivo safetensors de 295.144.520 bytes (aproximadamente 281 MiB) con rango y alpha de 16, entrenado sobre el UNet/MMDiT de Qwen-Image con el codificador de texto congelado.

El adaptador es relevante en el nicho de la direccion de arte generativa: permite fijar una identidad visual consistente en entornos de fondo (exteriores e interiores portuarios) manteniendo intactas las capacidades del modelo base, que conserva la responsabilidad sobre anatomia, personajes y composicion. Al ser una LoRA de bajo rango, el coste de almacenamiento y de carga es minimo frente a un ajuste completo.

La informacion disponible es limitada: el autor no publica tabla de benchmarks para este peso, lo selecciono mediante revision cualitativa contra las 73 laminas de referencia y remite a una version posterior sobre Qwen-Image-2512 para obtener evaluaciones cuantitativas. El dataset de entrenamiento es integramente sintetico (imagenes generadas por IA) y el modelo solo declara soporte de prompts en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet/MMDiT de Qwen/Qwen-Image (codificador de texto congelado) |
| Parametros totales | no disponible (adaptador de rango 16; peso de 295.144.520 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen/Qwen-Image) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; el autor no documenta variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (`saltroad_style_v2_lowlr_000001500.safetensors`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alpha 16 sobre el UNet/MMDiT de Qwen-Image, dejando el codificador de texto congelado. El entrenamiento se ejecuto con el optimizador adamw8bit, una tasa de aprendizaje de 5e-5 dentro de un schedule denominado low-LR v2, y una duracion total de 2.500 pasos. El checkpoint publicado corresponde al paso 1.500, seleccionado por revision cualitativa de produccion frente a las 73 laminas de referencia del dataset, por delante de checkpoints de mayor tasa de aprendizaje y del paso 2.500.

El dataset mcp-tool-shop/salt-road-style contiene 73 laminas de entorno de 1344x768 pixeles, aprobadas y de origen sintetico (generadas por IA), con licencia CC-BY-4.0. No incluye placas de personajes: son exclusivamente entornos portuarios deshabitados. No se documenta el numero de tokens de texto ni la composicion detallada del pipeline de entrenamiento, ni si se aplicaron etapas de RLHF o DPO (no procede en un adaptador de difusion). Tampoco se describe ninguna innovacion tecnica adicional mas alla del ajuste LoRA convencional.

## Capacidades

- Generacion de imagenes de entorno en estilo gouache pictorico con pinceladas visibles, mediante el prompt disparador `saltroad style`.
- Transferencia de estilo sobre escenas completas: exteriores portuarios y, con fuerza recomendada de 1.00, interiores.
- Integracion con flujos de image-to-image y edicion sobre escenas existentes, segun indica el autor.
- Composicion con las capacidades del modelo base Qwen-Image para texto en imagen, anatomia de personajes y adherencia al prompt (no evaluadas especificamente en este adaptador).
- Control de intensidad del estilo mediante el peso de la LoRA (0.75 en exteriores, 1.00 en interiores).
- Carga en diffusers mediante `pipe.load_lora_weights(...)` y en ComfyUI mediante `LoraLoaderModelOnly`.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidad multilingue limitada al ingles en los prompts.

## Casos de uso

- Direccion de arte para videojuegos: generar un banco de fondos portuarios coherentes estilisticamente para escenarios de un titulo, aplicando la LoRA con fuerza 0.75 sobre prompts de exterior para mantener una identidad visual uniforme entre planos.
- Previsualizacion de entornos en preproduccion audiovisual: producir conceptos de localizacion en estilo gouache para presentar a direccion antes de modelar en 3D, aprovechando la rapidez de iteracion de una LoRA de bajo rango.
- Ilustracion editorial de escenarios: crear fondos pictoricos para portadas o interiorismo de libros, usando image-to-image sobre bocetos previos para conservar la composicion deseada.
- Fondos para narrativa visual y novela grafica: generar viñetas de ambiente con pincelada trabajada, delegando las figuras al modelo base o a un paso posterior de composicion, dado que el dataset no contiene personajes.
- Ambientacion de interiores en proyectos de arquitectura efimera: emplear la fuerza 1.00 recomendada para interiores y producir variaciones de un mismo espacio portuario con consistencia de material y luz.
- Prototipado de assets para experiencias interactivas: integrar la LoRA en un pipeline de diffusers o ComfyUI para generar variaciones de fondo bajo demanda en herramientas internas de diseno.
- Exploracion estilistica controlada: comparar el checkpoint del paso 1.500 con otras variantes para calibrar el equilibrio entre fidelidad al estilo y libertad creativa en un flujo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que este peso se valido solo cualitativamente contra las 73 laminas de referencia y que no se ejecuto ninguna tabla de evaluacion automatica con DINOv2, SigLIP2 ni VLM; esas metricas existen unicamente para la version posterior mcp-tool-shop/salt-road-2512-lora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el consumo vendra determinado por el modelo base Qwen-Image y la precision de carga empleada.
- El adaptador en si ocupa unos 281 MiB en disco, por lo que su coste adicional de memoria es marginal frente al modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen de los requisitos de Qwen-Image, no documentados en esta ficha.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; debe verificarse contra los requisitos del modelo base.
- Opciones de despliegue: diffusers (`load_lora_weights`) y ComfyUI (`LoraLoaderModelOnly`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un pipeline de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Evaluacion | Licencia | Estado |
|---|---|---|---|---|---|---|
| saltroad-style-lora (este) | LoRA de estilo, rango 16 | Qwen/Qwen-Image | 1344x768 en entrenamiento | Solo cualitativa | Apache 2.0 | Publicado |
| salt-road-2512-lora | LoRA de estilo | Qwen/Qwen-Image-2512 | no disponible | Cuantitativa (VLM/embedding) | no disponible en la informacion | Version posterior recomendada por el autor |
| Qwen/Qwen-Image | Modelo base texto-a-imagen | — | no disponible | no disponible | Apache 2.0 | Publicado |

No se dispone de datos sobre otras LoRAs de estilo comparables ni de metricas cuantitativas de este peso, por lo que la comparacion se limita a la relacion con el modelo base y con la version posterior del mismo autor.

## Limitaciones y advertencias

- Adaptador exclusivamente de escena: no se activa de forma fiable sobre objetos aislados con fondo plano, sea cual sea el peso aplicado; debe usarse con prompts de entorno completo o en flujos de image-to-image y edicion.
- Ausencia de personajes en el dataset: la anatomia y los rostros dependen enteramente del modelo base Qwen-Image, sin refuerzo estilistico alguno.
- Sin suite de benchmarks automatica para este peso: la seleccion del checkpoint fue cualitativa, lo que limita la reproducibilidad de la evaluacion.
- Origen sintetico: todas las laminas de entrenamiento y las salidas son imagenes generadas por IA, con los sesgos y artefactos que ello pueda implicar.
- Idioma: solo se declara soporte de ingles en los prompts; el comportamiento con otros idiomas no esta documentado.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar geometrias incoherentes, texto ilegible o detalles inconsistentes, especialmente en escenas complejas.
- Sesgos conocidos: no documentados por el autor.
- Licencia: Apache 2.0 en el adaptador y en el modelo base, permisiva para uso comercial; el dataset de entrenamiento es CC-BY-4.0, lo que exige atribucion si se redistribuye.
- Caveat de produccion: el autor recomienda migrar a salt-road-2512-lora si se trabaja con Qwen-Image-2512 o si se necesitan pesos evaluados cuantitativamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/saltroad-style-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/mcp-tool-shop/salt-road-style
- Version sobre Qwen-Image-2512: https://huggingface.co/mcp-tool-shop/salt-road-2512-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
- Organizacion en Hugging Face: https://huggingface.co/mcp-tool-shop
- Codigo fuente: https://github.com/mcp-tool-shop-org
- Tienda del estudio: https://mcptoolshop.com
