# ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF es una cuantizacion GGUF del modelo multimodal Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicada por el usuario ggufvault. El modelo base lo desarrolla inclusionAI a partir de Qwen/Qwen3.5-9B, y combina 16 mezclas de dominios (merge) para reforzar capacidades generales, verticales y multimodales. Esta publicacion concreta es una reedicion cuantizada con el perfil "i1" de ggufvault, que aplica una cuantizacion iMatrix (IQ4_XS) con proteccion tensorial y un proyector multimodal (mmproj) generado con llama.cpp.

El problema que resuelve es el despliegue local de un modelo de vision-lenguaje de ~9.650 millones de parametros en maquinas con recursos limitados: el repositorio pesa 6,2 GB y las etiquetas del Hub indican 9.197.093.888 parametros de peso. Su relevancia actual es que llega apenas dos dias despues de crearse (27 de diciembre de 2026) con 576 descargas, y permite ejecutar tareas de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal sobre Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

La arquitectura es Qwen3_5ForConditionalGeneration (multimodal, vision-lenguaje), con plantilla de chat ChatML compatible con modo de razonamiento ("thinking") y soporte de tool calling. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-lenguaje, emparentada con Qwen/Qwen3.5-9B) |
| Parametros totales | 9,65 B (metadatos del Hub: 9.197.093.888) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (perfil i1); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se ofrecen en un repositorio aparte |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyector multimodal mmproj; el modelo base esta en safetensors/transformers |
| Tamano del repositorio | 6,2 GB |
| Pipeline (Hub) | image-text-to-text |
| Libreria | transformers (etiquetado), ejecucion con llama.cpp / Ollama / LM Studio / Jan / Open WebUI |
| Plantilla de chat | ChatML (Qwen / thinking-ready), Jinja2 incrustada, --jinja, 7.756 caracteres |
| Tokens de parada | <|im_end|>, <|im_start|> |
| Corpus de calibracion | vlm_multimodal (VLM OCR/GUI/Chart Probes + Bartowski v5 + teknium/OpenHermes-2.5) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de aproximadamente 9.650 millones de parametros que procesa texto e imagenes (pipeline image-text-to-text). El modelo base es inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, un merge de 16 dominios sobre Qwen/Qwen3.5-9B; los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La aportacion de esta publicacion es la cuantizacion: se ha usado llama.cpp para generar pesos GGUF IQ4_XS con un metodo de iMatrix ponderado y un perfil de cuantizacion "tensor-protected" (vlm_mmproj_sota), calibrado con el corpus vlm_multimodal. Ese corpus mezcla sondas de OCR, interfaces graficas y graficos con Bartowski v5 y OpenHermes-2.5, con el objetivo declarado de preservar capacidades de OCR con layout, analisis de graficos, grounding de coordenadas y dialogo multimodal. Ademas se incluye el proyector mmproj necesario para la vision y una plantilla Jinja2 completa que gestiona conteo de imagenes y videos.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes: pipeline image-text-to-text, OCR con layout, analisis de graficos, grounding de coordenadas y datos GUI.
- Modo de razonamiento ("thinking") integrado en la plantilla Qwen (etiquetas think), con su uso documentado a 16K de contexto en las cifras del modelo base.
- Tool calling / function calling con formato <tool_call> y bloque <tools> en el mensaje de sistema.
- Capacidades matematicas y de codigo mejoradas por el merge: MATH-500 sube de 51,20 a 81,00 y LiveCodeBench de 26,86 a 38,29 frente al modelo base.
- Multilingue con enfasis en ingles, chino y otras lenguas (FLORES-200 de 60,55 a 62,13).
- Soporte de entrada con multiples imagenes y videos en la plantilla Jinja2 (se exige que el mensaje de sistema no contenga imagenes).

## Casos de uso

- Digitalizacion de documentos con OCR estructurado: usar el modelo con su proyector mmproj para extraer texto y layout de facturas o formularios; el corpus de calibracion incluye sondas de OCR y layout y el benchmark olmOCR-Bench del base sube de 49,62 a 50,40.
- Analisis de graficos y dashboards: subir capturas de graficos para obtener resumenes y valores; el calibrador esta orientado a chart probes y el base mejora en HR-Bench-4K (72,62 a 78,63).
- Automatizacion de interfaces GUI: grounding de coordenadas y deteccion de elementos en capturas para agentes de escritorio o movil; ScreenSpot-Pro pasa de 41,75 a 46,87 y ScreenSpot-Zoom (ZoomBench) de 48,70 a 51,66.
- Asistente multimodal local en estaciones de trabajo sin GPU de datacenter: al ser GGUF IQ4_XS de 6,2 GB, puede ejecutarse con llama.cpp u Ollama en un portatil o un PC con GPU de consumo, sirviendo de chatbot que interpreta imagenes y mantiene conversaciones con tool calling.
- Razonamiento matematico y de codigo en pipelines de agentes: el modo thinking y el soporte de function calling permiten resolucion de problemas (MATH-500 81,00) e integracion con herramientas y scripts dentro de flujos llama.cpp/Ollama.
- Evaluacion academica y vertical en medicina o comercio electronico en chino: el modelo base reporta mejoras en PathVQA (36,90 a 37,30) y Chinese-EcomQA (74,57 a 77,46), util para demostraciones y anotacion asistida.
- Documentacion multilingue y traduccion asistida: con FLORES-200 en 62,13 y soporte en/zh, sirve para describir imagenes o traducir contenidos en flujos de moderacion o soporte.

## Benchmarks y rendimiento

Las cifras provienen del modelo base inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 y son de referencia previa a la cuantizacion IQ4_XS; no hay benchmarks propios de la version GGUF en la informacion disponible.

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,53 | +3,00 |
| MMMU | 57,78 | 60,33 | +2,55 |
| BBH | 52,44 | 53,78 | +1,34 |
| MMBench-EN | 89,90 | 90,60 | +0,70 |
| C-Eval | 77,27 | 77,86 | +0,59 |
| Media comun de 5 benchmarks | 68,98 | 70,62 | +1,64 |
| GSM8K | 69,75 | 95,38 | +25,63 |
| MMLU | 67,23 | 84,63 | +17,40 |
| AfriMMLU | 41,80 | 50,00 | +8,20 |
| FLORES-200 | 60,55 | 62,13 | +1,58 |
| Jev-Decisions | 55,40 | 66,50 | +11,10 |
| HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| ZoomBench | 48,70 | 51,66 | +2,96 |
| olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| EmbSpatial | 70,40 | 81,60 | +11,20 |
| Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| PathVQA | 36,90 | 37,30 | +0,40 |
| MATH-500 | 51,20 | 81,00 | +29,80 |
| LiveCodeBench | 26,86 | 38,29 | +11,43 |
| Media de 14 benchmarks especializados | 54,81 | 64,42 | +9,61 |

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 6,2 GB, por lo que la inferencia con IQ4_XS requiere aproximadamente entre 6 y 8 GB de memoria, mas la cache KV y el proyector mmproj para imagenes.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (por ejemplo RTX 3060/4060 de 8 GB, RTX 4070, RTX 4090) ejecutando el perfil IQ4_XS; con 6 GB puede requerir offload parcial a CPU.
- GPU recomendadas: RTX 4090 o A100/H100 no son necesarias para el perfil cuantizado; son utiles si se quiere el modelo base en precision completa o mayor contexto.
- Opciones de despliegue: llama.cpp (via mmproj), Ollama, LM Studio, Jan y Open WebUI, tal como indica la model card; el uso de --jinja es necesario para aplicar la plantilla con imagenes y herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/vision | Notas |
|---|---:|---|---|---|---|
| Este modelo (IQ4_XS) | 9,65 B (metadatos Hub 9,197 B) | no disponible | apache-2.0 | GGUF IQ4_XS + mmproj | Cuantizacion de ggufvault del merge de inclusionAI |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (base) | 9,65 B | no disponible | apache-2.0 | safetensors/transformers | Mismo modelo sin cuantizar; referencia de benchmarks |
| Qwen/Qwen3.5-9B | 9 B (nominal) | no disponible | no disponible en la informacion | safetensors | Linaje upstream del merge |
| Variante K-quants de ggufvault (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 9,65 B | no disponible | apache-2.0 | GGUF | Mismo modelo, cuantizacion estandar en otro repo |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un merge de 16 dominios conviene auditar sesgos propios del modelo base.
- Riesgo de alucinacion: presente como en cualquier VLM de ~9 B; los benchmarks de OCR y grounding son modestos (olmOCR-Bench 50,40, ScreenSpot-Pro 46,87) y conviene validar salidas en produccion.
- Contexto e idioma: no se publica la longitud de contexto del modelo final; las figuras de thinking se refieren a 16K. Los idiomas declarados son ingles, chino y multilingue; no hay evidencia declarada de rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base de inclusionAI y los componentes heredados deberian revisarse antes de uso comercial.
- Caveats de produccion: las cifras de benchmarks son del modelo base pre-cuantizacion, no de los pesos IQ4_XS; la cuantizacion IQ4_XS puede degradar tareas de vision finas. Es necesario usar mmproj y una version de llama.cpp con soporte de Qwen3_5ForConditionalGeneration; el mensaje de sistema no puede contener imagenes. El repositorio tiene 576 descargas y 0 likes, y se creo el 27 de diciembre de 2026, por lo que carece de aval comunitario.
- No disponible: parametros activos (no se indica arquitectura MoE).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante K-quants: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
