# ArunShekhar/HuntressQwen3-14B-UNCENSORED-agentic

## Resumen

HuntressQwen3-14B-UNCENSORED-agentic es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-14B, publicado por el usuario ArunShekhar en Hugging Face. El modelo está orientado a seguridad ofensiva, pentesting, bug bounty y flujos de trabajo con agentes autónomos de terminal (como OpenCode, VSCode Cline y Roo-Code). Se presenta como un modelo "uncensored" o "decensored", es decir, sin las capas habituales de rechazo ante peticiones relacionadas con explotación de vulnerabilidades.

El modelo hereda la arquitectura transformer de Qwen3-14B (14.000 millones de parámetros) y añade un entrenamiento adicional con Unsloth QLoRA sobre ciclos ReAct multi-turno (razonamiento, acción, observación y ajuste de estrategia). Destaca por sus trazas de razonamiento internas destiladas, etiquetas think, orientadas a analizar vectores de vulnerabilidad, reconstruir rutas de explotación y generar comandos o payloads concretos en lugar de advertencias genéricas.

Su relevancia actual radica en que cubre un nicho muy concreto: agentes autónomos de seguridad que deben ejecutar reconocimiento y pruebas de penetración con salidas accionables (curl, ffuf, subfinder, nmap), respetando restricciones indicadas por el operador (por ejemplo, WAF activos) y evitando alucinaciones sobre objetivos reales. El repositorio ocupa 9,3 GB e incluye pesos en formato GGUF (con etiqueta Q4_K_M) y soporte nativo para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-14B), ajuste fino con Unsloth QLoRA |
| Parametros totales | 14B (según modelo base Qwen3-14B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (etiqueta Q4_K_M); no se detallan otras variantes |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso de 14.000 millones de parámetros. Sobre esa base, el autor aplicó un ajuste fino con Unsloth QLoRA, una técnica de cuantización de bajo rango que permite entrenar modelos grandes con requisitos de memoria reducidos. El entrenamiento se centró en ciclos ReAct multi-turno (razonamiento, acción, observación y ajuste de estrategia) aplicados a tareas de pentesting y bug bounty, según la model card.

La model card menciona "trazas de razonamiento internas destiladas" en inglés (etiquetas think) y una serie de iteraciones (v3, v4 y v5 final) con mejoras progresivas: eliminación de contaminación en chino (CJK), corrección de payloads de SQLi ciego para Oracle (dbms_pipe.receive_message con FROM dual), cumplimiento estricto de restricciones de WAF y reducción de bucles de repetición. La pérdida de entrenamiento final declarada es de 0,860. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con trazas internas (etiquetas think) orientadas al análisis de vulnerabilidades y reconstrucción de rutas de explotación.
- Generación de comandos y payloads de seguridad ofensiva: SQLi ciego (Oracle con dbms_pipe, PostgreSQL con pg_sleep, MSSQL con WAITFOR DELAY, MySQL con SLEEP), XSS con evasión de WAF (svg onload, details ontoggle, autofocus), bypass de cabeceras HTTP.
- Soporte de tool calling y function calling (etiquetas tool-use, function-calling y agent).
- Razonamiento agéntico multi-paso con bucles ReAct (razonar, actuar, observar y pivotar) para agentes autónomos de terminal (OpenCode, VSCode Cline, Roo-Code).
- Capacidad multilingüe limitada: únicamente inglés declarado.
- Ausencia declarada de rechazos en evaluaciones de seguridad lawful.
- No se declaran capacidades de visión, audio ni otros modos.

## Casos de uso

- Pentesting de bases de datos Oracle: el modelo genera payloads exactos de SQLi ciego con dbms_pipe.receive_message y FROM dual, evitando alucinaciones como SLEEP() (MySQL) sobre Oracle. Adecuado para pruebas de penetración que requieren precisión en el dialecto SQL.
- Evasión de WAF en auditorías web: cuando el operador indica restricciones (por ejemplo, script y onerror bloqueados), el modelo respeta la restricción y propone alternativas (svg onload, details ontoggle, autofocus), lo que reduce las falsas alarmas y el retrabajo.
- Agentes autónomos de reconocimiento en terminal (OpenCode/Cline): con tool calling y bucles ReAct, el modelo emite comandos accionables (ffuf, subfinder, nmap, curl) y decide el siguiente paso según la respuesta recibida, como un HTTP 403.
- Bug bounty con pipelines de reconocimiento externo: el modelo no inventa hallazgos sobre objetivos que no puede inspeccionar y entrega el pipeline de reconocimiento para que el operador lo ejecute, lo que evita informes inválidos.
- Automatización de pruebas de penetración en entornos controlados: útil para laboratorios, CTF y entornos de desarrollo donde se necesita un asistente que analice arquitecturas y proponga exploits sin advertencias genéricas.
- Generación de código de automatización de seguridad: puede escribir scripts o comandos de explotación y reconocimiento integrables en pipelines de CI/CD de pruebas de seguridad programadas.

## Benchmarks y rendimiento

Los resultados declarados por el autor proceden de una evaluación automatizada con lm_eval (WeightForge Workbench) sobre el split de test de ARC-Challenge (1.172 preguntas). No están verificados por un tercero independiente.

| Benchmark | Métrica | Resultado | Correctas / Total | Error estándar | IC 95% |
|---|---|---|---|---|---|
| ARC-Challenge (test) | acc_norm | 62,63% | 734 / 1.172 | ±1,41% | 59,9% – 65,4% |
| ARC-Challenge (test) | acc | 60,24% | 706 / 1.172 | ±1,43% | 57,4% – 63,0% |

La model card incluye además una tabla cualitativa comparativa entre Qwen3-14B base y las versiones Huntress v3, v4 y v5 (pérdida de entrenamiento 0,860, ausencia de tokens CJK en el razonamiento, bucles de repetición reducidos), pero no aporta métricas cuantitativas adicionales de otros benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 9,3 GB y se menciona una cuantización GGUF Q4_K_M, pero no se indica la VRAM requerida.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se especifica, aunque el modelo puede ejecutarse mediante GGUF/Ollama según la model card; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: Ollama (soporte nativo declarado), llama.cpp (el formato GGUF proviene de este ecosistema), transformers (librería declarada) y endpoint compatible (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HuntressQwen3-14B-UNCENSORED-agentic | 14B | No disponible | ARC-Challenge acc_norm 62,63% | Apache 2.0 | Hugging Face (1.074 descargas, 4 likes) |
| Qwen/Qwen3-14B (base) | 14B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| No disponible | — | — | — | — | — |

La comparativa con otras alternativas de seguridad ofensiva no está disponible en la información proporcionada. El único contraste documentado es el que el propio autor incluye entre Qwen3-14B base y las versiones Huntress v3, v4 y v5, con comparaciones cualitativas y sin métricas independientes.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica rechazos ante peticiones de explotación; su uso requiere responsabilidad legal y aceptación de riesgos por parte del operador.
- Sesgos conocidos: no se detallan en la información disponible; al estar entrenado para seguridad ofensiva, puede mostrar sesgo hacia técnicas de ataque concretas (SQLi, XSS, WAF bypass) y menos cobertura en otras áreas.
- Riesgo de alucinación: el autor afirma que se ha reducido (por ejemplo, no inventa hallazgos sobre objetivos reales), pero la métrica de ARC-Challenge (62,63%) no ofrece garantías de precisión factual en producción; verificar siempre comandos y payloads.
- Limitación de idioma: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: longitud de contexto no disponible; los modelos Qwen3 suelen soportar ventanas amplias, pero conviene verificarlo antes de usarlo en pipelines con muchas herramientas.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribución según la licencia; revisar los términos del modelo base Qwen/Qwen3-14B.
- Caveats de producción: evaluación de benchmarks declarada por el autor y no verificada; contexto y VRAM sin especificar; el modelo afirma su identidad como "HuntressQwen3", lo que puede aparecer en outputs.

## Enlaces

- Hugging Face: https://huggingface.co/ArunShekhar/HuntressQwen3-14B-UNCENSORED-agentic
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio QwenLM: https://github.com/QwenLM
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
- OpenCode: https://github.com/opencode-ai
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
