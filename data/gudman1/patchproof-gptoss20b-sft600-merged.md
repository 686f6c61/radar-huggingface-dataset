# gudman1/patchproof-gptoss20b-sft600-merged

## Resumen

PatchProof SFT600 es un ajuste fino supervisado (SFT) del modelo gpt-oss-20b de OpenAI, desarrollado por el usuario gudman1 para la competicion White Circle Halo. El modelo esta especializado en la reparacion automatica de pequenos servicios Python mediante llamadas a herramientas en sandbox: recibe un fallo de seguridad o una migracion criptografica y propone un parche que debe superar comprobaciones ocultas. No es un lanzamiento de OpenAI y no cuenta con su revision ni respaldo.

Tecnicamente se trata de un transformer de 20.914.757.184 parametros (aproximadamente 20,9 mil millones) con arquitectura gpt_oss, distribuido en formato BF16 safetensors y con licencia Apache-2.0. El ajuste se realizo con LoRA unicamente en las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), rango 32 y alpha 64, manteniendo congelados el router y los expertos del modelo base. Los pesos liberados corresponden a la fusion del checkpoint 600; los experimentos posteriores con GRPO y continuacion con datos protegidos no se promovieron.

Su relevancia actual radica en que documenta de forma inusualmente rigurosa el efecto del SFT sobre la fiabilidad de las llamadas a herramientas y sobre el rendimiento en familias de tareas generadas: reduce los episodios con llamadas malformadas de 178 a 15 sobre 456 episodios guardados, y mejora ExploitFix@1 de 0,269 a 0,405 en la media de tres semillas. El propio autor advierte que la transferencia a avisos de seguridad frescos sigue siendo inconclusa y que las metricas no establecen capacidad general de reparacion de vulnerabilidades ni seguridad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer gpt_oss (familia gpt-oss de OpenAI) |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la receta de entrenamiento usa longitud maxima 8.192) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer de la familia gpt-oss publicada por OpenAI bajo Apache-2.0. El ajuste fino se aplico como LoRA solo en atencion (q_proj, k_proj, v_proj, o_proj) con rango 32 y alpha 64, dejando congelados el router y los expertos. La receta empleo tasa de aprendizaje 5e-5, schedule coseno, 32 pasos de calentamiento, dos epocas configuradas, tamano de lote 1 con ocho pasos de acumulacion, longitud maxima 8.192, conversaciones Harmony sin empaquetar y perdida sobre el ultimo turno del asistente. Se entreno en una H200 y se libero la fusion del checkpoint 600.

Los datos de entrenamiento contuvieron 1.521 turnos de reparacion procedentes de 283 tareas y 1.714 filas de replay general. La model card documenta que la procedencia y los derechos del dataset propuesto (gudman1/patchproof-sft-v2) no estan resueltos. Existe un brazo v2 con familias de tareas hermanas y variantes escaladas por fuerza bajo una confirmacion predeclarada, pero esta ficha describe unicamente SFT600 y no reporta resultados de v2. La receta completa esta en `competition/patchproof/configs/sft-warmstart-gptoss-20b-patchproof-lora-h200.yaml` del repositorio de codigo.

## Capacidades

- Reparacion de codigo Python: genera parches para pequenos servicios ante fallos de seguridad (criptografia ECB, deserializacion insegura, SSRF, path traversal) y migraciones post-cuantica.
- Uso de herramientas en sandbox: ejecuta llamadas a herramientas dentro de un entorno aislado para inspeccionar y validar los parches propuestos.
- Fiabilidad de tool calling: reduce drasticamente los episodios con llamadas malformadas respecto al modelo base (15 frente a 178 sobre 456 episodios guardados).
- Generacion de texto conversacional en formato Harmony.
- Razonamiento multi-paso orientado a tareas de reparacion con comprobaciones ocultas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de fallos criptograficos: el modelo detecta usos de cifrado en modo ECB y propone sustitucion por esquemas seguros, validando el parche mediante llamadas a herramientas en sandbox antes de entregarlo.
- Migracion post-cuantica de servicios: genera cambios en fixtures que deben superar comprobaciones PQ-Ready, un escenario donde el modelo base obtiene 0,000 y SFT600 alcanza 0,361 de media en tres semillas.
- Correccion de deserializacion insegura: identifica patrones de deserializacion peligrosos (por ejemplo, listas de pares de campos) y produce parches que respetan las comprobaciones ocultas del evaluador.
- Mitigacion de SSRF: analiza puntos de entrada de red en servicios pequenos y propone restricciones de destino, con validacion en entorno aislado.
- Prevencion de path traversal: revisa el manejo de nombres de fichero y rutas, aunque el rendimiento en esta familia es inferior al del modelo base en el subconjunto bien formado (0,37 frente a 0,52).
- Evaluacion comparativa de modelos de seguridad: sirve como referencia reproducible en competiciones o estudios internos que midan ExploitFix@1 y PQ-Ready@1 con semillas fijas y concurrencia controlada.
- Generacion de parches asistida con revision humana: util como primer borrador en un flujo donde un ingeniero revisa y ejecuta las pruebas independientes exigidas por la model card.
- Investigacion sobre fiabilidad de tool calling: permite estudiar la reduccion de errores de formato en llamadas a herramientas dentro de pipelines agenticos.

## Benchmarks y rendimiento

Resultados en familias generadas held-out (140 items de reparacion y 12 de PQ por semilla, 152 items puntuados por ejecucion, cero errores de generacion y cero fallos de sandbox):

| Semilla | Base ExploitFix@1 | SFT ExploitFix@1 | Base PQ-Ready@1 | SFT PQ-Ready@1 |
|---|---:|---:|---:|---:|
| 20270101 | 0,293 | 0,379 | 0,000 | 0,333 |
| 20270102 | 0,236 | 0,457 | 0,000 | 0,250 |
| 20270103 | 0,279 | 0,379 | 0,000 | 0,500 |
| Media y desviacion tipica muestral | 0,269 ± 0,030 | 0,405 ± 0,045 | 0,000 | 0,361 |
| Pases agrupados | 113/420 | 170/420 | 0/36 | 13/36 |

Replica predeclarada a concurrencia 64 en la semilla 20270101: ExploitFix@1 base 0,264 (37/140) y SFT 0,414 (58/140); PQ-Ready@1 base 0,000 (0/12) y SFT 0,500 (6/12). De los 57 pases adicionales de reparacion sobre las tres semillas, 46 provienen de crypto_ecb; el resto aporta 11 pases (deserializacion +5, SSRF +6, path traversal 0). La comparacion previa de dos ejecuciones arrojo victorias/derrotas/empates de 52/27/61 con p aproximadamente 0,005 en test de signos, valor que no corresponde a la media de tres semillas.

En fixtures derivados de avisos frescos (75 tareas, cuatro extracciones por tarea y modelo): SFT pasa 208/300 y el base 197/300, con diferencia media pareada de +3,7 puntos porcentuales e intervalo bootstrap del 95 % de [-2,0, +9,3]. Victorias/derrotas/empates por tarea: 20/14/41; test de signos bilateral p = 0,392. La transferencia se declara inconclusa.

Sonda de sensibilidad del evaluador (re-puntuacion posterior a los resultados, solo como sensibilidad): al excusar dos entradas no declaradas, Opus 0,778, base 0,307 y SFT600 0,471 en la semilla 20270101; al excusar tambien nombres vacios, 1,000, 0,407 y 0,621. Sobre las semillas 20270101-03, el base pasa de 0,269 a 0,302 y 0,410, y SFT600 de 0,405 a 0,467 y 0,614.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio ocupa 41,9 GB.
- GPU recomendadas: H200 (usada en el entrenamiento y en las evaluaciones), A100 80 GB, H100 80 GB. Para BF16 se requiere al menos una GPU de 80 GB o reparto multi-GPU.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) ni de 48 GB; seria necesaria cuantizacion, cuyos formatos no se documentan en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se confirman vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: las evaluaciones se ejecutaron a concurrencia 32 y 64 sobre una H200; no se publican cifras de latencia por token ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ExploitFix@1 (media 3 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatchProof SFT600 | 20,9 B | no disponible | 0,405 ± 0,045 | Apache-2.0 | Hugging Face, 89 descargas |
| gpt-oss-20b (base) | 20,9 B | no disponible | 0,269 ± 0,030 | Apache-2.0 | Hugging Face (openai/gpt-oss-20b) |
| Claude Opus 5.5 | no disponible | no disponible | 0,253 (0,778 con reglas de excusa) | propietaria | API comercial |

La comparacion con Claude Opus 5.5 procede de la sonda de sensibilidad del evaluador y no es directamente equiparable: sus fallos fueron rechazos de entradas no declaradas en el prompt, no exploits exitosos. No se dispone de datos de otros modelos de reparacion de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- La transferencia a avisos de seguridad frescos es inconclusa: diferencia media de +3,7 puntos con intervalo [-2,0, +9,3] y p = 0,392.
- El 81 % de los pases adicionales de reparacion (46 de 57) proviene de crypto_ecb, familia adyacente al entrenamiento, lo que limita la afirmacion de transferencia.
- En el subconjunto bien formado de path traversal el rendimiento cae de 0,52 (base) a 0,37 (SFT), aunque el subconjunto es descriptivo y seleccionado.
- Las metricas no establecen seguridad de produccion ni capacidad general de reparacion de vulnerabilidades; todo parche requiere revision independiente y pruebas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- La procedencia y los derechos del dataset de entrenamiento no estan resueltos segun la model card.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no cuenta con revision ni respaldo de OpenAI.
- El modelo se creo para una competicion concreta; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gudman1/patchproof-gptoss20b-sft600-merged
- Modelo base (BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Dataset propuesto: https://huggingface.co/datasets/gudman1/patchproof-sft-v2
- Repositorio de codigo y receta: ruta `competition/patchproof/configs/sft-warmstart-gptoss-20b-patchproof-lora-h200.yaml` (URL no disponible en la informacion proporcionada)
- Declaracion held-out: `competition/HELD-OUT-DECLARATION.md` (URL no disponible)
- Declaracion de confirmacion v2: `competition/FIX-DECLARATION.md`, Amendment 2 (URL no disponible)
