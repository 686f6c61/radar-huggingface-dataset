# calibress/DT-OCR-1.0-MLX-4bit

## Resumen

DT-OCR-1.0-MLX-4bit es una cuantizacion en 4 bits del modelo de vision-lenguaje DT-OCR-1.0 de Ant Digital Technologies (publicado bajo la organizacion inclusionAI), convertida y publicada por el usuario calibress mediante MLX-VLM 0.8.6. El modelo esta especializado en tareas de OCR y parseo de documentos: extraccion de texto, conversion de tablas a OTSL y transcripcion de formulas matematicas a LaTeX a partir de imagenes recortadas.

La arquitectura declarada en los metadatos es qwen3_5, con pipeline image-text-to-text, y esta distribuido en formato MLX safetensors. El lenguaje se cuantiza con cuantizacion afin de 4 bits y tamano de grupo 64, mientras que el codificador visual se mantiene en BF16. El repositorio ocupa 0,6 GB, con un archivo `model.safetensors` de 625.229.448 bytes.

Su relevancia practica es directa para desarrolladores con hardware Apple silicon: permite ejecutar un OCR multimodal de documentos en local con `mlx-vlm`, sin depender de servicios en la nube, en un paquete de pesos reducido. La licencia Apache 2.0 y el soporte de ingles y chino lo hacen util para pipelines de digitalizacion documental bilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (vision-lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin con grupo 64 (lenguaje); BF16 en el codificador visual |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (indexado) |
| Tamano de pesos | 625.229.448 bytes (625,2 MB) |
| Libreria | mlx, mlx-vlm 0.8.6 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/DT-OCR-1.0, de Ant Digital Technologies. Esta ficha corresponde a una variante cuantizada, no a un entrenamiento nuevo: calibress convirtio el modelo original con MLX-VLM 0.8.6 aplicando cuantizacion afin de 4 bits con grupo 64 al modelo de lenguaje y manteniendo el codificador visual en BF16. La etiqueta de arquitectura es qwen3_5, y el pipeline es image-text-to-text, propio de un modelo multimodal que acepta imagenes y devuelve texto.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco describe innovaciones tecnicas adicionales. Si se documenta un protocolo de validacion: el modelo original y el convertido superaron las mismas seis comprobaciones sobre recortes sinteticos, cubriendo texto en ingles y chino, dos tablas en OTSL y dos formulas en LaTeX; una segunda ejecucion sobre una factura en ingles devolvio los mismos tokens.

## Capacidades

- Extraccion de texto facilitada por OCR a partir de recortes de imagen con bloques de texto.
- Conversion de tablas a OTSL mediante la instruccion indicada en la model card.
- Transcripcion de formulas matematicas a formato LaTeX a partir de imagen.
- Comprension de imagen y texto con salida conversacional (pipeline image-text-to-text).
- Soporte bilingue de ingles y chino en las tareas de OCR.
- Inferencia local en Apple silicon mediante MLX-VLM.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y documentos comerciales: el modelo extrae el texto de recortes de imagen y permite reconstruir el contenido en formato estructurable. La model card verifica una factura en ingles como caso de prueba.
- Parseo de tablas de informes financieros: con la instruccion "Parse the table in the image into OTSL." se obtiene la tabla en OTSL, formato util para convertirla antes a CSV o a una tabla relacional.
- Captura de formulas cientificas: la instruccion para representar formulas en LaTeX permite transcribir ecuaciones desde capturas de articulos o apuntes, aptas para editores LaTeX.
- Procesamiento documental bilingue ingles-chino: util en entornos empresariales con documentacion en ambos idiomas, dado el soporte de los dos idiomas en los tags.
- Ejecucion local en portatiles Apple silicon: con 625,2 MB de pesos en formato MLX y la libreria mlx-vlm, se puede integrar el OCR en flujos de escritorio sin envio de datos a servicios externos.
- Investigacion y prototipado en pipelines de imagen-texto: el modelo puede servir de bloque de extraccion previo a sistemas de busqueda documental o extraccion de informacion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el modelo original y el convertido superaron las seis comprobaciones sinteticas de OCR (texto en ingles y chino, dos tablas en OTSL y dos formulas en LaTeX) y que una segunda ejecucion sobre una factura en ingles devolvio los mismos tokens.

## Requisitos de hardware

- Pesos en disco: 625.229.448 bytes (625,2 MB) para `model.safetensors`, en cuantizacion 4 bits del lenguaje con codificador visual en BF16.
- Hardware objetivo: Apple silicon (MLX); la model card solo documenta ejecucion con `mlx_vlm.generate`.
- No se proporcionan recomendaciones de GPU por modelo (A100, H100, RTX 4090) ni estimaciones de VRAM; el repositorio es de inferencia MLX para chips Apple.
- Despliegue: MLX-VLM 0.8.6 con el comando `mlx_vlm.generate --model calibress/DT-OCR-1.0-MLX-4bit --image crop.png --prompt "Extract the text in the image." --temperature 0 --max-tokens 128`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la model card recomienda aumentar `--max-tokens` para salidas largas (tablas, formulas extensas).

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Idiomas | Licencia | Nota |
|---|---|---|---|---|---|
| calibress/DT-OCR-1.0-MLX-4bit | MLX safetensors | 4 bits afin (grupo 64), vision BF16 | en, zh | Apache 2.0 | 625,2 MB de pesos; inference con mlx-vlm |
| inclusionAI/DT-OCR-1.0 | no disponible | original sin cuantizar | en, zh | Apache 2.0 | Modelo base del cual deriva esta variante |

No se dispone de informacion en la busqueda proporcionada sobre otros modelos comparables (por ejemplo, alternativas de OCR multimodal del mismo tamano); por tanto, la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits; no se documenta una evaluacion de degradacion frente al modelo original, solo la equivalencia en las seis pruebas sinteticas mencionadas.
- La model card indica recortes de imagen de bloques de texto, tablas o formulas; no documenta el comportamiento con paginas completas o documentos de baja calidad.
- La cuantizacion afecta al modelo de lenguaje; el codificador visual permanece en BF16, por lo que el ahorro de memoria no es total.
- Idiomas soportados limitados a en y zh; no se menciona espanol ni otros idiomas.
- No se documenta las longitudes de contexto, lo que impide evaluar su uso en documentos largos o conversaciones extendidas.
- El modelo es una conversion de terceros (calibress) del modelo de Ant Digital Technologies; para produccion conviene fijar el modelo base y verificar el pin de commit referenciado en la model card.
- Riesgo de alucinacion en OCR: no se documenta; conviene validar salidas en tareas criticas.
- Licencia Apache 2.0: se permite uso comercial, pero es necesario revisar el aviso de licencia del repositorio y el del modelo base.
- No se documentan limitaciones de seguridad, sesgos ni notas de uso etico en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/calibress/DT-OCR-1.0-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Model card original (pin de commit): https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/5013ff115d34528a2b99fe664cc7c03041f9bb15/README.md
- Arbol de archivos del modelo base (pin de commit): https://huggingface.co/inclusionAI/DT-OCR-1.0/tree/5013ff115d34528a2b99fe664cc7c03041f9bb15
- Licencia: https://huggingface.co/calibress/DT-OCR-1.0-MLX-4bit/blob/main/LICENSE
- Perfil del autor de la conversion: https://huggingface.co/calibress
