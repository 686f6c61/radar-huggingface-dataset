# Alliiance/noisy-rlvr-models

## Resumen

Noisy RLVR models es una coleccion de puntos de control (checkpoints) publicada por Alliiance que estudia el aprendizaje por refuerzo con recompensas verificables (RLVR) en escenarios donde una parte de las etiquetas de referencia son incorrectas. El repositorio agrupa 13 modelos derivados de Qwen3-4B (y Qwen3-4B-Base en el caso de la familia `bird/base-*`), todos con 4.000 millones de parametros, entrenados con GRPO y tecnicas de destilacion on-policy (OPD) sobre dos dominios: rompecabezas logicos del conjunto SynLogic-Fixed y generacion de SQL sobre bases de datos (BIRD y ReViSQL).

El proyecto resulta relevante porque cuantifica experimentalmente cuanto se pierde al entrenar con etiquetas ruidosas y como recuperar rendimiento combinando un profesor entrenado sobre datos corregidos con un estudiante entrenado sobre datos ruidosos. En SynLogic-Fixed, el modelo sin entrenar obtiene 0,102 de mean@8 y el mejor checkpoint con etiquetas limpias alcanza 0,691; en BIRD mini-dev el mejor checkpoint alcanza 0,767 de mean@16 frente a 0,668 del entrenado con etiquetas originales.

El repositorio pesa 169 GB porque contiene todos los checkpoints, en su mayoria en fp32, junto con el tokenizer y las configuraciones. Cada subcarpeta es un modelo Hugging Face cargable de forma independiente con `transformers` o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (base Qwen3-4B; arquitectura interna detallada no disponible en la informacion proporcionada) |
| Parametros totales | 4.000 millones (heredados de Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los checkpoints se publican en bf16 y fp32; no se listan formatos GGUF o cuantizados) |
| Idiomas soportados | No disponible; el entrenamiento se centra en ingles para SynLogic y en SQL para BIRD |
| Licencia | No disponible: el autor indica explicitamente que no ha elegido licencia para estos modelos; el modelo base Qwen3 es Apache-2.0 y BIRD es CC BY-SA 4.0 |
| Formato de pesos | safetensors (con config y tokenizer en cada carpeta) |

## Arquitectura y entrenamiento

Los modelos parten de `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`) y, en la familia `bird/base-*`, de `Qwen/Qwen3-4B-Base` (revision `906bfd4b4dc7f14ee4320094d8b41684abff8539`). Todos se emplean con la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (`enable_thinking=False`). El metodo de entrenamiento es RLVR con GRPO sobre funciones de recompensa verificables: coincidencia exacta con la respuesta de referencia en SynLogic y execution match sobre el conjunto BIRD en text-to-SQL.

En SynLogic-Fixed (14 tareas, 7.146 preguntas de entrenamiento y 375 de validacion) se comparan tres regimenes: un profesor entrenado con 358 preguntas de las cuales el 10 % tiene la etiqueta incorrecta (paso 200, 0,472 de mean@8); un estudiante entrenado con las 7.146 preguntas con el 50 % de etiquetas erroneas (paso 220, 0,384); y un modelo de referencia entrenado con todas las etiquetas limpias (paso 480, 0,691). Profesor y estudiante son los extremos de los experimentos de destilacion on-policy, en los que el estudiante recibe la distribucion del profesor sobre sus propias trayectorias.

En BIRD se entrenan modelos sobre distintos conjuntos: 1.974 preguntas con etiquetas corregidas (`teacher-clean-230`), 8.580 preguntas con las etiquetas originales de BIRD (`noisy-original-190`), y variantes del split Dev1 que combinan etiquetas corregidas, etiquetas originales y filtrado por mediana (por ejemplo, `dev1-median-filter-210`, que anade 1.354 preguntas que el profesor Dev1 respondio correctamente en 32 de 32 muestras). La destilacion on-policy usa como profesor el checkpoint entrenado con etiquetas corregidas y como estudiante el entrenado con etiquetas ruidosas; el resultado `opd-noclip-70` mantiene las etiquetas del estudiante pero transfiere el comportamiento del profesor tras solo 70 pasos. Se indica que los checkpoints `bird/base-*` corresponden a los mejores pasos hasta 239 y 300 de ejecuciones que seguian entrenando.

## Capacidades

- Generacion de texto autoregresiva con la plantilla de chat de Qwen3 y modo de razonamiento desactivado (`enable_thinking=False`).
- Razonamiento simbolico y resolucion de rompecabezas logicos de 14 tareas del conjunto SynLogic (evaluadas con muestreo a temperatura 0,6 y hasta 4.096 tokens de respuesta).
- Generacion de SQL a partir de esquemas y preguntas en lenguaje natural, evaluada con execution match sobre BIRD mini-dev (497 preguntas corregidas) y ReViSQL (374 preguntas retenidas).
- Capacidades generales heredadas de Qwen3-4B (multilingue, codigo, matematicas); no se documentan en la informacion proporcionada.
- No se documenta soporte de tool calling, agentes, vision, audio ni decodificacion especulativa.
- Los modelos `bird/base-*` requieren usar los tokens de parada `[151643, 151645]` (`<|endoftext|>`, `<|im_end|>`) al generar, ya que su configuracion de generacion solo incluye el primero.

## Casos de uso

- Investigacion sobre aprendizaje por refuerzo con recompensas ruidosas: los checkpoints permiten reproducir las comparaciones entre profesor limpio, estudiante ruidoso y destilacion on-policy, y analizar la curva de recuperacion del rendimiento con solo decenas o cientos de pasos de GRPO.
- Generacion de SQL sobre bases de datos reales: `bird/opd-noclip-70` o `bird/teacher-clean-230` pueden integrarse en un asistente de consultas para obtener SQL ejecutable con 0,767 y 0,759 de mean@16 respectivamente en BIRD mini-dev, con 4 B de parametros.
- Recuperacion de modelos entrenados con anotaciones imperfectas: el resultado de `opd-noclip-70` (0,785 de mean@4 en validacion) demuestra que la destilacion desde un profesor corregido eleva al estudiante ruidoso sin necesidad de reetiquetar el conjunto completo, util en equipos con presupuesto de etiquetado limitado.
- Filtrado activo de datos: la estrategia `dev1-median-filter-210`, que conserva preguntas respondidas correctamente 32 de 32 veces por el profesor, sirve como metodo de seleccion de datos para conjuntos parcialmente etiquetados.
- Evaluacion y benchmarking de tecnicas RLVR: los checkpoints de SynLogic-Fixed permiten medir el impacto de la tasa de ruido (10 % frente a 50 %) en un entorno de verificacion exacta y controlado.
- Resolucion de tareas logicas estructuradas: el modelo `full-clean-500` alcanza 0,691 de mean@8 en SynLogic-Fixed, util como componente de sistemas que requieren validar razonamiento simbolico antes de escalar a modelos de mayor tamano.
- Servicio de inferencia mediante vLLM: el autor indica que `model_dir` funciona directamente con vLLM, lo que facilita desplegar cualquiera de los checkpoints como endpoint compatible con la API de OpenAI en un solo GPU.

## Benchmarks y rendimiento

SynLogic-Fixed: validacion mean@8 (8 muestras, temperatura 0,6, 4.096 tokens de respuesta). Referencia sin entrenar: Qwen3-4B con 0,102.

| Checkpoint | Datos de entrenamiento | Paso | Validacion | dtype |
|---|---|---:|---:|---|
| `synlogic-fixed/teacher-200` | 358 preguntas, 10 % etiquetas erroneas | 200 | 0,472 | bf16 |
| `synlogic-fixed/student-220` | 7.146 preguntas, 50 % etiquetas erroneas | 220 | 0,384 | fp32 |
| `synlogic-fixed/full-clean-500` | 7.146 preguntas, etiquetas limpias | 480 | 0,691 | fp32 |

BIRD text-to-SQL: validacion sobre ReViSQL (374 preguntas) con mean@8 y test sobre BIRD mini-dev corregido (497 preguntas) con mean@16, ambos a temperatura 0,6.

| Checkpoint | Datos de entrenamiento | Paso | Validacion | Test |
|---|---|---:|---:|---:|
| `bird/teacher-clean-230` | 1.974 preguntas con etiquetas corregidas | 230 | 0,766 | 0,759 |
| `bird/noisy-original-190` | 8.580 preguntas con etiquetas originales de BIRD | 190 | 0,717 | 0,668 |
| `bird/opd-noclip-70` | OPD desde Noisy-Original 190, profesor Teacher-Clean 230 | 70 | 0,785 (mean@4) | 0,767 |
| `bird/dev1-teacher-clean-190` | Dev1, 800 preguntas corregidas | 190 | 0,735 | 0,678 (mean@8) |
| `bird/dev1-noisy-union-160` | Dev1, 3.949 preguntas con etiquetas corregidas donde existen y originales en el resto | 160 | 0,714 | 0,659 (mean@8) |
| `bird/dev1-median-filter-210` | Dev1, 2.154 preguntas (800 corregidas mas 1.354 con 32/32 aciertos del profesor) | 210 | 0,755 | 0,708 (mean@8) |
| `bird/base-teacher-clean-230` | 1.974 preguntas corregidas, desde Qwen3-4B-Base | 230 | 0,745 | no ejecutado |
| `bird/base-noisy-union-220` | 8.275 preguntas, corregidas donde existen y originales en el resto, desde Qwen3-4B-Base | 220 | 0,689 | no ejecutado |

## Requisitos de hardware

- VRAM estimada para inferencia de un Qwen3-4B en bf16: alrededor de 8-9 GB de pesos mas la cache KV; en fp32 los checkpoints de BIRD y de `student-220` y `full-clean-500` ocupan aproximadamente 16-17 GB de pesos.
- GPU recomendadas: A100 40 GB, H100, L40S o GPU de 24 GB para bf16; si se carga en fp32 conviene al menos 24 GB de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen amplio; en tarjetas de 16 GB es viable en bf16 solo con contextos cortos y sin gran batching.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), vLLM (el autor indica que el mismo `model_dir` funciona con vLLM). No se documentan GGUF, llama.cpp ni Ollama, aunque el modelo base Qwen3-4B si cuenta con esos formatos por otros autores.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 169 GB, por lo que conviene descargar solo la carpeta necesaria con `snapshot_download(..., allow_patterns="synlogic-fixed/teacher-200/*")`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SQL/text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bird/opd-noclip-70` (este repositorio) | 4 B | no disponible | Test 0,767 mean@16 en BIRD mini-dev | Sin licencia elegida | Hugging Face (Alliiance/noisy-rlvr-models) |
| `bird/teacher-clean-230` (este repositorio) | 4 B | no disponible | Test 0,759 mean@16 en BIRD mini-dev | Sin licencia elegida | Hugging Face (Alliiance/noisy-rlvr-models) |
| Qwen3-4B base sin ajustar | 4 B | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen/Qwen3-4B) |
| Modelos text-to-SQL sobre BIRD de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de terceros sobre BIRD mini-dev en la informacion proporcionada para construir una comparativa externa fiable. La unica referencia interna es el propio Qwen3-4B sin entrenar, que obtiene 0,102 de mean@8 en SynLogic-Fixed.

## Limitaciones y advertencias

- Las etiquetas de BIRD contienen errores: el entrenamiento con etiquetas originales reduce el rendimiento en test a 0,668 frente a 0,759 con etiquetas corregidas; las etiquetas de salida no son fiables como verdad absoluta.
- Los resultados de `bird/base-teacher-clean-230` y `bird/base-noisy-union-220` corresponden a ejecuciones que seguian entrenando (mejores pasos hasta 239 y 300), no a runs completos, y la parte de test no se ejecuto.
- Los modelos `bird/base-*` necesitan los tokens de parada `[151643, 151645]` para generar correctamente; su configuracion de generacion solo lista el primero, lo que puede truncar responsabilidades si no se ajusta.
- La licencia no esta definida: el autor indica que no ha elegido licencia para estos modelos. Esto bloquea el uso comercial sin aclaracion previa, pese a que el modelo base Qwen3 es Apache-2.0 y BIRD es CC BY-SA 4.0.
- Riesgo de alucinacion en SQL: el rendimiento se mide con execution match sobre un esquema concreto; las consultas pueden ejecutarse con exito pero responder preguntas distintas a las pedidas.
- La longitud de contexto y los idiomas de entrenamiento no estan documentados; el uso fuera de ingles y SQL no ha sido evaluado.
- Los modelos estan entrenados con `enable_thinking=False`; no hay evidencia de su comportamiento con el modo de razonamiento activado.
- Los checkpoints estan en fp32 en su mayoria (SynLogic teacher en bf16), por lo que el despliegue en produccion requiere conversion manual a bf16 o cuantizacion.

## Enlaces

- Repositorio de modelos: https://huggingface.co/Alliiance/noisy-rlvr-models
- Checkpoints completos de entrenamiento de BIRD (reanudacion de runs): https://huggingface.co/Alliiance/bird-rlvr-qwen3-4b-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base (variante Base): https://huggingface.co/Qwen/Qwen3-4B-Base
