# CaryPalmer/Kintsugi-27B

## Resumen

Kintsugi-27B es una cuantización extrema del modelo Qwen/Qwen3.8-27B, publicada por el usuario CaryPalmer bajo licencia Apache-2.0. Se distribuye como un archivo GGUF de aproximadamente 2,47 bits por peso que, según la model card, permite ejecutar el modelo completo con su ventana de contexto de 262.144 tokens en una única GPU de 12 GB de VRAM. El objetivo declarado es ofrecer una alternativa de despliegue local para tareas de agente y tool calling sin renunciar a la longitud de contexto del modelo original.

La propuesta técnica se apoya en tres piezas: pesos ajustados (fits) propios derivados de los pesos BF16, una cabeza de salida de 8 bits y una asignación de bits por matriz basada en el esquema publicado L0xRE-V2 de YourHighnessLA. El autor documenta pruebas de agente (AppWorld, BFCL v3), recuperación en contexto largo (needles a 245k tokens), fidelidad frente a BF16 y velocidad de decodificación en una RTX 4070.

Es relevante ahora porque demuestra que un modelo de 27B con contexto de 256k puede caber en hardware de consumo, algo que normalmente requiere GPUs de 80 GB o más. No obstante, conviene tratar las cifras de la model card como resultados autoinformados por el autor, no replicados de forma independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 6.758.409.216 (según safetensors del repo); la nomenclatura comercial indica 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF a ~2,47 bits por peso (asignación mixta 2/3 bits por matriz); cabeza de salida en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Kintsugi-27B-12G.gguf`); repo de 22,2 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso del que no se detallan en la información proporcionada ni la composición del dataset ni las fases de alineación (RLHF/DPO). Kintsugi-27B no es un reentrenamiento: es una cuantización post-entrenamiento. Los pesos se obtienen mediante un único ajuste por matriz con hiperparámetros fijos y sin muestreo de semillas, seleccionado exclusivamente por divergencia KL respecto a BF16, nunca por puntuación en tareas. La cabeza de salida de 8 bits también se eligió por KL.

La asignación de bits (qué matrices reciben 2 bits y cuáles 3) reutiliza el esquema publicado L0xRE-V2 de YourHighnessLA sin modificaciones. El autor declara explícitamente que ninguna parte del archivo se alteró para mejorar un benchmark, y documenta qué conjuntos se usaron para tomar decisiones (marcados como "No" o "Fresh seeds" en su tabla). Se menciona además decodificación especulativa con MTP (multi-token prediction) y lookup, y un proyector de visión opcional para entrada de imágenes.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (`KINTSUGI_EFFORT`: `low`, `medium`, `xhigh`).
- Tool calling y function calling: evaluado en BFCL v3 multi-turn (800 entradas) y en AppWorld.
- Uso como agente con trazas largas: mantiene reglas de system prompt tras hasta 237k tokens de traza propia.
- Recuperación en contexto largo: needles y copias exactas de código a 245k tokens.
- Generación de código: HumanEval en modo de pensamiento medio.
- Integración con arneses de codificación: Claude Code, OpenAI Codex, Pi y OpenCode.
- Visión (opcional): mediante un proyector externo, evaluado con 19/20 en su conjunto de prueba.
- API compatible con OpenAI en `http://127.0.0.1:8080/v1`.

## Casos de uso

- Agentes autónomos de larga duración: el modelo conserva reglas de sistema tras más de 200k tokens de traza, lo que permite ejecutar bucles de agente con historial extenso sin perder instrucciones persistentes.
- Asistentes de codificación en local: se integra con Claude Code, Codex, Pi y OpenCode a través de la API compatible con OpenAI, con 5/6 tareas resueltas en cada arnés según el autor.
- Análisis de repositorios completos: con 262k tokens de contexto puede ingerir múltiples archivos y responder preguntas cruzadas sin trocear el código.
- Tool calling en producción: los resultados de BFCL v3 multi-turn y AppWorld indican que puede gestionar cadenas de llamadas a funciones con argumentos estructurados.
- Despliegue en estaciones de trabajo con GPU de consumo: una RTX 4070 de 12 GB ejecuta el modelo completo con contexto largo, útil para equipos sin acceso a clúster.
- Recuperación documental sobre corpus extensos: la prueba de needles a 245k tokens sugiere uso en RAG con ventanas muy amplias en lugar de chunking agresivo.
- Restauración de conversaciones guardadas: recupera una conversación de 245k tokens en 2,8 s, adecuado para sesiones persistentes.
- Procesamiento de imágenes con documentación: el proyector opcional permite tareas multimodales ligeras junto al texto.

## Benchmarks y rendimiento

| Prueba | Resultado | Conjunto retenido |
|---|---|---|
| AppWorld agent tasks (semillas 102 y 103) | 294/336; mismos pesos en setup BF16: 295; BF16: 293 (p = 0,88) | Semillas nuevas |
| BFCL v3 multi-turn tool use (800 entradas) | 507/800 vs BF16 461 en el mismo setup (+46, p = 0,0006) | Primera ejecución tras congelar el archivo |
| Reglas de system prompt tras 237k tokens | 5/5 mantenidas, sin degradación | Sí |
| HumanEval (pensamiento medio) | 161/164 | No (puerta de release ≥ 158) |
| Needles + copias exactas a 245k tokens | 24/24 y 20/20 | No (puerta de release) |
| Fidelidad a BF16 (golden set público, primera mitad) | top-1 90,8 %, KL media 0,058, ratio PPL 1,035 | No |
| Decodificación en RTX 4070 a 64k/117k/200k/245k | 67/59/49/31 tokens por segundo | Velocidad |
| Restaurar conversación de 245k tokens | 2,8 s | Velocidad |
| Claude Code, OpenAI Codex, Pi, OpenCode | 5/6 tareas cada uno, sin tool calls malformadas | No |
| Imágenes (proyector opcional) | 19/20; llama.cpp con Qwen Q8_0: 19/20 | No |

Todas las cifras proceden de la model card del autor y no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM: aproximadamente 12 GB para el archivo GGUF completo con contexto de 262k tokens, según el autor.
- GPU NVIDIA soportadas: RTX 20/30/40/50 (12 GB o más), H100 y H200 (Hopper, desde v1.1.2). Se mencionan también Blackwell, Turing, Ada y Ampere en las etiquetas.
- Apple Silicon: probado en un M5 Max de 48 GB; equipos de 16 GB y M1-M4 sin probar.
- Controladores: NVIDIA 580+ en Windows, 570+ en Linux con glibc 2.34+ (Ubuntu 22.04/24.04).
- Despliegue: bundle propio con servidor compatible con OpenAI (`start-server.ps1` / `start-server.sh`), kit de macOS (`run.sh install`, `chat`, `serve`). No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Rendimiento: 31-67 tokens/s en RTX 4070 según longitud de contexto; restauración de caché de 245k tokens en 2,8 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintsugi-27B | 6,76B (nominal 27B) | 262.144 | GGUF ~2,47 bits | Apache-2.0 | Hugging Face + GitHub Releases |
| Qwen3.8-27B (BF16) | Nominal 27B | 262.144 (heredado) | BF16 | Según modelo base (no disponible) | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.8-27B | Nominal 27B | Variable | 4-8 bits típicos | Según autor | No disponible en esta ficha |

La comparación directa con alternativas de cuantización extrema (por ejemplo, esquemas de 2 bits de otras comunidades) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks son autoinformadas por el autor; no se ha encontrado replicación independiente en la información disponible.
- La cuantización a ~2,47 bits implica pérdida de fidelidad frente a BF16: top-1 del 90,8 % y KL media de 0,058 en el golden set, lo que puede degradar tareas fuera de las evaluadas.
- El autor reconoce que sus conjuntos de puerta (HumanEval, needles, imágenes) no son held-out, por lo que solo demuestran que el archivo funciona, no que generalice a tareas nuevas.
- Idiomas soportados no documentados; el comportamiento multilingüe heredado de Qwen no está verificado para esta cuantización.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización agresiva.
- Soporte de hardware limitado: Apple Silicon solo probado en M5 Max; M1-M4 y equipos de 16 GB sin validar.
- El ecosistema de despliegue es específico del bundle del autor; no hay evidencia de compatibilidad con vLLM, TGI u Ollama.
- La licencia Apache-2.0 del artefacto no exime de verificar la licencia y condiciones del modelo base Qwen3.8-27B para uso comercial.
- El proyector de visión es opcional y externo; su calidad fuera del conjunto de prueba del autor no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/CaryPalmer/Kintsugi-27B
- Repositorio GitHub: https://github.com/professorpalmer/Kintsugi-27B
- Releases (bundles Windows/Linux): https://github.com/professorpalmer/Kintsugi-27B/releases/latest
- Benchmarks: https://github.com/professorpalmer/Kintsugi-27B/blob/main/benchmarks/README.md
- BFCL: https://github.com/professorpalmer/Kintsugi-27B/blob/main/benchmarks/bfcl/README.md
- Estudio de persistencia en profundidad: https://github.com/professorpalmer/Kintsugi-27B/blob/main/research/persistence-at-depth/README.md
- Arneses: https://github.com/professorpalmer/Kintsugi-27B/blob/main/harnesses/README.md
- Bundle: https://github.com/professorpalmer/Kintsugi-27B/blob/main/bundle/README.md
- Guía macOS: https://github.com/professorpalmer/Kintsugi-27B/blob/main/mac/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
