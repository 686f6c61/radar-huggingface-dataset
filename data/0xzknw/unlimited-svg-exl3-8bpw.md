# 0xzknw/Unlimited-SVG-EXL3-8bpw

## Resumen

Unlimited-SVG-EXL3-8bpw es una cuantización de 8 bits en formato EXL3 del modelo baidu/Unlimited-SVG, un sistema multimodal imagen-a-SVG desarrollado originalmente por Baidu. La cuantización la firma 0xzknw y su propósito es hacer viable la inferencia del modelo en GPUs de consumo mediante ExLlamaV3, reduciendo el peso del language model de los 3,28 GB originales a un formato EXL3 de 8 bits por peso, manteniendo la torre de visión en BF16 sin tocar.

El modelo resuelve una tarea concreta: dado un mapa de bits (icono, logotipo, ilustración, gráfico o fotografía), genera un documento SVG editable. Internamente combina una torre de visión DeepEncoder (SAM ViT-B + CLIP-L con proyector) con un language model tipo DeepSeek-V2 MoE de 12 capas, 64 expertos con top-6 más 2 compartidos. El resultado es un pipeline image-text-to-text que emite el SVG como texto.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización con métricas de calidad explícitas frente al modelo FP32 de referencia (KL media de 2,60e-4, acuerdo top-1 del 98,08 %); por otro, advierte de que el soporte nativo en Apple Silicon (MLXL3) está en desarrollo y no forma parte de una release estable. El modelo base es MIT y la cuantización conserva esa licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V2-style MoE (12 capas, 64 expertos top-6 + 2 compartidos) + torre de visión DeepEncoder (SAM ViT-B + CLIP-L + proyector) |
| Parametros totales | 1.638.279.424 |
| Parametros activos | no disponible (MoE top-6 sobre 64 expertos; el número exacto de activos no se publica) |
| Longitud de contexto | 32.768 posiciones declaradas; calibrado y verificado hasta 8.192 tokens (1.060 de prompt de imagen + hasta 7.132 de SVG) |
| Tipos de cuantizacion | EXL3 8 bpw con head de 16 bits (`-b 8 -hb 16 -eb 16 -cb mcg --out_scales auto`); torre de visión en BF16 original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 para el LM, BF16 para visión); requiere exllamav3 |

## Arquitectura y entrenamiento

El language model sigue la arquitectura DeepSeek-V2 con atención MLA y mezcla de expertos: 12 capas, 64 expertos con enrutado top-6 más 2 expertos compartidos. El router es un softmax plano sobre todos los expertos sin renormalización, tal como en el modelo original. La torre de visión es DeepEncoder, compuesta por SAM ViT-B y CLIP-L con un proyector, que procesa la imagen de entrada con padding a 2.048 píxeles y entrega las características como un MMEmbedding. El prompt de inferencia es `<BOS>` + 1.057 tokens `<image>` + ` SVG:`.

La cuantización se calibró con 152 filas (531.594 tokens) compuestas por imágenes reales de svg-stack, MMSVG-Illustration, ChartQA y COCO, cada una seguida del SVG que genera el modelo original con vLLM en modo greedy. Lo relevante es que la calibración es image-conditioned: las posiciones de imagen llevan las activaciones reales de visión durante la calibración, de modo que cada capa se cuantiza contra las activaciones que verá en inferencia y no contra texto plano. El autor probó además una variante con ponderación por experto (`-mae 0.01`) que obtuvo 2,27e-4 agrupado pero solo ganó en 19 de 32 imágenes, dentro del ruido, por lo que se descartó.

## Capacidades

- Generación de SVG editable a partir de una imagen de entrada (image-to-SVG).
- Vectorización de iconos, logotipos, ilustraciones, gráficos y fotografías.
- Procesamiento multimodal imagen-texto con torre de visión DeepEncoder.
- Generación autoregresiva de documentos SVG completos, con cierre ``.
- Modo greedy (temperatura 0) recomendado para iconos, logotipos, ilustraciones y gráficos; temperatura 0,6 para fotografías.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo recibe un PNG o JPG del logotipo y devuelve un SVG editable, adecuado para equipos de diseño que necesitan reescalar sin pérdida. Conviene usar temperatura 0 para preservar geometría.
- Conversión de iconos para sistemas de diseño: integrar el modelo en un pipeline que tome assets rasterizados y genere SVG compatibles con Figma o Illustrator, reduciendo el trabajo manual de redibujado.
- Digitalización de gráficos y diagramas: con imágenes de ChartQA como dominio de calibración, el modelo puede extraer la estructura de un gráfico y emitir un SVG con ejes, series y etiquetas aproximadas.
- Reconstrucción de ilustraciones técnicas: para manuales y documentación, convertir ilustraciones rasterizadas en SVG que se puedan escalar a cualquier resolución sin pixelado.
- Procesamiento por lotes en servidor CUDA: con ExLlamaV3 y los ficheros de arquitectura incluidos, se puede desplegar un servicio que vectorice imágenes en cola, siempre que las secuencias SVG no superen los 7.132 tokens.
- Vectorización de fotografías con fines creativos: con temperatura 0,6 el modelo produce SVG estilizados a partir de fotos, útil para generar arte vectorial o aproximaciones de bajo detalle.
- Prototipado en Apple Silicon (cuando MLXL3 se libere): el comando `mlxl3-rs svg` permitirá vectorizar localmente en Macs con chip M-series, con un pipeline nativo verificado frente a FP32.

## Benchmarks y rendimiento

Evaluación teacher-forced de distribuciones next-token frente al modelo FP32 oficial sobre 32 imágenes reservadas (8 de svg-stack, 8 de MMSVG-Illustration, 8 de ChartQA, 8 de COCO), cubriendo 97.660 posiciones de secuencias SVG completas:

| Modelo | KL media (nat) | KL máxima | Acuerdo top-1 |
|---|---|---|---|
| Este EXL3 8 bpw | 2,60e-4 | 1,59 | 98,08 % |
| FP16 sin cuantizar en ExLlamaV3 (referencia) | 1,15e-4 | 3,39 | 98,23 % |
| Modelo oficial en BF16 (escala) | 1,21e-2 | 9,49 | 90,97 % |

Desglose por fuente (KL media): svg-stack 7,6e-4, illustration 4,0e-4, chart 3,2e-4, photo 9,5e-5. La KL media de la cuantización frente a FP32 es unas 47 veces menor que la del modelo original ejecutado en BF16, y el acuerdo top-1 queda a 0,15 puntos del modelo sin cuantizar. En generación greedy sobre 4 imágenes reservadas produjo 4 de 4 SVG completos y bien formados. En Apple Silicon, el pipeline nativo MLXL3 (píxeles → visión nativa → LM nativo, chip M5) se comparó con los logits FP32 oficiales en 2 imágenes × 512 posiciones: KL media 4,48e-4 y 3,93e-4, top-1 del 99,22 % y 100 %.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son distancias distribucionales, no evaluaciones humanas ni de renderizado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,1 GB (3,28 GB de LM EXL3 + 0,80 GB de visión BF16); con overhead de ExLlamaV3 y caché KV para hasta 8.192 tokens, se puede estimar un consumo en torno a 5-6 GB, aunque el dato exacto no está publicado.
- GPU recomendadas: cualquier GPU CUDA compatible con ExLlamaV3 1.6.8; una RTX 3090 o RTX 4090 es suficiente por capacidad de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, dado el tamaño del repo.
- Opciones de despliegue: ExLlamaV3 en CUDA con los ficheros `usvg_arch.py`, `usvg_routing.py` y `usvg_common.py` incluidos; MLXL3 en Apple Silicon (en desarrollo, sin release).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-EXL3-8bpw (esta ficha) | 1.638.279.424 | 32.768 declarados, 8.192 verificados | EXL3 8 bpw + visión BF16 | MIT | Hugging Face, 45 descargas |
| baidu/Unlimited-SVG (base) | no disponible en la información | no disponible | safetensors BF16/FP32 | MIT | Hugging Face (modelo oficial de Baidu) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de información sobre modelos alternativos de image-to-SVG comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo declara 32.768 posiciones, pero esta cuantización solo se calibró y verificó hasta 8.192 tokens (1.060 de prompt de imagen + hasta 7.132 de SVG). MLXL3 limita el SVG a 7.132 tokens por defecto; las fotos muy detalladas pueden alcanzar ese tope antes de `` y entonces no se devuelve ningún SVG.
- Las cifras de calidad son distancias distribucionales teacher-forced sobre un conjunto reservado pequeño, no evaluaciones humanas ni basadas en renderizado.
- En GPUs de Apple, los productos matriciales FP32 en MLX se ejecutan con precisión interna reducida, por lo que la torre de visión nativa se aproxima a FP32 con un error de aproximadamente 1e-2 (aun así más cerca que el pipeline BF16 oficial).
- El soporte nativo en Apple Silicon (MLXL3) está en desarrollo y no forma parte de una release; no debe considerarse listo para producción.
- No hay información publicada sobre sesgos, riesgo de alucinación específico ni cobertura idiomática.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base baidu/Unlimited-SVG.
- El modelo requiere ficheros de arquitectura out-of-tree y ExLlamaV3 1.6.8; no funciona con llama.cpp, Ollama ni TGI de forma directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/Unlimited-SVG-EXL3-8bpw
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- MLXL3 (Apple Silicon): https://github.com/0xZKnw/mlxl3
- Baidu en Hugging Face: https://huggingface.co/baidu
