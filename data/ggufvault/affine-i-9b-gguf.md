# ggufvault/Affine-I-9B-GGUF

## Resumen

Affine-I-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Affine-I-9B, publicado por el usuario ggufvault a partir del modelo base affine-sn120/Affine-I-9B. El modelo base traza su linaje al checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo derivado de la familia Qwen3.5 con capacidad de vision y entrada image-text-to-text. El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo cuenta con 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration, con soporte de plantilla ChatML preparada para etiquetas think. Su relevancia actual radica en que permite ejecutar un modelo multimodal de casi 9.000 millones de parametros en hardware de consumo, manteniendo capacidades de codigo, agentes y tool calling, con licencia MIT. Se publico el 20 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026, acumulando 2.050 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9.41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible (etiquetado como long-context, sin cifra concreta) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo ggufvault/Affine-I-9B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj |
| Tamano del repositorio | 22.0 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con --jinja |
| Tokens de parada | &lt;|im_end|&gt;, &lt;|im_start|&gt; |
| Sampling por defecto | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). La model card incluye la plantilla Jinja2 completa con tokens especiales de vision (&lt;|vision_start|&gt;, &lt;|image_pad|&gt;, &lt;|vision_end|&gt;) y de video, ademas de tokens de audio (&lt;|mimo_audio_start|&gt;, &lt;|audio_pad|&gt;, &lt;|mimo_audio_end|&gt;) heredados del linaje MiMo. El modelo usa plantilla ChatML preparada para etiquetas think, lo que indica soporte de modo de razonamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

El proceso de cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Se trata de una mezcla estratificada multidominio que combina conversacion multi-turno, function/tool calling, matematicas con cadena de pensamiento y fragmentos de codigo, lo que busca preservar la precision de las cuantizaciones en esos dominios.

## Capacidades

- Generacion de texto conversacional y razonamiento, con plantilla ChatML preparada para etiquetas think.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector mmproj incluido en el repositorio.
- Soporte de tool calling / function calling, con formato &lt;tools&gt;...&lt;/tools&gt; en el prompt y salida en &lt;tool_call&gt;{"name": "...", "arguments": {...}}&lt;/tool_call&gt;.
- Capacidades de agente y razonamiento multi-paso, segun las etiquetas agent y los benchmarks de tareas de automatizacion (AutomationBench, Terminal Bench, Toolathlon, JobBench).
- Generacion de codigo, con evaluaciones de SWE Verified y SWE Pro en el modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tokens de audio y video definidos en la plantilla, aunque no se confirma si estan activos en este checkpoint.
- Uso con contexto largo (etiqueta long-context, sin cifra concreta).
- Compatible con endpoints y runtimes de llama.cpp: Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente de codigo local: el modelo puede generar y revisar codigo en un entorno de desarrollo sin conexion, cuantizado en Q6_K o Q5_K_M en una GPU de consumo; el linaje MiMo-V2.6 y los benchmarks SWE Verified (61.1 en el modelo base) lo orientan a tareas de ingenieria de software.
- Agente de terminal y automatizacion: con soporte de tool calling y el benchmark Terminal Bench 2.1 (37.1 en el modelo base), puede ejecutar tareas de shell, gestion de ficheros y pipelines automatizados llamando a funciones externas mediante el formato &lt;tool_call&gt;.
- Analisis de imagenes en local: el pipeline image-text-to-text y el fichero mmproj permiten describir capturas, extraer datos de documentos escaneados o interpretar graficos grabados en disco sin depender de APIs.
- Atencion al cliente en multi-turno: la plantilla ChatML con soporte de herramientas permite gestionar conversaciones con llamadas a funciones (consultas de estado, busqueda en bases de conocimiento) ejecutadas localmente.
- Razonamiento matematico y resolucion de problemas con cadena de pensamiento: la calibracion incluye gsm8k y la plantilla es thinking-ready, apto para generar pasos intermedios antes de la respuesta final.
- Copiloto de escritorio con privacidad de datos: al ejecutarse en Ollama, LM Studio o Open WebUI, el procesamiento de documentos internos, imagenes y datos sensibles se hace en el equipo del usuario sin enviar nada a la nube.
- Evaluacion y fine-tuning experimental: con licencia MIT y pesos GGUF de diferentes precisiones, sirve para prototipar cuantizaciones o comparar calidad entre Q4_K_M y Q8_0 en un flujo de trabajo de investigacion.

## Benchmarks y rendimiento

Los datos siguientes son figuras de referencia del modelo base antes de la cuantizacion, copiadas de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
| --- | --- | --- | ---: | ---: |
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini) | avg@3 | 19.5 | 51.6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini) | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61.7 | 64.0 |

No se han publicado en la informacion disponible resultados de benchmarks de las cuantizaciones GGUF concretas (Q4_K_M, Q5_K_M, Q6_K, Q8_0) frente al modelo base en fp16/bf16.

## Requisitos de hardware

- VRAM estimada: un modelo de 9.41B en bf16 requiere aproximadamente 19 GB; en Q8_0 unos 10 GB; en Q6_K unos 7,5 GB; en Q5_K_M unos 6,5 GB; en Q4_K_M unos 5,5 GB (estimaciones teoricas a partir del numero de parametros, sin datos oficiales del repositorio).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con margen amplio de contexto; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q8_0 y Q6_K con contextos largos; RTX 4080 (16 GB) o similar para Q6_K y Q5_K_M; GPUs de 8-10 GB para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M y Q5_K_M; con 12-16 GB se puede usar Q6_K; con 24 GB, Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio incluye proyector mmproj para multimodal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affine-I-9B-GGUF (este) | 9.41B | no disponible (etiqueta long-context) | Figuras heredadas de MiMo-V2.6-Distill-Qwen-9B (SWE Verified 61.1, Terminal Bench 37.1) | MIT | Hugging Face, GGUF en Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen3.5-9B | 9B (aprox.) | no disponible | SWE Verified 60.0, Terminal Bench 27.0 segun tabla de referencia | no disponible | no disponible |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aprox.) | no disponible | SWE Verified 61.1, AutomationBench 30.3, MiMo General 62.2 | no disponible | Hugging Face (checkpoint original) |
| ggufvault/Affine-I-9B-i1-GGUF | 9.41B | no disponible | Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M), sin benchmarks publicados | MIT | Hugging Face |

No se dispone de datos sobre modelos comparables adicionales de la misma categoria (9B multimodales) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad publicadas para este checkpoint cuantizado.
- La cuantizacion puede degradar la precision en tareas sensibles (razonamiento matematico, codigo en contextos largos); se recomienda validar con Q5_K_M o superior antes de producir.
- No se especifican los idiomas soportados ni la calidad en castellano; no hay datos disponibles.
- La longitud de contexto real no se detalla en la ficha del repositorio; la etiqueta long-context es declarativa.
- Los tokens de audio y video aparecen en la plantilla Jinja2, pero no se confirma que el proyector mmproj incluya el componente de audio o video.
- La licencia MIT del repositorio de cuantizacion no garantiza por si sola los terminos del modelo base; conviene revisar la licencia de affine-sn120/Affine-I-9B y de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B antes de uso comercial.
- Los benchmarks mostrados corresponden al modelo base pre-cuantizacion; no hay mediciones de las versiones GGUF.
- El modelo se publico hace pocos dias (20 de diciembre de 2026) y el mantenimiento del repositorio es reciente; faltan datos de estabilidad en produccion.
- Se recomienda usar la plantilla ChatML con --jinja y los tokens de parada indicados; un formato incorrecto puede producir salidas malformadas en tool calling.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Cuantizaciones iMatrix (IQ): https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
