# karthikeyan48/vaultcobol-v22m

## Resumen

VaultCOBOL v22m es un adaptador LoRA PEFT sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario karthikeyan48, orientado a tareas de COBOL: autocompletado, reparacion de codigo y traduccion. El repositorio contiene unicamente los pesos del adaptador (1,275 GB, 318.767.104 parametros en 256 pares de matrices LoRA) y su configuracion; no incluye el modelo base ni el tokenizador, que deben cargarse por separado.

El adaptador aplica LoRA de rango 64 sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en las 16 capas de atencion completa de las 64 capas de texto del base, y sobre las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) en las 64 capas. Se entreno con instruction tuning de AutoScientist sobre 15.837 conversaciones (9.577 de codigo y 6.260 de prosa), con alpha 128, dropout 0.05, learning rate 0.0002, schedule coseno, 4 epocas y 780 pasos.

Su relevancia es acotada pero concreta: demuestra que un adaptador pequeno puede multiplicar el rendimiento en COBOL de un modelo generalista, pasando de 8/146 a 66/146 tareas en COBOLEval y de 0/120 a 117/120 en AgentHuntBench-Wide, a costa de una caida en HumanEval (de 152/164 a 131/164). El propio autor marca la release como "on hold" pendiente de confirmar licencia, derechos de entrenamiento y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer (Qwen/Qwen3.6-27B) |
| Parametros totales | 318.767.104 parametros de adaptador (256 pares de matrices LoRA) |
| Parametros activos | No aplica (no es MoE; el adaptador se suma al base denso) |
| Longitud de contexto | No disponible (heredada del base Qwen/Qwen3.6-27B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (propuesta por defecto, pendiente de confirmacion por el propietario) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre Qwen/Qwen3.6-27B. Las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) se adaptan en las 16 capas de atencion completa de las 64 capas de texto, mientras que las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) se adaptan en las 64 capas. El entrenamiento empleo AutoScientist instruction tuning con alpha 128, dropout 0.05, learning rate 0.0002, schedule coseno, 4 epocas y 780 pasos. Los pesos del adaptador ocupan 1.275.145.144 bytes (1,275 GB) y tienen SHA-256 `de445449bf9b5e6c037a329dc4400562ea756155b9ba87d2713f58c945a01e52`.

El dataset de entrenamiento es exactamente el archivo publicado `v22/train.jsonl` (15.837 chats, SHA-256 `3e35113b70bd54be3aadc3893ed4aca3198adc48520725cd99d300df7071efc6`), con 9.577 tareas de codigo y 6.260 de prosa. La composicion por linaje de pipeline es: 48,03 % teacher, 39,21 % reescrito por Adaption, 7,70 % generado por Adaption, 2,85 % publico y 2,22 % de otro proyecto. El autor documenta auditorias previas (Q58, Q59, Q60, Q61) que eliminaron filas por errores de cabeceras, casos limite fallidos, instrucciones contradictorias, repeticion y permisos; el archivo final v22 no tiene exclusiones de esas categorias. No se declara una estimacion independiente de errores post-eliminacion.

## Capacidades

- Autocompletado de codigo COBOL.
- Reparacion de programas COBOL con errores.
- Traduccion de codigo hacia y desde COBOL.
- Razonamiento sobre estructuras COBOL (divisiones, `LINKAGE SECTION`, `PROCEDURE DIVISION`).
- Generacion de texto en general, heredada del modelo base Qwen/Qwen3.6-27B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente evidenciado por AgentHuntBench-Wide (117/120), sin detalles de mecanismo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Migracion de sistemas legacy COBOL: el adaptador puede traducir rutinas COBOL a otros lenguajes o reescribir programas antiguos, aprovechando su especializacion demostrada en COBOLEval (66/146 frente a 8/146 del base).
- Reparacion automatizada de codigo COBOL en pipelines de mantenimiento: el modelo puede recibir un programa con errores de compilacion y proponer correcciones, dado que las compilaciones exitosas subieron de 15 a 127 en la evaluacion del autor.
- Asistencia a desarrolladores en entornos bancarios y de seguros: autocompletado de `PROCEDURE DIVISION` y secciones de datos con contexto de cabeceras `LINKAGE SECTION`, tarea para la que el adaptador fue entrenado especificamente.
- Generacion de pruebas y casos limite para programas COBOL: el modelo puede producir casos de prueba a partir de la logica del programa, aunque el autor advierte que pasar los tests disponibles puede no detectar todos los errores.
- Agentes de analisis de codigo en entornos mainframe: el rendimiento en AgentHuntBench-Wide (117/120) sugiere utilidad en tareas de seguimiento de instrucciones sobre repositorios COBOL.
- Formacion y documentacion tecnica: generacion de explicaciones en prosa sobre fragmentos COBOL, apoyandose en las 6.260 tareas de prosa del dataset de entrenamiento.
- Evaluacion comparativa de adaptadores especializados: el propio autor lo usa como referencia frente al base stock en COBOLEval y AgentHuntBench-Wide.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el mismo harness y decodificacion greedy para ambos modelos:

| Modelo | COBOLEval | AgentHuntBench-Wide | HumanEval |
|---|---:|---:|---:|
| Qwen3.6-27B (stock) | 8/146 | 0/120 | 152/164 |
| VaultCOBOL v22m | 66/146 | 117/120 | 131/164 |

El adaptador gana 58 tareas en COBOLEval y no pierde ninguna que el base superase; las compilaciones pasan de 15 a 127. En AgentHuntBench-Wide, el base no alcanzo el formato de respuesta requerido dentro del limite de tokens. HumanEval (Python general) baja de 152/164 a 131/164 como consecuencia de la especializacion en COBOL. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 1,275 GB y debe sumarse a la VRAM necesaria para el modelo base Qwen/Qwen3.6-27B (27.000 millones de parametros), que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; depende del base de 27B y de la cuantizacion elegida, no especificada.
- Opciones de despliegue: carga mediante `PeftModel.from_pretrained` sobre el base con codigo remoto deshabilitado; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COBOLEval | AgentHuntBench-Wide | HumanEval | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen3.6-27B (stock) | 27B (base) | No disponible | 8/146 | 0/120 | 152/164 | No disponible |
| VaultCOBOL v22m | 27B + 318,8M adaptador | No disponible | 66/146 | 117/120 | 131/164 | Apache-2.0 (propuesta) |
| Otros adaptadores COBOL comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa publicada es frente al modelo base stock. No se dispone de datos de otros adaptadores o modelos especializados en COBOL en la informacion proporcionada.

## Limitaciones y advertencias

- Release en pausa: el propietario debe confirmar licencia, derechos de entrenamiento y exportacion, rutas de teacher, permisos de AtCoder y terminos de redistribucion antes de publicar; los terminos de terceros siguen siendo independientes.
- La licencia Apache-2.0 es una propuesta por defecto para las contribuciones del adaptador, no una confirmacion definitiva.
- No se ha realizado una prueba local de carga del base ni de decodificacion ("No local base load or decoding smoke test is claimed").
- El adaptador no incluye el modelo base ni el tokenizador; hay que verificar revision y compatibilidad del tokenizador antes de usarlo.
- La configuracion del proveedor hace referencia a `togethercomputer/Qwen3.6-27B`, distinto del base declarado `Qwen/Qwen3.6-27B`; hay que validar la correspondencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor advierte que pasar los tests disponibles puede no detectar errores.
- No existe una estimacion independiente de errores post-eliminacion para los archivos finales v22 y v22code.
- 5.414 continuaciones de v22 y 5.450 de v22code requieren un ensamblado manual especifico (cortar el bloque desde `LINKAGE SECTION.` hasta la siguiente linea de comentario con `*` en columna 7 e insertarlo antes de `PROCEDURE DIVISION`); la concatenacion directa puede fallar.
- Repeticion y linaje: v22 tiene 9.311 chats en grupos de prompt de mas de 100 y 2.915 patrones de evidencia en prosa; v22code tiene 8.045 y 1.837 respectivamente. Tareas distintas pueden compartir estructura y redaccion similar tras los filtros.
- Caida de rendimiento en Python general: HumanEval baja de 152/164 a 131/164 por la especializacion en COBOL.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingue.
- Los adaptadores v8large, v15 y v21code se entrenaron antes de las eliminaciones de Q58-Q61 y no se ven afectados por los filtros posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeyan48/vaultcobol-v22m
- Write-up del autor: WRITEUP.md (referenciado en la model card, sin URL absoluta en la informacion disponible)
- Avisos legales: NOTICE.md (referenciado en la model card, sin URL absoluta en la informacion disponible)
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.6-27B
- Modelo base referenciado en la configuracion del proveedor: https://huggingface.co/togethercomputer/Qwen3.6-27B
