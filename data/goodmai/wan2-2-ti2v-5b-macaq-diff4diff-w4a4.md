# goodmai/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4

## Resumen

Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 es una version cuantizada en W4A4 del modelo de generacion de video texto-a-video Wan2.2-TI2V-5B, distribuida como espejo sin modificar del repositorio original de huawei-csl. La cuantizacion se ha aplicado con el metodo MACaQ (arXiv:2611.10649) sobre el transformer de difusion, junto con Diff4Diff (arXiv:2611.36272), que realiza cuantizacion diferencial de activaciones especifica para diffusion transformers, y una correccion SVD de rango 16 en BF16 para mitigar la degradacion numerica.

El problema que resuelve es la huella de memoria: el transformer cuantizado ocupa 2,90 GB en el repositorio (2.741.607.616 pesos en los metadatos del Hub, tamano total del repo de 2,9 GB), lo que permite ejecutar generacion de video en equipos con VRAM limitada, incluidos entornos Apple Silicon mediante el runtime Basalt en Swift 6.4 y MLX. Es relevante porque el checkpoint no requiere repetir la calibracion: el proceso de cuantizacion ya esta materializado y el pipeline carga el encoder de texto, tokenizer, VAE y scheduler automaticamente desde el modelo base Wan-AI/Wan2.2-TI2V-5B-Diffusers.

El paquete soporta text-to-video a traves del adaptador de MACaQ, con generacion configurable en resolucion, numero de frames, pasos de muestreo, guidance y semilla. La licencia es Apache 2.0 y se conserva la atribucion al proyecto oficial Wan2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (base Wan2.2-TI2V-5B), con cuantizacion W4A4 y correccion SVD de rango 16 en BF16 |
| Parametros totales | 2.741.607.616 (metadatos del Hub); transformer cuantizado de 2,90 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A4 (pesos y activaciones de 4 bits), correccion SVD de rango 16 en BF16; tambien se menciona formato de 8 bits en los tags |
| Idiomas soportados | no disponibles (prompts en texto; el modelo base es de generacion de video) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MACaQ `macaq-diffusers-v1`, Diff4Diff W4A4) |

## Arquitectura y entrenamiento

El modelo deriva del Wan2.2-TI2V-5B, un diffusion transformer para generacion de video texto-a-video. El autor no publica detalles de entrenamiento propios: no se indica numero de tokens, composicion del dataset ni uso de RLHF o DPO, porque esta ficha corresponde a una version cuantizada, no a un entrenamiento nuevo. La innovacion tecnica se concentra en la cuantizacion: MACaQ es un metodo de cuantizacion calibrada agnostico al modelo para pesos y activaciones de baja precision, y Diff4Diff aplica cuantizacion diferencial de activaciones pensada especificamente para diffusion transformers, combinada con una correccion SVD de rango 16 en BF16 para preservar el rendimiento del transformer tras reducir pesos y activaciones a 4 bits.

El checkpoint contiene unicamente el transformer cuantizado; el encoder de texto, tokenizer, VAE y scheduler se cargan automaticamente desde Wan-AI/Wan2.2-TI2V-5B-Diffusers. El runtime de MACaQ restaura Diff4Diff y la correccion SVD desde el propio checkpoint y activa la inferencia fusionada por defecto. El despliegue en Apple Silicon se realiza con Basalt, runtime en Swift 6.4 / MLX que expone una API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.

## Capacidades

- Generacion de video a partir de prompts de texto (pipeline text-to-video) con control de resolucion (por ejemplo 512x896), numero de frames (49 en el ejemplo de la model card), pasos de muestreo (30), guidance (5), semilla y FPS (16).
- Carga de checkpoint cuantizado sin recalibracion: el pipeline restaura Diff4Diff y la correccion SVD automaticamente.
- Inferencia fusionada habilitada por defecto en el runtime de MACaQ.
- Soporte de despliegue local en Apple Silicon mediante Basalt (Swift 6.4 / MLX).
- Exposicion mediante API local compatible con OpenAI, Anthropic y MCP cuando se ejecuta con `basalt serve --rest` o `basalt serve --mcp`.
- No se documentan capacidades de razonamiento textual, tool calling generico, agentes multi-paso, vision de entrada, audio ni generacion de codigo: la tarea del modelo es la sintesis de video.

## Casos de uso

- Generacion de clips de demostracion para prototipos de producto: el modelo permite sintetizar videos cortos (por ejemplo 49 frames a 512x896 y 16 FPS) a partir de descripciones textuales, adecuado para iterar rapidamente sobre conceptos visuales sin infraestructura de GPU de gran tamano.
- Produccion de material para redes y marketing: con prompts controlados y semilla fija se generan variantes reproducibles de clips cortos, y la cuantizacion W4A4 reduce el coste de memoria frente al modelo base.
- Investigacion en cuantizacion de diffusion transformers: el checkpoint sirve como referencia reproducible del metodo MACaQ + Diff4Diff (W4A4 con correccion SVD de rango 16 en BF16) para comparar calidad frente al Wan2.2-TI2V-5B original.
- Desarrollo local en Apple Silicon: el runtime Basalt permite cargar el modelo en equipos Mac con MLX y generar video sin recalibrar la cuantizacion, util para pruebas de concepto en estaciones de trabajo personales.
- Integracion en pipelines automatizados de contenido: la API local compatible con OpenAI/Anthropic/MCP permite invocar la generacion de video desde orquestadores de agentes o herramientas internas que ya hablan esos protocolos.
- Evaluacion de despliegue en produccion con VRAM reducida: al ser un transformer cuantizado de 2,90 GB, permite estimar costes y latencias en entornos donde no cabe el modelo en BF16/FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en detalle; el transformer cuantizado ocupa 2,90 GB y el repositorio completo 2,9 GB, a lo que hay que sumar el encoder de texto, el VAE y el scheduler cargados desde Wan-AI/Wan2.2-TI2V-5B-Diffusers, cuyo consumo no se especifica.
- GPU recomendadas: no disponibles en la model card; no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no se indica explicitamente, pero el tamano del transformer cuantizado y la existencia de un runtime para Apple Silicon (Basalt, Swift 6.4 / MLX) apuntan a escenarios de hardware moderado; los requisitos exactos de VRAM no estan documentados.
- Opciones de despliegue: runtime de MACaQ para Diffusers (`python diffusers/cli.py run --checkpoint ...`), Basalt en Apple Silicon (`basalt models pull`, `basalt serve --model ... --rest` o `--mcp`), descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El ejemplo de uso configura 49 frames, 512x896, 30 pasos, guidance 5 y FPS 16, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 (este) | Diffusion transformer, texto-a-video | 2.741.607.616 | no disponible | safetensors, MACaQ W4A4, correccion SVD rango 16 BF16 | Apache 2.0 | Hugging Face, espejo Basalt |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (base) | Diffusion transformer, texto-a-video | no disponible en la informacion | no disponible | Diffusers | Apache 2.0 (heredada segun la model card) | Hugging Face |
| huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 | Diffusion transformer cuantizado | no disponible en la informacion | no disponible | MACaQ Diff4Diff W4A4 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio de `goodmai` es un espejo sin modificar del original `huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4`; posibles actualizaciones deben consultarse en el repositorio upstream.
- La generacion de video es estocastica: la model card recomienda usar un nombre de fichero de salida nuevo para cada generacion y controlar la semilla para reproducibilidad.
- No se publican evaluaciones cuantitativas de la degradacion introducida por la cuantizacion W4A4 frente al modelo base; no hay benchmarks ni metricas de calidad percibida.
- No se documentan sesgos, idiomas de los prompts ni cobertura multilingue.
- Riesgo de alucinacion visual: no se aportan datos sobre fidelidad al prompt, coherencia temporal o artefactos en videos generados.
- Restricciones de licencia: Apache 2.0, pero cada repositorio de modelo lleva su propia licencia segun la nota de Basalt; es necesario revisar la licencia efectiva en el entorno de despliegue.
- El checkpoint solo incluye el transformer cuantizado: sin el modelo base Wan-AI/Wan2.2-TI2V-5B-Diffusers no es funcional por si solo (encoder de texto, tokenizer, VAE y scheduler se cargan desde el base).
- El despliegue via Basalt esta vinculado a Apple Silicon (Swift 6.4 / MLX); en CUDA u otras plataformas habria que usar el runtime de MACaQ para Diffusers, cuyos requisitos no se detallan.

## Enlaces

- Repositorio del modelo: https://huggingface.co/goodmai/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4
- Repositorio original (upstream): https://huggingface.co/huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
- Repositorio MACaQ (GitHub): https://github.com/huawei-csl/MACaQ
- Guia Wan con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#wan-with-diff4diff
- Proyecto Wan2.2: https://github.com/Wan-Video/Wan2.2
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Basalt en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Basalt 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
