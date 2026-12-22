# Harsha001/Unlimited-SVG-ROCmFPX

## Resumen

Unlimited-SVG-ROCmFPX es una cuantización en formato GGUF del modelo baidu/Unlimited-SVG, un modelo multimodal imagen-texto diseñado para convertir imágenes (iconos, diagramas, gráficos, dibujos o fotografías) en código SVG. Lo publica el usuario Harsha001 y no es una release oficial de Baidu. El modelo base sigue el diseño de DeepSeek-OCR: un modelo de texto MoE de aproximadamente 2.930 millones de parámetros (64 expertos, 6 activos) que procesa una vista global de 2048 x 2048 píxeles mediante el codificador visual DeepEncoder y genera el SVG resultante.

Esta variante está cuantizada para el fork de llama.cpp denominado ROCmFPX, orientado a GPUs AMD (HIP/ROCm y Vulkan) y al hardware Strix Halo. El repositorio incluye un archivo de pesos de 8 bits (3,04 GB) y un proyector visual en F16 (0,83 GB). Es relevante porque permite ejecutar un modelo de vectorización de imágenes en GPUs de consumo AMD con una degradación mínima respecto a BF16 (KL de 0,0093 en texto SVG y 96,7 % de coincidencia en el token superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) en el modelo de texto y codificador visual DeepEncoder (diseño DeepSeek-OCR) |
| Parametros totales | 2.934.736.277 (aproximadamente 2,93 mil millones) |
| Parametros activos | 6 expertos activos de 64 (número de parámetros activos no disponible) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantizacion | ROCmFPX 8 bits (`Q8_0_ROCMFPX` con escalas por tensor); embedding de tokens en `Q8_0` estándar; proyector visual en F16; no hay build de 6 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos del modelo y proyector visual `mmproj` separados) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG se construye sobre el diseño de DeepSeek-OCR. Un modelo de texto con arquitectura de mezcla de expertos (64 expertos, de los cuales 6 están activos por token) recibe una única vista global de la imagen de 2048 x 2048 píxeles procesada por el codificador visual DeepEncoder, sin recortes por mosaicos (`crop_mode = False`) y con relleno gris. A partir de esa representación, el modelo genera código SVG dentro de un marco de 1024 x 1024 píxeles, ajustando la imagen manteniendo su relación de aspecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con el script `convert_hf_to_gguf.py` del fork ROCmFPX (rama `unlimited-svg`) y `llama-quantize` con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, aplicando una escala potencia de dos por tensor de pesos que el runtime aplica automáticamente. El tokenizador se verificó contra el modelo original con los mismos identificadores de token para un SVG de muestra.

## Capacidades

- Generación de código SVG a partir de imágenes: iconos, diagramas, gráficos de barras, dibujos y fotografías.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`) con una vista global de 2048 x 2048 píxeles.
- Generación de salidas largas: las imágenes detalladas pueden requerir miles de tokens de SVG.
- Conversación mediante plantilla de chat Jinja (`--jinja` obligatorio).
- Control de temperatura recomendado: 0 a 0,3 para iconos, diagramas y dibujos; 0,5 a 0,8 para fotografías.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión adicional o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte una imagen rasterizada en SVG editable, adecuado para equipos de diseño que necesitan recuperar activos vectoriales con temperatura baja (0 a 0,3) para maximizar la fidelidad.
- Reconstrucción de diagramas técnicos: diagramas de flujo, esquemas de arquitectura o planos sencillos se transforman en SVG con elementos y etiquetas de texto, útil para documentación técnica versionable.
- Digitalización de gráficos de barras y de líneas: el modelo reproduce títulos, etiquetas de valores y ejes en SVG, lo que permite reutilizar visualizaciones de informes en formato vectorial.
- Automatización de pipelines de documentación: integrado en un flujo que detecte imágenes en documentos y las convierta a SVG para reducir el tamaño de los repositorios y permitir su edición.
- Generación de activos web ligeros: a partir de capturas o bocetos se obtienen SVG escalables que pesan menos que las imágenes rasterizadas equivalentes.
- Procesamiento local en GPUs AMD: gracias a la cuantización ROCmFPX de 8 bits (3,04 GB de pesos más 0,83 GB de proyector), puede desplegarse en estaciones de trabajo con GPUs AMD (por ejemplo, RX 7900 o Strix Halo) sin depender de servicios en la nube.
- Extracción de contenido de figuras en artículos o informes: el modelo transcribe texto y estructura de figuras a SVG, facilitando la reutilización de contenido gráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente a BF16:

| Metrica | Q8_0_ROCMFPX | Build 6 bits (no publicado) |
|---|---|---|
| Tamano de pesos | 3,04 GB | 2,50 GB |
| Divergencia KL vs BF16 en texto SVG | 0,0093 | 0,017 |
| Mismo token superior que BF16 (SVG) | 96,7 % | No disponible |
| Divergencia KL vs BF16 en WikiText-2 (inglés) | 0,039 | 0,068 |
| Mismo token superior que BF16 (WikiText-2) | 88,5 % | 84,4 % |

En dos imágenes de prueba (formas con etiqueta de texto y un gráfico de barras con título, valores y ejes), el archivo de 8 bits generó el mismo SVG que BF16: los mismos elementos y texto, colores con diferencias de pocas unidades y coordenadas dentro de 1 píxel. Las mediciones se realizaron en CPU sobre salidas SVG BF16, en bloques de 256 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,9 GB de pesos en disco (3,04 GB del modelo cuantizado más 0,83 GB del proyector F16); la VRAM real depende del contexto y de los buffers de KV cache, no disponible con precisión.
- GPU recomendadas: GPUs AMD con soporte HIP/ROCm o Vulkan, como RX 7900 (objetivo `gfx1100`) o Strix Halo (objetivo `gfx1151`).
- Cabe en GPU de consumo: sí, en GPUs AMD de gama alta y en APUs Strix Halo; no se indica compatibilidad con GPUs NVIDIA.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp, compilando `llama-mtmd-cli` con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. llama.cpp estándar, LM Studio y Ollama no cargan estos archivos.
- Latencia y throughput estimados: no disponible. El autor advierte que los archivos se comprobaron en CPU y no se han probado todavía en hardware AMD.
- Requiere `--jinja` para la plantilla de chat y `--mmproj` para el proyector visual; el ejemplo usa `-ngl 99`, `-c 32768`, `-n 30000` y `--temp 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harsha001/Unlimited-SVG-ROCmFPX (esta ficha) | 2,93 mil millones (MoE, 6/64 activos) | No disponible | GGUF (ROCmFPX 8 bits) | MIT | Hugging Face, requiere fork ROCmFPX |
| baidu/Unlimited-SVG | 2,93 mil millones (MoE, 6/64 activos) | No disponible | Pesos originales (BF16) | MIT | Hugging Face |
| Modelos de vectorización de imagen a SVG alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Los archivos se verificaron únicamente en CPU y no se han probado en hardware AMD; el rendimiento real en GPU ROCm/Vulkan está sin validar.
- Requiere el fork HV3002/ROCmFPX `main` del 19 de diciembre de 2026 o posterior (o la rama `unlimited-svg` como alternativa). llama.cpp estándar, LM Studio y Ollama no cargan estos archivos.
- No es una release oficial de Baidu; todos los créditos del modelo corresponden a sus autores.
- No existe build de 6 bits: el autor descartó una versión de 2,50 GB porque duplicaba etiquetas del gráfico de prueba en una posición incorrecta.
- El modelo está entrenado para SVG; en texto plano en inglés (WikiText-2) la fidelidad de la cuantización baja a 0,039 de KL y 88,5 % de coincidencia en el token superior.
- Las imágenes detalladas pueden requerir miles de tokens; hay que aumentar `-n` y `-c` en consecuencia.
- La salida se limita a un marco de 1024 x 1024 píxeles con la imagen ajustada manteniendo la relación de aspecto.
- Sesgos conocidos, riesgo de alucinación, idiomas soportados y restricciones de licencia para uso comercial: no disponible (la licencia MIT permite uso comercial).
- La model card incluye una promoción de otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo); no forma parte de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Unlimited-SVG-ROCmFPX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo promocionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
