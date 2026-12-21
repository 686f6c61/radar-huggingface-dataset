# infosave/MiniCPM-OCR-1.0-cmf

## Resumen

MiniCPM-OCR-1.0-cmf es una cuantización del modelo MiniCPM-OCR-1.0 de OpenBMB, un modelo de visión-lenguaje de 1.3B parámetros especializado en OCR y parsing de documentos: texto, tablas, fórmulas, gráficos, sellos y extracción estructurada de campos. La arquitectura combina un encoder visual SigLIP con un modelo de lenguaje Qwen3.5, y fue entrenado sobre MiniCPM-V 4.6.

La versión publicada por infosave empaqueta los pesos en formato CMF (Cortiq Model Format), diseñado para `cortiq`, un motor de inferencia en Rust sin dependencias de Python ni frameworks de machine learning. Se ofrecen dos variantes cuantizadas: `q8_2f` (lenguaje a 8 bits, encoder a 16 bits, 1.67 GB) y `q4tp` (lenguaje a 4 bits, encoder a 16 bits, 1.43 GB).

El interés de esta ficha radica en que permite ejecutar OCR de alta calidad en hardware modesto (4 GB de VRAM en Vulkan/DX12, o GPU integrada de Apple silicon vía Metal) con un binario nativo, sin necesidad de stack Python. La ventana de contexto y el número de tokens de entrenamiento del modelo base no están detallados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: encoder SigLIP + modelo de lenguaje Qwen3.5 |
| Parámetros totales | 1.3B (modelo base) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q8_2f (lenguaje 8 bits, encoder 16 bits), q4tp (lenguaje 4 bits, encoder 16 bits) |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (Cortiq Model Format), empaquetado en archivos únicos |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje compuesta por un encoder visual SigLIP que procesa la imagen y un modelo de lenguaje Qwen3.5 que genera la salida. El modelo base MiniCPM-OCR-1.0 fue entrenado por OpenBMB sobre MiniCPM-V 4.6, orientado específicamente a tareas de reconocimiento óptico de caracteres y parsing de documentos.

La cuantización realizada por infosave preserva el encoder visual en 16 bits y reduce únicamente el modelo de lenguaje (8 o 4 bits). Según la model card, el preprocesamiento es exacto y las filas que el encoder entrega al modelo de lenguaje tienen un coseno de al menos 0.9999998 respecto al original en float32. En una prueba de 300 tokens greedy sobre una página impresa, `q8_2f` produce una salida idéntica al original y `q4tp` genera el mismo texto con una diferencia de 48 caracteres en la longitud. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes: párrafos, títulos y páginas completas mediante el prompt `Text Recognition:`.
- Reconocimiento de tablas: extracción de estructura tabular mediante `Table Recognition:`.
- Reconocimiento de fórmulas: conversión a LaTeX mediante `Formula Recognition:`.
- Reconocimiento de sellos: extracción de texto en sellos mediante `Seal Recognition:`.
- Conversión de gráficos a tabla: mediante `Chart to Table:`.
- Extracción estructurada de campos: salida en JSON con claves definidas por el usuario, usando `###` para campos ausentes.
- Procesamiento de imágenes únicamente: la ruta de vídeo del modelo original, el modo de downsampling `16x` y el borrador DSpark no están incluidos en estos archivos.
- Soporte multilingüe limitado a inglés, ruso y chino.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de documentos administrativos: el modelo procesa páginas A4 completas (hasta 2470 tokens de imagen en el ejemplo de la model card) y extrae texto plano con el prompt `Text Recognition:`, adecuado para archivar facturas o formularios escaneados.
- Extracción de campos estructurados: mediante un prompt con las claves deseadas y formato JSON, se pueden obtener campos como número de factura, fecha o importe de documentos, con `###` como marcador de ausencia.
- Conversión de tablas a formato estructurado: el prompt `Table Recognition:` permite transformar tablas impresas en tablas de texto, útil para migrar informes en papel a hojas de cálculo.
- Reconocimiento de fórmulas matemáticas: `Formula Recognition:` convierte fórmulas impresas a LaTeX, aplicable en digitalización de artículos científicos o libros de texto.
- Extracción de datos de gráficos: `Chart to Table:` convierte gráficos de barras o líneas en tablas, útil para recuperar series de datos de informes en PDF escaneados.
- Procesamiento de documentos en ruso o chino: el soporte multilingüe permite aplicar los mismos prompts a documentos en esos idiomas sin cambiar de modelo.
- Despliegue en entornos sin Python: el servidor `cortiq serve` expone una API compatible con `/v1/chat/completions`, lo que permite integrar el OCR en servicios existentes con un binario Rust nativo.
- Procesamiento en hardware de consumo: con 4 GB de VRAM en Vulkan/DX12 o unos 4 GB de memoria en Apple silicon, el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card incluye mediciones de rendimiento de inferencia:

| Archivo | Plataforma | Decodificación | Imagen y prompt al primer token |
|---|---|---:|---:|
| q8_2f | RTX PRO 4500 Blackwell, Vulkan | 254 tok/s | 2.0 s |
| q4tp | RTX PRO 4500 Blackwell, Vulkan | 267 tok/s | 1.9 s |
| q8_2f | M4, GPU de 10 núcleos, Metal | 73 tok/s | 8.1 s |
| q4tp | M4, GPU de 10 núcleos, Metal | 102 tok/s | 7.7 s |

Datos adicionales: el encoder tarda 0.13 s por vista en la RTX PRO 4500 y 0.5 s en el M4; la primera petición en la tarjeta añade 4 s de carga de pesos. En una cuota de 10 núcleos Xeon con `CMF_GPU=0`, el modelo de lenguaje decodifica a 61 tok/s. En una RTX A5000 (24 GB) con CUDA (`CMF_GPU=cuda`, cortiq 0.8.89), el modelo de lenguaje `q4tp` decodifica texto a 276.9–321.4 tok/s (sin imagen, `cortiq bench --tokens 64`); Vulkan en la misma tarjeta da 125.1–153.6 tok/s con el mismo texto greedy.

## Requisitos de hardware

- VRAM estimada: 4 GB de VRAM contienen cualquiera de los dos archivos en Vulkan/DX12; en Apple silicon una página requiere aproximadamente 4 GB de memoria.
- GPU recomendadas: RTX PRO 4500 Blackwell (Vulkan), RTX A5000 (CUDA o Vulkan), Apple M4 con GPU de 10 núcleos (Metal).
- GPU de consumo: cabe en GPU de consumo con 4 GB de VRAM o más; la model card no enumera modelos concretos de consumo.
- Opciones de despliegue: `cortiq` (CLI y servidor HTTP con endpoint `/v1/chat/completions`), con backends Vulkan, DX12, Metal y CUDA (este último requiere compilar con `--features cuda` y las librerías CUDA 12.x). Modo solo CPU con `CMF_GPU=0`.
- Latencia y throughput: 254–267 tok/s en RTX PRO 4500; 73–102 tok/s en M4; 61 tok/s en CPU Xeon de 10 núcleos; 276.9–321.4 tok/s con CUDA en RTX A5000. Primer token tras imagen y prompt: 1.9–2.0 s en la RTX PRO 4500 y 7.7–8.1 s en el M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-cmf (esta ficha) | 1.3B | No disponible | en, ru, zh | Apache-2.0 | CMF (cortiq) |
| MiniCPM-OCR-1.0 (original) | 1.3B | No disponible | en, ru, zh | Apache-2.0 | Transformers (float32) |
| MiniCPM-V 4.6 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con otros modelos OCR de la misma categoría (por ejemplo, alternativas basadas en Qwen-VL o PaddleOCR) no está disponible en la información proporcionada. La diferencia principal frente al original es el formato CMF y la cuantización, que reducen el tamaño a 1.67 GB y 1.43 GB y eliminan la dependencia de Python, manteniendo una salida equivalente en la prueba de 300 tokens.

## Limitaciones y advertencias

- Solo procesa imágenes: no incluye la ruta de vídeo, el modo de downsampling `16x` ni el borrador DSpark del modelo original.
- El SDK upstream añade detección de layout (PP-DocLayoutV3) y orden de lectura; estos archivos cubren únicamente el paso de reconocimiento, por lo que el usuario debe gestionar el troceado de páginas y el orden de lectura.
- Idiomas limitados a inglés, ruso y chino; no se garantiza el rendimiento en otros idiomas.
- No se han publicado datos de sesgos, tasa de alucinación ni benchmarks estándar en la información disponible.
- La cuantización `q4tp` produce el mismo texto que el original en la página de prueba, pero con 48 caracteres menos en 300 tokens; en documentos densos podría implicar pérdida de contenido.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base en su repositorio original.
- El backend CUDA requiere compilación específica (`cargo install cortiq-cli --features cuda`) y las librerías CUDA 12.x; el resto de backends (Vulkan, DX12, Metal) funcionan sin esa dependencia.
- El modelo tiene 21 descargas y 1 like en el momento de la consulta; es una cuantización de terceros, no una publicación oficial de OpenBMB.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/infosave/MiniCPM-OCR-1.0-cmf
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
