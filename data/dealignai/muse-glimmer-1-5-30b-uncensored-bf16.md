# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-BF16 es un modelo multimodal de tipo imagen-texto-a-texto publicado por dealignai el 19 de diciembre de 2026, derivado por ajuste fino de pesos del checkpoint meta-models/Muse-Glimmer-1.5-30B. Se trata de un transformer denso de 29,6B parametros con una torre de vision integrada, distribuido en precision nativa BF16 a traves de 12 shards de safetensors (59,6 GB en el repositorio). Su propuesta diferencial es una version "sin censura" obtenida a nivel de pesos, sin LoRA ni tecnicas de prompt, que conserva intactos el tokenizer, la plantilla de chat, el config y el encoder vision-lenguaje del modelo base.

El modelo incorpora modos de razonamiento configurables (off, low, medium, high, xhigh), soporte nativo de tool calling y capacidad multilingue en nueve idiomas (ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes). Es relevante ahora porque ofrece una alternativa abierta y desplegable en local para cargas de trabajo multimodal con agentes, y porque su licencia comunitaria permite uso personal, investigacion y uso empresarial interno, aunque restringe la operacion de servicios de inferencia alojados para terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (backbone de texto denso de 29,6B + torre vision-lenguaje integrada) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; suite GGUF (BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS) y suite JANG para Apple Silicon (JANG_6M, JANG_4M, JANGH2) en repositorios separados |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (con Apache-2.0 upstream preservada) |
| Formato de pesos | safetensors (12 shards, BF16); GGUF y JANG en repositorios derivados |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MuseGlimmerForConditionalGeneration, un transformer denso de 29,6B parametros para el backbone de texto combinado con una torre de vision-lenguaje integrada que habilita el pipeline image-text-to-text. No es un modelo MoE: todos los parametros estan activos en cada pasada. El checkpoint se construye como ajuste fino directo sobre meta-models/Muse-Glimmer-1.5-30B, manteniendo la configuracion, el procesador, el tokenizer y el encoder multimodal del modelo original.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. La innovacion declarada por el autor es la eliminacion de restricciones a nivel de pesos (weight-level uncensored) sin recurrir a LoRA ni a trucos de prompt, lo que segun la documentacion preserva la funcionalidad del modelo base. El modelo expone cinco niveles de esfuerzo de razonamiento (off, low, medium, high, xhigh) seleccionables en la plantilla de chat mediante el parametro reasoning_effort.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (off, low, medium, high, xhigh).
- Comprension de imagenes y texto combinados (vision-lenguaje, pipeline image-text-to-text).
- Tool calling y function calling nativo.
- Soporte para flujos de agentes y razonamiento multi-paso.
- Multilingue en nueve idiomas: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Generacion de codigo (el ejemplo de la model card muestra la escritura de un ring buffer lock-free en C17).
- Modo conversacional con plantilla de chat integrada (chat_template.jinja).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto en conversaciones multi-turno, con soporte de nueve idiomas para atender usuarios internacionales.
- Generacion de codigo en produccion: su soporte nativo de tool calling permite integrarlo en pipelines de CI/CD para tareas como revision de codigo, generacion de tests o consulta de herramientas externas.
- Agentes autonomos con vision: el razonamiento multi-paso combinado con entrada de imagenes permite construir agentes que interpretan interfaces graficas, documentos escaneados o diagramas y ejecutan acciones mediante herramientas.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de planos, graficos o capturas para resumenes estructurados, aprovechando la torre de vision integrada.
- Asistentes de investigacion en local: al distribuirse en BF16 y con cuantizaciones GGUF y JANG, puede desplegarse en infraestructura propia para procesar material sensible sin enviar datos a servicios externos.
- Desarrollo de aplicaciones multilingues: la cobertura de nueve idiomas permite construir asistentes de traduccion, resumen o soporte sin modelos adicionales.
- Evaluacion de seguridad y red-teaming: el caracter "uncensored" del checkpoint lo hace util como objeto de estudio para investigar comportamientos sin restricciones en entornos controlados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB.
- Cuantizaciones GGUF (Q8_0, Q6_K, Q4_K_M, IQ4_XS) en el repositorio dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF permiten reducir el requisito de memoria hasta rangos compatibles con GPUs de consumo de 24 GB en las variantes mas agresivas.
- Suite JANG (JANG_6M, JANG_4M, JANGH2) orientada a Apple Silicon, con el modulo dflash2 incluido en JANGH2.
- GPUs recomendadas: A100 80GB, H100 80GB o multiples GPUs para BF16; RTX 4090 (24 GB) viable con cuantizacion Q4_K_M o IQ4_XS.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp mediante los GGUF, y endpoints compatibles segun el tag endpoints_compatible. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- El checkpoint se distribuye explicitamente como "uncensored": no se han aplicado filtros de seguridad a nivel de pesos, por lo que puede generar contenido inapropiado o danino sin restricciones; debe evaluarse antes de cualquier despliegue en produccion orientado al publico.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- Longitud de contexto no disponible, lo que impide dimensionar cargas de trabajo con ventanas largas.
- La licencia dealignai-community-v0.3 permite uso personal, investigacion y uso empresarial interno, pero operar un servicio de inferencia alojado para terceros requiere un acuerdo escrito separado (contacto eric@dealign.ai).
- El autor solicita atribucion a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados.
- No se documentan sesgos conocidos ni datos de entrenamiento que permitan auditarlos.
- El modelo base pertenece a meta-models; la licencia Apache-2.0 upstream se preserva en LICENSE.upstream, pero las condiciones comunitarias adicionales pueden afectar a la redistribucion.
- El repositorio tiene 745 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio principal: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- JANG_6M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M
- JANG_4M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M
- JANGH2: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2
- Perfil del autor: https://huggingface.co/dealignai
- X (Twitter): https://x.com/dealignai
