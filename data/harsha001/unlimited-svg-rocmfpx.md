# Harsha001/Unlimited-SVG-ROCmFPX

## Resumen

Unlimited-SVG-ROCmFPX es una cuantización en formato GGUF del modelo baidu/Unlimited-SVG, un modelo de imagen-a-texto especializado en convertir imágenes (iconos, diagramas, gráficos, dibujos o fotografías) en código SVG. El modelo original lo desarrolla Baidu y sigue el diseño de DeepSeek-OCR: un modelo de lenguaje de 3.000 millones de parámetros con arquitectura de mezcla de expertos (64 expertos, 6 activos) que lee una vista de 2048 x 2048 píxeles de la imagen a través de la torre de visión DeepEncoder y escribe el SVG resultante.

Esta versión concreta la publica el usuario Harsha001 y está cuantizada para la bifurcación ROCmFPX de llama.cpp, que incorpora tipos de peso de baja precisión orientados a GPU AMD (Vulkan y HIP/ROCm). El archivo principal es un Q8_0 de 3,04 GB con escalas por tensor, acompañado de un proyector de visión F16 de 0,83 GB que siempre debe cargarse con `--mmproj`.

Es relevante ahora porque demuestra la vectorización automática de imágenes a SVG ejecutable en hardware de consumo AMD, un caso de uso práctico para diseñadores, herramientas de diagramación y pipelines de documentación técnica. Conviene advertir de que el autor indica que los archivos se verificaron en CPU y no se han probado aún en hardware AMD real, y que requieren una rama específica del fork, por lo que no cargan en llama.cpp estándar, LM Studio ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con torre de visión DeepEncoder (diseño DeepSeek-OCR) |
| Parametros totales | 2.934.736.277 (aproximadamente 2,93 mil millones) |
| Parametros activos | 6 expertos de 64 (número de parámetros activos no disponible) |
| Longitud de contexto | 32.768 tokens en la invocación de ejemplo (`-c 32768`); longitud máxima oficial no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX con escalas por tensor (8 bits); proyector de visión en F16; se descartó una build de 6 bits por errores de calidad |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo está orientado a generar SVG a partir de imágenes) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo principal Q8_0_ROCMFPX y mmproj F16) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de DeepSeek-OCR: un modelo de lenguaje de mezcla de expertos de 3.000 millones de parámetros con 64 expertos y 6 activos por token, acoplado a una torre de visión DeepEncoder que procesa la imagen. La entrada visual es una única vista global de 2048 x 2048 píxeles, sin mosaicos, con relleno gris, tal como en la función `infer()` original con `base_size = image_size = 2048` y `crop_mode = False`. La salida se escribe en un marco de 1024 x 1024 píxeles, ajustando la imagen manteniendo la relación de aspecto.

La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base baidu/Unlimited-SVG y no está incluida en la información disponible. La innovación técnica de esta publicación es la cuantización ROCmFPX: una escala de potencia de dos por tensor de pesos que el runtime aplica automáticamente, junto con la conversión del proyector de visión que almacena el preprocesado propio del modelo. El tokenizador se verificó contra el original obteniendo los mismos identificadores de token para un SVG de muestra.

## Capacidades

- Conversión de imagen a SVG: transforma iconos, diagramas, gráficos de barras, dibujos y fotografías en código SVG vectorial.
- Comprensión de texto dentro de la imagen: reproduce etiquetas de texto, títulos, valores y etiquetas de ejes en el SVG generado.
- Generación de código estructurado: produce marcado SVG con elementos, colores y coordenadas.
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con prompt de imagen seguido de ` SVG:`.
- Conversación: la etiqueta `conversational` y el uso de plantilla de chat con `--jinja` indican soporte de formato conversacional.
- Control de creatividad mediante temperatura: 0 a 0,3 para iconos, diagramas y dibujos; 0,5 a 0,8 para fotografías.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Vectorización de iconos para diseño: se introduce un icono en PNG y el modelo devuelve el SVG equivalente, útil para generar activos vectoriales editables a partir de capturas o bocetos.
- Reconstrucción de diagramas técnicos: diagramas de arquitectura o flujos se convierten en SVG editable, lo que facilita su inclusión en documentación y su modificación posterior.
- Digitalización de gráficos de barras y ejes: el modelo reproduce títulos, valores y etiquetas de ejes, adecuado para extraer gráficos de informes en formato vectorial.
- Conversión de dibujos y bocetos a vectores: bocetos a mano se transforman en SVG, un paso previo a su limpieza en herramientas de ilustración.
- Procesamiento local en estaciones de trabajo AMD: al ejecutarse con la bifurcación ROCmFPX sobre Vulkan o HIP, permite vectorizar imágenes sin enviar datos a servicios en la nube.
- Generación de activos para pipelines de documentación: integrado mediante `llama-mtmd-cli`, puede automatizar la creación de SVG a partir de capturas en un flujo de publicación técnica.
- Vectorización de fotografías con temperatura alta (0,5 a 0,8): para obtener interpretaciones estilizadas en SVG de imágenes fotográficas.

## Benchmarks y rendimiento

| Metrica | Q8_0_ROCMFPX | Build de 6 bits (descartada) |
|---|---:|---:|
| Divergencia KL frente a BF16 en texto SVG (menor es mejor) | 0,0093 | 0,017 |
| Mismo token superior que BF16 en texto SVG | 96,7% | no disponible |
| Divergencia KL en texto inglés plano (WikiText-2, 40 fragmentos de 512 tokens) | 0,039 | 0,068 |
| Mismo token superior que BF16 en texto inglés plano | 88,5% | 84,4% |
| Tamano del archivo | 3,04 GB | 2,50 GB |

En la prueba con dos imágenes (formas con etiqueta de texto y un gráfico de barras con título, valores y etiquetas de ejes), el archivo de 8 bits generó el mismo SVG que BF16: los mismos elementos y texto, colores con diferencias de unas pocas unidades y coordenadas con desviación de 1 píxel. La build de 6 bits escribió dos veces las etiquetas de cuartil del gráfico, una de ellas en posición incorrecta, por lo que no se publicó. Las mediciones se realizaron en CPU, con fragmentos de 256 tokens, contra el GGUF BF16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 3,04 GB y el proyector de visión 0,83 GB, por lo que se necesitan aproximadamente 4 GB solo para los pesos; hay que añadir la caché KV para contextos largos (el ejemplo usa 32.768 tokens, y las imágenes detalladas pueden requerir miles de tokens de salida).
- GPU recomendadas: el fork soporta Vulkan y HIP/ROCm; el ejemplo de compilación usa `gfx1151` (Strix Halo) y `gfx1100` (RX 7900).
- GPU de consumo: por tamaño de pesos, cabe en GPU de consumo con al menos 6-8 GB de VRAM, aunque el autor no ha verificado el funcionamiento en hardware AMD real.
- Despliegue: exclusivamente mediante la bifurcación ROCmFPX de llama.cpp, rama `unlimited-svg`, con el binario `llama-mtmd-cli` y las opciones `--mmproj`, `--jinja`, `-ngl 99`, `--temp 0`, `-n 30000` y `-c 32768`. No carga en llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles; las pruebas documentadas se hicieron en CPU, sin mediciones de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-ROCmFPX (esta ficha) | 2,93 mil millones (MoE, 6 de 64 activos) | 32.768 tokens en el ejemplo | Imagen a SVG, cuantizado para AMD | MIT | GGUF en Hugging Face, requiere fork ROCmFPX |
| baidu/Unlimited-SVG (modelo base) | 2,93 mil millones (MoE) | No disponible | Imagen a SVG | MIT | Pesos originales en Hugging Face |
| DeepSeek-OCR | No disponible | No disponible | OCR y comprensión de documentos | No disponible | No disponible |

La información disponible no incluye datos de benchmarks del modelo base ni de DeepSeek-OCR que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- No probado en hardware AMD: el autor indica que los archivos se verificaron en CPU y no se han testeado en GPU AMD, pese a estar orientados a ROCm y Vulkan.
- Compatibilidad restringida: requiere la rama `unlimited-svg` del fork ROCmFPX; llama.cpp estándar, LM Studio y Ollama no cargan el archivo.
- Calidad en cuantización de 6 bits insuficiente: se descartó por duplicar etiquetas en un gráfico; debe usarse el archivo de 8 bits.
- Rendimiento en texto plano limitado: en WikiText-2 la divergencia KL sube a 0,039 y el acierto de token superior baja al 88,5%, porque el modelo no está entrenado para texto genérico.
- Riesgo de errores en imágenes complejas: puede omitir o duplicar etiquetas de texto y desviar coordenadas; las imágenes detalladas requieren muchos miles de tokens y pueden truncarse si no se amplían `-n` y `-c`.
- Idiomas no declarados: la model card no especifica idiomas soportados.
- Sesgos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero el autor aclara que no es una publicación oficial de Baidu y que todo el crédito del modelo corresponde a sus autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Unlimited-SVG-ROCmFPX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama del fork para este modelo: https://github.com/HarshaVardhan3002/ROCmFPX/tree/unlimited-svg
