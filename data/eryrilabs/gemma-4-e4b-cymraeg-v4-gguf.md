# EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF

## Resumen

Gemma 4 E4B Cymraeg v4 (GGUF) es una adaptación al galés (cymraeg) del modelo google/gemma-4-E4B-it, publicada por EryriLabs en formato GGUF cuantizado para su ejecución local con llama.cpp y LM Studio. El modelo parte de la base de Gemma 4 E4B, un transformer de aproximadamente 6,9 mil millones de parámetros totales con unos 4 mil millones efectivos por token, y añade un entrenamiento continuado en galés (43,8 millones de tokens en una pasada) seguido de ajuste supervisado (SFT) sobre un conjunto de datos de conversación en galés y inglés.

El objetivo es doble: ofrecer un modelo conversacional en galés de calidad utilizable en hardware de consumo (portátiles, móviles y placas tipo Raspberry Pi) y mantener al mismo tiempo el inglés del modelo base. La relevancia radica en que el galés es un idioma de bajos recursos, con muy pocos modelos abiertos comparables, y este proyecto publica además una evaluación ciega detallada y una comparativa directa con BangorAI/Mistral-7B-Cymraeg-Welsh-v2, el principal referente abierto en la categoría de 7B.

La versión GGUF se distribuye en tres cuantizaciones (Q8_0, Q6_K y Q4_K_M) con sumas sha256 y recuentos de corrupción en un archivo MANIFEST.json. El autor recomienda Q6_K o superior, y documenta una advertencia importante: el modelo requiere `--jinja` en llama.cpp para aplicar la plantilla de chat correcta y debe mantenerse el modo de pensamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con parámetros efectivos (~4B activos por token), modelo base google/gemma-4-E4B-it |
| Parametros totales | ~6,9 mil millones (8.134.102.314 según metadatos del Hub) |
| Parametros activos | ~4 mil millones efectivos por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un fine-tune conversacional del modelo base google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con aproximadamente 6,9B de parámetros totales y unos 4B efectivos por token. El entrenamiento se realizó en dos fases: primero un entrenamiento continuado en galés (CPT) con 43,8 millones de tokens en una sola pasada, y después un ajuste supervisado (SFT) para conversación. Los datos de entrenamiento provienen de cinco conjuntos de datos: HuggingFaceFW/fineweb-2, techiaith/cardiff-university-tm-en-cy, techiaith/llyw-cymru-cy-ogl, techiaith/cofnodycynulliad_en-cy y techiaith/banc-trawsgrifiadau-bangor.

La innovación técnica destacable es la eficiencia del entrenamiento en galés: con solo 43,8 millones de tokens de preentrenamiento continuado (una pasada), el modelo alcanza un 100 % de respuestas en el idioma solicitado en la evaluación de un solo turno, frente al 47,5 % del modelo base sin ajustar. El autor compara este cómputo con el de BangorAI/Mistral-7B-Cymraeg-Welsh-v2, que usó del orden de 412 millones de token-passes en galés (aproximadamente 9,4 veces más). No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en galés e inglés, con retención completa del inglés del modelo base (fluidez 5,0 y tarea 4,95 en la evaluación del autor).
- Conversaciones multi-turno: puntuación de 3,99/5 en la evaluación de 14 turnos fijos, frente a 1,97 del modelo base.
- Razonamiento y resolución de tareas en galés: puntuación de tarea de 2,70/5 en la evaluación de un solo turno.
- Modo de pensamiento (canal think de Gemma 4): disponible en la plantilla de chat, pero el autor recomienda mantenerlo desactivado (valor por defecto de la plantilla).
- Ejecución local sin conexión en llama.cpp y LM Studio, con cuantizaciones GGUF para presupuestos de memoria ajustados.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente conversacional en galés para uso personal o educativo: el modelo mantiene conversaciones multi-turno con una puntuación de 3,99/5 en la evaluación del autor y puede ejecutarse sin conexión en un portátil con llama.cpp, lo que lo hace adecuado para aulas o entornos con conectividad limitada.
- Aplicaciones de preservación lingüística: generación de texto y diálogo en galés en dispositivos de bajo consumo (móviles, placas tipo Raspberry Pi), gracias a que Q4_K_M requiere unos 5 GB de memoria y Q6_K unos 7 GB.
- Prototipado de interfaces conversacionales bilingües galés-inglés: el modelo responde en el idioma solicitado el 100 % de las veces en la evaluación de un solo turno y conserva el inglés del modelo base, lo que permite atender usuarios en ambos idiomas con un único modelo.
- Evaluación de modelos para idiomas de bajos recursos: el repositorio incluye un protocolo de evaluación ciega con LLM-as-judge, puntuaciones por respuesta y una comparativa directa con BangorAI/Mistral-7B-Cymraeg-Welsh-v2, útil como referencia metodológica para investigadores.
- Generación de contenido en galés con contexto recuperado: el modelo puede recibir hechos y contexto mediante el prompt de sistema o recuperación (RAG), aunque el autor advierte que tiende a sobrecitar el contexto largo; es adecuado para tareas donde los hechos se inyectan externamente.
- Despliegue en entornos sin conexión o con requisitos de privacidad: al ejecutarse localmente con llama.cpp o LM Studio, no requiere enviar datos a servicios en la nube, lo que encaja en escenarios con datos sensibles o conectividad intermitente.
- Investigación sobre entrenamiento continuado eficiente: la receta de 43,8M de tokens de CPT más SFT, con evaluación publicada, sirve como punto de partida replicable para adaptar modelos multilingües a idiomas de bajos recursos.

## Benchmarks y rendimiento

Evaluación ciega con LLM-as-judge (Opus), mismos prompts y ajustes para todos los brazos (nf4, pensamiento desactivado, greedy, 400 tokens máximos, sin prompt de sistema). El juez no es hablante nativo: los hallazgos estructurales son fiables, los juicios finos de idioma menos.

**Un solo turno, 40 prompts en galés**

| Modelo | Respuestas en el idioma solicitado | Fluidez /5 | Gramática /5 | Tarea /5 |
|---|---|---|---|---|
| gemma-4-E4B-it base | 47,5 % | 2,46 | 2,38 | 1,45 |
| v3 (solo SFT) | 97,5 % | 3,87 | 3,59 | 2,33 |
| v4 (CPT 43,8M tokens + SFT) | 100 % | 3,68 | 3,76 | 2,70 |

Comparativa por pares v4 frente a v3 (ciega): 23 victorias, 13 empates, 4 derrotas. El inglés se mantiene completo (fluidez 5,0, tarea 4,95). Las palabras inventadas en galés se reducen aproximadamente a la mitad respecto a v3.

**Multi-turno (14 turnos fijos, historial conservado, muestreo recomendado)**

| Modelo | Puntuación de conversación /5 |
|---|---|
| Base | 1,97 |
| v3 | 3,35 |
| v4 | 3,99 |

**Cuantización:** Q6_K obtuvo la puntuación más alta de las tres cuantizaciones en llama.cpp (fluidez 4,42, gramática 4,36); Q4_K_M no mostró daño medible; las tres cuantizaciones presentaron 0 tokens corruptos en el subconjunto propenso a corrupción.

**Comparativa con BangorAI/Mistral-7B-Cymraeg-Welsh-v2**

| | Este modelo (v4) | BangorAI 7B v2 |
|---|---|---|
| Parámetros | 6,9B totales, ~4B efectivos por token | 7B denso |
| Preentrenamiento continuado en galés | 43,8M tokens, 1 pasada | MADLAD galés, 2 épocas, del orden de 412M token-passes |
| Ratio | 1x | ~9,4x los tokens en galés, ~1,75x los parámetros activos |

La comparativa de un solo turno (40 prompts en galés y 20 en inglés) y multi-turno con BangorAI se detalla en la tarjeta del modelo base, pero los resultados completos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q6_K requiere unos 7 GB de memoria; Q4_K_M unos 5 GB; Q8_0 no tiene cifra explícita en la información disponible (el tamaño del repositorio es de 20,4 GB, que incluye las tres cuantizaciones).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí; el autor indica que el modelo es lo bastante pequeño para ejecutarse sin conexión en un portátil, un móvil o una placa tipo Raspberry Pi. No se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio. Comando de ejemplo: `llama-server -m gemma4-e4b-cymraeg-v4-Q6_K.gguf --jinja -c 4096 -ngl 99`. El flag `--jinja` es obligatorio; sin él, llama.cpp sustituye la plantilla de chat por una genérica, el canal de pensamiento de Gemma 4 nunca se cierra y las respuestas llegan con `content` vacío tras agotar el presupuesto de tokens. LM Studio ha mostrado el mismo fallo.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Ajustes de muestreo recomendados: temperature 0.3, top_p 0.9, min_p 0.05, repeat_penalty 1.05.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en galés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF | 6,9B totales, ~4B efectivos | No disponible | 100 % respuestas en idioma solicitado; fluidez 3,68; gramática 3,76; tarea 2,70 (un turno); 3,99/5 multi-turno | Apache 2.0 | Hugging Face (GGUF) |
| BangorAI/Mistral-7B-Cymraeg-Welsh-v2 | 7B denso | No disponible | Referente abierto en la clase 7B; resultados head-to-head parciales en la tarjeta del modelo base | No disponible en la información proporcionada | Hugging Face |
| google/gemma-4-E4B-it (base) | 6,9B totales, ~4B efectivos | No disponible | 47,5 % respuestas en idioma solicitado; fluidez 2,46; gramática 2,38; tarea 1,45 (un turno); 1,97/5 multi-turno | No disponible en la información proporcionada | Hugging Face |

El autor señala que techiaith (Universidad de Bangor) y BangorAI publican los únicos otros LLM abiertos en galés con los que comparar, y que sus conjuntos de datos abiertos forman parte de los datos de entrenamiento de este modelo.

## Limitaciones y advertencias

- Bucles de repetición ocasionales en respuestas largas y abiertas; se mitigan con `repeat_penalty`.
- Recuerdo factual débil (fechas, estadísticas): los hechos deben suministrarse mediante el prompt de sistema o recuperación (RAG).
- Con contexto recuperado largo, el modelo puede sobrecitar el contexto.
- Los hechos relacionados con fraude (números de contacto, nombres de organizaciones, rutas de denuncia) no deben confiarse a la memoria del modelo; deben inyectarse mediante el prompt de sistema o contexto recuperado (véase README-stopthinkfraud.md).
- El modo de pensamiento debe mantenerse desactivado; sin `--jinja` en llama.cpp las respuestas llegan vacías.
- La cuantización Q4_K_M se ofrece para presupuestos de memoria ajustados, no como opción por defecto; el autor recomienda Q6_K o superior cuando la precisión en galés importa.
- La evaluación se realizó con un juez LLM no nativo; los juicios finos de idioma son menos fiables y se solicita revisión por hablantes nativos.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia para uso comercial: la licencia declarada es Apache 2.0; no se documentan restricciones adicionales en la información proporcionada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF
- Modelo base del fine-tune: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Comparativa BangorAI: https://huggingface.co/BangorAI/Mistral-7B-Cymraeg-Welsh-v2
- Conjuntos de datos: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Conjuntos de datos: https://huggingface.co/datasets/techiaith/cardiff-university-tm-en-cy
- Conjuntos de datos: https://huggingface.co/datasets/techiaith/llyw-cymru-cy-ogl
- Conjuntos de datos: https://huggingface.co/datasets/techiaith/cofnodycynulliad_en-cy
- Conjuntos de datos: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
