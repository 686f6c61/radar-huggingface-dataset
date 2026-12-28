# moganai/MoganOCR-TR-MLX-4bit

## Resumen

MoganOCR-TR-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo OCR MoganOCR-TR, desarrollado por moganai. Se trata de un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros especializado en digitalizar documentos turcos: recibe una imagen de pagina y devuelve el contenido completo en orden de lectura como Markdown, con tablas convertidas a HTML y formulas en LaTeX.

Esta variante concreta esta pensada para ejecutarse en Apple silicon mediante la libreria MLX y el paquete mlx-vlm, lo que permite realizar OCR de documentos en Mac sin GPU dedicada. El modelo base deriva de la arquitectura Qwen3.5 y mantiene una licencia Apache 2.0 permisiva, ademas de soportar turco e ingles.

Su relevancia radica en cubrir un nicho poco atendido (OCR de documentos turcos con salida estructurada) dentro del ecosistema Apple, donde las opciones de VLM cuantizados para este idioma son escasas. Segun el autor, el repo ocupa 1,7 GB, el codificador visual se mantiene en bfloat16 y esta version prioriza tamano y velocidad a costa de cierta perdida de precision frente a las variantes de 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3.5 (codificador visual + LLM, segun tag qwen3_5); detalles completos no disponibles |
| Parametros totales | 2B en el modelo base (MoganOCR-TR); el conteo de esta cuantizacion no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), codificador visual en bfloat16; tambien existen 6 bits, 8 bits y GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-text-to-text basado en Qwen3.5 (tag `qwen3_5`), con un codificador visual encargado de procesar imagenes de pagina y un modelo de lenguaje que genera la transcripcion en Markdown. Esta variante aplica cuantizacion de 4 bits en MLX manteniendo el codificador visual en bfloat16, lo que reduce la huella en memoria a 1,7 GB por repo con una perdicion de precision respecto a las versiones de 8 y 6 bits.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, etapas de RLHF/DPO ni innovaciones de atencion o decodificacion especulativa. La especializacion en documentos turcos, con tablas en HTML y formulas en LaTeX, proviene del modelo base MoganOCR-TR.

## Capacidades

- OCR de pagina completa: convierte una imagen de documento en Markdown respetando el orden de lectura.
- Reconstruccion de tablas como HTML y de formulas matematicas como LaTeX.
- Procesamiento de documentos en turco e ingles.
- Generacion de texto conversacional dentro del pipeline image-text-to-text.
- Integracion con `mlx_vlm` para ejecucion local en Apple silicon.
- Prompt recomentado por el autor: `Sayfayı markdown olarak yaz.` con temperatura 0 y una pagina por peticion.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision adicional o audio: no disponible (solo OCR de imagen a texto).

## Casos de uso

- Digitalizacion de archivos turcos historicos o administrativos: pasar escaneos de una pagina al prompt recomendado produce Markdown editable con tablas y formulas preservadas, adecuado para indexar documentos en un buscador interno.
- Extraccion de tablas normativas o contables turcas: las tablas se devuelven como HTML, lo que facilita un parseo posterior con librerias como BeautifulSoup o pandas.
- Conversion de manuales tecnicos con formulas: la salida LaTeX permite publicar directamente en plataformas tipo MkDocs o Notion con soporte matematico.
- Alimentacion de bases RAG en entornos Apple: un pipeline en Mac con mlx-vlm permite ingerir PDFs turcos escaneados a Markdown troceable en chunks.
- Procesamiento local con requisitos de privacidad: al ejecutarse en Apple silicon sin enviar imagenes a la nube, sirve para documentos legales o sanitarios bajo normativas de residencia de datos.
- Prototipado rapido en desarrollo: la cuantizacion 4 bits (1,7 GB) permite pruebas en portatiles con chip M para validar el pipeline antes de usar las versiones de 6 u 8 bits en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a TurkishOCR-Bench en Hugging Face Spaces, pero no ofrece cifras concretas en esta pagina.

## Requisitos de hardware

- VRAM/unified memory estimada: repo de 1,7 GB en 4 bits; el autor indica que es la "smallest and fastest" de sus variantes. Requiere memoria unificada suficiente para pesos mas overhead de MLX y KV cache; la cifra exacta no esta publicada.
- GPU recomendadas: chips Apple silicon (serie M) con soporte MLX; no se indica compatibilidad con CUDA.
- Aptitud para GPU consumer: si, en Apple silicon considerando la cuantizacion 4 bits y el tamano de 1,7 GB; el detalle por chip no disponible.
- Opciones de despliegue: `mlx-vlm` (comando `mlx_vlm generate --model moganai/MoganOCR-TR-MLX-4bit`); para otros backends existen las versiones 6 bits, 8 bits y GGUF del mismo modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MoganOCR-TR-MLX-4bit | 2B (base) | no disponible | tr, en | Apache 2.0 | MLX safetensors |
| MoganOCR-TR-MLX-6bit | 2B (base) | no disponible | tr, en | Apache 2.0 | MLX safetensors |
| MoganOCR-TR-MLX-8bit | 2B (base) | no disponible | tr, en | Apache 2.0 | MLX safetensors |
| MoganOCR-TR-GGUF | 2B (base) | no disponible | tr, en | Apache 2.0 | GGUF |

La model card no compara con otros modelos OCR externos ni publica resultados frente a alternativas; los unicos equivalentes referenciados son las otras cuantizaciones del propio MoganOCR-TR.

## Limitaciones y advertencias

- El autor advierte de "some loss in accuracy" en esta version de 4 bits respecto a las de mayor precision (6 y 8 bits); conviene validar calidad en el dominio concreto antes de pasar a produccion.
- Disenado para documentos turcos; el soporte de ingles existe pero no hay detalles sobre calidad.
- Se recomienda procesar una sola pagina por peticion con temperatura 0; el comportamiento fuera de ese flujo no esta documentado.
- Riesgo de alucinacion en OCR de documentos de baja calidad (escaneos borrosos, sellos, caligrafia) no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto y limites de tamano de pagina no disponibles.
- Compatibilidad limitada a MLX/Apple silicon; para CUDA u otros entornos hay que usar la variante GGUF u otras.
- Licencia Apache 2.0 permisiva para uso comercial; conservar los avisos de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moganai/MoganOCR-TR-MLX-4bit
- Modelo base: https://huggingface.co/moganai/MoganOCR-TR
- Variante MLX 8bit: https://huggingface.co/moganai/MoganOCR-TR-MLX-8bit
- Variante MLX 6bit: https://huggingface.co/moganai/MoganOCR-TR-MLX-6bit
- Variante GGUF: https://huggingface.co/moganai/MoganOCR-TR-GGUF
- Pagina del modelo: https://moganai.com/en/models/moganocr-tr
- Benchmark TurkishOCR-Bench: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Repositorio MLX: https://github.com/ml-explore/mlx
