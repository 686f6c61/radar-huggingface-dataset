# kingjones777/Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF

## Resumen

Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo base Qwen/Qwen-AgentWorld-35B-A3B, publicada por el usuario kingjones777 y optimizada para su ejecución en el motor de inferencia local Super Roc sobre chips AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). El modelo base es un transformer de tipo Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, orientado a generación de texto y flujos conversacionales con soporte de tool calling y modo de razonamiento opcional (etiquetas think).

El artefacto se distribuye como un único archivo GGUF de aproximadamente 18,8 GB con cuantización Q4_0 combinada con ROCm-FP4 e imatrix, lo que permite cargar el modelo completo en memoria unificada de 128 GB y mantener una ventana de contexto de hasta 131.072 tokens. Su relevancia actual radica en que demuestra inferencia local de un MoE de 35B a velocidades superiores a 70 tok/s de generación en hardware de consumo AMD, con soporte de tool calling y contexto largo, sin depender de GPUs NVIDIA ni de servicios en la nube.

La model card indica que el checkpoint original no incluye pesos de visión, por lo que esta build es exclusivamente de texto. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según el modelo base Qwen-AgentWorld-35B-A3B |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | 131.072 tokens (configurada en la orden de ejemplo de Super Roc) |
| Tipos de cuantizacion | Q4_0 combinada con ROCm-FP4 (FAST-imatrix); un único archivo GGUF |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen-AgentWorld-35B-A3B-Q4_0-ROCmFP4-FAST-imatrix.gguf, 18.797.590.976 bytes) |
| Modelo base | Qwen/Qwen-AgentWorld-35B-A3B |
| Motor de inferencia objetivo | Super Roc (llama.cpp/ggml con soporte ROCm-FP4) |
| Perplejidad reportada | 7,51 sobre un documento técnico en inglés de 11K tokens con contexto 4096 |
| Tamaño del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen-AgentWorld-35B-A3B emplea una arquitectura Mixture-of-Experts con 34.660.610.688 parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso del mismo tamaño. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base en Hugging Face.

La build publicada por kingjones777 no modifica la arquitectura: es una cuantización de pesos a Q4_0 con formato ROCm-FP4 y calibración imatrix, orientada a maximizar el rendimiento en GPUs AMD con soporte ROCm. Incluye soporte de modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking`, con etiquetas think, y una plantilla de chat conversacional. El motor Super Roc añade prompt lookup y caché de prompt (en la medición, 6.961 de 6.986 tokens de prompt reutilizados en el segundo turno). No se ha publicado información sobre decodificación especulativa en esta build: el campo "Drafter" figura como "off" en las mediciones.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento opcional mediante modo thinking activable por petición (etiquetas think).
- Tool calling / function calling: la model card reporta 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Generación de código: se reportan 71,8 tok/s en un promedio de dos prompts de código.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas del modelo base no se detallan en esta ficha).
- Capacidades de visión: no soportadas; el checkpoint original no incluye pesos de visión y esta build es solo de texto.
- Capacidades de audio: no disponibles.
- Integración con clientes compatibles con la API de chat de Super Roc y con Lemonade.

## Casos de uso

- Asistente local de código en estación de trabajo AMD: con 71,8 tok/s de generación en código y 131.072 tokens de contexto, el modelo puede mantener conversaciones largas sobre un repositorio completo cargado en el prompt, sin salir del equipo ni enviar código a terceros.
- Agentes con tool calling en local: la tasa reportada de 7/8 llamadas correctas en modos required y auto permite construir agentes que invoquen funciones (consulta de bases de datos, APIs internas, ejecución de scripts) en un entorno controlado y sin coste por token.
- Atención al cliente automatizada multi-turno: la ventana de 131.072 tokens y la caché de prompt (más del 99% de tokens reutilizados en el segundo turno de la medición) reducen el coste de mantener historiales largos y documentación de producto en contexto.
- Análisis de documentación técnica extensa: la perplejidad de 7,51 sobre un documento técnico en inglés de 11K tokens con contexto 4096 indica un comportamiento razonable para resumen, extracción y preguntas y respuestas sobre manuales y especificaciones.
- Razonamiento con modo thinking en tareas de planificación: activando el modo de razonamiento por petición, el modelo puede descomponer problemas multi-paso antes de responder, útil en pipelines de agentes que requieren justificación intermedia.
- Despliegue en portátiles y mini-PC con memoria unificada: el GGUF de 18,8 GB cabe en equipos con 32 GB o más de memoria unificada (con capas parcialmente en memoria del sistema en GPUs con menos VRAM), lo que permite inferencia local en hardware de consumo AMD.
- Servidor de inferencia personal compatible con API de chat: la orden `superroc serve` expone un endpoint compatible con clientes tipo OpenAI, lo que facilita integrarlo en herramientas de desarrollo, editores y scripts propios.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden al motor Super Roc 0.20.0 sobre Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria, una petición a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1799,9 |
| Prompt tok/s (p8k) | 1894,2 |
| Generación tok/s (p1k) | 71,83 |
| Generación tok/s (p8k) | 169,03 |
| Generación de código tok/s | 71,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt tokens) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Perplejidad (documento técnico inglés 11K tokens, contexto 4096) | 7,51 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~18,8 GB para el archivo GGUF Q4_0 ROCm-FP4, más overhead de contexto KV. En la medición de referencia se cargó con contexto de 131.072 tokens en un chip con 128 GB de memoria unificada.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), arquitectura RDNA 3.5 con memoria unificada.
- Otras GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1 de Super Roc. No hay velocidades publicadas para estos chips.
- GPUs NVIDIA: no soportadas por esta build ROCm-FP4; para NVIDIA habría que usar otra cuantización GGUF del modelo base con llama.cpp o vLLM.
- Cabe en GPU de consumo: sí, en GPUs AMD con al menos ~20-24 GB de memoria (o con offload parcial de capas a memoria del sistema, a menor velocidad). En GPUs NVIDIA de consumo no aplica esta build concreta.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (con `llamacpp.rocm_bin=/opt/superroc/lemonade`), y en general llama.cpp/ggml con soporte ROCm-FP4. vLLM, TGI y Ollama no están documentados para esta build en la información disponible.
- Latencia y throughput: 1799,9 tok/s de prompt y 71,83 tok/s de generación con prompt de 1K; 1894,2 tok/s de prompt y 169,03 tok/s de generación con prompt de 8K; tiempo de carga de 20 s; 71,8 tok/s en generación de código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF (esta build) | 35B totales, ~3B activos | 131.072 tokens (configurado) | 71,83 tok/s gen (p1k), 169,03 tok/s gen (p8k) en Strix Halo; perplejidad 7,51 | Apache 2.0 | GGUF en Hugging Face; motor Super Roc y Lemonade |
| Qwen/Qwen-AgentWorld-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible en la información proporcionada | No disponible | Apache 2.0 (según metadatos heredados) | Pesos originales en Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 35B totales, ~3B activos | Depende de la build | No disponible | Apache 2.0 | Repositorios GGUF comunitarios |
| Modelos densos de ~30-35B en GGUF Q4 | ~30-35B | Variable | No disponible | Variable | Amplia disponibilidad |

No se dispone en la información proporcionada de datos comparativos de benchmarks frente a modelos de la misma categoría (por ejemplo, otros MoE de ~30-35B con 3B activos). La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse en la model card del modelo base Qwen-AgentWorld-35B-A3B.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la perplejidad de 7,51 no garantiza veracidad factual. En producción conviene validar salidas y usar tool calling para datos críticos.
- Limitaciones de contexto o idioma: la ventana configurada es de 131.072 tokens, pero las mediciones de calidad (perplejidad) se hicieron con contexto 4096; el rendimiento puede degradarse en longitudes mayores. Los idiomas soportados no están documentados en esta ficha.
- Sin visión: el checkpoint original no incluye pesos de visión; esta build es solo de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos; verificar los términos del modelo base y de las dependencias (llama.cpp/ggml, MIT; ROCmFPX).
- Dependencia de hardware AMD: la build ROCm-FP4 está optimizada para Strix Halo (gfx1151); en otras GPUs AMD es preview sin velocidades publicadas, y en NVIDIA no es aplicable.
- Cuantización Q4_0: introduce pérdida de precisión frente a pesos originales; para tareas sensibles conviene comparar con cuantizaciones de mayor bits.
- Tool calling imperfecto: 7/8 llamadas correctas en las mediciones; en producción se recomienda validación y reintentos.
- Modo thinking desactivado por defecto en la orden de ejemplo; hay que activarlo por petición con `chat_template_kwargs.enable_thinking`.
- Fecha de creación futura (2026-11-23) en los metadatos: verificar la procedencia y reproducibilidad del artefacto antes de usarlo en producción.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/kingjones777/Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
