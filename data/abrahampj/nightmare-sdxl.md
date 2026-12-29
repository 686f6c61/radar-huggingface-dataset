# AbrahamPJ/nightmare-sdxl

## Resumen

Nightmare SDXL es un paquete de diez checkpoints de Stable Diffusion XL (SDXL) convertidos y cuantizados para la NPU Hexagon de Qualcomm, dirigido a dispositivos Android con Snapdragon 8 Gen 2, 8s Gen 3, 8s Gen 4 y posteriores. El autor, AbrahamPJ, genera los ficheros con la herramienta npuforge (QAIRT 2.50) y los consume su aplicacion Nightmare Mobile. El modelo es un finetune derivado de dos checkpoints base: Illustrious XL v1.0 (OnomaAI Research) y Juggernaut XL Ragnarok (KandooAI con RunDiffusion).

El problema que resuelve es la ejecucion de generacion de imagenes SDXL a 1024x1024 en el telefono, sin servidor ni GPU dedicada, aprovechando la NPU del SoC en lugar de la CPU o la GPU Adreno. La relevancia es practica: demuestra un flujo reproducible de conversion SDXL a contextos QNN (UNet, VAE encoder y decoder) combinados con encoders CLIP-L y CLIP-G en formato MNN, cubriendo tres generaciones de NPU Hexagon (HTP v73 y v75) y dos perfiles de memoria (8 MB y 4 MB).

El autor advierte que solo se han probado los diez ficheros en un Galaxy S25 Ultra (Snapdragon 8 Elite); ninguno se ha ejecutado todavia en un 8 Gen 2, 8 Gen 3 u 8s. El repositorio ocupa 51,8 GB y acumula 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (UNet + VAE + encoders CLIP-L/CLIP-G), compilada para NPU Hexagon via QNN (QAIRT 2.50); encoders en MNN |
| Parametros totales | No disponible (modelo base SDXL; el repo no publica el recuento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; limite de prompt: 231 tokens en Juggernaut plain, 462 tokens en Illustrious plain y en los ficheros SDXL Swap |
| Tipos de cuantizacion | Cuantizado para NPU por npuforge; contexto QNN por componente. Variante `_4mb` sin fp16 (VAE con enteros de 16 bits) |
| Idiomas soportados | No disponibles (prompts de texto; no se especifican idiomas) |
| Licencia | `other` — CreativeML Open RAIL-M y OpenRAIL++-M combinadas (`creativeml-openrail-m-and-openrail-plus-plus-m`) |
| Formato de pesos | ZIP con contextos QNN (UNet, VAE encoder/decoder), encoders MNN, tokenizer, embeddings y `swap_features.json`; no safetensors ni GGUF |

Resolucion de generacion: 1024x1024. Tamano de cada ZIP: entre 3.916.436.817 y 4.097.841.142 bytes (aproximadamente 3,9-4,1 GB por fichero).

## Arquitectura y entrenamiento

La arquitectura es la de SDXL: un UNet de difusion latente con condicionamiento textual dual mediante los encoders CLIP-L y CLIP-G, mas un VAE para codificar y decodificar imagenes. En este repositorio no se entrena ningun modelo nuevo: se toman dos checkpoints SDXL existentes y se recompilan para la NPU Hexagon. Los componentes de difusion (UNet y VAE) se exportan como contextos QNN, mientras que los encoders de texto se sirven en formato MNN. El VAE utilizado es `sdxl-vae-fp16-fix` de madebyollin (MIT) en lugar del VAE original de cada checkpoint.

Se ofrecen dos variantes por checkpoint base: "plain" y "SDXL Swap". Los ficheros Swap incorporan LoRA seleccionable en tiempo de renderizado, admitiendo cualquier LoRA SDXL de rango 64 o inferior sin reconversion. No incluyen ControlNet ni IP-Adapter. Los ficheros `_4mb` reducen el presupuesto de memoria de la NPU de 8 MB a 4 MB y eliminan fp16, lo que obliga a un VAE con entradas y salidas enteras de 16 bits; requieren una version de Nightmare Mobile que los reconozca. Los contextos v75 se dirigen a Snapdragon 8 Gen 3 y posteriores. El constructor declara los datos de entrenamiento originales no disponibles y no documenta RLHF ni DPO.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 en SDXL.
- Dos estilos o distribuciones distintas segun el checkpoint: Illustrious XL v1.0 (orientado a ilustracion y estetica anime, segun la base) y Juggernaut XL Ragnarok (fotorrealismo y contenido adulto).
- Carga dinamica de LoRA SDXL (rango <= 64) en los ficheros SDXL Swap, sin reconversion previa.
- Prompts largos de hasta 462 tokens en los ficheros Swap y en Illustrious plain; hasta 231 tokens en Juggernaut plain.
- Ejecucion en NPU Hexagon de Android con perfiles para HTP v73 y HTP v75 y dos limites de memoria (4 MB y 8 MB).
- Sin soporte de ControlNet ni IP-Adapter en estos paquetes.
- Sin tool calling, agentes, vision de entrada ni razonamiento multi-paso: es un modelo de difusion, no un LLM.

## Casos de uso

- Generacion de ilustraciones en el telefono sin conexion: la app Nightmare Mobile carga el ZIP QNN y genera 1024x1024 en local en un Galaxy S25 Ultra, evitando costes de API y manteniendo las imagenes en el dispositivo.
- Estilizado rapido con LoRA en dispositivo: los ficheros SDXL Swap permiten intercambiar LoRAs SDXL (rango <= 64) por render sin recompilar ni reconvertir, util para probar estilos sobre el mismo checkpoint base.
- Prototipado de pipelines de imagen en Android: desarrolladores que integran QNN y MNN en una app pueden usar los diez ZIP como referencia de estructura (`swap_features.json`, tokenizer, embeddings) para construir su propia conversion.
- Creacion de fondos y recursos graficos para apps moviles: Illustrious aporta estetica ilustrada y Juggernaut fotorrealismo, ambos a resolucion nativa SDXL suficiente para pantallas de alta densidad.
- Evaluacion de rendimiento NPU en distintos Snapdragon: los perfiles v73 (8 MB), v73 4 MB y v75 permiten comparar ocupacion de memoria y compatibilidad entre 8 Gen 2, 8s Gen 3, 8s Gen 4 y 8 Elite.
- Contenido creativo para adultos bajo control del usuario: Juggernaut Ragnarok puede generar desnudos y contenido adulto; el despliegue local en un telefono evita subir prompts a servicios en la nube, siempre que se cumplan las restricciones RAIL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica una validacion visual cualitativa: los diez ficheros generaron imagenes correctas en un Galaxy S25 Ultra comparadas a ojo con las de los checkpoints originales. No hay datos de latencia, throughput, FID, CLIP score ni consumo energetico.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Snapdragon 8 Gen 2, 8s Gen 3, 8s Gen 4 y posteriores.
- HTP v73 con 8 MB de memoria NPU: ficheros `_v73.zip` (8 Gen 2, 8 Gen 3 y posteriores).
- HTP v73 con 4 MB y sin fp16: ficheros `_v73_4mb.zip`, solo para 8s Gen 3 y 8s Gen 4.
- HTP v75 con 8 MB: ficheros `_v75.zip`, para 8 Gen 3 y posteriores.
- Almacenamiento: cada ZIP ocupa entre 3,9 y 4,1 GB; el repositorio completo suma 51,8 GB.
- No es ejecutable en GPU de escritorio ni en consumer GPU con los formatos publicados (QNN/MNN para NPU Android); no se ofrecen pesos safetensors ni GGUF en este repo.
- Opciones de despliegue: Nightmare Mobile (app del autor) o cualquier programa capaz de leer el tipo de las entradas y salidas del VAE, necesario para los ficheros `_4mb`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nightmare SDXL (este repo) | No disponible (base SDXL) | 231 o 462 tokens segun fichero | QNN + MNN para NPU Hexagon | RAIL-M y RAIL++-M combinadas | Hugging Face, 0 descargas |
| Illustrious XL v1.0 | No disponible | No disponible | SDXL original (safetensors) | CreativeML Open RAIL++-M | Hugging Face, checkpoint base |
| Juggernaut XL Ragnarok | No disponible | No disponible | SDXL original (safetensors) | CreativeML Open RAIL-M | Hugging Face, checkpoint base |
| Stable Diffusion XL base 1.0 | 3,5 B aprox. (UNet + VAE + encoders, cifra de referencia de la familia; no consta en el repo) | 77 tokens por encoder en el original | safetensors, GGUF, ONNX en la comunidad | CreativeML Open RAIL++-M | Hugging Face |

La diferencia clave frente a los modelos base es el destino de ejecucion: Nightmare SDXL no compite en calidad sino en portabilidad a NPU movil. Los checkpoints originales requieren GPU o CPU con frameworks de escritorio o nube; estos ZIP estan compilados para QNN/MNN. El coste es la perdida de ecosistema: sin ControlNet, sin IP-Adapter y con prompts mas cortos en la variante Juggernaut.

## Limitaciones y advertencias

- Validacion insuficiente: solo probado en un Galaxy S25 Ultra (Snapdragon 8 Elite). No hay verificacion en 8 Gen 2, 8 Gen 3 ni 8s.
- Los ficheros `_4mb` requieren un lector que detecte el VAE de enteros de 16 bits; versiones antiguas de Nightmare Mobile no los cargaran.
- Sin ControlNet ni IP-Adapter: no hay control estructural ni condicionamiento por imagen de referencia.
- Limite de prompt reducido: 231 tokens en Juggernaut plain, 462 en el resto.
- Los pesos estan cuantizados y recompilados; el autor no publica metricas de degradacion respecto a los originales, solo comparacion visual.
- Riesgo de contenido inapropiado: Juggernaut XL Ragnarok puede generar desnudos y contenido adulto; el tag `not-for-all-audiences` aplica al repo.
- Restricciones de licencia: se heredan las de cada checkpoint base (RAIL-M y RAIL++-M). Incluyen restricciones de uso (no generar contenido ilegal, danino o desinformativo, entre otras) y deben transmitirse con cualquier copia y con cualquier salida. Revisar ambos textos antes de uso comercial.
- Al ser una recompilacion para un SoC concreto, los ZIP no son portables a otros aceleradores (GPU, Apple Neural Engine, CPU x86) sin reconversion.
- Repositorio con 0 descargas y 0 likes: no hay comunidad que haya validado los ficheros de forma independiente.
- No se especifican idiomas soportados para los prompts; los encoders CLIP de SDXL estan entrenados principalmente en ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-sdxl
- Herramienta de conversion npuforge: https://github.com/AbrahamPaulJ/npuforge
- App Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Checkpoint base Illustrious XL v1.0: https://huggingface.co/OnomaAIResearch/Illustrious-XL-v1.0
- Checkpoint base Juggernaut XL Ragnarok: https://huggingface.co/Kandoo/Juggernaut-XL-Ragnarok
- VAE sdxl-vae-fp16-fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Licencia CreativeML Open RAIL++-M (SDXL): https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
