# goodmai/DeepSeek-OCR-2-8bit

## Resumen

DeepSeek-OCR-2-8bit es una conversion a cuantizacion de 8 bits en formato MLX del modelo DeepSeek-OCR-2, un modelo vision-language especializado en reconocimiento optico de caracteres (OCR) y extraccion de texto a partir de imagenes. El repositorio lo publica el usuario goodmai y deriva del checkpoint original de mlx-community, que a su vez parte de prince-canuma/DeepSeek-OCR-2. La licencia es Apache 2.0.

El modelo resuelve el problema de convertir imagenes de documentos, capturas y contenido visual en texto estructurado, con soporte multilingue y pipeline `image-text-to-text`. Su relevancia actual radica en que ofrece una alternativa ejecutable en Apple Silicon mediante MLX y el runtime Basalt, sin necesidad de Python, lo que facilita el despliegue local de OCR de calidad en equipos macOS.

El repositorio ocupa 4,0 GB y utiliza `custom_code` de transformers, por lo que requiere confiar en codigo remoto al cargarlo. No se dispone de informacion detallada sobre arquitectura interna, numero de parametros ni longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language para OCR (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. Se trata de un modelo vision-language con pipeline `image-text-to-text`, orientado a tareas de OCR y extraccion de texto desde imagenes, con soporte multilingue. El checkpoint ha sido convertido a formato MLX mediante `mlx-vlm` version 0.3.10 desde el modelo `prince-canuma/DeepSeek-OCR-2`.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo requiere `custom_code` de transformers, lo que implica que parte de la implementacion se distribuye junto a los pesos.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y contenido visual.
- Generacion de texto a partir de imagenes (pipeline `image-text-to-text`).
- Extraccion de caracteristicas visuales (`feature-extraction`).
- Soporte multilingue en el reconocimiento de texto.
- Modo conversacional (`conversational`).
- Ejecucion local en Apple Silicon mediante MLX y el runtime Basalt.
- Servidor local compatible con APIs OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP mediante Basalt.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos en macOS: el modelo puede procesar imagenes de documentos y extraer el texto mediante `mlx-vlm` o Basalt, aprovechando la aceleracion en Apple Silicon sin dependencias de Python en el flujo de Basalt.
- Extraccion de texto de capturas y facturas: integrado en un pipeline local que recibe imagenes y devuelve texto estructurado, adecuado para automatizar la entrada de datos en equipos de sobremesa.
- OCR multilingue en aplicaciones de escritorio: su soporte multilingue permite procesar documentos en varios idiomas dentro de una app macOS nativa construida con Basalt.
- Servicio local compatible con OpenAI: mediante `basalt serve --rest` se expone un endpoint local que permite integrar el OCR en herramientas existentes que ya hablan la API de OpenAI.
- Procesamiento por lotes de imagenes: la CLI de `mlx-vlm` permite ejecutar generacion sobre imagenes individuales con parametros de temperatura y longitud de salida controlados, util para scripts de conversion masiva.
- Integracion en flujos con MCP: Basalt expone el modelo via MCP (`basalt serve --mcp`), lo que permite conectarlo a agentes y asistentes que consumen herramientas mediante ese protocolo.
- Extraccion de caracteristicas visuales: el tag `feature-extraction` indica que puede emplearse para obtener representaciones de imagenes en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,0 GB en cuantizacion de 8 bits, lo que da una referencia del espacio en disco y memoria aproximado.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple Silicon mediante MLX.
- Cabe en consumer GPU: no disponible; el formato MLX esta pensado para chips Apple Silicon (M-series), no para GPU NVIDIA.
- Opciones de despliegue: `mlx-vlm` (CLI `python -m mlx_vlm.generate`), Basalt v0.11.0 / v0.23.0 (macOS 27+, Swift 6.4, Apple Silicon), servidor local con APIs OpenAI, Anthropic y MCP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de la cadena de origen, el modelo deriva de `prince-canuma/DeepSeek-OCR-2` y de `mlx-community/DeepSeek-OCR-2-8bit`, que son los checkpoints upstream de los que parte esta conversion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la documentacion; en tareas OCR conviene validar la salida frente a la imagen original.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara pero no se detalla la lista de idiomas.
- Requiere `custom_code` de transformers, por lo que es necesario habilitar `trust_remote_code` al cargar el modelo.
- El formato MLX limita su ejecucion a Apple Silicon; no es directamente desplegable en GPU NVIDIA sin conversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero cada repositorio de Basalt puede llevar su propia licencia de pesos; conviene verificar la del checkpoint upstream.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/DeepSeek-OCR-2-8bit
- Modelo upstream MLX: https://huggingface.co/mlx-community/DeepSeek-OCR-2-8bit
- Modelo original: https://huggingface.co/prince-canuma/DeepSeek-OCR-2
- Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Indice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
