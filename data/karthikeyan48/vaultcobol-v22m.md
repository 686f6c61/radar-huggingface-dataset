# karthikeyan48/vaultcobol-v22m

## Resumen

VaultCOBOL v22m es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.6-27B, desarrollado por el usuario karthikeyan48, especializado en tareas de completado, reparacion y traduccion de codigo COBOL. El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3.6-27B y su tokenizador, y despues aplicar los pesos del adaptador mediante `PeftModel.from_pretrained`. El repositorio ocupa 1,3 GB y contiene unicamente los pesos del adaptador y su configuracion.

El adaptador aplica LoRA de rango 64 sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en las 16 capas de atencion completa de las 64 capas de texto del modelo base, y sobre las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) en las 64 capas. El total de parametros del adaptador es de 318.767.104, distribuidos en 256 pares de matrices LoRA. El entrenamiento se realizo con AutoScientist instruction tuning usando alpha 128, dropout 0,05 y tasa de aprendizaje 0,0002 con schedule coseno, durante 4 epocas y 780 pasos, sobre un dataset de 15.837 conversaciones (9.577 de codigo y 6.260 de prosa).

La relevancia del modelo radica en su especializacion vertical: COBOL sigue siendo critico en sistemas bancarios y mainframe, y este adaptador mejora drasticamente el rendimiento del modelo base en tareas COBOL, pasando de 8/146 a 66/146 tareas en COBOLEval y de 0/120 a 117/120 en AgentHuntBench-Wide. No obstante, la model card indica explicitamente que el lanzamiento esta en pausa ("Release on hold") a la espera de confirmacion de licencia, derechos de entrenamiento y terminos de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B; rango 64 en proyecciones de atencion (16 capas full-attention de 64) y MLP (64 capas) |
| Parametros totales | 318.767.104 parametros de adaptador (256 pares de matrices LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (propuesta por defecto, pendiente de confirmacion por el propietario) |
| Formato de pesos | safetensors (adaptador PEFT); requiere modelo base Qwen/Qwen3.6-27B |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.6-27B, un transformer de 27.000 millones de parametros con 64 capas de texto, de las cuales 16 son de atencion completa. El LoRA de rango 64 se aplica a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en esas 16 capas, y a las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) en las 64 capas. El adaptador pesa 1.275.145.144 bytes (1,275 GB) y su SHA-256 es `de445449bf9b5e6c037a329dc4400562ea756155b9ba87d2713f58c945a01e52`.

El entrenamiento uso AutoScientist instruction tuning con alpha 128, dropout 0,05, tasa de aprendizaje 0,0002 y schedule coseno, durante 4 epocas y 780 pasos. El dataset de entrenamiento contiene 15.837 conversaciones (9.577 de codigo y 6.260 de prosa), cada una con campos `user` y `assistant`. La composicion por linaje de pipeline es: 48,03% de profesor (teacher), 39,21% reescrito por Adaption, 7,70% generado por Adaption, 2,85% publico y 2,22% de otro proyecto. El fichero de entrenamiento y el fichero del dataset v22 son identicos byte a byte (SHA-256 `3e35113b70bd54be3aadc3893ed4aca3198adc48520725cd99d300df7071efc6`).

Una innovacion tecnica destacable es el proceso de auditoria y filtrado aplicado antes de v22: se eliminaron 660 filas de codigo de v21d por problemas de cabeceras de llamada, casos limite fallidos e instrucciones contradictorias (Q58), 411 programas adicionales por fallos de estado obsoleto en llamadas repetidas sin CANCEL (Q60), 7.734 filas de prosa por repeticion (Q59) y 13 pasajes por permisos (Q61). Ademas, 5.414 continuaciones de v22 y 5.450 de v22code requieren un ensamblaje especifico (recortar el bloque desde `LINKAGE SECTION.` hasta la siguiente linea de comentario con `*` en columna 7 y reinsertarlo antes de `PROCEDURE DIVISION`) porque la concatenacion directa puede fallar.

## Capacidades

- Completado de codigo COBOL: genera continuaciones de programas COBOL respetando la estructura de divisiones (IDENTIFICATION, ENVIRONMENT, DATA, PROCEDURE).
- Reparacion de codigo COBOL: corrige errores en programas existentes, incluyendo problemas de estado obsoleto en llamadas repetidas sin CANCEL.
- Traduccion a COBOL: traduce logica de otros lenguajes o descripciones en prosa a codigo COBOL.
- Razonamiento multi-paso: el adaptador mejora tareas de agente (AgentHuntBench-Wide: 117/120 frente a 0/120 del modelo base).
- Generacion de texto en prosa tecnica: el dataset incluye 6.260 tareas de prosa, orientadas a documentacion y explicaciones tecnicas.
- Capacidades heredadas del modelo base Qwen3.6-27B: no se documentan explicitamente en la model card, pero el adaptador no las elimina.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Migracion de sistemas mainframe a COBOL moderno: el adaptador puede reparar y completar programas COBOL legacy, reduciendo el esfuerzo manual en proyectos de modernizacion bancaria donde el codigo tiene decadas de antiguedad.
- Generacion automatica de programas COBOL a partir de especificaciones: el modelo traduce descripciones en prosa a codigo COBOL funcional, util para equipos que documentan requisitos de negocio y necesitan prototipos rapidos.
- Revision y correccion de codigo en pipelines de CI: el adaptador puede integrarse en un pipeline que detecte errores de compilacion COBOL y proponga parches, dado que el modelo paso de 15 a 127 compilaciones exitosas en COBOLEval.
- Asistente de desarrollo para equipos de mainframe: integrado en un IDE o chat interno, el adaptador ayuda a desarrolladores COBOL a completar secciones repetitivas (DATA DIVISION, LINKAGE SECTION) y a corregir errores de sintaxis.
- Generacion de documentacion tecnica: con las 6.260 tareas de prosa del dataset, el modelo puede explicar programas COBOL existentes, generar comentarios y documentar interfaces de llamada.
- Automatizacion de tareas de agente sobre repositorios COBOL: el rendimiento de 117/120 en AgentHuntBench-Wide lo hace adecuado para agentes que deben navegar y modificar repositorios COBOL de forma autonoma.
- Formacion y evaluacion de desarrolladores: el modelo puede generar ejercicios COBOL y evaluar soluciones, aprovechando su capacidad de reparacion y traduccion.

## Benchmarks y rendimiento

| Modelo | COBOLEval | AgentHuntBench-Wide |
|---|---:|---:|
| Qwen3.6-27B (stock) | 8/146 (5,48%) | 0/120 |
| VaultCOBOL v22m | 66/146 (45,21%) | 117/120 |

Los resultados se obtuvieron con el mismo harness y decodificacion greedy para ambos modelos. El modelo stock no alcanzo el formato de respuesta requerido en AgentHuntBench-Wide dentro del limite de tokens. VaultCOBOL v22m gano 58 tareas y no perdio ninguna que el stock superase; las compilaciones exitosas pasaron de 15 a 127.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Qwen3.6-27B (27.000 millones de parametros) y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo base de 27B en precision completa se requiere hardware de datacenter (A100 80GB, H100); con cuantizacion de 4 bits podria caber en GPUs consumer de gama alta (RTX 4090 24GB), pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `PeftModel.from_pretrained` sobre el modelo base. No se documentan opciones de vLLM, llama.cpp, Ollama o TGI. La model card indica cargar el base explicitamente con codigo remoto deshabilitado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COBOLEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VaultCOBOL v22m (adaptador) | 318,8M adaptador sobre 27B base | No disponible | 66/146 | Apache-2.0 (pendiente confirmacion) | Hugging Face (release on hold) |
| Qwen3.6-27B (stock) | 27B | No disponible | 8/146 | No disponible | Base de referencia |
| v21code / v15 / v8large (mismo autor) | Adaptadores LoRA previos | No disponible | No disponible | No disponible | Entrenados antes de las eliminaciones de Q58-Q61 |

No se dispone de datos de benchmarks de v21code, v15 o v8large en la informacion proporcionada. La model card advierte que esos adaptadores se entrenaron antes de las eliminaciones de datos y no se han reentrenado.

## Limitaciones y advertencias

- Release on hold: la model card indica explicitamente que el lanzamiento esta en pausa. El propietario debe confirmar la licencia, los derechos de entrenamiento y exportacion, las rutas de profesor, los permisos de AtCoder y los terminos de redistribucion antes de publicar. La licencia Apache-2.0 es una propuesta por defecto, no confirmada.
- Sin prueba de carga local: la model card declara que no se ha realizado ninguna prueba de carga del modelo base ni de decodificacion ("No local base load or decoding smoke test is claimed").
- Sin estimacion independiente de errores post-eliminacion: los datos de error (11,33% en Q58, 8,00% en Q60) corresponden a revisiones manuales previas a las eliminaciones; no hay una estimacion independiente de errores en los ficheros finales.
- Ensamblaje obligatorio de continuaciones: 5.414 continuaciones de v22 y 5.450 de v22code requieren un procedimiento de ensamblaje especifico; la concatenacion directa puede fallar.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere Qwen/Qwen3.6-27B y su tokenizador, con verificacion de revision y compatibilidad.
- Repeticion y linaje: el dataset contiene grupos de prompts con hasta 1.217 chats en un grupo (v22) y 751 (v22code), y 9.311 chats en grupos de mas de 100 (v22). Esto puede introducir sesgos de repeticion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible explicitamente, pero al ser un modelo de generacion de codigo, existe riesgo de generar COBOL sintacticamente valido pero logicamente incorrecto.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: pendientes de confirmacion por el propietario; terceros mantienen sus propios terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthikeyan48/vaultcobol-v22m
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Write-up del juez: https://huggingface.co/karthikeyan48/vaultcobol-v22m/blob/main/WRITEUP.md
- Avisos legales: https://huggingface.co/karthikeyan48/vaultcobol-v22m/blob/main/NOTICE.md
- Grafico comparativo: https://huggingface.co/karthikeyan48/vaultcobol-v22m/resolve/main/charts/before_after.png
