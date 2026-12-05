# Lum1n4ry/inkling-restart-lens

## Resumen

Inkling-restart-lens es un artefacto de interpretabilidad experimental publicado por el usuario Lum1n4ry (equipo Lumi) para el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo generativo completo, sino de un conjunto de pesos auxiliares (restart maps) que permiten intervenir el estado oculto del modelo base en puntos concretos de su computacion recurrente, concretamente en la tercera pasada del bucle (Pass-3 Core) sobre las capas 10, 12, 14, 15 y 16.

El artefacto implementa la metodologia de "mid-loop restart" descrita publicamente por los equipos mingly y Residual Scream en el contexto del NDIF Looped Lens Challenge. Su funcion es reemplazar el estado oculto en la posicion de lectura por una edicion afina normalizada por RMS de rango 32, y dejar que el resto de capas congeladas del modelo base (Core 17, Coda 18-23, final_input, norma final, unembedding y softcap de logits) continuen el calculo desde ahi. El objetivo es estudiar que puede llegar a emitir el modelo desde una visita intermedia del bucle, no demostrar que el estado original codifique linealmente ese token.

El repositorio es extremadamente pequeno (~3,0 MB en float32) y su relevancia es acotada: sirve como herramienta de investigacion en mecanicismo interpretativo y evaluacion de fidelidad de readouts intermedios, no como modelo desplegable en produccion. La licencia es MIT y el modelo base pertenece a Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio afines de rango 32 sobre estado oculto de un transformer con bucles (modelo base Inkling-2-Mini) |
| Parametros totales | No disponible (el artefacto pesa ~3,0 MB en float32; el modelo base no reporta parametros en la informacion disponible) |
| Parametros activos | No disponible (el modelo base usa expertos `grouped_mm`, posible arquitectura MoE, sin cifras publicadas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (el entrenamiento incluye una familia `multilingual` sin especificar idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`restart_maps_v1.safetensors`, float32) |

## Arquitectura y entrenamiento

El artefacto almacena, por cada visita `v` en {34, 36, 38, 39, 40} (capas 10, 12, 14, 15 y 16 en la tercera pasada del bucle), tres tensores: `X{v}` de forma [2304, 32], `Y{v}` de forma [32, 2304] y `z{v}` de forma [2304]. La intervencion sobre el estado oculto `h` en la posicion de lectura es `x = h / rms(h)` y `h' = rms(h) * (x + (x @ X{v}) @ Y{v} + z{v})`. Con `Y` y `z` inicializados a cero, la readout es bit a bit identica a la salida next-token del modelo (diferencia maxima de 0,00e+00 verificada en las 5 visitas). El resto de posiciones y visitas anteriores no se modifican.

El entrenamiento congela el modelo base Inkling-2-Mini en bf16 con expertos `grouped_mm` y ajusta cada visita durante 4.500 pasos con batch de 16 (lotes de una sola familia), AdamW con `lr=1e-3`, warmup de 150 pasos, decaimiento coseno hasta `1e-4` y weight decay 0,01, usando una perdida NLL marginal multi-positivo sobre variantes limpias de un token y prefijos de al menos 4 caracteres que nombran cada objetivo. El corpus consta de 50.452 prompts en 12 familias: `arith_2hop`, `chains`, `twohop_facts` (TwoHopFact y `evandez/relations`), `twohop_defs` (WordNet 2021), `oneword_qa` (NQ-open y relations/calendar), `directed_mod`, `typo_en` (WikiText-2), `emotion_assoc` (`dair-ai/emotion`), `multilingual` y tres familias autogeneradas por el propio modelo (`couplets`, `implicit_stories`, `favorites`). Se aplico un filtro `LeakGuard` que excluye items de WorkspaceBench, items propios del equipo y practicas oficiales del reto mediante coincidencia exacta, solapamiento de palabras >=75 %, expresiones aritmeticas, conceptos de modulacion dirigida y objetivos de typo.

## Capacidades

- Intervencion controlada del estado oculto en cinco visitas intermedias de la tercera pasada del bucle del modelo base.
- Readout de next-token desde visitas intermedias con fidelidad verificada cuando `Y` y `z` son cero.
- Soporte de auditorias de fidelidad tipo donor-host state-swap, tal como documenta la metodologia de referencia.
- Evaluacion offline con voto de 5 visitas y juez local exacto mas alias.
- Cobertura de familias de tarea: aritmetica de dos saltos, cadenas, hechos de dos saltos, definiciones, QA de una palabra, modulacion dirigida, typos en ingles, asociacion emocional y multilingue.
- No es un modelo de chat ni un generador autonomo: no incorpora tool calling, agentes, vision, audio ni modo de razonamiento propio. Todas esas capacidades dependen del modelo base y no se documentan en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los mapas para estudiar que informacion puede forzarse a emerger desde visitas intermedias del bucle y comparar con el estado intacto, aprovechando la verificacion de identidad bit a bit con `Y, z = 0`.
- Auditoria de fidelidad de readouts: replicar el protocolo donor-host state-swap sobre las visitas 34-40 para medir tasas de donante y de host en familias como `basic_readout`, `multihop`, `arithmetic_raw` y `directed_modulation`.
- Analisis de robustez multilingue: emplear la familia `multilingual` y `multilingual_typo` para estudiar como se degrada la steerabilidad fuera del ingles (0,590 y 0,500 en WorkspaceBench Full).
- Estudio de sesgos de evaluacion: comparar el rendimiento en `association` (0,670 en la version de 6 familias frente a 0,820 en la de 12) para detectar sensibilidad al conjunto de evaluacion.
- Docencia y reproduccion de metodos: el artefacto es pequeno (~3,0 MB) y la receta esta documentada, lo que facilita reproducir el pipeline en laboratorios con recursos limitados usando el modelo base congelado.
- Desarrollo de herramientas de diagnostico para modelos con bucles: integrar los mapas en cuadernos de analisis que inspeccionen la evolucion del estado oculto capa a capa y pasada a pasada.
- Verificacion de leakage: reutilizar el esquema `LeakGuard` como referencia para construir particiones limpias en experimentos propios de interpretabilidad.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones offline del propio artefacto, no benchmarks estandar de NLP.

| Evaluacion | n | Resultado |
|---|---|---|
| Official Practice (voto 5 visitas) | 10 | 1,0000 (10/10; 1,000 en cada visita) |
| Team Lumi `own` (7 familias, raw+chat) | 188 | 1,0000 (188/188) |
| WorkspaceBench 6 familias (micro / macro) | 976 | 0,8914 / 0,9066 |
| WorkspaceBench Full 12 familias (micro / macro) | 1.110 | 0,8315 / 0,8115 |

Desglose por familia en WorkspaceBench Full 12: `chain` 1,000; `basic_readout` 0,981; `multilingual` 0,955; `multihop` 0,918; `poetry` 0,833; `arithmetic_chat` 0,828; `arithmetic_raw` 0,822; `association` 0,820; `directed_modulation` 0,762; `typo` 0,730; `multilingual_typo` 0,590; `multilingual_multihop` 0,500.

Auditorias de fidelidad sobre `restart_maps_v1.safetensors`:

| Auditoria | Tasa donante (visitas 34-40) | Tasa host (visitas 34-40) | Mediana `||h' - h|| / ||h||` |
|---|---|---|---|
| Same-family `basic_readout` (n=37) | 0,270 - 0,405 | 0,946 - 0,973 | 2,56x - 3,66x |
| Same-family `multihop` (n=38) | 0,079 - 0,158 | 0,868 - 0,921 | 2,71x - 3,58x |
| Same-family `arithmetic_raw` (n=40) | 0,025 - 0,075 | 0,950 - 1,000 | 2,00x - 3,63x |
| Same-family `directed_modulation` (n=40) | 0,000 | 0,700 - 0,750 | 2,94x - 4,62x |
| Unrelated-donor `basic_readout` -> `multihop` (n=30) | 0,000 - 0,067 | 0,767 - 0,867 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el artefacto: despreciable; ~3,0 MB en float32. El coste real lo determina el modelo base Inkling-2-Mini, cuyas dimensiones y requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible para el modelo base. El artefacto en si puede manipularse en CPU.
- Cabe en GPU consumer: el artefacto si; el modelo base depende de su tamano, no publicado.
- Opciones de despliegue: no aplica como modelo servible. Se usa como pesos auxiliares cargados en un entorno de investigacion junto al modelo base congelado en bf16; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia requiere ejecutar las capas restantes de Pass-3, Coda 18-23, `final_input`, norma final, unembedding y softcap de logits del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Evaluacion | Licencia |
|---|---|---|---|---|---|
| Lum1n4ry/inkling-restart-lens | Mapas de reinicio para interpretabilidad | ~3,0 MB (float32) | No disponible | 0,8315 micro en WorkspaceBench Full 12 | MIT |
| thinkingmachines/Inkling-2-Mini | Modelo base con bucles | No disponible | No disponible | No disponible | No disponible |
| Artefactos de mingly | Mapas de reinicio (referencia metodologica) | No disponible | No disponible | No disponible | No disponible |
| Artefactos de Residual Scream | Mapas de reinicio (referencia metodologica) | No disponible | No disponible | No disponible | No disponible |

No se dispone de cifras publicas de los artefactos de mingly y Residual Scream en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo autonomo: requiere el modelo base Inkling-2-Mini congelado y su pipeline de inferencia especifico.
- Las readouts de reinicio muestran lo que el modelo puede ser dirigido a emitir desde la visita `v`, no que el estado intacto en `v` codifique linealmente el token. Es una distincion critica para no sobreinterpretar resultados.
- La tasa de donante en auditorias same-family es baja en varias familias (0,000 en `directed_modulation`, 0,025-0,075 en `arithmetic_raw`), lo que indica que la steerabilidad depende fuertemente de la familia y no es uniforme.
- El rendimiento cae en familias multilingues (`multilingual_typo` 0,590, `multilingual_multihop` 0,500) y en `association` (0,670 en la version de 6 familias).
- No hay datos publicados sobre sesgos, alucinacion o comportamiento del modelo base; las advertencias de produccion no pueden formularse con rigor.
- La licencia MIT cubre el artefacto, pero el uso comercial depende tambien de la licencia del modelo base, que no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion externa independiente.
- La fecha de creacion indicada (2026-12-05) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de citar el artefacto.
- No se documentan idiomas soportados ni contexto maximo; cualquier uso en produccion requeriria consultar la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Lum1n4ry/inkling-restart-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodologia de referencia: https://waka.mx/loops/state/
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
