# EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF

## Resumen

Gemma 4 E4B Cymraeg v4 (GGUF) es una familia de cuantizaciones GGUF de `EryriLabs/gemma-4-e4b-cymraeg-v4`, un ajuste fino conversacional en galés (cymraeg) del modelo `google/gemma-4-E4B-it`, con retención del inglés. Lo publica EryriLabs y está pensado para ejecutar un asistente en galés de forma local y sin conexión en portátiles, móviles o placas tipo Raspberry Pi mediante llama.cpp o LM Studio.

El modelo parte de una arquitectura Gemma 4 de 6,9B parámetros totales con unos 4B efectivos por token (los metadatos del Hub informan de 8.134.102.314 parámetros de pesos completos), y se distribuye en tres cuantizaciones (Q8_0, Q6_K y Q4_K_M) con licencia Apache 2.0. Su relevancia actual radica en que cubre un hueco poco poblado: modelos abiertos de calidad para una lengua de bajos recursos como el galés, con una evaluación comparativa frente a `BangorAI/Mistral-7B-Cymraeg-Welsh-v2` y validación explícita de cada cuantización frente a corrupción de salida.

La model card recomienda Q6_K (unos 7 GB de memoria) o superior; Q4_K_M (unos 5 GB) se ofrece para presupuestos de memoria ajustados, no como opción por defecto. El uso requiere `--jinja` en llama.cpp para aplicar la plantilla de chat correcta y mantener desactivado el canal de razonamiento ("etiquetas think").

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 4 (E4B, con parámetros efectivos por token); detalles internos no disponibles |
| Parámetros totales | 6,9B (según la model card); 8.134.102.314 según metadatos del Hub |
| Parámetros activos | Aproximadamente 4B efectivos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M (formato GGUF) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-4-E4B-it` en dos fases: preentrenamiento continuado (CPT) de 43,8 millones de tokens en galés en una pasada, seguido de ajuste supervisado (SFT). Los datos proceden de `HuggingFaceFW/fineweb-2` y de varios corpus del ecosistema Techiaith, como `techiaith/cardiff-university-tm-en-cy`, `techiaith/llyw-cymru-cy-ogl`, `techiaith/cofnodycynulliad_en-cy` y `techiaith/banc-trawsgrifiadau-bangor`. No se indica el uso de RLHF ni DPO.

La model card destaca la retención del inglés (fluidez 5,0 y tarea 4,95 en la evaluación) y una reducción aproximadamente a la mitad de palabras inventadas en galés respecto a la versión v3. Se mencionan mutaciones lingüísticas instaladas por el corpus (*i Gaerdydd*, *i Fangor*, *dy fore di*) que en v3 fallaban y ahora se resuelven correctamente. Cada cuantización se validó a temperatura 0 frente a un subconjunto de prompts propensos a corrupción, con sumas SHA-256 y recuentos en `MANIFEST.json`.

## Capacidades

- Generación de texto conversacional en galés e inglés, con cambio de idioma según el idioma solicitado en el prompt.
- Conversaciones multi-turno con historial (evaluada con 14 turnos fijos).
- Retención del inglés capacitada para mantener el uso bilingüe.
- Plantilla de chat compatible con llama.cpp mediante `--jinja` y con integración en LM Studio.
- Modo de razonamiento (canal think de Gemma 4) presente en la plantilla, pero se recomienda mantenerlo desactivado.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente; no disponible.

## Casos de uso

- Asistente de escritorio o portátil sin conexión en galés: con Q6_K (unos 7 GB) se puede ejecutar en llama.cpp o LM Studio para conversaciones multilingües en cy/en sin enviar datos a la nube.
- Aplicación en dispositivo móvil o placa embebida: la cuantización Q4_K_M (unos 5 GB) permite despliegue en dispositivos con memoria limitada para respuestas en galés donde no se exija máxima precisión lingüística.
- Atención ciudadana bilingüe en contextos galeses: el modelo conversa en galés e inglés según el idioma solicitado y mantiene el contexto en diálogos multirronda; las respuestas dependen de la ventana de contexto, que no está documentada.
- Generación de contenidos educativos o de divulgación en galés: útil para redactar borradores y variantes de texto en una lengua con pocos recursos, siempre con revisión humana por la tasa de palabras inventadas.
- Chat auxiliar con datos inyectados por recuperación: la model card indica que los hechos (fechas, estadísticas, números de contacto) deben suministrarse vía system prompt o contexto recuperado, lo que encaja en un patrón RAG para FAQ administrativas.
- Evaluación e investigación sobre LLM en lenguas de bajos recursos: el modelo y su protocolo de evaluación (blinding, LLM-as-judge) sirven como base reproducible para estudiar ajuste fino en galés frente a `BangorAI/Mistral-7B-Cymraeg-Welsh-v2`.

## Benchmarks y rendimiento

Evaluación con LLM-as-judge ciego (Opus), mismos prompts y ajustes para todos los brazos (nf4, razonamiento desactivado, codicioso, máximo 400 tokens, sin system prompt). El juez no es nativo, por lo que la card advierte que los juicios idiomáticos finos son menos fiables que los estructurales.

Turno único, 40 prompts en galés:

| Modelo | Respuestas en el idioma solicitado | Fluidez /5 | Gramática /5 | Tarea /5 |
|---|---|---|---|---|
| `gemma-4-E4B-it` original | 47,5 % | 2,46 | 2,38 | 1,45 |
| v3 (solo SFT) | 97,5 % | 3,87 | 3,59 | 2,33 |
| v4 (CPT 43,8M tokens + SFT) | 100 % | 3,68 | 3,76 | 2,70 |

Comparación por pares v4 frente a v3 (ciega): 23 victorias, 13 empates y 4 derrotas. En inglés se reporta fluidez 5,0 y tarea 4,95.

Multiturno (14 turnos fijos, con historial, muestreo recomendado):

| Modelo | Puntuación de conversación /5 |
|---|---|
| Original | 1,97 |
| v3 | 3,35 |
| v4 | 3,99 |

Cuantizaciones: Q6_K obtuvo la puntuación más alta de las tres en llama.cpp (fluidez 4,42, gramática 4,36); Q4_K_M no mostró daño medible; las tres cuantizaciones registraron 0 tokens corruptos en el subconjunto propenso a corrupción. La comparativa completa frente a `BangorAI/Mistral-7B-Cymraeg-Welsh-v2` se detalla en el repositorio base; la model card solo incluye el inicio de esa sección.

## Requisitos de hardware

- Memoria estimada según la model card: Q6_K unos 7 GB; Q4_K_M unos 5 GB; Q8_0 no se especifica, pero será superior a Q6_K.
- GPU recomendadas: no se indican modelos concretos; la card apunta a portátil, móvil y placas tipo Raspberry Pi como objetivos de despliegue.
- Cabida en GPU de consumo: no confirmado explícitamente; por tamaño de memoria, Q4_K_M y Q6_K encajan en GPUs de consumo con 8-16 GB, siempre que la longitud de contexto no sea grande.
- Opciones de despliegue: llama.cpp (`llama-server -m <modelo> --jinja -c 4096 -ngl 99`), LM Studio. No se documentan vLLM, TGI ni Ollama.
- Ajustes de muestreo recomendados: temperatura 0,3, top_p 0,9, min_p 0,05 y repeat_penalty 1,05.
- Latencia y throughput: no disponibles. El repo ocupa 20,4 GB en total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento en galés | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B Cymraeg v4 (este) | 6,9B totales, ~4B efectivos | No disponible | 43,8M tokens, 1 pasada | Apache 2.0 |
| BangorAI/Mistral-7B-Cymraeg-Welsh-v2 | 7B denso | No disponible | MADLAD Welsh, 2 épocas, orden de 412M token-passes | No disponible en la información proporcionada |
| gemma-4-E4B-it original | Como indican los metadatos: 8.134.102.314 | No disponible | Ninguno específico | No disponible en la información proporcionada |

La propia card califica a `BangorAI/Mistral-7B-Cymraeg-Welsh-v2` como el estándar de referencia abierto en la clase de 7B, al haber recibido aproximadamente 9,4 veces más tokens de galés y 1,75 veces más parámetros activos que este ajuste. No se han publicado los resultados completos del enfrentamiento en la información disponible.

## Limitaciones y advertencias

- Bucles de repetición ocasionales en respuestas largas y abiertas; la card indica que se mitiga con `repeat_penalty`.
- Recuerdo factual débil (fechas y estadísticas): los hechos deben aportarse mediante system prompt o recuperación.
- Tendencia a citar en exceso el contexto recuperado largo.
- No basar en la memoria del modelo datos sensibles de fraude (teléfonos, organismos, rutas de denuncia); deben inyectarse.
- La evaluación del juez LLM no es de un hablante nativo, por lo que los juicios de idiomaticidad fina son menos fiables y se pide revisión nativa.
- `--jinja` es obligatorio en llama.cpp: sin ella la etiqueta think de Gemma 4 nunca se cierra y las respuestas llegan con `content` vacío; LM Studio ha mostrado el mismo fallo. Mantener el razonamiento desactivado.
- Q4_K_M no es la opción por defecto recomendada para precisión en galés; revisar `MANIFEST.json` antes de confiar en ella.
- Contexto de ventana no documentado: no planificar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0 declarada, aunque conviene verificar los términos del modelo base de Google en su propia ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF
- Repositorio base (no cuantizado): https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Modelo base de Google: `google/gemma-4-E4B-it`
- Web del autor (EryriLabs): https://asiant.ai/
- Comparativa citada: https://huggingface.co/BangorAI/Mistral-7B-Cymraeg-Welsh-v2
- Datasets empleados: `HuggingFaceFW/fineweb-2`, `techiaith/cardiff-university-tm-en-cy`, `techiaith/llyw-cymru-cy-ogl`, `techiaith/cofnodycynulliad_en-cy`, `techiaith/banc-trawsgrifiadau-bangor`
- Documentos internos referenciados en el repo: `MANIFEST.json`, `README-DEPLOY.md`, `README-stopthinkfraud.md`, `eval/judgement_e4b_v4.md`, `eval/scores_e4b_v4.jsonl`
