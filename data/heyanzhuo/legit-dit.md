# heyanzhuo/Legit-DiT

## Resumen

Legit-DiT es un modelo de difusion para generacion de imagenes especializado en retratos de 192 x 288 pixeles a partir de atributos de prendas, lenceria, calzado y pose. Lo desarrolla el usuario de Hugging Face heyanzhuo y se distribuye bajo la libreria diffusers con pesos en formato safetensors. El modelo resuelve un problema muy concreto: la sintesis controlada de figuras humanas de cuerpo completo condicionada por un vocabulario estructurado de atributos y, opcionalmente, por una silueta de pose en escala de grises.

La familia incluye tres variantes con propositos distintos. Willow es el modelo profesor, un modelo denso entrenado durante tres pasadas completas sobre 1.159.690 imagenes por pasada en ocho conjuntos de datos de alta calidad. Aspen 8 y Aspen 4 son estudiantes densos de 61,1 millones de parametros obtenidos mediante poda de Willow, recuperacion sobre los datos de entrenamiento y destilacion sobre 32.768 trayectorias del profesor. Aspen 8 genera en 8 pasos y Aspen 4 en 4 pasos, lo que reduce drasticamente el coste de inferencia frente a los 24 pasos por defecto de Willow con el sampler Heun.

El modelo es relevante por su enfoque de destilacion agresiva hacia estudiantes muy pequenos (61,1 M de parametros) manteniendo una fidelidad medible frente al profesor: sobre 768 trayectorias reservadas de Willow, Aspen 8 alcanza un MSE latente de punto final de 0,09722 y Aspen 4 de 0,10545. Ademas, incluye un demo web con LiteRT y WebGPU en FP32, lo que sugiere un interes en el despliegue en navegador. El repositorio ocupa 4,2 GB e incluye el VAE de FLUX.2 Klein 4B de Black Forest Labs bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (DiT, Diffusion Transformer) con variantes profesor y estudiantes destilados |
| Parametros totales | Aspen: 61,1 M (estudiantes densos); Willow: no disponible |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; el demo web usa FP32 y el entrenamiento/inferencia referencia BF16 |
| Idiomas soportados | No disponible (modelo de generacion de imagen, sin interfaz de texto libre) |
| Licencia | No disponible para el modelo; el VAE incluido es Apache 2.0 (FLUX.2 Klein 4B) |
| Formato de pesos | safetensors (con configuracion JSON asociada) |

## Arquitectura y entrenamiento

Legit-DiT es un modelo de difusion basado en transformer (DiT) que opera sobre latentes de un VAE heredado de FLUX.2 Klein 4B. La generacion se condiciona mediante dos vias: un vocabulario expandido de atributos dividido en campos `global` y `local` (prendas, lenceria, calzado, pose) y, opcionalmente, una mascara de pose que consiste en una silueta blanca sobre lienzo negro en proporcion 2:3 con bordes ligeramente difuminados (el ejemplo usa un desenfoque gaussiano de 5 pixeles a 192 x 288). Tambien admite inicializacion image-to-image mediante `--init-image` y `--strength`.

El entrenamiento se articula en torno a Willow, el modelo profesor, que continuo su entrenamiento durante tres pasadas completas sobre 1.159.690 imagenes por pasada en ocho conjuntos de datos de alta calidad. Los estudiantes Aspen se obtuvieron en tres fases: poda de Willow hasta 61,1 M de parametros, recuperacion sobre los datos de entrenamiento y destilacion sobre 32.768 trayectorias generadas por el profesor. Los tres ficheros publicados contienen pesos de inferencia con media movil exponencial (EMA). Aspen incorpora en sus pesos un CFG de atributos de 3,0 y una guia de pose de 1,5; Willow, en cambio, expone `--guidance` y `--pose-guidance` como parametros ajustables en tiempo de inferencia. Willow usa 24 pasos con Heun por defecto, mientras que Aspen 8 usa 8 pasos y Aspen 4 usa 4 pasos por defecto (aunque admite `--steps 8`).

## Capacidades

- Generacion de retratos de cuerpo completo a 192 x 288 pixeles condicionados por atributos estructurados de prendas, lenceria, calzado y pose.
- Control de pose mediante mascara de silueta en escala de grises, incluida una mascara dibujada a mano con bordes difuminados.
- Generacion solo por atributos, omitiendo la mascara de pose.
- Inicializacion image-to-image con imagen de referencia en proporcion 2:3 y control de fuerza.
- Destilacion por pasos: Aspen 8 en 8 pasos y Aspen 4 en 4 pasos, con fidelidad medida frente al profesor.
- Guia ajustable en Willow (CFG de atributos y guia de pose); valores fijos integrados en Aspen.
- Herramientas auxiliares para renderizar poses y extraer mascaras a partir de imagenes sobre fondo gris neutro.
- Demo web con LiteRT y WebGPU en FP32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Prototipado de moda y catalogo: generar retratos de cuerpo completo a partir de fichas de atributos (prenda, calzado, pose) para previsualizar combinaciones antes de producir fotografia real, aprovechando el vocabulario estructurado de atributos.
- Previsualizacion de lenceria y calzado: usar los campos `global` y `local` para fijar prendas concretas y generar variantes controladas, con Aspen 4 para iteracion rapida en 4 pasos.
- Control de pose en ilustracion: dibujar una silueta blanca sobre negro con borde difuminado y dejar que el modelo rellene la figura respetando la pose, util para storyboards o bocetos de personajes.
- Iteracion image-to-image sobre referencias: partir de una imagen 2:3 y aplicar `--strength 0.75` para explorar variaciones manteniendo la composicion original.
- Despliegue en navegador: el demo LiteRT con WebGPU en FP32 permite probar el modelo en cliente sin GPU dedicada, adecuado para demos interactivas o herramientas de diseno web.
- Generacion por lotes con destilados: usar Aspen 8 como opcion por defecto de calidad/velocidad y Aspen 4 para volumen alto donde el coste por imagen importa, gracias a la reduccion de 24 a 8 o 4 pasos.
- Reproducibilidad de experimentos: fijar semilla (el ejemplo usa `42`) y reutilizar la cache y los atributos de ejemplo para comparar variantes Willow, Aspen 8 y Aspen 4 bajo identicas condiciones.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de fidelidad de los estudiantes frente al profesor Willow, medidas como MSE latente de punto final sobre 768 trayectorias reservadas de Willow (menor es mejor):

| Modelo | Pasos | MSE latente de punto final (768 trayectorias) |
|---|---|---|
| Willow (referencia) | 24 | Referencia (0 por definicion) |
| Aspen 8 | 8 | 0,09722 |
| Aspen 4 | 4 | 0,10545 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el estudante Aspen tiene solo 61,1 M de parametros, por lo que su huella en BF16 es del orden de decenas de MB para los pesos, mas el VAE y las activaciones. El repositorio completo ocupa 4,2 GB.
- GPU recomendadas: el autor indica usar una GPU CUDA con soporte BF16 y PyTorch con CUDA. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probablemente si, dado el tamano de los estudiantes Aspen, pero no se confirma en la informacion disponible.
- Opciones de despliegue: script propio `python -m qwq_high.sample` con configuracion JSON y checkpoint safetensors; demo LiteRT con WebGPU en FP32 para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles; la reduccion de pasos (24 en Willow frente a 8 o 4 en Aspen) es el principal mecanismo de aceleracion documentado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de especificaciones de modelos alternativos en la informacion proporcionada. A continuacion se indica lo que se conoce del propio modelo frente a alternativas genericas de la misma categoria, marcando como no disponible lo que falta:

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Legit-DiT (Aspen) | 61,1 M (estudiante denso) | 192 x 288 px | MSE latente 0,09722 (8 pasos) / 0,10545 (4 pasos) frente a Willow | No disponible | Hugging Face, diffusers, safetensors |
| Alternativas de difusion para retratos condicionados por atributos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia del modelo no esta declarada en la informacion disponible; antes de uso comercial es imprescindible verificar los terminos. Solo el VAE incluido tiene licencia Apache 2.0 declarada (FLUX.2 Klein 4B).
- La resolucion esta fijada a 192 x 288 pixeles en proporcion 2:3; no se documenta soporte para otras resoluciones o relaciones de aspecto.
- El condicionamiento es por atributos estructurados y mascara de pose, no por texto libre; el vocabulario aceptado esta limitado a lo listado en `attributes.json`.
- Riesgo de sesgo: el modelo se entrena sobre conjuntos de imagenes de moda y figura humana; puede reproducir sesgos de representacion corporal, genero, etnia o estilismo presentes en esos datos. No se documentan mitigaciones.
- Riesgo de alucinacion visual: como modelo generativo, puede producir anatomia incorrecta, prendas incoherentes o artefactos, especialmente en Aspen 4 por su menor numero de pasos.
- La fidelidad de los estudiantes se mide solo frente a Willow (MSE latente), no frente a imagenes reales; no hay metricas de calidad perceptual publicadas.
- El modelo requiere GPU CUDA con BF16; no se documenta soporte para CPU ni para otras plataformas mas alla del demo WebGPU.
- El estudiante Aspen lleva CFG y guia de pose fijos en los pesos, lo que limita el ajuste fino en inferencia comparado con Willow.
- El autor advierte de usar una ruta de salida nueva en cada ejecucion y de que los modelos destilados ajustan el paso de inicio al mas cercano en image-to-image, lo que puede introducir diferencias inesperadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/Legit-DiT
- Demo LiteRT WebGPU: https://legit-dit.vercel.app/
- Release anterior de Mask Refine (Feather Mix V2): https://huggingface.co/heyanzhuo/Legit-DiT/tree/51ddd3bfcc784b0f73afe86d3a35e94dbec73b1a
- VAE de origen (FLUX.2 Klein 4B): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
