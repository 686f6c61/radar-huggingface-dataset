# mradermacher/Max-1-phantasma-v3-GGUF

## Resumen

Max-1-phantasma-v3 es un modelo de lenguaje conversacional afinado para escritura con estilo "humano", desarrollado por MaximusAILabs y distribuido en formato GGUF por el usuario mradermacher. El modelo base pertenece a la familia LFM3 (etiqueta `lfm3` en la model card), lo que sugiere una arquitectura derivada de los modelos Liquid Foundation Models de tercera generación, con aproximadamente 1.730 millones de parametros totales segun los metadatos del Hub.

La ficha que nos ocupa corresponde exclusivamente a la version cuantizada en GGUF para inferencia local, generada con herramientas de cuantizacion estandar (tipos Q2_K a Q8_0, IQ4_XS y f16). El modelo esta orientado a generacion de texto conversacional en ingles, con enfasis declarado en escritura natural y human-like, y se publica bajo licencia LFM 1.0 (licencia "other" en el Hub).

Su relevancia practica radica en que ofrece una alternativa ligera (1,7B parametros, archivos de 0,9 a 3,6 GB) ejecutable en GPU de consumo y CPU, con cuantizaciones optimizadas para distintos presupuestos de memoria, lo que facilita el despliegue en entornos de escritorio y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `lfm3` sugiere familia LFM3; detalles de capas no publicados) |
| Parametros totales | 1.728.801.600 (~1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (version i1/imatrix en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (repo cuantizado); base original en transformers/safetensors segun libreria declarada |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base MaximusAILabs/Max-1-phantasma-v3 en la informacion proporcionada. La etiqueta `lfm3` en la model card apunta a la familia LFM3 (Liquid Foundation Models, tercera generacion), pero no se confirman detalles como tipo de capas, mecanismo de atencion, dimensiones o configuracion del transformer. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Lo unico documentado en esta ficha es el proceso de cuantizacion realizado por mradermacher: cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre el modelo base, con una bateria de 12 variantes GGUF. Existe ademas un repositorio separado con cuantizaciones ponderadas/imatrix (i1) para quienes priorizan calidad sobre tamano. No se reportan innovaciones tecnicas especificas del modelo original en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con orientacion declarada a escritura natural y human-like (tags `writing`, `human-like`, `conversational`).
- Conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como API.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de escritura creativa en local: el modelo puede generar relatos, dialogos y textos con estilo natural en ingles, ejecutandose en una GPU de consumo con cuantizaciones Q4_K_M (1,2 GB) o Q5_K_M (1,4 GB), lo que permite iterar sin coste de API.
- Chatbot conversacional de escritorio: con 1,73B parametros y cuantizacion Q4_K_S, cabe en portatiles con 4-8 GB de VRAM o incluso en CPU, adecuado para asistentes personales offline.
- Prototipado rapido de aplicaciones de escritura: integrable via llama.cpp u Ollama para validar prompts y flujos conversacionales antes de migrar a modelos mayores.
- Generacion de contenido en ingles para blogs o redes: su enfasis en estilo human-like lo hace util para borradores que luego se editan manualmente.
- Despliegue en edge o entornos sin conexion: el archivo Q2_K (0,9 GB) permite ejecucion en dispositivos con recursos muy limitados, aunque con perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en perplejidad y calidad de generacion para este modelo concreto.
- Fine-tuning ligero o adaptacion de estilo: al ser un modelo de 1,7B, es viable aplicar LoRA en una unica GPU de 16-24 GB para especializarlo en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): ~0,9 GB (Q2_K), ~1,2 GB (Q4_K_M), ~1,5 GB (Q6_K), ~1,9 GB (Q8_0), ~3,6 GB (f16). Anadir aproximadamente 0,5-2 GB adicionales segun longitud de contexto y backend.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4-Q5; RTX 3060, RTX 4060, RTX 4090 o superiores sobran para este tamano. Tambien viable en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; incluso en iGPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-cpp-python, llama-server). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano (1,7B) y cuantizacion Q4, se espera alta velocidad en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Max-1-phantasma-v3 (este) | ~1,73B | no disponible | lfm1.0 | GGUF (12 cuants) | Escritura human-like, solo ingles |
| Modelos LFM2/LFM3 base (Liquid AI) | variable (350M-1,2B en LFM2) | no disponible | licencia Liquid | safetensors/GGUF | Familia de referencia; no se confirman equivalencias exactas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | safetensors/GGUF | Multilingue, mas permisivo en licencia |
| Llama-3.2-1B-Instruct | 1,24B | 128K | Llama 3.2 Community | safetensors/GGUF | Contexto amplio, tool calling |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada; la comparativa con LFM2/LFM3 es aproximada porque no se confirma la arquitectura exacta del modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para aplicaciones en castellano u otros idiomas.
- Licencia LFM 1.0: es una licencia "other" con posibles restricciones para uso comercial; es imprescindible revisar los terminos antes de desplegar en produccion.
- No hay datos publicados de benchmarks, contexto maximo ni calidad tras cuantizacion; el rendimiento real debe validarse empiricamente.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- Riesgo de alucinacion inherente a modelos de 1,7B; no se recomienda para tareas que exijan precision factual sin verificacion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su soporte.
- El modelo esta afinado para estilo "human-like", lo que puede introducir sesgos estilisticos o de tono no deseados en contextos tecnicos.
- La fecha de creacion del repo (2026-12-12) y la ausencia de likes/downloads moderados (2263 descargas, 0 likes) indican un modelo poco contrastado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Max-1-phantasma-v3-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v3
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Max-1-phantasma-v3-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Max-1-phantasma-v3-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa responsable de la cuantizacion: https://www.nethype.de/
