# jarrelscy/Ergo-NestQuant-1.5-4bit

## Resumen

Ergo-NestQuant-1.5-4bit es una cuantización profunda del modelo Amazon Ergo, un transformer de tipo Mixture-of-Experts (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos por token, desarrollado originalmente por Amazon-FMR y re-cuantizado por el usuario jarrelscy mediante la técnica NestQuant. El modelo conserva la ventana de contexto original de 1.048.576 tokens y capacidades multimodales (image-text-to-text), pero reduce el peso de los expertos enrutados a un esquema anidado de 1,5 bits / 4 bits, lo que permite ejecutarlo en 4 GPU RTX PRO 6000 Blackwell de 96 GB cada una con el contexto completo.

La relevancia de esta ficha radica en que demuestra una estrategia viable para servir modelos MoE de escala trillón en hardware de estación de trabajo de gama alta, combinando residuos de expertos en SSD, un predictor de saliencia para promover expertos "calientes" a 4 bits y decodificación especulativa con un draft DSpark. El repositorio ocupa 634,2 GB y está orientado a despliegue con vLLM sobre SM120 (Blackwell), con API compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (pool KV de 1.057.853 tokens) |
| Tipos de cuantizacion | NestQuant anidado 1,5 bits / 4 bits en expertos enrutados; FP8 en atención, experto compartido y capas densas; embedding F32, LM head BF16, normas y router sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (librería vllm) |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer MoE de 1,1T parámetros con 55B activos y 1M de contexto. La cuantización NestQuant actúa exclusivamente sobre los expertos enrutados: cada experto reside en GPU a nivel de 1,5 bits (aproximadamente 50 GB por GPU en el conjunto de 4), y un conjunto flotante de expertos "calientes" se promueve dinámicamente a 4 bits (4,19 bits por peso) mediante la lectura de un residuo desde RAM o NVMe, guiado por un predictor de saliencia sobre el historial de routing de la petición. Los prompts largos se pre-rellenan en orden layer-major con todos los expertos enrutados a 4 bits.

Todo lo que no son expertos enrutados se mantiene como en la release de Amazon: atención, experto compartido y lineales de capas densas se cuantizan a FP8 en carga; el embedding (F32), la LM head (BF16), las normas y el router permanecen sin cambios. El despliegue incorpora decodificación especulativa con un draft DSpark incluido en la descarga (~633 GB) y una caché KV opcional en SSD que permite reanudar prefijos largos sin re-prefill (un prompt de 228K tokens se reanuda en ~25 s frente a ~121 s). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 1M de tokens.
- Razonamiento y coding, según los tags del modelo (coding, conversational).
- Capacidades multimodales de imagen-texto-a-texto (pipeline image-text-to-text, tag vision).
- Soporte de tool calling / function calling con parser de herramientas propio (las argumentaciones de tool call se liberan al cerrarse la llamada; el texto posterior se streamea de inmediato).
- Compatibilidad con clientes de agentes como Claude Code mediante la API Anthropic `/v1/messages` en el puerto 8001.
- Decodificación especulativa con draft DSpark para acelerar la generación.
- Modo de contexto extendido con auto-compactación configurable en clientes (por ejemplo, Claude Code con ventana de 900K y compactación en 400K).
- Capacidad de caché KV en SSD para reanudación de prefijos largos tras reinicios o evicciones.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite mantener historiales extensos y documentos de referencia sin truncar. La API compatible con OpenAI facilita la integración en backends existentes.
- Generación de código en producción: con soporte de tool calling y compatibilidad con Claude Code, puede integrarse en pipelines de CI/CD como asistente de revisión, generación de tests o parcheo de código, aprovechando la ventana de 900K configurable para repositorios completos.
- Agentes autónomos multi-paso: el soporte de la API Anthropic `/v1/messages` y el parser de tool calls permiten construir agentes que encadenan llamadas a herramientas con razonamiento intermedio, con timeouts ajustables (API_TIMEOUT_MS de 3.600.000 ms) para argumentos largos.
- Análisis multimodal de documentos: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo, útil en extracción de información de informes técnicos o contratos.
- Asistente de investigación con contexto masivo: la ventana de 1M tokens permite cargar libros completos, bases de código o transcripciones extensas y hacer preguntas sobre ellos, con la caché KV en SSD reduciendo el coste de reanudar prefijos largos.
- Servicio interno de inferencia con vLLM: el despliegue en 4x RTX PRO 6000 Blackwell con API OpenAI y Anthropic permite ofrecer un endpoint interno para equipos de desarrollo, con throughput de prefill medido de 1.341 tok/s a 8K y 2.201-2.371 tok/s a 64K en el equipo de referencia.
- Evaluación de técnicas de cuantización extrema: el modelo sirve como caso de estudio reproducible de NestQuant para investigadores que quieran medir el impacto de 1,5/4 bits en calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de infraestructura: en el equipo de referencia (4 discos NVMe a 13,1, 6,8, 6,8 y 6,4 GiB/s), el prefill alcanza 1.341 tok/s a 8K tokens y 2.201-2.371 tok/s a 64K tokens; con 33 GB de RAM fijada el prefill de 8K sube a ~1.220-1.340 tok/s frente a ~1.080 tok/s con 16 GB. La reanudación de un prompt de 228K tokens desde caché SSD tarda ~25 s (195K tokens cargados, 6,5 GB en 3,7 s) frente a ~121 s de prefill completo.

## Requisitos de hardware

- VRAM: 4x RTX PRO 6000 Blackwell de 96 GB cada una (384 GB totales); cada experto residente a 1,5 bits ocupa ~50 GB por GPU.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) exclusivamente; no se indica soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo; el requisito mínimo son 4 GPU profesionales de 96 GB.
- RAM de host: ~120 GB de huella del servidor (medido en una máquina de 251 GB); RING_RAM_GB por defecto 16 GB por GPU (64 GB total), ampliable para acelerar prefills cortos.
- Almacenamiento: ~650 GB libres en NVMe rápido para la descarga (~633 GB, incluye el draft DSpark); los residuos de expertos (~360 GB) se leen de SSD en cada prefill largo y swap de hot-set.
- Opciones de despliegue: vLLM sobre Docker con NVIDIA container toolkit, mediante el repositorio `jarrelscy/nestquant` (rama `ergo`, directorio `sm120/serve/ergo`) y el script `start_ergo.sh` con subcomandos `download`, `up`, `down`, `stripe` y `shard`.
- Latencia y throughput: prefill de 8K a ~1.080-1.341 tok/s y de 64K a ~2.201-2.371 tok/s según la configuración de discos y RAM; el primer arranque tarda 10-20 minutos (compilación de kernels y carga de pesos). No se proporcionan cifras de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ergo-NestQuant-1.5-4bit | 1,1T totales / 55B activos | 1.048.576 | amazon-ergo-open-weight-license | Hugging Face (jarrelscy) | Cuantización NestQuant 1,5/4 bits; requiere 4x RTX PRO 6000 Blackwell |
| Amazon-FMR/Ergo (base) | 1,1T totales / 55B activos | 1.048.576 | amazon-ergo-open-weight-license | Hugging Face (Amazon-FMR) | Modelo original sin cuantizar; referencia de calidad y requisitos de hardware superiores |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Licencia: amazon-ergo-open-weight-license (categoría "other"); es necesario revisar los términos del enlace de licencia antes de cualquier uso comercial, ya que no se detallan en la información disponible.
- Hardware muy restrictivo: solo funciona en 4x RTX PRO 6000 Blackwell (SM120); no hay soporte indicado para otras GPU, lo que limita su portabilidad.
- Dependencia de SSD: la velocidad de prefill está limitada por el ancho de banda de lectura de los discos NVMe que alojan los residuos de expertos; un SSD lento degrada gravemente el rendimiento.
- Riesgo de alucinación: no se han publicado benchmarks de calidad que permitan cuantificar el impacto de la cuantización 1,5/4 bits frente al modelo base; se recomienda validación propia antes de producción.
- Sesgos: no se dispone de información sobre sesgos conocidos del modelo base ni del efecto de la cuantización.
- Tool calling: las argumentaciones de tool call se liberan solo al cerrarse la llamada, lo que puede afectar a clientes que esperan streaming parcial de argumentos; el servidor envía pings SSE cada 15 s para evitar timeouts.
- Configuración de clientes: en Claude Code es necesario ajustar variables de contexto y compactación (por ejemplo, ventana de 900K y compactación en 400K) para evitar errores de "Prompt is too long".
- Repositorio de 634,2 GB y huella de servidor de ~120 GB de RAM: requisitos de infraestructura elevados para cualquier despliegue.
- Estado del modelo: 0 descargas y 2 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jarrelscy/Ergo-NestQuant-1.5-4bit
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Repositorio NestQuant: https://github.com/jarrelscy/nestquant (rama `ergo`, directorio `sm120/serve/ergo`)
