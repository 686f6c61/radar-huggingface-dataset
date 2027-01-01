# fortik11/Frosya_2_XL

## Resumen

Frosya 2 XL es un modelo generativo text-to-image de aproximadamente 200 millones de parametros desarrollado por el usuario fortik11 y publicado en Hugging Face bajo la etiqueta LGTT-2. Emplea una arquitectura propia de tipo Mixture-of-Experts (MoE) con RoPE, GQA y SwiGLU, y sintetiza imagenes de 256×256 pixeles a partir de prompts en ingles mediante tokenizacion visual discreta con un vocabulario VQ-VAE de 8.192 tokens.

El modelo esta pensado para sintesis de imagen local y rapida: su tamano reducido (repo de 2,4 GB, pesos en un unico fichero `img_lgtt_200m.bin`) permite ejecutarlo en hardware modesto, algo poco comun en el espacio text-to-image, dominado por modelos de miles de millones de parametros como SDXL o Flux. Incluye scripts de inferencia (`chat.py`) y la definicion de arquitectura (`LGTT-2.py`) en el propio repositorio.

Es relevante como ejemplo de arquitectura experimental MoE aplicada a generacion visual y por su licencia permisiva CC-BY-SA 4.0, aunque el proyecto es muy reciente (publicado el 31 de diciembre de 2026), no tiene descargas ni likes registrados y no aporta datos de entrenamiento ni benchmarks, por lo que su evaluacion debe ser cautelosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LGTT-2, transformer Mixture-of-Experts con RoPE, GQA y SwiGLU |
| Parametros totales | ~200M |
| Parametros activos | no disponible (MoE con 6 expertos por capa y top_k = 2) |
| Longitud de contexto | 77 tokens de texto (encoder de texto de 768 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | fichero binario propietario `img_lgtt_200m.bin` (PyTorch) |

Datos adicionales de arquitectura: 14 capas, `embed_dim = 512`, 8 cabezas de atencion con 4 cabezas KV (GQA), 6 expertos por capa con enrutamiento top-2 y jitter de router de 0,01 para balanceo de carga. La salida es de 256×256 pixeles con factor de downsample 16× (rejilla de 16×16 tokens) y vocabulario visual VQ-VAE de 8.192 tokens.

## Arquitectura y entrenamiento

LGTT-2 es una arquitectura transformer personalizada con bloques Mixture-of-Experts: cada una de las 14 capas contiene 6 expertos y selecciona los 2 mas relevantes por token mediante un router con ruido de jitter (0,01) para favorecer el reparto de carga. Utiliza atencion con RoPE y GQA (8 cabezas de consulta y 4 de clave/valor), lo que reduce el coste de memoria en la atencion, y capas feed-forward SwiGLU. El modelo trabaja en un espacio latente discreto: un VQ-VAE con 8.192 entradas convierte la imagen de 256×256 en una rejilla de 16×16 tokens visuales, y el transformer los predice condicionado por el encoder de texto (768 dimensiones, contexto de 77 tokens).

El entrenamiento se realizo con classifier-free guidance, configurando `cfg_drop_prob = 0.1` durante el entrenamiento para mejorar el ajuste al prompt en inferencia. No se han publicado el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni detalles sobre la fase de entrenamiento del VQ-VAE o del encoder de texto.

## Capacidades

- Generacion de imagenes 256×256 a partir de prompts en ingles.
- Tokenizacion visual discreta mediante VQ-VAE de 8.192 tokens.
- Condicionamiento de texto con contexto de hasta 77 tokens.
- Classifier-free guidance entrenado con `cfg_drop_prob = 0.1` para mayor adherencia al prompt.
- Ejecucion local en PyTorch con scripts incluidos (`chat.py` interactivo por CLI).
- Razonamiento multi-paso, tool calling, agentes, vision de entrada y multilingue: no disponibles.

## Casos de uso

- Prototipado local de assets 256×256: el modelo se ejecuta en un portatil o GPU de consumo gracias a sus ~200M de parametros, ideal para generar placeholders o bocetos rapidos en entornos sin conexion.
- Investigacion en arquitecturas MoE para generacion visual: el codigo de `LGTT-2.py` sirve como implementacion de referencia de un transformer MoE con GQA y RoPE aplicado a imagenes, util para experimentos academicos.
- Aumento de datos sinteticos en tareas de vision: generar miles de imagenes etiquetadas por prompt para preentrenar clasificadores o detectores en proyectos con presupuesto y hardware limitados.
- Educacion y demostraciones: el CLI `chat.py` permite ilustrar en clase como funciona un pipeline text-to-image discreto (encoder de texto, transformer, VQ-VAE) sin depender de infraestructura cloud.
- Generacion de iconos y miniaturas: la resolucion nativa de 256×256 encaja en avatares, thumbnails y sprites de interfaz que luego se reescalan o procesan.
- Exploracion de inferencia cuantizada o acelerada: al ser un modelo pequeno con pesos en un unico `.bin`, es candidato para cuantizacion propia y benchmarking de tecnicas de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con ~200M de parametros en precision de 32 bits rondaria el orden de 1-2 GB incluyendo el VQ-VAE y el encoder de texto, pero no hay cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no hay recomendaciones del autor.
- GPU de consumo: el tamano del modelo y del repo (2,4 GB) sugiere que cabe en GPU de consumo, aunque el autor no lo confirma.
- Opciones de despliegue: solo integracion directa en PyTorch con los scripts `chat.py` y `LGTT-2.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frosya 2 XL | ~200M | 77 tokens | 256×256 | CC-BY-SA 4.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860M (UNet) | 77 tokens | 512×512 | CreativeML OpenRAIL-M | Hugging Face |
| SDXL-Turbo | ~2.6B | 77 tokens | 512×512 | OpenRAIL++ | Hugging Face |

Frosya 2 XL es mucho mas pequeno que las alternativas mainstream y reduce la resolucion nativa a 256×256, pero usa una arquitectura MoE experimental sin soporte ecosistema. No hay benchmarks que permitan comparar calidad de generacion.

## Limitaciones y advertencias

- Sin benchmarks ni evaluaciones publicas: no hay evidencia cuantitativa de calidad de generacion, adherencia al prompt ni fidelidad.
- Solo ingles: los prompts en castellano no estan soportados oficialmente.
- Resolucion limitada: 256×256 con downsample 16×, insuficiente para produccion de imagen de alta calidad sin postproceso.
- Riesgo de alucinacion visual y artefactos desconocido: al no haber evaluaciones, no se conoce su comportamiento en prompts complejos o composiciones con multiples objetos.
- Sesgos no documentados: no se describe la composicion del dataset de entrenamiento.
- Licencia CC-BY-SA 4.0: permite uso comercial pero impone compartir-al-igual y atribucion; las obras derivadas deben mantenerse bajo la misma licencia, lo que puede limitar su integracion en productos cerrados.
- Dependencias no empaquetadas: el quick start exige pesos del VQ-VAE y del encoder de texto que no se incluyen en el repo; sin ellos el modelo no es ejecutable tal cual.
- Proyecto individual y muy reciente (publicado el 31 de diciembre de 2026, 0 descargas), sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/fortik11/Frosya_2_XL
