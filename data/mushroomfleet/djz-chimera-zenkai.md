# mushroomfleet/djz-chimera-zenkai

## Resumen

djz Chimera Zenkai es un checkpoint fine-tuned de Stable Diffusion 2.1-768 (predicción v, 768×768) desarrollado por Drift Johnson (djz) bajo la cuenta mushroomfleet, orientado a generación text-to-image con soporte de múltiples estilos. Se entrena sobre Johnson Diffusion Zenkai con el conjunto de datos Zenkai Beta2 y su enfoque principal es preservar el conocimiento estilístico previo del modelo base frente a la pérdida de memoria que suele producirse en ajustes posteriores.

A diferencia de su modelo hermano Pegasus, que adopta una aproximación "abrogativa", Chimera es "revisionista": conserva en mayor grado los estilos originales contenidos en Beta1. El repositorio incluye pesos en safetensors y ckpt (fp16, podados), cinco cuantizaciones GGUF para stable-diffusion.cpp y los conjuntos de caption y wildcards de Zenkai Beta2.

El modelo cuenta con 1.303.609.230 parámetros según los metadatos del Hub, se distribuye bajo licencia CreativeML Open RAIL++-M y está pensado para flujos de trabajo de difusión con prompts normales, disparadores de estilo o wildcards de caption.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 2.1-768 (difusión latente, predicción v, resolución nativa 768×768) |
| Parametros totales | 1.303.609.230 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_1, Q5_0, Q4_1, Q4_0; pesos originales en fp16 |
| Idiomas soportados | no disponible (el prompt se procesa con el codificador de texto de SD 2.1; la model card no lista idiomas) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors, ckpt (pickle de PyTorch), GGUF |

## Arquitectura y entrenamiento

Chimera Zenkai es un fine-tune de Stable Diffusion 2.1-768, un modelo de difusión latente con predicción v y resolución nativa de 768×768. El entrenamiento se realiza sobre Johnson Diffusion Zenkai utilizando el nuevo dataset Zenkai Beta2. La innovación declarada por el autor es metodológica: mientras Pegasus busca sustituir estilos previos, Chimera está diseñado para retenerlos, mitigando la pérdida de preservación que acompaña al entrenamiento continuado.

Los pesos se publican en fp16 y podados. El repositorio incluye además los conjuntos de caption y archivos wildcard de Zenkai Beta2 (solo texto, sin imágenes), que permiten reproducir el formato de prompting usado en el entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (en modelos de difusión no aplica del mismo modo). Las cuantizaciones GGUF se generaron con stable-diffusion.cpp, cuantizando los tensores de mayor tamaño y manteniendo el resto en fp16; Q8_0 es la más cercana al original y Q4_0 la más pequeña.

## Capacidades

- Generación text-to-image a 768×768 con predicción v, compatible con el pipeline estándar de Stable Diffusion 2.1.
- Soporte de múltiples estilos mediante disparadores de estilo en el prompt (por ejemplo TropicalAstronaut, ModernCity, ArizonaSunset, GlassDevice, GlitchSlums).
- Compatibilidad con wildcards y conjuntos de caption de Zenkai Beta2 para prompting estructurado.
- Uso con embeddings negativos (DangerGoose, DangerHorse, DangerMoose) en el prompt negativo, según los ejemplos del autor.
- Compatibilidad con hires pass (upscaling a 1280×1280 con denoising 0.3 en los ejemplos).
- Compatibilidad con cuantizaciones GGUF para inferencia con stable-diffusion.cpp.
- No dispone de tool calling, function calling, razonamiento multi-step ni capacidades de agente: es un modelo puramente generativo de imagen.

## Casos de uso

- Generación de ilustraciones conceptuales: el modelo produce escenas complejas a partir de prompts descriptivos largos, como demuestra el ejemplo del "Lovecraftian machine" con campo de energía pulsante, adecuado para bocetos de concepto en preproducción.
- Creación de arte con estilos consistentes: usando disparadores como TropicalAstronaut o ArizonaSunset se pueden generar series de imágenes con una estética coherente, útil para proyectos de branding o editorial.
- Prototipado rápido de escenarios urbanos y paisajísticos: prompts como "a woman with pink hair standing in the middle of a city at night" permiten explorar composiciones antes de pasar a render 3D o fotografía.
- Generación de fondos y texturas para videojuegos: la resolución nativa 768×768 y el hires pass a 1280×1280 permiten obtener assets de fondo con detalle suficiente para escenas 2D.
- Exploración de estilo en pipelines de stable-diffusion.cpp: las cuantizaciones GGUF (desde 1,74 GB en Q4_0 hasta 2,04 GB en Q8_0) permiten ejecutar el modelo en entornos con VRAM limitada o en CPU.
- Integración en flujos de trabajo con wildcards: los archivos de caption y wildcard de Zenkai Beta2 permiten construir prompts aleatorios o plantillas reutilizables para generación por lotes.
- Fine-tuning posterior o merging: al ser un checkpoint SD 2.1-768 estándar en safetensors, puede servir como base para LoRA, LyCORIS o merges con otros checkpoints de la colección Zenkai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fp16 rondan los 2,6 GB (1.303.609.230 parámetros × 2 bytes), por lo que la inferencia a 768×768 requiere aproximadamente 4-6 GB de VRAM según el sampler, el hires pass y el tamaño de lote.
- Cuantizaciones GGUF: Q8_0 ocupa 2,04 GB, Q5_1 1,85 GB, Q5_0 1,82 GB, Q4_1 1,78 GB y Q4_0 1,74 GB, lo que reduce el requisito de VRAM y permite ejecución en CPU con stable-diffusion.cpp.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 2060, RTX 3060, RTX 4060) es suficiente para 768×768; para hires pass a 1280×1280 se recomienda 8 GB o más (RTX 3070, RTX 4070). GPUs de datacenter como A100 o H100 no son necesarias para inferencia de un solo usuario, aunque permiten lotes grandes.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 6 GB o más; con cuantización GGUF puede ejecutarse incluso en equipos sin GPU dedicada.
- Opciones de despliegue: stable-diffusion.cpp (formato GGUF), diffusers/AUTOMATIC1111/ComfyUI con los archivos safetensors o ckpt, y cualquier runtime compatible con SD 2.1-768.
- Latencia y throughput estimados: no disponibles en la información proporcionada; los ejemplos del autor usan Euler a con 32 pasos, CFG 7 y hires pass ×1,667, lo que da una referencia de configuración pero no de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Contexto / prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| djz Chimera Zenkai | 1.303.609.230 | 768×768 (v-prediction) | Prompt de texto SD 2.1 | CreativeML Open RAIL++-M | safetensors, ckpt, GGUF |
| djz Pegasus Zenkai | no disponible | 768×768 (SD 2.1-768) | Prompt de texto SD 2.1 | no disponible en la informacion | safetensors/ckpt (repositorio hermano) |
| Stable Diffusion 2.1-768 (base) | ~865M UNet + codificadores (no detallado) | 768×768 | Prompt de texto SD 2.1 | CreativeML Open RAIL++-M | safetensors, ckpt |
| DJZ Liminal Space | no disponible | 768×768 (SD 2.1-768) | Prompt de texto SD 2.1 | no disponible en la informacion | safetensors/ckpt |

La comparativa se limita a los modelos de la misma familia publicados por el autor; no se dispone de datos de benchmarks que permitan comparar rendimiento objetivo frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Stable Diffusion 2.1, hereda los sesgos del dataset de entrenamiento original; la model card no documenta sesgos específicos del fine-tune.
- Riesgo de alucinación: como todo modelo de difusión, puede generar anatomías incorrectas, texto ilegible y detalles incoherentes, especialmente en prompts muy largos o con múltiples sujetos.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el codificador de texto de SD 2.1 está entrenado principalmente en inglés, por lo que prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye restricciones de uso (uso comercial permitido con condiciones de uso responsable); es necesario revisar los términos completos antes de desplegar en producción.
- El archivo `.ckpt` es un pickle de PyTorch y puede ejecutar código al cargarse; el autor recomienda usar `.safetensors` o cargar el ckpt con `weights_only`.
- Las cuantizaciones GGUF Q4_0 y Q4_1 introducen pérdida de calidad respecto al fp16; para máxima fidelidad se recomienda Q8_0 o los pesos originales.
- El modelo está orientado a estilos concretos de la colección Zenkai; fuera de ese dominio estilístico su comportamiento puede ser menos predecible.
- No se han publicado benchmarks objetivos, por lo que las afirmaciones de preservación de estilo son cualitativas y basadas en los ejemplos del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- Colección Johnson Diffusion Zenkai: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes: https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
