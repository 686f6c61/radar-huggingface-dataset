# dhiiitraaa/rupastra-10M

## Resumen

RUPASTRA Text-to-Image 10M es un modelo de generacion de imagenes texto-a-imagen de caracter autoregresivo y tamano compacto (10.234.624 parametros, aproximadamente 10,23 millones) desarrollado por el usuario dhiiitraaa bajo la marca WRSPATI. Genera imagenes RGB de 128x128 pixeles en estilo pixel-art inspirado en los personajes de Nouns, condicionado por descripciones textuales breves. El problema que aborda es la generacion de imagenes con un presupuesto de parametros muy reducido, entrenado desde cero en lugar de partir de un modelo preentrenado de gran escala.

La relevancia del modelo reside en su arquitectura personalizada: introduce mecanismos propietarios como Grouped Query Dual-Attention (GQDA), RoPE-2D multimodal para informacion posicional espacial, decodificacion espacial de parches 2x2 y weight tying de embeddings, combinados con un decodificador VQ-VAE externo. Todo ello en aproximadamente 40 MB de pesos en safetensors, lo que permite experimentacion en hardware muy modesto.

Se trata de un modelo experimental, no apto para produccion, orientado a investigacion sobre generacion autoregresiva de imagenes, arquitecturas compactas y estilos pixel-art. Su dominio de entrenamiento esta restringido al dataset `m1guelpf/nouns`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GQDATextToImageForConditionalGeneration (transformer autoregresivo custom con GQDA) |
| Parametros totales | 10.234.624 (~10,23 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; secuencia de imagen expandida de 1.024 tokens (32x32) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (~40 MB, `model.safetensors`) |

Detalles adicionales de la configuracion: 8 capas de transformer, `d_model = 288`, 8 cabezas de query y 2 cabezas key-value en atencion, `ffn_dim = 768` con activacion SwiGLU, 256 pasos autoregresivos sobre rejilla latente 16x16, decodificador VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages` (subcarpeta `vqvae`, codebook de 8.192 entradas) y tokenizador BPE propio con vocabulario de 828 tokens.

## Arquitectura y entrenamiento

RUPASTRA emplea un transformer autoregresivo de arquitectura propia en el que destacan cuatro componentes. La atencion Grouped Query Dual-Attention (GQDA) aplica agrupamiento de consultas con 8 cabezas de query frente a 2 de key-value, reduciendo coste y ademas aplicando una doble atencion de la que el autor no detalla el reparto interno. Las posiciones se codifican con RoPE-2D, que aporta informacion posicional espacial bidimensional tanto a la secuencia de texto como a la rejilla de tokens de imagen.

La generacion se realiza por pasos autoregresivos sobre una rejilla latente de 16x16 (256 pasos), descomponiendo cada posicion latente en parches espaciales de 2x2 que expanden la secuencia a 32x32 tokens (1.024 tokens en total). Estos tokens se decodifican a RGB de 128x128 mediante un VQ-VAE externo con codebook de 8.192 entradas. Finalmente, el modelo utiliza weight tying para compartir pesos de embeddings, una tecnica de eficiencia parametrica en un modelo de solo 10 M de parametros.

El entrenamiento se realizo desde cero sobre el dataset `m1guelpf/nouns` durante 12 epocas y 9.348 pasos totales, con un ratio de dropout de Classifier-Free Guidance de 0,1. Las perdidas finales registradas fueron 1,1018 de entrenamiento y 0,9337 de evaluacion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF, DPO u otra etapa de alineamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen a 128x128 RGB en estilo pixel-art de personajes tipo Nouns.
- Condicionamiento textual mediante prompts descriptivos breves (hasta 64 tokens) que combinan forma de cabeza, color del cuerpo y caracteristicas del fondo.
- Capacidad experimental de Classifier-Free Guidance (cfg dropout = 0,1 durante entrenamiento), aunque no se documentan los parametros recomendados de muestreo.
- Generacion autoregresiva por pasos espaciales (256 pasos sobre rejilla 16x16), lo que permite en principio controlar el detalle progresivamente.
- Capacidades de extraccion de caracteristicas (feature-extraction) segun las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio, thinking mode ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de avatares pixel-art para comunidades web3 o juegos indie: el modelo produce personajes de 128x128 con combinaciones controladas de cabeza, color y fondo, ideales como sprites basicos o avatares de perfil en entornos de baja resolucion.
- Prototipado rapido de assets de pixel-art en pipelines de preproduccion: al estar entrenado sobre Nouns, genera variaciones de personajes coherentes con ese estilo en decenas de milisegundos por muestra si se ejecuta en GPU, acelerando la iteracion de disenadores antes de refinar a mano.
- Investigacion academica en generacion autoregresiva compacta: el modelo publica su configuracion completa (GQDA, RoPE-2D, parches 2x2) en 40 MB, lo que lo convierte en un banco de pruebas accesible para estudiar estos mecanismos sin grandes presupuestos computacionales.
- Experimentos de destilacion o expansion de vocabulario: el codebook VQ-VAE de 8.192 entradas y el tokenizador BPE de 828 tokens sirven como base para estudiar trade-offs entre vocabulario y calidad en modelos pequenos.
- Educacion y demos interactivas: al cargar en transformers con apenas 40 MB de pesos, puede desplegarse en notebooks gratuitas y entornos con RAM/VRAM limitada para ensenar fundamentos de modelos generativos autoregresivos.
- Generacion de iconos o tiles tematicos con paleta y forma controladas: indicando combinaciones de color de cuerpo y fondo (por ejemplo, "warm background" o "cool background"), se obtienen set de imagenes consistentes para tableros o interfaces retro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (1,1018) y evaluacion (0,9337), que el propio autor advierte que no deben interpretarse como medidas directas de calidad de imagen, alineacion con el prompt ni diversidad de generacion. No se proporcionan FID, CLIPScore ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo usa aproximadamente 40 MB de pesos en safetensors; en precision habitual (fp32) rondaria unos 40-50 MB de memoria de pesos, mas el decodificador VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages` y los bufferes de la rejilla latente. La VRAM total necesaria deberia situarse en torno a 1 GB o menos.
- GPU recomendadas: cualquier GPU consumer con mas de 2 GB de VRAM es suficiente (RTX 3060, RTX 4060, GTX 1650, incluso GPUs integradas modernas). Tambien puede ejecutarse en CPU, probablemente con latencias de segundos por imagen.
- Cabe en consumer GPU: si, en practicamente todas las GPU actuales y en la mayoria de portatiles.
- Opciones de despliegue: carga directa con `transformers` (requiere `trust_remote_code=True` por la arquitectura custom) y descarga del VQ-VAE desde Hugging Face. Llama.cpp, Ollama, vLLM y TGI no estan soportados de forma nativa al tratarse de una arquitectura de generacion de imagenes personalizada.
- Latencia y throughput estimados: no disponibles. Dado el reducido numero de parametros (10 M) y los 256 pasos autoregresivos, se espera una generacion del orden de segundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUPASTRA Text-to-Image 10M | 10,23 M | 64 tokens texto; 128x128 RGB | Sin benchmarks publicados; perdida eval 0,9337 | Apache 2.0 | Hugging Face (79 descargas) |
| DALLE-mini | ~33 M | Prompt corto; 256x256 | Sin comparacion oficial con RUPASTRA | MIT (implementacion) | GitHub / Hugging Face |
| SSD-1B / SDXL-Turbo | 1 B - 3,5 B | 512-1024 px; 77 tokens | Benchmarks estandar de difusion | Diversas | Hugging Face |

No se dispone de comparaciones cuantitativas entre RUPASTRA y las alternativas mencionadas, por lo que la comparativa solo refleja diferencias de escala, resolucion y licencia, no calidad.

## Limitaciones y advertencias

- Modelo experimental y orientado a investigacion: el propio autor indica que no esta establecido como sistema listo para produccion.
- Dominio restringido al dataset `m1guelpf/nouns`: las salidas se limitan a personajes y estilos similares a Nouns; los prompts fuera de ese dominio produciran resultados pobres o incoherentes.
- Riesgo de alucinacion y artefactos: al ser autoregresivo sobre tokens VQ-VAE, pueden aparecer incoherencias espaciales, colores rotos o texturas no plausibles.
- Sesgos derivados del dataset: los personajes reflejan la distribucion de formas y colores presente en `m1guelpf/nouns`, sin control de sesgos.
- Contexto limitado: 64 tokens de texto, lo que descarta prompts complejos o encadenados.
- Idioma: solo ingles; prompts en otros idiomas degradaran la calidad.
- Sin benchmarks de calidad publicados: no hay garantias cuantitativas de FID, CLIPScore ni alineacion con prompt.
- Requiere codigo custom (`trust_remote_code=True`) y una dependencia externa (`CompVis/ldm-super-resolution-4x-openimages`) para el decodificador, lo que anade superficie de mantenimiento y riesgo de compatibilidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo experimental conviene no utilizarlo como base de un producto sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhiiitraaa/rupastra-10M
- Perfil del autor: https://huggingface.co/wrspatii
- Sitio web de WRSPATI: https://wrspati.ai.id
- Repositorio de assets del autor: https://github.com/wrspatii/wrspatii
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- Decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
