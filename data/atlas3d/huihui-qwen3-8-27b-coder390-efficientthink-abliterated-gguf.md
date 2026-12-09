# Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF

## Resumen

Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF es una cuantización Q4_K_M en formato GGUF de un modelo de lenguaje de 27.320.697.856 parámetros (unos 27,3 mil millones), derivado a su vez del modelo huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated. El autor de la cuantización es Atlas3D, mientras que el modelo base procede de huihui-ai y de una cadena de autores previos citados en la model card (entre ellos nerkyor). El pipeline declarado es image-text-to-text, lo que indica que el modelo original es multimodal (acepta imagen y texto como entrada), aunque esta build GGUF concreta no incluye el proyector de visión.

El interés de esta ficha reside en dos rasgos poco habituales: por un lado, es una variante "abliterated", es decir, con el comportamiento de rechazo eliminado, por lo que carece de salvaguardas integradas; por otro, conserva las capas MTP (multi-token prediction) del modelo original, lo que permite a llama.cpp usarlas como borrador especulativo propio (self-speculative drafting) y acelerar la generación sin un modelo draft separado. La cuantización Q4_K_M ocupa 16.810.715.136 bytes (unos 16,8 GB) y contiene 866 tensores con arquitectura interna `qwen35`.

La relevancia práctica es que permite ejecutar un modelo de 27B en una única GPU de consumo de 24 GB (el autor lo prueba en una RTX 3090) con velocidades de 42 a 63 tokens/s según la tasa de aceptación del borrador especulativo, y hasta 74 tokens/s en generaciones largas. La licencia es Apache-2.0. No se han publicado métricas de calidad (KL divergence, top-1 agreement ni tests de código) para esta build concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer denso, segun metadatos GGUF); incluye capas MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (unos 27,3B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | hasta 65.536 tokens segun el ejemplo de ejecucion del autor (`-c 65536`); limite nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica build publicada en este repo); sin imatrix (Q4_K_M plano) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); 866 tensores; fichero de 16.810.715.136 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 27,3 mil millones de parámetros con arquitectura identificada como `qwen35` en los metadatos del GGUF. Incorpora capas MTP (multi-token prediction) que, en esta cuantización, se conservan deliberadamente para que llama.cpp pueda usarlas como mecanismo de decodificación especulativa interna (`--spec-type draft-mtp --spec-draft-n-max 2`). Esta es la innovación técnica más destacable de la build: no requiere un modelo borrador externo, sino que reutiliza las cabezas MTP del propio modelo para proponer tokens candidatos y verificarlos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o RLOO en el modelo original; la model card de esta cuantización no los detalla y remite al repositorio de huihui-ai. La variante "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo en el espacio de activaciones, eliminando el comportamiento de negativa del modelo. El proceso de cuantización es un Q4_K_M estándar sin matriz de importancia (imatrix), lo que el propio autor advierte explícitamente.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo (hasta 65.536 tokens en la configuración de ejemplo).
- Generación y razonamiento sobre código, dado el sufijo "Coder390" del modelo base, orientado a tareas de programación.
- Modo "thinking" eficiente (EfficientThink): el modelo base incorpora razonamiento con etiquetas think, según la nomenclatura del nombre.
- Capacidad multimodal imagen-texto en el modelo original (pipeline image-text-to-text), aunque esta build GGUF no incluye el proyector de visión; es necesario usar el `.mmproj-f16.gguf` de mradermacher.
- Decodificación especulativa integrada mediante capas MTP, que acelera la inferencia sin modelo draft externo.
- Comportamiento sin rechazos (uncensored/abliterated): no aplica negativas de seguridad integradas.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo thinking del modelo base lo hace plausible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de programación local en estación de trabajo: con 16,8 GB en Q4_K_M cabe en una RTX 3090 y permite autocompletado y generación de código con 55-56 tokens/s en texto de código (tasa de aceptación de borradores en torno al 85%), adecuado para integrarse en editores o terminales sin depender de la nube.
- Servidor de inferencia personal con llama.cpp: el flag `--spec-type draft-mtp` con hasta 2 borradores ofrece 42-63 tokens/s en una sola GPU, suficiente para un asistente conversacional de uso individual o de equipo pequeño.
- Procesamiento de documentos con imágenes: usando el proyector de visión de mradermacher, el modelo puede leer capturas, diagramas o figuras y responder preguntas sobre ellos, útil para extracción de información de documentación técnica.
- Generación de código en pipelines de revisión: el perfil de aceptación especulativa alto en código (85%) lo hace especialmente rentable en tareas de generación de parches, tests o refactorizaciones por lotes.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como objeto de estudio para comparar comportamientos con y sin salvaguardas, siempre en entornos controlados y con las advertencias legales correspondientes.
- Experimentación con decodificación especulativa: permite medir el impacto de las capas MTP en throughput y latencia sin necesidad de desplegar un modelo draft adicional, útil para estudiar técnicas de aceleración.
- Generación de texto creativo sin filtros: para proyectos donde se requiere ausencia de rechazos (ficción, guiones, contenido sensible), con la salvedad de que el operador debe asumir la responsabilidad del filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, KL divergence, top-1 agreement) en la información disponible. El autor indica explícitamente que esta build no tiene métricas de calidad y que el método de comparación contra los pesos BF16 quedó "pendiente".

Sí se publican métricas de velocidad medidas en una RTX 3090 (24 GB) con el proyector de visión en CPU, medianas de los registros del servidor durante cuatro semanas de uso diario, en peticiones de 100 tokens o más:

| Tasa de aceptacion del borrador | Velocidad de generacion | Peticiones |
|---|---|---|
| 40-55% | 42,5 tokens/s | 70 |
| 80-90% | 56,6 tokens/s | 3.158 |
| 90-100% | 62,9 tokens/s | 6.930 |

Datos adicionales: las peticiones de 2.000 tokens o más tuvieron una mediana de 74 tokens/s con 86% de aceptación (154 peticiones); la ejecución más rápida de 500 tokens o más alcanzó 89 tokens/s. En una prueba corta, la prosa aceptó alrededor del 50% de los borradores (42-44 tokens/s) y el código alrededor del 85% (55-56 tokens/s). El autor advierte que estos registros provienen de una máquina con otras cargas y no son benchmarks controlados.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16,8 GB solo para los pesos en Q4_K_M; con caché KV para 65.536 tokens hay que sumar varios GB adicionales, por lo que en la práctica conviene reservar 20-24 GB.
- GPU recomendadas: RTX 3090 (24 GB) es la referencia del autor; también cabe en RTX 4090 (24 GB) y en GPUs profesionales como A100 (40/80 GB) o H100 (80 GB), donde sobra margen para contextos largos y mayor paralelismo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, 4090) con contexto moderado; en 16 GB no cabe el modelo completo en GPU y habría que repartir capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server) es el soportado explícitamente, con la build master `f74e2fa` (2026-10-16) o posterior para disponer de `--spec-type draft-mtp`. Ollama y otros frontends basados en llama.cpp pueden funcionar, pero no se confirma el soporte de MTP. vLLM y TGI no se mencionan para este formato GGUF.
- Latencia y throughput estimados: 42-63 tokens/s en RTX 3090 según aceptación del borrador; hasta 74 tokens/s en generaciones de 2.000 tokens o más; pico observado de 89 tokens/s. El proyector de visión se ejecuta en CPU en la configuración del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF (este) | 27,3B | hasta 65.536 (config. ejemplo) | Q4_K_M (16,8 GB) | Apache-2.0 | Conserva MTP para draft especulativo; sin proyector de vision incluido |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated | 27,3B | no disponible | BF16 (pesos originales) | Apache-2.0 | Modelo base sin cuantizar; requiere mucha mas VRAM |
| mradermacher/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF | 27,3B | no disponible | Q4_K_M y otras | Apache-2.0 | Build alternativa del mismo modelo; incluye `.mmproj-f16.gguf` que este repo no trae |
| nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2 | 27,3B (presumiblemente) | no disponible | no disponible | no disponible | Ancestro citado en la cadena de modelos; detalles no verificados |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que no tiene salvaguardas integradas. No es adecuado para aplicaciones orientadas al público sin un filtrado externo robusto.
- Sin métricas de calidad: el autor reconoce que no hay KL divergence, top-1 agreement ni tests de código para esta build; la evidencia es de uso diario, no un benchmark.
- Sin imatrix: es un Q4_K_M plano, lo que puede degradar la calidad en comparación con cuantizaciones con matriz de importancia.
- Proyector de visión ausente: el repo no incluye `.mmproj`, por lo que la capacidad multimodal requiere descargar el proyector de mradermacher; sin él, el modelo funciona solo con texto.
- Sesgos conocidos: no disponibles; al derivar de un modelo base sin documentación de dataset, no se puede caracterizar la composición ni los sesgos.
- Riesgo de alucinación: no cuantificado; como todo modelo de 27B sin evaluación publicada, debe asumirse un riesgo estándar y validar salidas en producción.
- Limitaciones de contexto e idioma: el contexto máximo nativo del modelo base no está documentado; los idiomas soportados no están disponibles.
- Dependencia de versión de llama.cpp: el modo MTP requiere una build master concreta (`f74e2fa` o posterior); versiones antiguas no reconocen `--spec-type draft-mtp`.
- Licencia Apache-2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado por un modelo sin filtros.
- Repositorio con pocas descargas (489) y sin likes: menor validación comunitaria que otros modelos; conviene verificar el SHA256 del fichero antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Cuantizaciones alternativas y proyector de vision: https://huggingface.co/mradermacher/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF
- Modelo ancestro citado: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Preguntas y prior art del autor: https://nulspec.com/questions/
- Organizacion huihui-ai: https://huggingface.co/huihui-ai
