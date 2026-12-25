# aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt

## Resumen
`DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt` es un pack de cuantización de 407 GB publicado por el usuario aesoteric sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo MoE con capacidad de visión, tool calling en paralelo y ventana de contexto de 1.048.576 tokens (1M). El pack está en formato `.basalt` v2, orientado al motor de inferencia local `aesoteric-labs/basalt`, con cuantización dinámica STQ (`pair1`) a 2,724 bits por peso de media, una tabla Engram en MXFP8 sin pérdida y un propulsor especulativo DSpark.

La particularidad del modelo es su estrategia de "abliteración" (eliminación del subespacio de rechazo). En lugar de almacenar pesos ya modificados en disco, el pack mantiene los pesos base 100 % intactos y aplica la edición en tiempo de ejecución mediante el hook `--proj-edit` en FP32 exacto, a partir de un fichero `abliteration-edit.npz` de 41.780 bytes. Así, el mismo pack permite servir la variante estándar o la variante sin censura con un simple flag de CLI, lo que evita el ruido de la doble cuantización.

El interés actual del repositorio radica en que despliega un modelo de la familia DeepSeek-V4.1 de tamaño masivo (~379 GiB en disco) en GPUs NVIDIA Ampere, Hopper y Blackwell, con soporte de visión y tool calling en un solo paquete, y con una licencia MIT declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con trunk denso, 40 capas de expertos enrutables (384 expertos por capa, 15.360 en total), tabla Engram, propulsor especulativo DSpark y proyector de visión |
| Parametros totales | No disponible de forma explícita; el footprint en disco es 407,03 GB (379,08 GiB) a 2,724 bpw promedio |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) según la API del autor |
| Tipos de cuantizacion | STQ dinámico `pair1` (2,724 bpw promedio: 10.869 expertos a 2,5 bpw, 2.098 a 3,0 bpw, 2.393 a 3,5 bpw); Engram en MXFP8 (`F8_E4M3_RAW`); trunk `Q8_0`, routers `BF16`, normas y gates `F32`; DSpark `Q8_0`; proyector de visión `BF16` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (lectura en streaming desde NVMe, `--ple-io direct`); edición opcional `.npz` (compatible también con `.safetensors`) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de mezcla de expertos (MoE) con trunk denso, routers y normas en precisión reducida al mínimo imprescindible para la estabilidad numérica (routers en BF16, normas en F32). Los 15.360 expertos enrutables se almacenan como trellis STQ `pair1` con asignación dinámica de bits por capa; la conversión se realizó con `tools/convert/stq_pack.py` de `aesoteric-labs/basalt` a partir del pack Sushi, calibrado sobre 906.240 tokens del corpus `6pCorpus-1m` con Hessianos por capa, verificando la biyección del router con `min_cos=0.999990` y `max_bias=0.00e+00`.

Además del bloque MoE, el pack incorpora un módulo Engram en MXFP8 nativo sin pérdida (188,83 GiB, idéntico bit a bit a la versión original), un propulsor especulativo DSpark en Q8_0 para decodificación especulativa (7,43 GiB) y un proyector de visión BF16 (0,91 GiB). La variante sin censura se obtiene aplicando en tiempo de ejecución un edit de rango 2 del subespacio de rechazo, tomado de `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated`, mediante `--proj-edit` en FP32 exacto. No se dispone de información sobre el número de tokens de entrenamiento original del modelo base, la composición del dataset ni sobre fases de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multiturno con ventana de hasta 1.048.576 tokens.
- Comprensión de imágenes (pipeline `image-text-to-text`, entrada de texto e imagen).
- Tool calling en paralelo, con plantilla de chat específica para herramientas en paralelo.
- Capacidad de agente y razonamiento en múltiples pasos (soporte de tool calling + contexto largo).
- Decodificación especulativa con DSpark para acelerar la generación.
- Modo sin censura activable en tiempo de ejecución mediante `--proj-edit`; también es posible servir el modelo estándar sin ese flag.
- Compatible con OpenAI API y Anthropic API mediante la API alojada del autor.

## Casos de uso
- Atención al cliente automatizada: con 1M de tokens de contexto, el modelo puede sostener conversaciones multiturno largas con historial completo y políticas internas extensas, reduciendo la pérdida de contexto al final de sesiones prolongadas.
- Generación y revisión de código en producción: el soporte de tool calling en paralelo permite integrarlo en pipelines de CI/CD para lanzar correcciones, ejecutar tests y consultar documentación en una sola pasada.
- Agentes autónomos de investigación: la combinación de razonamiento multi-step y tool calling paralelo es adecuada para tareas que requieren orquestar varias herramientas (búsqueda, cálculo, lectura de ficheros) en secuencia.
- Análisis documental con visión: el proyector de visión permite procesar capturas, diagramas y páginas escaneadas junto a texto, útil en extracción estructurada de informes y PDFs.
- Evaluación de sesgos y alineación en investigación: la posibilidad de alternar entre pesos base y versión abliterada con un flag facilita estudios comparativos sobre comportamiento de rechazo y tasas de negativa sin entrenar variantes separadas.
- Servicio en local en nodos con GPU NVIDIA modernas: para entornos con requisitos de privacidad que no quieren depender de API externas, el pack `.basalt` con streaming de Engram desde NVMe permite servir el modelo en Ampere, Hopper o Blackwell.
- Despliegue de un asistente multimodal interno con salida sin filtros: útil en dominios técnicos o creativos donde los filtros de contenido bloquean respuestas legítimas, siempre con controles de uso responsables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el pack completo ocupa 379,08 GiB en disco; la tabla Engram (188,83 GiB) puede servirse en streaming desde NVMe mediante `--ple-io direct`, de modo que no toda la cifra necesita residir en VRAM. El resto de componentes (expertos STQ, trunk, DSpark, visión) suma aproximadamente 190 GiB, aunque el reparto exacto en VRAM no está publicado.
- GPUs objetivo: NVIDIA Ampere (`sm_86`), Hopper (`sm_90a`), Blackwell (`sm_100a`, `sm_120`, `sm_121`).
- En GPU de consumo: no está indicado; por el volumen de pesos, el pack completo no cabe en una única GPU de consumo tipo RTX 4090.
- Motor de despliegue: `aesoteric-labs/basalt` (commit `6b11f3d` o posterior) es el motor oficial; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona que incluye decodificación especulativa DSpark para acelerar la generación, sin cifras publicadas.
- Alternativa gestionada: la API alojada del autor, con contexto de 1.048.576 tokens, precio de $0,32 por millón de tokens de entrada, $0,008 en caché y $1,31 por millón de salida, con crédito inicial de $1 para cuentas nuevas elegibles.

## Comparativa con modelos similares

| Modelo | Licencia | Formato | Contexto | Notas |
|---|---|---|---|---|
| `aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt` | MIT | `.basalt` v2 | 1M | Edición de abliteración aplicada en tiempo de ejecución; visión y tool calling |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | No disponible | No disponible | 1M (según el autor) | Modelo base original, sin cuantizar ni editar |
| `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw` | No disponible | STQ 2,7 bpw | No disponible | Fuente de los expertos enrutables del pack |
| `mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt` | No disponible | `.basalt` | No disponible | Fuente de Engram, trunk, DSpark, proyector y tokenizador |
| `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated` | MIT | No disponible | No disponible | Origen del fichero de edición `abliteration-edit.npz` |

No se dispone de datos suficientes para comparar rendimiento (benchmarks) ni tamaño de parámetros activos frente a alternativas como DeepSeek-V4 u otros MoE de rango similar.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la documentación; el modelo base procede de DeepSeek y no se detalla la composición del dataset.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se publican evaluaciones de fidelidad.
- La variante "uncensored / abliterated" elimina parcialmente el comportamiento de rechazo del modelo base; puede generar contenido sensible o inapropiado si no se aplican salvaguardas a nivel de aplicación.
- La ablación se aplica solo con `--proj-edit` y en FP32; el efecto exacto sobre la calidad en tareas sensibles no está documentado.
- No se especifican los idiomas soportados; aunque la familia DeepSeek suele cubrir varios idiomas, la ficha no lo confirma.
- El tamaño del pack (407,03 GB) exige almacenamiento NVMe rápido y un nodo con GPU Ampere, Hopper o Blackwell; no es viable en equipos de consumo.
- La compatibilidad está restringida al motor `aesoteric-labs/basalt`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- El precio y la política de datos de la API alojada (retención cero según el autor) no están verificados de forma independiente en esta ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack Sushi STQ 2,7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Pack Mixture88 Basalt STQ 2,5: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Modelo abliterado de origen: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Variante sin censura alternativa: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Motor de inferencia `basalt`: https://github.com/aesoteric-labs/basalt
- Pull request del hook `--proj-edit`: https://github.com/aesoteric-labs/basalt/pull/12
- API alojada: https://api.aesoteric.ai/v1
- Documentación de la API: https://docs.aesoteric.ai
- Claves de API: https://app.aesoteric.ai/keys
- Portal del autor: https://aesoteric.ai
