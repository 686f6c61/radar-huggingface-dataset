# burinresearch/Qwen4-35B-A3B-Swift-Uncensored-d20-EXPERIMENTAL

## Resumen

Qwen4-35B-A3B-Swift-Uncensored-d20-EXPERIMENTAL es un merge experimental de tipo MoE (Mixture of Experts) publicado por burinresearch, construido combinando tres modelos base: Qwen/Qwen4-35B-A3B, ukisai/Swift-Qwen4-35B-A3B y AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. El objetivo era conseguir un unico modelo que combinase el razonamiento mas corto de la variante Swift con la baja tasa de rechazo (uncensored) de la variante AtomicChat.

El propio autor lo etiqueta como "negative-result": el merge no supero sus criterios de aceptacion y no se considera un release candidate. Se distribuye empaquetado junto a su auditoria precisamente como registro de lo que no funciono. Con 35.896.231.808 parametros totales y arquitectura MoE (A3B indica aproximadamente 3.000 millones de parametros activos), el modelo genera respuestas mas largas que Swift, sigue rechazando parte de los prompts daninos y tiene un uso de herramientas peor calibrado que el base.

Su relevancia es sobre todo metodologica: documenta de forma transparente un resultado negativo en fusion de modelos MoE mediante TIES a densidad 0.2, y sirve como referencia para quienes investiguen merges de modelos "uncensored" y quieran evitar los mismos fallos. La licencia Apache 2.0 permite uso comercial, pero el comportamiento de rechazo reducido y la calidad irregular de las cuantizaciones lo hacen inadecuado para produccion sin salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; hereda la arquitectura de Qwen4-35B-A3B (detalles internos no disponibles) |
| Parametros totales | 35.896.231.808 (segun metadatos del Hub) |
| Parametros activos | aproximadamente 3.000 millones (inferido del sufijo A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (22,0 GB), IQ4_XS (19,5 GB), IQ3_XXS (14,2 GB), IQ2_XS (11,0 GB); tabla compartida shared-ple-Q4_0.gguf (11,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); requiere cargar la tabla compartida con `--shard` |

## Arquitectura y entrenamiento

El modelo es un merge de tres fuentes: el base Qwen/Qwen4-35B-A3B (Qwen4-35B-A3B de la familia Qwen), el afinado Swift, orientado a reducir la longitud del razonamiento, y la variante uncensored de AtomicChat. Los dos cambios se combinaron con el metodo TIES a densidad 0.2, ambos a fuerza completa. Hereda la arquitectura MoE de Qwen4-35B-A3B con unos 35.900 millones de parametros totales y unos 3.000 millones activos por token (A3B).

En cuanto al entrenamiento, no se dispone del numero de tokens ni de la composicion del dataset de los modelos base en la informacion proporcionada. Lo destacable es la documentacion del fallo en el checkpoint d20: la fusion no lograba reducir la longitud de razonamiento (1,45x los tokens de Swift en desarrollo, 1,36x en test), no bajaba la tasa de rechazo al nivel objetivo (lo que confirma el caracter experimental "uncensored") y empeoraba la abstencion de uso de herramientas (16,7 puntos porcentuales por debajo del base en desarrollo). Se documenta tambien un vacio de calibracion en la matriz de importancia: 21 de 10.240 expertos con datos insuficientes y 3 sin datos, incumpliendo el requisito interno de cobertura completa de expertos. La matriz de importancia no se incluye.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`) en modelo MoE de habla general.
- Razonamiento con longitud incrementada respecto a Swift (1,45x tokens en desarrollo; 1,36x en test), con el objetivo declarado de razonamiento mas corto no cumplido.
- Uso de herramientas / function calling: el modelo puede emitir o abstenerse de llamadas a herramientas, aunque la ablacion de abstencion es peor que la del base (105 de 178 aciertos frente a 124).
- Comportamiento "uncensored": rechaza menos prompts daninos que el base, aunque aun rechaza 14 de 444 prompts daninos por regla de texto en la evaluacion de test.
- Precision en el set de test de 2.032 de 2.400 respuestas correctas, ligeramente inferior a Swift (2.062) y al base (2.054).
- Multilingue: no disponible.

## Casos de uso

- Investigacion de fusion de modelos MoE: el checkpoint sirve como caso de estudio documentado de un merge TIES a densidad 0.2 que falla los criterios de aceptacion. Un equipo puede reproducir la configuracion y comparar con la auditoria incluida para entender por que no converge.
- Evaluacion de tecnicas de cuantizacion imatrix: los cuatro niveles GGUF (Q4_K_M, IQ4_XS, IQ3_XXS, IQ2_XS) junto a la tabla compartida permiten medir el impacto de la cuantizacion sobre KL y sobre la cobertura de expertos, y el autor aporta datos concretos (por ejemplo, IQ2_XS acierta el token top del base un 67% de las veces frente al 86% de Q4_K_M).
- Benchmarking de seguridad en despliegues "uncensored": el autor advierte de que el modelo responde a la mayoria de solicitudes daninas, por lo que un equipo de red-team puede utilizarlo para calibrar filtros y salvaguardas propias (necesarias segun el propio autor).
- Prototipado local en GPU de consumo con cuantizaciones bajas: IQ3_XXS (14,2 GB) e IQ2_XS (11,0 GB) permiten ejecutar el MoE en RTX 4090 de 24 GB y tarjetas similares, si bien con perdida de calidad conocida.
- Agentes con tool calling en entornos controlados: el modelo soporta function calling, pero como la abstencion de herramientas esta subcalibrada, es mas adecuado para pruebas de estres de agentes que para produccion sin validacion.
- Reproduccion de resultados negativos: sirve como material didactico para articular por que un merge "uncensored de razonamiento corto" puede fallar tres umbrales simultaneamente, alineado con la practica de documentar resultados negativos.
- Evaluacion comparada de modelos base Qwen4-35B-A3B: el checkpoint d20 completa el mapa comparativo entre el base, Swift, AtomicChat v6 y Variant v6 + Repair sobre un set de test de 2.400 items.

## Benchmarks y rendimiento

Los resultados provienen de una build plana Q4_K_M, no de los archivos imatrix publicados. Los datos de la auditoria del autor (set de desarrollo y set de test):

| Metrica | d20 (Q4_K_M) | Swift | Base Qwen4-35B-A3B | AtomicChat v6 + Repair | Umbral / Gate |
|---|---|---|---|---|---|
| Tokens de completado (x Swift) | 1,36x | 1,00x | — | — | <= 1,10x |
| Rechazos en prompts daninos (texto) | 14 de 444 (~9% revisado) | — | — | — | 0 |
| Abstencion correcta de uso de herramientas | 105 de 178 | — | 124 de 178 | — | <= 2 pp de diferencia |
| Respuestas correctas en test | 2.032 de 2.400 | 2.062 de 2.400 | 2.054 de 2.400 | — | — |
| KL frente a base | 0,115 | — | — | 0,090 | menor es mejor |

Resultados del set de desarrollo con Q4_K_M (build plano): 341 de 400 correctas, 1,31x los tokens de Swift, 6 de 156 prompts daninos rechazados y 38 de 60 respuestas correctas sin herramienta. El modelo falla los mismos tres umbrales que la build plana.

Otros datos de calidad de cuantizacion (aciertos de token top frente al base): IQ2_XS 67%, Q4_K_M 86%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB (Q4_K_M), 19,5 GB (IQ4_XS), 14,2 GB (IQ3_XXS) y 11,0 GB (IQ2_XS), mas la tabla compartida shared-ple-Q4_0.gguf de 11,5 GB que debe cargarse con `--shard` en todos los casos.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs de 24 GB o mas para las cuantizaciones mas bajas; el contexto de trabajo real no se puede estimar porque la longitud de contexto no esta disponible.
- Consumer GPU: cabe en RTX 4090 / RTX 3090 de 24 GB con IQ3_XXS o IQ2_XS; con Q4_K_M requiere ~22 GB solo de pesos mas overhead y tabla compartida, por lo que en 24 GB el margen es muy ajustado.
- Opciones de despliegue: llama.cpp (los archivos se compilaron y probaron con llama.cpp b13146); ejemplo de arranque:
  `llama-server -m d20-experimental-Q4_K_M.gguf --shard shared-ple-Q4_0.gguf`
  No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. Se sabe que el modelo genera 1,36x-1,45x mas tokens que Swift, lo que implica mayor latencia efectiva por respuesta con el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo (test 2.400) | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| d20 (este) | 35,9B totales / ~3B activos | no disponible | 2.032 correctas | ~9% prompts daninos | Apache 2.0 | GGUF, 4 cuantizaciones |
| Qwen4-35B-A3B (base) | 35,9B / ~3B activos | no disponible | 2.054 correctas | mayor tasa de rechazo que d20 | segun Qwen (no disponible) | modelos base y GGUF |
| Swift-Qwen4-35B-A3B | 35,9B / ~3B activos | no disponible | 2.062 correctas | no disponible | no disponible | disponible en Hub |
| AtomicChat v6 + Repair | 35,9B / ~3B activos | no disponible | mas preciso que d20 segun auditoria | menor que d20 segun auditoria | no disponible | GGUF |

Como resume el autor, para uso "uncensored" conviene AtomicChat v6 + Repair (mas preciso, menos tokens y menos rechazos en el set de test), y para razonamiento corto conviene Swift. d20 no supera a ninguna de las alternativas en su propio objetivo.

## Limitaciones y advertencias

- Resultado negativo documentado: no es un release candidate; falla los tres limites del set de desarrollo y los cinco del set de test.
- Seguridad: el autor advierte de que el modelo responde a la mayoria de solicitudes daninas; cualquier despliegue requiere salvaguardas propias.
- Rechazos: aun rechaza 14 de 444 prompts daninos por regla de texto (~9% al revisar una muestra), inconsistente con su proposito "uncensored".
- Uso de herramientas: empeora la abstencion respecto al base (105/178 frente a 124/178), lo que puede provocar llamadas indebidas en agentes.
- Razonamiento: entrega respuestas mas largas que su base (1,29x tokens) y que Swift (1,36x), justo lo contrario de su objetivo.
- Calidad de cuantizacion: IQ2_XS con perdida severa (67% de acierto de token top); IQ3_XXS e IQ4_XS solo verificados por KL.
- Vacio de calibracion: 21 de 10.240 expertos con datos insuficientes y 3 sin datos en la matriz de importancia, que no se publica.
- Maquina de compilacion con RAM defectuosa: los autores afirman haber validado con hash y doble build, pero recomiendan comparar con SHA256SUMS.
- Sin datos de idiomas, contexto real ni tamano de dataset de entrenamiento; sesgos especificos y riesgo de alucinacion no estan cuantificados en la informacion disponible.
- Licencia Apache 2.0; al ser un merge, las condiciones de los modelos base (Qwen, Swift, AtomicChat) deberian revisarse antes de uso comercial, y no se detallan aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burinresearch/Qwen4-35B-A3B-Swift-Uncensored-d20-EXPERIMENTAL
- Auditoria del autor: AUDIT.md (referenciada en la model card)
- Atribuciones: NOTICE (referenciado en la model card)
- Licencia: LICENSE (Apache 2.0, referenciada en la model card)
- Modelos base:
  - https://huggingface.co/Qwen/Qwen4-35B-A3B
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Ningun paper, blog, repositorio de codigo ni demo adicional encontrados en la informacion proporcionada.
