# ethduke/inkling-2-mini-lean-proof-repair

## Resumen

Inkling-2-Mini Lean 4 proof-repair es un adaptador LoRA (DPO) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `ethduke` para la competicion White Circle Halo, en la pista `ft-inkling`. Su proposito concreto es la reparacion de demostraciones en Lean 4: recibe una prueba rota junto con el mensaje de error de Lean y debe devolver una demostracion completa que el verificador acepte, con hasta tres rondas de reintento realimentadas por el propio comprobador.

El adaptador no busca mejorar la precision del modelo base, sino reducir el coste en tokens manteniendo una tasa de reparacion equivalente en un bucle verificado. Segun la model card, en tres rondas repara 129 de 192 ejecuciones frente a 124 del modelo sin ajustar (diferencia no significativa), generando un 25,6 % menos de tokens. En una unica ronda, en cambio, rinde peor (70 frente a 82 de 192), por lo que su uso previsto esta ligado al bucle con comprobacion de Lean.

Se trata de un adaptador pequeno (repositorio de 0,0 GB) con licencia Apache 2.0, entrenado una sola vez sobre 593 pares de preferencia y orientado exclusivamente al ingles. Es relevante para quienes trabajan en demostracion automatica de teoremas y quieren reducir el gasto computacional de bucles de reparacion con verificador, aunque sus garantias son limitadas: una unica evaluacion, una unica version de Lean y un unico par de versiones de portado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Inkling-2-Mini); objetivo en `q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj` |
| Parametros totales | no disponible (adaptador LoRA: rango 16, alpha 32, dropout 0) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el base; entrenamiento con longitud maxima de 7.168 tokens; evaluacion con 4.096 tokens nuevos por respuesta |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion del modelo de lenguaje del base Inkling-2-Mini (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). Se entreno con el entrenador DPO de Halo (`scripts/training/preference/dpo.py`), con perdida sigmoide y beta 0,1, sobre 593 pares de preferencia, 75 pasos, tasa de aprendizaje 5e-5 con decaimiento coseno y 5 pasos de calentamiento, longitud maxima de 7.168 tokens, precision bf16 y checkpointing de gradientes. El entrenamiento se ejecuto en una H200 mediante Hugging Face Jobs con la imagen Halo 1.3.0 hopper, en unos 3.598-3.678 segundos.

La construccion de los pares es la parte mas relevante tecnicamente: cada par contiene un prompt (prueba rota, error de Lean e instruccion), una respuesta elegida y una rechazada. La elegida pasa la comprobacion estricta de Lean y tiene como maximo 3.000 tokens; procede del propio Mini en 389 pares y de Inkling-2-Small en 204 pares donde Mini no lograba pasar. La rechazada es la respuesta del propio Mini al mismo prompt que superaba los 4.096 tokens. En 301 de los 593 pares la respuesta rechazada tambien pasa Lean, de modo que el entrenamiento ensena longitud, no correccion. Los prompts de entrenamiento provienen de items de entrenamiento de APRIL y de pruebas de Left to Solve, sin solapamiento con el conjunto de evaluacion salvo dos pares que enuncian el mismo teorema que un item de APRIL-194 (`tme-331`).

## Capacidades

- Reparacion de demostraciones en Lean 4: recibe una prueba rota y el mensaje de error, y devuelve una prueba completa.
- Bucle de reintento con realimentacion del verificador, hasta tres rondas, usando el nuevo error en cada iteracion.
- Generacion de texto orientada a razonamiento formal en el dominio de Lean 4 y Mathlib.
- Reduccion del coste en tokens: 25,6 % menos tokens generados en tres rondas frente al modelo sin ajustar.
- Menor tasa de respuestas truncadas: 5 respuestas alcanzan el limite de 4.096 tokens frente a 30 del modelo sin ajustar, en el conjunto de portado real.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: limitado al bucle de reparacion con verificador descrito; no se documentan otras capacidades agenticas.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna adicional documentada (sin vision ni audio).

## Casos de uso

- Reparacion automatizada de pruebas en proyectos Lean 4: integrar el adaptador como primer modelo de un bucle que compila cada respuesta con Lean y reinyecta el error hasta tres rondas; es adecuado porque mantiene la tasa de reparacion del base con menos tokens.
- Portado de versiones de Lean en repositorios Mathlib: usar el adaptador para corregir roturas producidas al migrar entre versiones (probado en el portado de 4.36.0 a 4.33.1 en cuatro repositorios de AxiomMath), donde repara 51 de 64 frente a 52 del base con un 31 % menos de tokens.
- Reduccion de coste en pipelines de verificacion formal: en entornos con presupuesto de tokens ajustado, el adaptador rebaja el gasto en respuestas largas que no reparan nada, lo que abarata el bucle completo.
- Generacion de candidatos en un sistema de demostracion asistida: emplearlo como generador de primer intento en herramientas de asistencia a matematicos, dejando la validacion final al verificador.
- Investigacion en aprendizaje por preferencias aplicado a dominios formales: sirve como referencia reproducible de DPO sobre pares corto-largo en reparacion de pruebas, con receta y script publicados.
- Evaluacion comparativa de adaptadores en competiciones de demostracion: util como linea base en la pista `ft-inkling` de White Circle Halo para medir el equilibrio entre precision y coste en tokens.
- Filtrado previo en bucles de reparacion multi-modelo: usarlo como primera pasada barata y derivar a un modelo mayor (por ejemplo, Inkling-2-Small) solo los casos que fallen tras tres rondas.

## Benchmarks y rendimiento

Resultados en 64 items frescos de APRIL (16 por tipo de error: `tme`, `thme`, `lme`, `mlme`) por 3 semillas, es decir, 192 ejecuciones, con Lean 4.33.1 y comprobacion estricta.

| Metrica | Mini sin ajustar | Mini con adaptador |
|---|---|---|
| Reparaciones en 3 rondas (192 ejecuciones) | 124 | 129 (diferencia no significativa) |
| Reparaciones en 1 ronda (192 ejecuciones) | 82 | 70 |
| Reparaciones en 3 rondas, portado real (64 declaraciones) | 52 | 51 |
| Tokens generados en 3 rondas | referencia | 25,6 % menos |
| Respuestas que alcanzan 4.096 tokens (portado real) | 30 | 5 |
| Tokens en portado real | referencia | 31 % menos |

La comprobacion estricta exige que la respuesta compile, no contenga `sorry`, no use axiomas distintos de `propext`, `Classical.choice` y `Quot.sound`, y conserve el enunciado del teorema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador se carga sobre el base en bf16, por lo que la VRAM depende del tamano de Inkling-2-Mini, no del adaptador.
- GPU recomendadas: H200 para el bucle de evaluacion completo (cada semilla tarda entre 1,75 y 1,91 horas de generacion en tres rondas); el script de evaluacion requiere una sola GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: unicamente probado con el cargador de adaptadores de Halo (`apply_adapter`) dentro de la imagen publica `halo:hopper`; otros cargadores no han sido probados. El script `scripts/inference/lean_repair/generate_transformers.py` carga el base en bf16 y aplica el adaptador.
- Latencia y throughput: no disponible de forma desagregada; el dato de referencia es el tiempo de evaluacion por semilla en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reparacion en 3 rondas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini + este adaptador | no disponible (LoRA r16 sobre base) | 4.096 tokens nuevos por respuesta en evaluacion | 129/192 (eval fresca); 51/64 (portado real) | apache-2.0 | Hugging Face |
| Inkling-2-Mini sin ajustar | no disponible | 4.096 tokens nuevos por respuesta en evaluacion | 124/192 (eval fresca); 52/64 (portado real) | segun modelo base | Hugging Face |
| Inkling-2-Small | no disponible | no disponible | no disponible (usado como fuente de 204 respuestas elegidas) | segun modelo base | Hugging Face |

No se dispone de datos publicados de otros adaptadores de reparacion de pruebas Lean 4 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No mejora la precision: la diferencia de reparaciones frente al base (129 frente a 124) no es significativa; el beneficio es de coste en tokens.
- Peor en una sola ronda: 70 frente a 82 de 192; no debe usarse sin realimentacion del verificador.
- Requiere comprobacion de Lean en cada respuesta; sin ella el adaptador no ofrece garantias.
- Evaluacion limitada: un unico conjunto de evaluacion (64 items APRIL de un solo error) y un unico conjunto de portado real (64 declaraciones de 4 repositorios de AxiomMath, un par de versiones 4.36.0 a 4.33.1, no ascendente).
- No probado en otras versiones de Lean ni en reparaciones multi-archivo.
- No probado con otros limites de tokens distintos de 4.096 tokens nuevos ni con esfuerzos de razonamiento distintos de `low`.
- Entrenamiento ejecutado una sola vez y la receta no fija semilla, por lo que la reproducibilidad es limitada.
- Solo probado con el cargador de adaptadores de Halo; otros cargadores no estan validados.
- Sesgos conocidos: no documentados; el dominio es formal y en ingles, lo que limita su aplicacion fuera de Lean 4.
- Riesgo de alucinacion: las respuestas no verificadas pueden parecer validas pero no compilar; la comprobacion estricta mitiga este riesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- En produccion, presupuestar el coste del verificador Lean y del bucle de hasta tres rondas, no solo el de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethduke/inkling-2-mini-lean-proof-repair
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Halo (entrenador DPO, scripts de evaluacion y recetas): no disponible como URL en la informacion proporcionada
- Conjunto de evaluacion `competition/lean_repair/fresh_eval64.jsonl`: no disponible como URL en la informacion proporcionada
- White Circle Halo Competition, pista `ft-inkling`: no disponible como URL en la informacion proporcionada
