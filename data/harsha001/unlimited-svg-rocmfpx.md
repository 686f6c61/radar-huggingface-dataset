# Harsha001/Unlimited-SVG-ROCmFPX

## Resumen

Unlimited-SVG-ROCmFPX es una cuantización en GGUF del modelo baidu/Unlimited-SVG, desarrollada por el usuario Harsha001 y orientada a la conversión de imágenes (iconos, diagramas, gráficos, dibujos y fotografías) en código SVG. El modelo original de Baidu se basa en el diseño de DeepSeek-OCR: un modelo de texto de tipo mezcla de expertos (MoE) de aproximadamente 3.000 millones de parámetros (64 expertos, 6 activos) que lee una vista global de 2048 x 2048 píxeles a través del codificador visual DeepEncoder y genera el SVG correspondiente.

Esta variante concreta está cuantizada para el fork ROCmFPX de llama.cpp, que añade tipos de peso de baja precisión para GPU AMD (Vulkan y HIP/ROCm). El repositorio ofrece un archivo de pesos de 8 bits (3,04 GB) y un proyector visual en F16 (0,83 GB), con una divergencia KL de 0,0093 frente a BF16 y un 96,7 % de coincidencia en el token superior. Es relevante porque permite ejecutar un modelo de vectorización de imágenes en hardware de consumo AMD, aunque el propio autor advierte de que los archivos solo se han verificado en CPU y no se han probado todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (diseño DeepSeek-OCR) con codificador visual DeepEncoder |
| Parametros totales | 2.934.736.277 (aproximadamente 2,93 mil millones) |
| Parametros activos | 6 expertos de 64 activos (número exacto de parámetros activos no disponible) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de ejecución (`-c 32768`); longitud máxima nativa no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (`Q8_0_ROCMFPX` con escalas por tensor), embedding de tokens en `Q8_0` estándar, proyector visual F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos del modelo y proyector visual `mmproj` separados) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de DeepSeek-OCR: un decodificador de texto de tipo mezcla de expertos con 64 expertos y 6 activos, acoplado a un codificador visual denominado DeepEncoder que procesa una única vista global de 2048 x 2048 píxeles sin teselado y con relleno gris (equivalente a la inferencia original con `base_size = image_size = 2048` y `crop_mode = False`). El proyector visual almacena el preprocesado propio del modelo, de modo que la imagen se introduce como un único bloque de 2048 x 2048.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó a partir de un GGUF en BF16 convertido con el script `convert_hf_to_gguf.py` del fork ROCmFPX (rama `unlimited-svg`), aplicando escalas por tensor en potencias de dos (`LLAMA_ROCMFPX_TENSOR_SCALE=1`). El tokenizador se verificó contra el modelo original, obteniendo los mismos identificadores de token para un SVG de muestra. El autor descartó una versión de 6 bits (2,50 GB, divergencia KL de 0,017) porque duplicaba etiquetas en un gráfico de prueba, por lo que solo se publica la de 8 bits.

## Capacidades

- Generación de código SVG a partir de imágenes: iconos, diagramas, gráficos de barras, dibujos y fotografías.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el codificador visual DeepEncoder.
- Generación de secuencias largas: las imágenes detalladas pueden requerir muchos miles de tokens; el ejemplo de ejecución usa `-n 30000` y `-c 32768`.
- Salida SVG en un marco de 1024 x 1024 con la imagen ajustada manteniendo la relación de aspecto.
- Control de temperatura recomendado: 0 a 0,3 para iconos, diagramas y dibujos; 0,5 a 0,8 para fotografías.
- Soporte de plantilla de chat Jinja (`--jinja`), necesaria para leer la plantilla del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte un PNG o JPG de un icono en SVG editable con temperatura baja (0 a 0,3), lo que permite reutilizar y escalar activos gráficos sin redibujarlos manualmente.
- Reconstrucción de diagramas técnicos: diagramas de flujo o esquemas con etiquetas de texto se traducen a SVG con elementos y texto equivalentes, útil para documentación técnica versionable en Git.
- Digitalización de gráficos de barras y figuras de informes: el modelo reproduce títulos, etiquetas de valores y ejes como elementos SVG, facilitando la edición posterior de figuras en publicaciones o presentaciones.
- Automatización de pipelines de diseño: integrado en un flujo que recibe capturas o bocetos y genera SVG en un marco de 1024 x 1024, se puede usar para producir borradores vectoriales que después revisa un diseñador.
- Conversión de bocetos a mano alzada: con temperatura media (0,5 a 0,8) para fotografías y dibujos, el modelo puede generar una aproximación vectorial de un croquis para prototipado rápido.
- Procesamiento por lotes en hardware AMD de consumo: al estar cuantizado en ROCmFPX 8-bit (3,04 GB de pesos más 0,83 GB de proyector), cabe en equipos con GPU AMD como Strix Halo o RX 7900 mediante Vulkan o HIP/ROCm, lo que permite vectorizar lotes de imágenes localmente sin depender de la nube.
- Extracción de activos desde capturas de pantalla: capturas con iconos y texto pueden convertirse en SVG para reconstruir interfaces o material de marketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente a BF16:

| Metrica | Q8_0_ROCMFPX (8-bit) | Build 6-bit (no publicado) |
|---|---|---|
| Divergencia KL vs BF16 en texto SVG | 0,0093 | 0,017 |
| Coincidencia de token superior vs BF16 (SVG) | 96,7 % | no disponible |
| Divergencia KL en texto inglés plano (WikiText-2) | 0,039 | 0,068 |
| Coincidencia de token superior en inglés plano | 88,5 % | 84,4 % |

En dos imágenes de prueba (formas con etiqueta de texto y un gráfico de barras con título, etiquetas de valor y ejes), el archivo de 8 bits generó el mismo SVG que BF16: mismos elementos y texto, colores con diferencias de unas pocas unidades y coordenadas con desviación de 1 píxel. Las mediciones se realizaron en CPU, con fragmentos de 256 tokens y frente al GGUF en BF16; no hay datos de rendimiento en GPU AMD.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,9 GB de pesos en disco (3,04 GB del modelo de 8 bits más 0,83 GB del proyector F16); con caché KV para 32.768 tokens la huella en memoria es mayor, aunque no se proporciona una cifra exacta.
- GPU recomendadas: el fork ROCmFPX está orientado a GPU AMD (Vulkan y HIP/ROCm), con ejemplos de compilación para `gfx1151` (Strix Halo) y `gfx1100` (RX 7900). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el autor lo orienta a equipos AMD como Strix Halo (menciona también una variante de 128 GB para DeepSeek) y RX 7900.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (rama `unlimited-svg`) con `llama-mtmd-cli`; el autor indica explícitamente que llama.cpp estándar, LM Studio y Ollama no cargan estos archivos.
- Latencia y throughput: no disponibles. Los archivos se verificaron en CPU y no se han probado en hardware AMD.
- Compilación: `cmake -B build -DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o `gfx1100` para RX 7900), con objetivo `llama-mtmd-cli`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-ROCmFPX (esta ficha) | 2,93 mil millones (MoE, 6/64 activos) | Hasta 32.768 tokens en ejemplo | Imagen a SVG, cuantizado ROCmFPX 8-bit | MIT | GGUF para fork ROCmFPX |
| baidu/Unlimited-SVG (base) | 2,93 mil millones (MoE, 6/64 activos) | No disponible | Imagen a SVG, pesos originales | MIT | Hugging Face (baidu) |
| DeepSeek-OCR | No disponible | No disponible | OCR y comprensión de documentos; arquitectura de referencia | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estas opciones en la información proporcionada. La diferencia principal de esta variante frente al modelo base es el formato GGUF cuantizado para ROCmFPX, que reduce el tamaño a 3,04 GB más 0,83 GB de proyector a costa de una pequeña divergencia KL (0,0093) y de requerir un fork específico de llama.cpp.

## Limitaciones y advertencias

- Los archivos solo se han comprobado en CPU y no se han probado en hardware AMD; el funcionamiento en GPU ROCm/Vulkan no está verificado por el autor.
- Requiere la rama `unlimited-svg` del fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio y Ollama no cargan estos archivos.
- Es necesaria la opción `--jinja` para leer la plantilla de chat del modelo.
- El prompt debe seguir el formato original: imagen seguida de ` SVG:`.
- Las imágenes detalladas pueden necesitar muchos miles de tokens; con `-n` o `-c` insuficientes la salida SVG puede truncarse.
- La cuantización de 6 bits se descartó por errores de duplicación de etiquetas; solo se recomienda el archivo de 8 bits.
- En texto inglés plano (fuera del dominio de entrenamiento) la fidelidad baja a 0,039 de divergencia KL y 88,5 % de coincidencia de token superior.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo.
- La licencia MIT del modelo base se mantiene, por lo que el uso comercial está permitido según la información disponible; no es una versión oficial de Baidu y todo el crédito del modelo corresponde a sus autores.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Unlimited-SVG-ROCmFPX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama `unlimited-svg` del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/unlimited-svg
- Repositorio relacionado mencionado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
