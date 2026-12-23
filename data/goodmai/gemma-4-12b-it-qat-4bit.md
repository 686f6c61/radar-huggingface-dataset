# goodmai/gemma-4-12B-it-qat-4bit

## Resumen

`goodmai/gemma-4-12B-it-qat-4bit` es una redistribucion en formato MLX del modelo multimodal `mlx-community/gemma-4-12B-it-qat-4bit`, una variante de Gemma 4 de 12.000 millones de parametros ajustada para instrucciones (it) y cuantizada a 4 bits mediante Quantization-Aware Training (QAT). El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada y genera texto como salida. El repositorio pertenece al autor `goodmai` y esta pensado para ejecutarse en Apple Silicon a traves del runtime Basalt o de `mlx-vlm`.

La relevancia de esta ficha es acotada: se trata de un espejo de conveniencia para macOS/Apple Silicon, no de un modelo original. El autor no publica model card tecnica propia (solo instrucciones de ejecucion), no declara licencia en los metadatos y el unico idioma listado es ingles. El tamaño del repositorio es de 11,0 GB, coherente con pesos de 12B en 4 bits mas componentes auxiliares, aunque el recuento de parametros aparece sin verificar.

Para evaluar el modelo en si conviene remitirse al repositorio upstream `mlx-community/gemma-4-12B-it-qat-4bit` y a la documentacion oficial de Gemma 4, ya que esta ficha solo puede documentar con rigor lo que el autor expone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4, transformer multimodal); detalles internos no disponibles en la model card |
| Parametros totales | 12B segun el nombre del modelo; recuento sin verificar y no disponible en metadatos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit QAT (Quantization-Aware Training) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en metadatos; la model card remite a la licencia de los pesos del repositorio |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |
| Pipeline | image-text-to-text (multimodal imagen + texto) |
| Tamaño del repositorio | 11,0 GB |
| Runtime objetivo | MLX / Apple Silicon (macOS), via `mlx-vlm` o Basalt |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los metadatos indican el tipo `gemma4_unified` y el pipeline `image-text-to-text`, lo que confirma que es un modelo multimodal de la familia Gemma 4 que procesa imagenes y texto. El sufijo `it` indica ajuste para instrucciones y `qat-4bit` indica cuantizacion a 4 bits mediante entrenamiento consciente de cuantizacion, tecnica que reduce la perdida de calidad frente a la cuantizacion post-entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta el proceso de cuantizacion aplicado por `mlx-community` ni por `goodmai`. Cualquier afirmacion sobre estos puntos requeriria consultar el repositorio upstream y la documentacion oficial de Gemma 4.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `conversational`).
- Comprension de imagenes y generacion de texto a partir de imagen + texto (`image-text-to-text`).
- Ajuste para instrucciones (`it`), orientado a uso conversacional.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de Python si se usa Basalt.
- Exposicion de API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP cuando se sirve con Basalt (`basalt serve --mcp`).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, audio o vision avanzada: no disponible en la informacion proporcionada (no se documenta explicitamente).

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede servirse con `basalt serve --model goodmai/gemma-4-12B-it-qat-4bit --rest` y consumirse desde una aplicacion de escritorio mediante la API compatible con OpenAI, sin enviar datos a la nube.
- Descripcion y analisis de imagenes en flujo local: con `mlx-vlm` se puede pasar una imagen y un prompt ("Describe this image.") para generar descripciones, utiles en catalogacion de fotos o accesibilidad.
- Prototipado de agentes con MCP: Basalt expone el modelo por MCP (`basalt serve --mcp`), lo que permite conectarlo a herramientas locales en un entorno de desarrollo en Apple Silicon.
- Integracion en pipelines de desarrollo con API Anthropic-compatible: al exponer `/v1/messages`, se puede apuntar un cliente existente a la instancia local para pruebas de prompts y evaluacion de respuestas sin coste de API.
- Evaluacion comparativa de cuantizacion QAT 4-bit: util para medir en hardware Apple la perdida de calidad frente a pesos de mayor precision del mismo Gemma 4 12B.
- Demo y experimentacion educativa: el repositorio incluye botones de lanzamiento "1-Click" y una app macOS/CLI (Basalt), lo que facilita probar un modelo multimodal de 12B en un portatil Apple Silicon sin configurar entornos Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma oficial. El tamaño del repositorio es de 11,0 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas overhead de ejecucion; el recuento de parametros aparece sin verificar, por lo que no se debe inferir VRAM a partir de el.
- GPU recomendadas: el modelo esta orientado a Apple Silicon (MLX). No se documentan requisitos para GPU NVIDIA (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: disenado para Apple Silicon; no se indica compatibilidad con GPUs de consumo NVIDIA en esta ficha.
- Opciones de despliegue: `mlx-vlm` (Python) y Basalt v0.11.0 / v0.23.0 (macOS 27+, Swift 6.4, sin Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/gemma-4-12B-it-qat-4bit` | 12B (sin verificar) | no disponible | imagen + texto | no disponible | Hugging Face, formato MLX |
| `mlx-community/gemma-4-12B-it-qat-4bit` (upstream) | 12B | no disponible | imagen + texto | no disponible | Hugging Face, formato MLX |
| Gemma 4 12B it (pesos originales) | 12B | no disponible | imagen + texto | no disponible en esta ficha | Repositorio oficial de Gemma 4 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria. No disponible para alternativas fuera de la familia Gemma 4.

## Limitaciones y advertencias

- Licencia no declarada en los metadatos del repositorio; antes de uso comercial hay que verificar la licencia de los pesos originales de Gemma 4 y la del repositorio upstream.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- No hay model card tecnica propia: faltan contexto, arquitectura detallada, datos de entrenamiento y benchmarks.
- El recuento de parametros figura como no verificado; no debe usarse para calcular VRAM ni requisitos de despliegue.
- Es una redistribucion de terceros (`goodmai`) sobre `mlx-community`; la trazabilidad de la cuantizacion QAT no esta documentada en este repositorio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los riesgos habituales de modelos de lenguaje multimodales.
- Restriccion de plataforma: el formato MLX y el runtime Basalt estan orientados a Apple Silicon; no es directamente desplegable en infraestructura NVIDIA sin conversion.
- El numero de descargas (112) y likes (0) es bajo, lo que sugiere poca validacion comunitaria de este espejo concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/gemma-4-12B-it-qat-4bit
- Repositorio upstream: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-4bit
- Lanzador Basalt (1-Click): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-12B-it-qat-4bit&role=chat
- Web de Basalt: https://bas-alt.vercel.app
- Indice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Releases de Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Releases de Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
