# Harsha001/Unlimited-SVG-ROCmFPX

## Resumen

Unlimited-SVG-ROCmFPX es una cuantizacion en formato GGUF del modelo baidu/Unlimited-SVG, una variante especializada del diseno DeepSeek-OCR orientada a convertir imagenes (iconos, diagramas, graficos, dibujos o fotografias) en codigo SVG. El modelo base emplea una torre de vision DeepEncoder que procesa una vista global de 2048 x 2048 pixeles y un modelo de texto de tipo mixture-of-experts de 3B parametros (64 expertos, 6 activos) que genera el SVG resultante.

Esta version concreta, publicada por Harsha001, aplica cuantizacion de 8 bits con el esquema ROCmFPX (tipos de peso de bajo bit para GPUs AMD, Vulkan y HIP/ROCm) sobre un fork de llama.cpp. El repositorio incluye el archivo de pesos cuantizado (3,04 GB) y el proyector de vision en F16 (0,83 GB), con una divergencia KL de 0,0093 frente a BF16 en texto SVG y un 96,7% de coincidencia en el token top.

Su relevancia radica en que permite ejecutar un modelo de vectorizacion de imagenes a SVG en hardware AMD de gama consumer (incluido Strix Halo) con una perdida de calidad minima, aunque requiere un fork especifico de llama.cpp y no es compatible con llama.cpp estandar, LM Studio ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE) con torre de vision DeepEncoder, basado en el diseno DeepSeek-OCR |
| Parametros totales | 2.934.736.277 (aproximadamente 2,93B) |
| Parametros activos | 6 de 64 expertos activos (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | ROCmFPX 8-bit (`Q8_0_ROCMFPX` con escalas por tensor), embedding de tokens en `Q8_0` estandar; proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (requiere el fork ROCmFPX de llama.cpp, rama `unlimited-svg`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno DeepSeek-OCR: una torre de vision DeepEncoder procesa una unica vista global de 2048 x 2048 pixeles (sin tiles, con relleno gris, equivalente a `base_size = image_size = 2048` y `crop_mode = False` en la funcion `infer()` original) y un modelo de texto MoE de 3B parametros con 64 expertos (6 activos) genera el codigo SVG. El proyector de vision almacena el preprocesamiento propio del modelo.

La cuantizacion se realizo a partir del GGUF en BF16 mediante `convert_hf_to_gguf.py` del fork y `llama-quantize` con `--token-embedding-type q8_0 --output-tensor-type q8_0_rocmfpx` y `LLAMA_ROCMFPX_TENSOR_SCALE=1`. El esquema ROCmFPX aplica una escala potencia de dos por tensor de pesos que el runtime aplica automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversion de imagenes a codigo SVG: iconos, diagramas, graficos de barras, dibujos y fotografias.
- Generacion de SVG en un marco de 1024 x 1024, ajustando la imagen manteniendo la relacion de aspecto.
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`).
- Modo conversacional segun los tags del repositorio.
- Control de temperatura recomendado: 0 a 0,3 para iconos, diagramas y dibujos; 0,5 a 0,8 para fotografias.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: el modelo convierte un PNG o JPG de un icono en SVG editable con temperatura 0 para maximizar la fidelidad, util en pipelines de diseno y activos de marca.
- Digitalizacion de diagramas tecnicos: esquemas y diagramas de arquitectura se transforman en SVG escalable, aprovechando la vista global de 2048 x 2048 para capturar etiquetas y formas.
- Extraccion de graficos de barras y charts: el modelo reproduce titulos, etiquetas de valores y ejes como elementos SVG, lo que permite reutilizar graficos de informes en documentos web.
- Conversion de dibujos y bocetos a SVG: con temperatura entre 0,5 y 0,8 para fotografias y dibujos, se obtienen trazos vectoriales editables para ilustracion.
- Ejecucion local en hardware AMD: al estar cuantizado en ROCmFPX 8-bit, puede desplegarse en GPUs AMD con Vulkan o HIP/ROCm (por ejemplo, Strix Halo o RX 7900) mediante `llama-mtmd-cli` con `--mmproj`.
- Generacion de activos SVG en lote: el modelo admite prompts largos (hasta decenas de miles de tokens para imagenes detalladas), lo que permite procesar imagenes complejas con muchas formas y textos.
- Integracion en herramientas de diseno asistido: el SVG generado en un marco de 1024 x 1024 puede insertarse directamente en editores vectoriales o paginas web.

## Benchmarks y rendimiento

| Metrica | Q8_0_ROCMFPX | Build 6-bit (no publicado) |
|---|---|---|
| Divergencia KL vs BF16 en texto SVG | 0,0093 | 0,017 |
| Coincidencia de token top vs BF16 en SVG | 96,7% | No disponible |
| Divergencia KL vs BF16 en WikiText-2 (40 chunks de 512 tokens) | 0,039 | 0,068 |
| Coincidencia de token top vs BF16 en WikiText-2 | 88,5% | 84,4% |

Prueba cualitativa con dos imagenes (formas con etiqueta de texto y grafico de barras con titulo, etiquetas de valores y ejes): el archivo de 8 bits genero el mismo SVG que BF16, con los mismos elementos y texto, colores dentro de unas pocas unidades y coordenadas dentro de 1 pixel. Mediciones realizadas en CPU sobre salidas SVG BF16 de las imagenes de prueba, en chunks de 256 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,9 GB para los pesos (3,04 GB del GGUF Q8_0_ROCMFPX mas 0,83 GB del proyector F16), mas el overhead de contexto (el ejemplo usa `-c 32768`, lo que incrementa el consumo de memoria KV).
- GPU recomendadas: GPUs AMD con soporte Vulkan o HIP/ROCm, incluido Strix Halo (gfx1151) y RX 7900 (gfx1100), segun el ejemplo de compilacion del repositorio.
- Cabe en GPU consumer: si, con 4 GB o mas de VRAM para los pesos; el contexto largo puede requerir mas memoria.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (rama `unlimited-svg`), binario `llama-mtmd-cli` con `--mmproj` y `--jinja`. No es compatible con llama.cpp estandar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles. Los archivos se verificaron en CPU y no se han probado en hardware AMD todavia, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG-ROCmFPX (este) | 2,93B (MoE, 6/64 activos) | No disponible | GGUF ROCmFPX | MIT | Requiere fork ROCmFPX; orientado a AMD/Vulkan |
| baidu/Unlimited-SVG (base) | 2,93B (MoE, 6/64 activos) | No disponible | Pesos originales (BF16) | MIT | Modelo de referencia sin cuantizar |
| DeepSeek-OCR | No disponible | No disponible | No disponible | No disponible | Diseno base en el que se inspira Unlimited-SVG |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Requiere el fork HV3002/ROCmFPX (rama `unlimited-svg`); llama.cpp estandar, LM Studio y Ollama no cargan el archivo.
- Los archivos se comprobaron en CPU y no se han probado en hardware AMD, por lo que el rendimiento real en GPU es desconocido.
- No es una version oficial de Baidu; el credito del modelo corresponde a sus autores.
- No se publico un build de 6 bits porque generaba etiquetas duplicadas en un grafico de prueba (2,50 GB, KL 0,017); el archivo de 8 bits es el recomendado.
- En texto plano en ingles (WikiText-2), tarea para la que el modelo no esta entrenado, la divergencia KL sube a 0,039 y la coincidencia de token top baja al 88,5%.
- Imagenes detalladas pueden requerir decenas de miles de tokens; hay que aumentar `-n` y `-c` en consecuencia.
- El SVG se genera siempre en un marco de 1024 x 1024 con la relacion de aspecto preservada, lo que puede no ajustarse a formatos arbitrarios.
- Riesgo de alucinacion en elementos graficos complejos: el build de 6 bits mostro duplicacion de etiquetas, lo que indica sensibilidad a la cuantizacion en tareas de detalle fino.
- No se documentan sesgos conocidos ni idiomas soportados; la informacion sobre capacidades multilingues no esta disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del modelo base baidu/Unlimited-SVG.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Unlimited-SVG-ROCmFPX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Rama `unlimited-svg` del fork: https://github.com/HV3002/ROCmFPX/tree/unlimited-svg
- Repositorio ROCmFPX (enlace citado en la model card): https://github.com/HV3002/ROCmFPX
- Modelo relacionado citado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
