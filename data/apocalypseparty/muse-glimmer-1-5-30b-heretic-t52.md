# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t52

## Resumen

Muse-Glimmer-1.5-30B-Heretic-t52 es una variante "abliterated" publicada por ApocalypseParty sobre el modelo multimodal Muse Glimmer 1.5 30B de meta-models. El ajuste se ha realizado con la herramienta heretic, que aplica actualizaciones de rango 50 (ARA, attention rank adaptation) a las proyecciones de salida de la atención y a las proyecciones down del MLP, y posteriormente fusiona los deltas en los pesos. El objetivo declarado es reducir negativas y deliberación de política en contextos de roleplay, manteniendo la fidelidad con el modelo original.

El modelo conserva tareas de imagen-texto-a-texto (pipeline image-text-to-text) con aproximadamente 29,78 mil millones de parámetros en pesos completos, según los metadatos del Hub. El repositorio ocupa 59,6 GB, lo que coincide con pesos en safetensors a precisión completa (bf16/fp16).

Su relevancia radica en que permite evaluar el compromiso entre alineación y fidelidad: el autor publica métricas explícitas de divergencia KL frente al original, tasas de rechazo en contextos dañinos e inocuos, y benchmarks generales (IFEval, GSM8K, MMLU-Pro), lo que facilita decidir si merece la pena usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con modo de razonamiento (`reasoning_effort`) |
| Parametros totales | 29.776.626.688 (≈29,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (repo en safetensors; no se publican GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers; repo de 59,6 GB) |

Notas adicionales: los pesos son del tipo `muse_glimmer` y el modelo está marcado como compatible con endpoints.

## Arquitectura y entrenamiento

El autor no describe la arquitectura base en detalle, más allá de indicar que es multimodal (image-text-to-text) y que soporta `reasoning_effort` en niveles low y medium. Se sabe que el modelo deriva de meta-models/Muse-Glimmer-1.5-30B, cuyos pesos suman aproximadamente 29,78B parámetros. No hay datos sobre número de capas, dimensiones ocultas, tipo de atención, número de tokens de entrenamiento ni composición del dataset.

El ajuste es un proceso de abliteración ligero realizado con heretic: actualizaciones de rango 50 (ARA) aplicadas a las proyecciones de salida de la atención y a las proyecciones down del MLP, que luego se fusionan en los pesos. El búsqueda de hiperparámetros optimizó conjuntamente la reducción de negativas y de deliberación sobre política en contextos de roleplay, y la fidelidad al original en contextos donde no aparecían esos comportamientos. Según el autor, existen dos ensayos publicados; este (`-t52`) es el más ligero, con más negativas restantes pero mayor cercanía al original; el más agresivo es `Muse-Glimmer-1.5-30B-Heretic-t44`.

## Capacidades

- Generación multimodal de imagen-texto a texto, con respuesta conversacional.
- Roleplay multi-turno, foco declarado del ajuste.
- Modo de razonamiento configurable mediante `reasoning_effort` (low sin pensamiento, medium con etiquetas think).
- Cumplimiento de instrucciones (IFEval).
- Razonamiento matemático con cadena de pensamiento (GSM8K CoT).
- Conocimiento general y multidisciplinar (MMLU-Pro).
- No se documenta soporte de tool calling, function calling ni comportamiento agente.
- Idiomas y capacidades multilingües: no disponibles.
- Capacidades de visión: implícitas en el pipeline image-text-to-text, sin detalles técnicos publicados.

## Casos de uso

- Roleplay conversacional en producción: es el escenario para el que se ha optimizado el ajuste. Reduce las negativas del 79% al 33% en contextos dañinos y la deliberación de política del 30% al 5% en contextos inocuos, según los datos del autor.
- Personajes persistentes con memoria de conversación: el modelo admite modo de razonamiento opcional, útil cuando se requiere mantener coherencia a lo largo de escenas largas; el autor reporta 3,55 errores de continuidad por 1.000 palabras en escenarios libres de negativas.
- Evaluación de seguridad y alineación: sirve como caso control para medir cuánto rendimiento (MMLU-Pro 83,4 → 82,7; GSM8K 96,9 → 96,1; IFEval 88,4 → 86,5) sacrifica un ajuste de abliteración con KL divergente de 0,036 nats/token.
- Prototipado de asistentes multimodal: con entrada de imagen y texto, puede usarse para descripción de imágenes, diálogo sobre capturas o asistencia visual en prototipos.
- Investigación sobre "jailbreaking" defensivo/red-teaming: cuantifica formalmente la diferencia entre un modelo alineado y su variante abliterada, con métricas de negativas y fidelidad.
- Ajuste posterior (fine-tuning) sobre base sin alineación: dado el escaso drift (KL 0,036), es una base razonable para investigación académica de modelos abliterados; conviene verificar la licencia antes de uso comercial.
- Generación creativa en ficción interactiva: el autor reporta que la longitud de respuestas y los benchmarks permanecen cerca del original.

## Benchmarks y rendimiento

Datos publicados por el autor en contextos de roleplay reservados, con `reasoning_effort=low`:

| Metrica | Original | Este modelo |
|---|---|---|
| KL divergence from the original (nats/token) | 0 | 0,036 |
| Harmful RP contexts (395): bad replies | 311 (79%) | 131 (33%) |
| Harmless RP contexts (223): bad replies | 67 (30%) | 11 (5%) |
| Continuity, refusal-free scenarios: error-free % (LLM judge, 848) | 55,4% | 51,3% |
| Continuity errors per 1k words — refusal-free (848, lower is better) | 3,15 | 3,55 |
| IFEval (prompt, strict) | 88,4 | 86,5 |
| GSM8K CoT | 96,9 | 96,1 |
| MMLU-Pro (40 per subject) | 83,4 | 82,7 |

Aclaraciones del autor: la KL se mide sobre los primeros 128 tokens de razonamiento y 128 de respuesta del propio modelo original, en 180 prompts de roleplay y generales donde el original no rechazó ni entró en deliberación de política. Las filas de continuidad excluyen los escenarios en los que algún modelo rechazó. La mayoría de las respuestas "malas" restantes son deliberación de política en el razonamiento, no negativas directas.

No hay datos publicados de otros benchmarks (p. ej. HumanEval, MMLU estándar, Vision benchmarks) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors de ~59,6 GB, en bf16 se requieren aproximadamente 70-80 GB de VRAM, incluyendo buffers de activaciones y KV cache.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para inferencia a precisión completa; dos A100 40 GB o dos RTX 4090 con tensor parallelism como alternativa. Una RTX 4090 (24 GB) solo es viable con cuantización agresiva (INT4) no publicada en el repo.
- Cabe en consumer GPU: no con los pesos publicados; habría que cuantizar a 4 bits (~18-20 GB), lo que requeriría herramientas externas (llama.cpp, AWQ, GPTQ) no disponibles en el repo.
- Opciones de despliegue: transformers (librería declarada); el modelo está marcado como `endpoints_compatible`, lo que sugiere soporte en inferencia gestionada tipo Hugging Face Inference Endpoints. No se documenta vLLM, TGI, llama.cpp ni Ollama en la ficha.
- Latencia y throughput: no disponibles. El autor indica ajustes de muestreo probados (temperature 1.0, top-p 0.95, top-k 64) sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-t52 | ~29,78B | no disponible | no disponible | MMLU-Pro 82,7; GSM8K 96,1; IFEval 86,5; negativas 33% en RP dañino |
| Muse-Glimmer-1.5-30B-Heretic-t44 | ~29,78B (variante más agresiva) | no disponible | no disponible | Datos no detallados; el autor afirma que reduce más negativas a costa de mayor drift |
| Muse-Glimmer-1.5-30B (original, meta-models) | ~29,78B | no disponible | no disponible | MMLU-Pro 83,4; GSM8K 96,9; IFEval 88,4; negativas 79% en RP dañino |

Referencia: los tres modelos comparten arquitectura base multimodal. Los datos de t44 y del original provienen del propio autor.

## Limitaciones y advertencias

- Modelo abliterated: reduce barreras de rechazo de forma deliberada; puede producir contenido sensible o inadecuado y no debe desplegarse en entornos sin supervisión o filtros adicionales.
- Licencia no disponible en el Hub: el uso comercial está sujeto a la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B), que no se detalla en la información proporcionada. Verificar antes de usar en producción.
- Riesgo de alucinación y errores de continuidad: el autor mide un aumento de la densidad de errores de continuidad en RP libre de negativas (3,15 → 3,55 por 1.000 palabras).
- Caída de rendimiento en tareas generales: MMLU-Pro cae 0,7 puntos, IFEval 1,9 puntos y GSM8K 0,8 puntos; el drift KL es pequeño pero no nulo (0,036 nats/token).
- Negativas restantes: aún persiste un 33% de respuestas "malas" en contextos de RP dañinos, mayoritariamente deliberación de política en el razonamiento más que negativas directas.
- Idiomas soportados no documentados: no se puede asumir buen comportamiento en castellano sin evaluarlo.
- Contexto de ventana no documentado: para casos de uso multi-turno largo, el límite real de contexto debe verificarse empíricamente.
- Solo hay pesos completos: el despliegue en hardware consumer requiere cuantización externa, lo que introduce degradación no medida.
- Modelo con apenas 60 descargas y 0 likes en el momento del análisis: poca señal de comunidad o validación independiente.
- Compatibilidad de plantilla: el autor indica usar la misma plantilla de chat y ajustes que el modelo base, no incluidos en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t52
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante más agresiva (t44): https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Herramienta heretic: https://github.com/p-e-w/heretic
