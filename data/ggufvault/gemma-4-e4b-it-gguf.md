# ggufvault/gemma-4-E4B-it-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-GGUF` es una colección de ficheros GGUF cuantizados (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo multimodal `google/gemma-4-E4B-it`, generada por la comunidad ggufvault con llama.cpp. El modelo base es la variante E4B de la familia Gemma 4 de Google, con pipeline `image-text-to-text` y aproximadamente 8.000 millones de parámetros según la model card (7.518.069.290 parámetros en los metadatos del Hub).

Su relevancia es práctica: permite ejecutar un modelo instructivo multimodal (texto e imagen) en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, algo que el formato original de Transformers no facilita en equipos de consumo. Incluye además el fichero `mmproj` necesario para el proyector de visión y una plantilla de chat Jinja del formato Gemma 4 compatible con tool calling.

La licencia declarada es Apache 2.0 y la actualización más reciente del repositorio es del 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal con proyector de visión, según la model card) |
| Parametros totales | ~8,00 B en la model card; 7.518.069.290 en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edición estática K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para visión; repositorio de 27,8 GB con todas las variantes |
| Pipeline | image-text-to-text (any-to-any en las etiquetas) |
| Plantilla de chat | Formato Gemma 4 Turn Format (18.566 caracteres, lista para `--jinja`) |
| Tokens de parada | `<turn|>`, `<eos>` |
| Muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Herramientas de ejecución | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

La model card indica la arquitectura `Gemma4ForConditionalGeneration` y describe el modelo como multimodal (visión + texto), con etiquetas `any-to-any`, `vision` y `mmproj`. Se trata, por tanto, de un transformer condicional con un proyector multimodal separado (mmproj) que se carga junto al modelo de lenguaje en llama.cpp para procesar imágenes. No se detalla en la información disponible el número de capas, dimensión del modelo, tipo de atención ni si emplea alguna innovación concreta como atención lineal o decodificación especulativa.

El trabajo de ggufvault es exclusivamente de cuantización: los pesos proceden de `google/gemma-4-E4B-it`, cuyo entrenamiento, composición del dataset, número de tokens y proceso de alineación (RLHF/DPO) no se documentan en este repositorio. Sí se describe el corpus de calibración usado para las cuantizaciones: `bartowski_v6` (mezcla híbrida de chat, herramientas, código y razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (≈20.480 tokens de calibración). La plantilla Jinja embebida es la canónica de Google Gemma 4 (publicada el 2026-07-09 según la model card), con correcciones para bucles de tool calling, cierre de turnos y orden de contenido think.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Gemma 4.
- Entrada de imagen combinada con texto (pipeline `image-text-to-text`), gracias al fichero `mmproj`.
- Soporte de tool calling y function calling mediante la plantilla Jinja embebida, diseñada explícitamente para bucles de llamadas a herramientas.
- Modo de razonamiento con contenido think integrado en la plantilla (ordenación del contenido de pensamiento versionada en la plantilla).
- Capacidades multilingües: no disponibles en los metadatos del repositorio.
- Compatibilidad de extremos: etiqueta `endpoints_compatible` y formato GGUF estándar para servidores compatibles con llama.cpp.
- Tamaño apto para ejecución local en equipos con GPU de consumo o CPU, en las cuantizaciones Q4_K_M a Q8_0.

## Casos de uso

- Asistente local de visión: extraer descripciones, resúmenes o texto de capturas y fotografías en un escritorio sin conexión, cargando el GGUF Q4_K_M junto al `mmproj` en llama.cpp u Ollama.
- Agente de escritorio con herramientas: usar la plantilla Jinja con `--jinja` para que el modelo emita llamadas a funciones (calendario, sistema de ficheros, APIs) dentro de LM Studio o Open WebUI.
- Atención al cliente autoalojada: desplegar el Q8_0 en un servidor interno con formato Gemma 4 Turn Format para conversaciones multi-turno sin enviar datos a terceros.
- Generación de código asistida en el IDE: conectar el GGUF Q5_K_M o Q6_K como backend local de autocompletado y refactorización mediante extensiones compatibles con llama.cpp, aprovechando la calibración con datos de código (Python Code Instructions).
- Razonamiento matemático de apoyo: resolver problemas de aritmética y algebra con el modo de razonamiento, útil como verificación local de soluciones en pipelines educativos.
- Análisis de documentos escaneados en flujo batch: procesar lotes de imágenes con un script llama.cpp y un `mmproj` fijo, extrayendo resúmenes estructurados sin infraestructura cloud.
- Prototipado de agentes multi-paso: construir agentes ReAct sobre el endpoint compatible de llama.cpp u Open WebUI, validando el comportamiento del modelo antes de migrar a una inferencia en mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye etiquetas `eval-results`, pero la model card no presenta tablas con métricas (MMLU, HumanEval, GSM8K, etc.), por lo que no se ofrecen cifras.

## Requisitos de hardware

- VRAM estimada: con ~8.000 millones de parámetros, orientativamente 4,5–5,5 GB para Q4_K_M, 5,5–6,5 GB para Q5_K_M, 6,5–7,5 GB para Q6_K y 8,5–9 GB para Q8_0. Cálculos estimados a partir del tamaño del modelo; la model card no publica cifras exactas.
- GPU recomendadas: RTX 4090/4080 o superior para Q8_0 con margen de contexto amplio; RTX 3060 12 GB, RTX 4060 Ti 16 GB o portátiles con 8 GB+ para Q4_K_M y Q5_K_M. A100/H100 solo necesarias para servidores con muchas sesiones concurrentes.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_M y Q5_K_M con tarjetas de 8 GB o más; Q6_K requiere 8 GB justos; Q8_0 necesita ~10 GB.
- Opciones de despliegue: llama.cpp (binarios `llama-cli`/`llama-server`), Ollama, LM Studio, Jan, Open WebUI, Bartowski/llama.cpp-compatible.
- Latencia y throughput: no disponibles; dependen fuertemente de la cuantización y del hardware. La card solo documenta la configuración de muestreo por defecto para generación determinista y reproducible (temperature=1.0, top_p=0.95, top_k=64).

## Comparativa con modelos similares

No hay datos de rendimiento en la información disponible que permitan comparar objetivamente con otros modelos. Se indican los parámetros estructurales conocidos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-GGUF | ~8 B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it | ~8 B | no disponible | (según model card base: Apache 2.0 en este derivado) | Transformers en Hugging Face |
| ggufvault/gemma-4-E4B-it-i1-GGUF | ~8 B | no disponible | Apache 2.0 | GGUF iQuant en Hugging Face |

Otras alternativas de la misma categoría (modelos multimodales de ~8 B en GGUF) no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el corpus de entrenamiento ni los idiomas soportados, por lo que el comportamiento multilingüe y los sesgos deben evaluarse empíricamente antes de poner el modelo en producción.
- Riesgo de alucinación propio de modelos de ~8 B: desconfiar de respuestas factuales largas y verificar llamadas a herramientas antes de ejecutarlas.
- No se declara la ventana de contexto máxima, así que conviene probar límites reales con la cuantización elegida (los GGUF reducen el contexto efectivo si la memoria es escasa).
- La cuantización Q4_K_M introduce pérdida mensurable de calidad frente a Q8_0; para casos sensibles se recomienda Q6_K o Q8_0.
- El proyector `mmproj` es obligatorio para tareas de visión; sin él, el modelo solo procesa texto.
- La licencia Apache 2.0 es permisiva para uso comercial, pero al tratarse de un derivado conviene revisar también la licencia y condiciones del modelo base `google/gemma-4-E4B-it`.
- El repositorio agrupa todas las variantes en 27,8 GB; descargar solo los ficheros necesarios para evitar consumo innecesario de disco.
- La plantilla Jinja embebida depende de `--jinja`; con runners que no la apliquen correctamente, los bucles de tool calling pueden degradarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B
- Variantes iQuant: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
