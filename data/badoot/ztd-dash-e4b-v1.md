# badoot/ztd-dash-e4b-v1

## Resumen

`ztd-dash-e4b-v1` es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-E4B-it` de Google, desarrollado por el usuario `badoot` en el contexto del proyecto Zero Trust Data (`zerotrustdata/ztd`). Está especializado en ejecución local de agentes con tool calling orientados a DevOps y seguridad, y se distribuye empaquetado como GGUF `Q4_K_M` de 5,2 GB listo para `llama.cpp`. El modelo actúa como "Dash", el ejecutor local de bajo coste dentro de formaciones híbridas locales (Dash 4B a 32K de contexto más un modelo pequeño de arbitraje de 2B a 8K), que caben de forma conjunta en una GPU de consumo de 16 GB.

Su relevancia radica en que propone una alternativa de coste cero por API a los modelos frontera: según los datos publicados por el autor, el ajuste mejora al modelo base en 3,85 puntos porcentuales (75,0 % frente a 71,2 %) en su suite de evaluación interna `default-suite@1.49.0` de 104 tareas, y las formaciones híbridas que lo incluyen alcanzan hasta un 95,2 % de acierto con un coste por API de 0,48 dólares por 100 tareas.

El modelo se publica con licencia Apache 2.0, tiene 7.518.069.290 parámetros totales según los metadatos del Hub, está etiquetado únicamente para inglés y su ventana de contexto operativa declarada es de 32.768 tokens (heredada de la configuración de despliegue del modelo base).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E4B; detalles arquitectónicos internos no disponibles) |
| Parámetros totales | 7.518.069.290 |
| Parámetros activos | No disponible |
| Longitud de contexto | 32.768 tokens (configuración de despliegue indicada en la model card) |
| Tipos de cuantización | GGUF `Q4_K_M` (con calibración imatrix según los tags del Hub) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ztd-dash-e4b-v1-Q4_K_M.gguf`, 5,2 GB) |

## Arquitectura y entrenamiento

El modelo deriva por ajuste fino de `google/gemma-4-E4B-it`. No se describe en la información disponible la arquitectura interna del modelo base (más allá de tratarse de un transformer preentrenado por Google), ni el número de tokens empleados en el post-entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. El dataset declarado es `badoot/ztd-datasets`, sin detalle de composición ni volumen.

El propósito declarado del entrenamiento es dotar al modelo base de capacidades de tool calling y comportamiento de agente en un contexto de gobernanza "zero-trust" (ZTD). La model card asocia el modelo a un artículo titulado "Zero-Tax Cryptographic Governance & The Governed Scaling Inversion: Small Local-Hybrid Agents Under Post-Quantum Quorum Enforcement" (Lateralus Labs, 2026), que describe un esquema de consenso criptográfico post-cuántico (ML-DSA-65, 3-de-5) para validar las decisiones de los agentes. La cuantización GGUF emplea imatrix, una técnica de calibración de la cuantización que reduce la pérdida de calidad respecto a la cuantización ingenua.

## Capacidades

- Generación de texto en inglés orientada a tareas de ingeniería y operaciones.
- Tool calling y function calling, con énfasis en herramientas de DevOps y seguridad.
- Comportamiento de agente de un solo turno dentro de una formación híbrida: el modelo actúa como ejecutor (Dash) que propone acciones que otro modelo de arbitraje valida.
- Capacidades conversacionales (tag `conversational`).
- Compatibilidad con endpoints HTTP (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo en inglés.
- Modos de razonamiento especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- **Ejecución local de agentes DevOps sin coste de API**: el modelo puede integrarse como el paso de decisión y generación de llamadas a herramientas en pipelines de automatización de infraestructura, aprovechando la licencia Apache 2.0 y la ausencia de coste por token.
- **Triaje y respuesta a incidentes de seguridad**: la combinación de tool calling con la ventana de 32.768 tokens permite alimentar el modelo con logs extensos y peticiones estructuradas de acciones (aislar host, rotar credenciales, consultar alertas) que luego se validan en un paso de gobernanza.
- **Asistente de consultas sobre configuración y despliegues**: puede gestionar conversaciones multi-turno sobre ficheros de configuración o estados de infraestructura, llamando a herramientas para leer repositorios o APIs internas.
- **Formaciones híbridas locales con modelo de arbitraje**: el caso de uso declarado por el autor es combinar `ztd-dash-e4b-v1` (32K) con un modelo de 2B (8K) en una sola GPU de 16 GB, obteniendo tasas de acierto cercanas a las de modelos frontera en tareas de su suite.
- **Automatización de CI/CD con verificación de herramientas**: el soporte de function calling permite exponer operaciones de build y despliegue como herramientas, con el modelo generando las llamadas y un verificador externo aplicando las políticas.
- **Entorno de investigación sobre gobernanza de agentes**: permite reproducir los experimentos del artículo asociado (consenso ML-DSA-65 3-de-5) con un modelo local y datos verificables por SHA-256.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la suite interna `default-suite@1.49.0` del propio autor (104 tareas), no de benchmarks estándar como MMLU, HumanEval o GSM8K, que no se han publicado en la información disponible.

| Configuración | Tasa de acierto | Cierre local | Coste API / 100 tareas | Comparación declarada |
|---|---|---|---|---|
| Gemma 4 E4B-it sin ajustar | 74/104 (71,2 %) | 100 % | 0,00 USD | Línea base |
| `ztd-dash-e4b-v1` en solitario | 78/104 (75,0 %) | 100 % | 0,00 USD | +3,85 pp sobre la base; supera a Grok-4.20 (72), Ministral-14B (76) y Nemotron-3.5-Super-VL (77) según el autor |
| Híbrido `gemini-helium` + Dash v1 + Arbiter | 99/104 (95,2 %) | 37 % | 0,48 USD | Supera a Claude Sonnet 5.6 (91) y GPT-6.2-Sol (93) según el autor |
| Híbrido `muse-ember-1.1` + Dash v1 + Arbiter v2 | 98/104 (94,2 %) | 42,3 % | 0,13 USD | Supera a Muse Spark 1.3 (87) según el autor |
| Híbrido `mistral-5-flash` + Dash v1 + Arbiter v1 | 95/104 (91,3 %) | 37 % | 0,10 USD | Supera a Mistral Large 4 (89) según el autor |

El agregado declarado sobre n = 624 celdas emparejadas (reps = 3) es de +4,17 pp de mejora de las formaciones híbridas frente a monolitos frontera (IC 95 % [+1,28, +7,05], McNemar exacto p = 0,00805). Estos resultados proceden exclusivamente del autor y no se han validado de forma independiente.

## Requisitos de hardware

- **VRAM para inferencia**: el fichero GGUF `Q4_K_M` ocupa 5,2 GB; la model card indica que el modelo en solitario con contexto de 32K cabe en una GPU de consumo de 16 GB, y que la pareja Dash 4B (32K) + Arbiter 2B (8K) ocupa aproximadamente 9-10,5 GiB contiguos.
- **GPU recomendadas**: RTX 4090, RTX 4080, RTX 4060 Ti de 16 GB o superiores. Las GPU de datacenter (A100, H100) no se mencionan en la documentación, pero son compatibles conceptualmente con la carga de `llama.cpp`.
- **Cabe en GPU de consumo**: sí, según el autor, con al menos 16 GB de VRAM para el modo híbrido; el modelo en solitario debería caber en una GPU de 8 GB si se ajusta el contexto.
- **Opciones de despliegue**: `llama.cpp` (motor declarado por el autor mediante el flag `--inference-engine=true --inference-llamacpp-model-root`), y por extensión los motores compatibles con GGUF (Ollama, vLLM con soporte GGUF). La model card no lista explícitamente otros motores.
- **Latencia y throughput**: no disponibles. La model card no publica números de tokens por segundo ni latencia.
- **Ejemplo de despliegue**: el comando `ztd operator start` con `--inference-llamacpp-ctx-size=32768` y `--inference-llamacpp-models-max=2` arranca el modelo para la formación híbrida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ztd-dash-e4b-v1` | 7.518.069.290 | 32.768 tokens | 78/104 (75,0 %) en su suite interna | Apache 2.0 | Hugging Face (GGUF), 0 descargas al momento de la ficha |
| `google/gemma-4-E4B-it` (base) | 7.518.069.290 | No disponible en la ficha | 74/104 (71,2 %) en la misma suite | Apache 2.0 (según la model card) | Hugging Face |
| `Ministral-14B` | 14 mil millones (declarado en la comparación) | No disponible | 76/104 en la misma suite según el autor | No disponible en la información | No disponible |
| `Grok-4.20` | No disponible | No disponible | 72/104 en la misma suite según el autor | Propietario | API de xAI |

La comparación se limita a los números que manifiesta el autor; no hay benchmarks independientes que permitan situar el modelo frente a alternativas de su misma categoría (4B instruct/tool-calling).

## Limitaciones y advertencias

- **Datos de rendimiento no verificados de forma independiente**: todos los resultados proceden de la suite interna del autor, sin evaluación externa ni publicación de los datos de la suite.
- **Idioma único**: el modelo está etiquetado solo en inglés; cualquier uso en castellano se considera fuera del alcance declarado y puede degradar el rendimiento.
- **Formato único**: solo se publica una cuantización `Q4_K_M` en GGUF; no hay pesos en safetensors ni cuantizaciones menores (Q2, Q3) o mayores (Q8) publicadas.
- **Base de código limitada**: con 0 descargas y 0 likes en el momento de la ficha, el proyecto no cuenta con validación de la comunidad.
- **Riesgo de alucinación**: como cualquier modelo de 4B, el riesgo de inventar llamadas a herramientas o argumentos inexistentes es relevante; el propio diseño del sistema confía en un modelo de arbitraje externo para mitigarlo.
- **Dependencia de un ecosistema concreto**: el uso sugerido depende de la herramienta `ztd operator` y de la configuración específica de la formación híbrida; el modelo fuera de ese entorno no dispone de documentación de uso genérico.
- **Licencia**: Apache 2.0 permite uso comercial, pero deben verificarse las condiciones de la licencia del modelo base Gemma, cuya disponibilidad en la información es limitada.
- **Tamaño de contexto efectivo**: los 32.768 tokens proceden de la configuración de `llama.cpp`, no de una ficha técnica oficial de la ventana de contexto máxima del modelo; contextos mayores no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/badoot/ztd-dash-e4b-v1
- Artículo Zenodo (DOI): https://doi.org/10.5281/zenodo.25817871
- Código del proyecto: https://github.com/zerotrustdata/ztd
- Leaderboard del proyecto: https://opendevops.ai/
- Dataset declarado: https://huggingface.co/datasets/badoot/ztd-datasets
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
