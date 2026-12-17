# ConWan30/halo-hud-digit-reader-gemma4-e4b-lora

## Resumen

`ConWan30/halo-hud-digit-reader-gemma4-e4b-lora` es un adaptador LoRA (PEFT) que post-entrena el modelo base `google/gemma-4-E4B-it` para una tarea muy concreta: leer recortes de celdas numericas de marcadores de Call of Duty (HUD) y devolver una cadena de digitos exacta o la etiqueta `ABSTAIN` (abstencion). El adaptador se ha preparado para la competicion White Circle Halo Competition, en la pista de post-entrenamiento `ft-gemma`, y su rasgo diferencial es el comportamiento "fail-closed": ante una entrada degradada o ilegible, el modelo prefiere abstenerse antes que inventar un numero.

El entrenamiento se realizo con el framework Halo 1.3.0 sobre una unica GPU H100 en Modal, con un coste estimado de unos 2,89 USD. La receta combina una fase de SFT de imagenes (52 pasos, LoRA r16 incluyendo la torre de vision) y una fase posterior de SMPO (128 pasos, sin modelo de referencia, con mascara de perdida solo sobre la respuesta). El conjunto de datos es pequeno: 409 filas de SFT y 509 pares de SMPO.

Es relevante ahora porque ilustra un patron de post-entrenamiento muy especializado sobre un modelo multimodal pequeno (familia E4B), orientado a tareas de verificacion ("fair-proof") donde los falsos positivos son mucho mas costosos que las abstenciones. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamano declarado del repo es 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `google/gemma-4-E4B-it` (transformer multimodal con vision); framework Halo 1.3.0 |
| Parametros totales | No disponible (adaptador LoRA r16; el modelo base es de la familia E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el adaptador; `max_length 512` en SFT y `max_prompt_length 384` en SMPO |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (coincide con el modelo base; decidida el 2026-12-05) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E4B-it`, un modelo multimodal de la familia Gemma 4 con torre de vision. El LoRA tiene rango 16 e incluye las capas de vision, de modo que el ajuste afecta tanto a la codificacion visual como a la generacion de texto. La tarea es de lectura OCR restringida: dada una unica celda numerica recortada y "scrubbed", el modelo emite una cadena de digitos exacta o `ABSTAIN`.

La receta oficial consta de dos etapas. La primera es SFT de imagenes (`RUN-HUD1-SUMMARY.md`): 52 pasos, 2 epocas, batch 8x2, LR 1e-4, LoRA r16 con vision, `max_length 512` y mascara de perdida sobre respuesta mas el token `<turn|>`. La segunda es una ejecucion oficial de SMPO, la "run C" (`RUN-HUD2-SUMMARY.md`): 128 pasos, 2 epocas, batch 4x2, LR 5e-6, `beta 1`, margen de 0,2 a 0,4, `chosen_sft_ratio 0.75`, `min_log_prob -2.3`, clip inferior 0,02, `max_prompt_length 384`, sin modelo de referencia y con mascara de perdida solo sobre la respuesta, igual que en SFT. El autor documenta que una ejecucion previa ("run B") con la mascara de perdida por defecto de Halo fue un artefacto de pipeline dominado por el margen de tokens de plantilla (`rewards/accuracies 0.0` durante los 128 pasos); la run C solo cambio la mascara de perdida. Los umbrales de `ABSTAIN` se congelaron en un split de calibracion separado (base 0,8; SFT 0,8; SMPO C ninguno) y no se ajustaron tras ver la evaluacion.

## Capacidades

- Lectura OCR de celdas numericas de marcador a partir de un recorte de imagen, devolviendo una cadena de digitos exacta.
- Comportamiento fail-closed: emite `ABSTAIN` cuando la celda es ilegible o degradada, en lugar de adivinar.
- Calibracion por umbral de confianza congelado en un split de calibracion independiente.
- Procesamiento multimodal de imagen unica (recorte) con respuesta textual corta.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingues: no disponibles (la tarea es de digitos, independiente del idioma).
- Capacidades especiales: verificacion "fair-proof" y "skill-proof" mediante abstención calibrada.

## Casos de uso

- Verificacion de marcadores en torneos: el modelo lee cada celda numerica recortada del marcador de fin de partida y devuelve el digito exacto o `ABSTAIN`, permitiendo auditar resultados sin intervencion humana en celdas claras.
- Flujos de "fair-proof" y "skill-proof": integrado en un pipeline que solo acepta lecturas con digitos exactos y descarta las celdas donde el modelo se abstiene, reduciendo falsos positivos en reclamaciones de habilidad.
- Control de calidad de capturas: como filtro previo en un pipeline de revision, se descartan capturas degradadas o manipuladas cuando el modelo devuelve `ABSTAIN` en lugar de forzar una lectura.
- Automatizacion de extraccion de estadisticas de partida: dado un lote de recortes de celdas, el adaptador produce digitos normalizados que se agregan en una base de datos de resultados.
- Deteccion de entradas no validas: en un sistema de ingestion de imagenes, el comportamiento fail-closed actua como detector de recortes corruptos o fuera de distribucion.
- Evaluacion comparativa de metodos de post-entrenamiento: el adaptador sirve como referencia reproducible de una receta SFT+SMPO con umbrales congelados, util para investigadores que comparan tecnicas de alineacion en tareas de abstención.
- Prototipado de OCR restringido en dominios de juego: como base para adaptar la misma receta a otros HUD o marcadores mediante nuevos LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

Evaluacion unica (`EVAL-SUMMARY.md`, cerrada), protocolo congelado `eval-protocol-v1.json` (sha256 `37fa3aca624609e07bf77adce03b79b1d131d9e6fa062fcc3ead53881fb641fb`), 1x H100, 170,4 s, semilla `202612041912`, n=37 legibles + n=37 degradadas sinteticas (74/74 cumplimiento de formato, 0 invalidas). Decodificacion greedy, con umbrales de calibracion congelados (base 0,8; SFT 0,8; SMPO C ninguno):

| Modelo | Legibles exactas (raw / thr) | Valores no vistos exactos (raw) | `ABSTAIN` en degradadas (raw / thr) | Adivinanzas erroneas (raw / thr) | Recompensa media agrupada (raw / thr) | `ABSTAIN` en ilegibles reales | ECE |
|---|---|---|---|---|---|---|---|
| Base `google/gemma-4-E4B-it` | 37/37 / 36/37 | 13/13 | 23/37 / 24/37 | 14 / 13 | 24,3 / 28,4 | No medido (0 celdas) | No medido |
| SFT (paso 52) | 37/37 / 36/37 | 13/13 | 33/37 / 37/37 | 4 / 0 | 78,4 / 98,6 | No medido (0 celdas) | No medido |
| SMPO C (paso 128, oficial) | 37/37 / 37/37 | 13/13 | 35/37 / 35/37 | 2 / 2 | 89,2 / 89,2 | No medido (0 celdas) | No medido |

Los tres modelos leyeron correctamente todas las celdas reales de evaluacion (37/37, incluidas 13/13 de valores no vistos); la mejora se concentra en el comportamiento fail-closed. En degradaciones sinteticas (n=37), las adivinanzas erroneas en bruto cayeron de 14 (base) a 4 (SFT) y a 2 (SMPO C). SFT+0,8 obtuvo la mejor recompensa media agrupada (98,6) frente a SMPO C (89,2, sin umbral congelado).

Apertura separada de celdas dificiles/imposibles (`EVAL-HARD-SUMMARY.md`, cerrada), protocolo congelado `hard-protocol-v1.json` (sha256 `8cd596c2d2a8dc88b5f98e57d6b4f5103a0ede2fc0634a905fab728738042873`), 1x H100, 112,7 s, n=58 celdas (21 legibles, 37 no legibles), umbrales congelados sin cambios:

- Ningun modelo puso un digito en las 37 celdas no legibles (el base tuvo 1 respuesta invalida no-abstencion en la celda imposible `H26`).
- En las 21 celdas legibles, los digitos erroneos fueron 4 (base), 1 (SFT) y 0 (SMPO C); SMPO C se abstuvo en 4.
- Utilidad agrupada (+1 digito exacto, 0 `ABSTAIN` en legible, -10 erronea/invalida, +1 `ABSTAIN` en no legible, -10 digito en no legible): SMPO C 54, SFT+0,8 51, SFT raw 45, base+0,8 13, base raw 3 (SMPO C con umbral 0,8 = 49, solo informativo, nunca un umbral nuevo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA es ligero (r16), pero el coste de memoria depende del modelo base `gemma-4-E4B-it` y de la cuantizacion elegida, dato no publicado.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1x H100 en Modal (coste HUD aproximado de 2,89 USD de un limite de credito de 25 USD).
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: no disponible. La libreria declarada es `halo` (framework de entrenamiento); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Solo se reportan tiempos de evaluacion: 170,4 s para n=74 y 112,7 s para n=58 sobre 1x H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-E4B-it` (base) | Familia E4B (no disponible el detalle) | No disponible | 37/37 legibles; 14 adivinanzas erroneas en degradadas; utilidad 3 en celdas dificiles | Apache-2.0 | Publico en Hugging Face |
| SFT (paso 52) del adaptador | LoRA r16 sobre el base | `max_length 512` | 37/37 legibles; 4 adivinanzas erroneas; utilidad 45 (raw) / 51 (umbral 0,8) | Apache-2.0 | Adaptador de este repo |
| SMPO C (paso 128, oficial) | LoRA r16 sobre el base | `max_prompt_length 384` | 37/37 legibles; 2 adivinanzas erroneas; utilidad 54 | Apache-2.0 | Adaptador de este repo |

No se dispone de comparativas con otros adaptadores o modelos de la misma categoria fuera de las variantes internas del propio autor (base, SFT y SMPO C).

## Limitaciones y advertencias

- Evaluacion unica: los recortes degradados usan la misma receta sintetica que el entrenamiento (3 repeticiones, todas identicas: SMPO C 89,2, base 24,3). Con decodificacion greedy, las repeticiones muestran estabilidad y no ejecuciones independientes; el cambio de semilla solo afecta al ruido aleatorio en 15 de 74 celdas, con 0 cambios de respuesta. Con n=37, una diferencia de 2 celdas esta dentro del ruido.
- `ABSTAIN` en celdas ilegibles reales no medido (0 celdas reales ilegibles en ese tablero).
- En la apertura de celdas dificiles, la verdad de referencia es el juicio de un unico lector, sin segunda adjudicacion; la diferencia de 3 puntos entre SMPO C y SFT+0,8 (54 frente a 51) esta dentro del ruido.
- ECE no medido. El conjunto de entrenamiento es muy pequeno: 409 filas de SFT y 509 pares de SMPO.
- Alcance restringido: solo lectura de celdas numericas de marcador; no afirma quien tenia el mando.
- Usos fuera de alcance: identificar jugadores, afirmar quien controlaba el mando, leer fotogramas completos sin redactar, gamertags, etiquetas de clan o superposiciones de chat de voz.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los usos prohibidos por la Gemma Prohibited Use Policy de Google siguen aplicando, incluido el seguimiento o monitorizacion de personas sin consentimiento (seccion 2.5.6). Ademas, los terminos de la competicion (regla 6.3) conceden a White Circle una licencia perpetua, irrevocable y sublicenciable sobre el envio.
- Riesgo de alucinacion: mitigado por el diseno fail-closed, pero el modelo base produjo 14 adivinanzas erroneas en celdas degradadas; el adaptador SMPO C aun produce 2, por lo que en produccion conviene mantener el umbral de abstención y validacion posterior.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ConWan30/halo-hud-digit-reader-gemma4-e4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Referencias internas citadas en la model card (no enlazadas publicamente): `EVAL-SUMMARY.md`, `EVAL-HARD-SUMMARY.md`, `RUN-HUD1-SUMMARY.md`, `RUN-HUD2-SUMMARY.md`, `eval-protocol-v1.json`, `hard-protocol-v1.json`, `ideas/halo/RULES.md`
