# mradermacher/IteraCoder-27B-Adaptive-GGUF

## Resumen

IteraCoder-27B-Adaptive-GGUF es la distribucion en formato GGUF del modelo IteraCoder-27B-Adaptive, un modelo de 27.000 millones de parametros desarrollado por IteraCompute y cuantizado por mradermacher para su uso en entornos de inferencia local. El modelo esta orientado a tareas de programacion, agentes SWE (software engineering), uso de herramientas y function calling, con un modo de razonamiento adaptativo que ajusta el esfuerzo de computo segun la complejidad de la tarea.

La model card indica que el modelo se construye sobre una arquitectura de la familia Qwen 3.5 (etiquetas `qwen3.5` y `qwen3_5`), con capacidades multimodales y soporte de MTP (multi-token prediction), y que ha sido ajustado mediante SFT y ORPO sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, con tecnicas de LoRA. Los idiomas declarados son ingles y chino, y la licencia es Apache 2.0.

La relevancia de esta ficha radica en que ofrece cuantizaciones estaticas listas para usar en llama.cpp y derivados (Ollama, LM Studio, etc.), cubriendo desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB), lo que permite desplegar un modelo de 27B en GPUs de consumo con cuantizaciones agresivas o en GPUs profesionales con cuantizaciones de mayor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (segun etiquetas de la model card), con soporte multimodal y MTP |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como IteraCompute/IteraCoder-27B-Adaptive y lo etiqueta con `qwen3.5`, `qwen3_5`, `multimodal` y `mtp`, lo que sugiere una arquitectura transformer de la familia Qwen 3.5 con soporte de entrada multimodal (proyeccion mmproj incluida en los GGUF) y multi-token prediction. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion lineal ni configuracion exacta del MoE o denso.

El entrenamiento se realizo sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, combinando Supervised Fine-Tuning (SFT) con ORPO (Odds Ratio Preference Optimization) y tecnicas de LoRA. Las etiquetas `coding`, `swe-agent`, `tool-use`, `function-calling` y `adaptive-reasoning` indican que el ajuste se centro en tareas de programacion, agentes de software y razonamiento adaptativo, aunque no se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de codigo y asistencia en tareas de programacion (etiqueta `coding`).
- Agentes de software engineering (etiqueta `swe-agent`), orientados a resolucion de issues y tareas multi-paso.
- Tool calling y function calling (etiquetas `tool-use`, `function-calling`).
- Razonamiento adaptativo (etiqueta `adaptive-reasoning`): el modelo ajusta el esfuerzo de razonamiento segun la complejidad de la tarea.
- Capacidades multimodales: los GGUF incluyen ficheros `mmproj` (proyeccion multimodal) para entrada de imagenes.
- Multi-token prediction (etiqueta `mtp`).
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Conversacional (etiqueta `conversational`).

## Casos de uso

- Agente de resolucion de issues en repositorios: el modelo puede recibir un issue de GitHub, explorar el codigo con tool calling y proponer un parche, gracias a su entrenamiento especifico en tareas `swe-agent` y su soporte de function calling.
- Asistente de programacion integrado en IDE: con cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,8 GB) puede ejecutarse en una GPU de 24 GB para autocompletado, generacion de tests y refactorizacion con baja latencia.
- Automatizacion de pipelines de CI/CD: el modelo puede invocar herramientas (ejecutar tests, leer logs, consultar APIs) mediante function calling para diagnosticar fallos y proponer correcciones.
- Analisis multimodal de capturas y diagramas: gracias a los ficheros mmproj, puede procesar imagenes (capturas de pantalla de errores, diagramas de arquitectura) junto con texto para asistir en depuracion.
- Razonamiento adaptativo en tareas de distinta complejidad: en tareas simples responde con poco computo; en tareas complejas activa cadenas de razonamiento mas largas, lo que reduce coste en produccion.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q3_K_M (13,8 GB) o IQ4_XS (15,8 GB) puede ejecutarse en GPUs de consumo de 16-24 GB mediante llama.cpp u Ollama para desarrollo offline.
- Generacion de codigo en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable localmente, es adecuado para entornos donde el codigo no puede salir de la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion del GGUF):
  - Q2_K: ~11,4 GB de pesos, ~13-14 GB de VRAM con overhead.
  - Q3_K_M: ~13,8 GB de pesos, ~15-16 GB de VRAM.
  - IQ4_XS: ~15,8 GB de pesos, ~17-18 GB de VRAM.
  - Q4_K_M: ~17,1 GB de pesos, ~19-20 GB de VRAM.
  - Q5_K_M: ~19,8 GB de pesos, ~22-23 GB de VRAM.
  - Q6_K: ~22,6 GB de pesos, ~25 GB de VRAM.
  - Q8_0: ~29,2 GB de pesos, ~32 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q6_K/Q8_0; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers y vLLM/TGI (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive-GGUF | 27B | no disponible | Apache 2.0 | GGUF | Enfoque en coding, SWE-agent, tool calling y razonamiento adaptativo; multimodal |
| Qwen 2.5 Coder 32B | 32B | 128K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo de codigo de referencia de la familia Qwen; sin modo adaptativo declarado |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K (segun documentacion publica) | Licencia propia de DeepSeek | safetensors, GGUF | MoE mas ligero en activos; licencia no Apache |
| Codestral 22B | 22B | 32K (segun documentacion publica) | Licencia no comercial Mistral | safetensors | Buen rendimiento en codigo pero licencia restrictiva para uso comercial |

Nota: los datos de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos similares no puede verificarse con datos.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas sin verificar la configuracion del modelo base.
- El recuento de parametros (27B) proviene del nombre del modelo y no ha sido verificado; no inferir VRAM exacta a partir de el.
- Las cuantizaciones Q2_K y Q3_K_S implican perdida notable de calidad; para produccion se recomienda Q4_K_M o superior.
- El modelo es una cuantizacion de terceros (mradermacher); la calidad final depende del proceso de cuantizacion y del modelo base.
- Aunque la licencia es Apache 2.0, el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales que deben revisarse antes de uso comercial.
- Riesgo de alucinacion en generacion de codigo y llamadas a herramientas: validar siempre las salidas en pipelines automatizados.
- El soporte multimodal depende de cargar correctamente los ficheros mmproj junto con el GGUF principal.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/IteraCoder-27B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/IteraCoder-27B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#IteraCoder-27B-Adaptive-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
