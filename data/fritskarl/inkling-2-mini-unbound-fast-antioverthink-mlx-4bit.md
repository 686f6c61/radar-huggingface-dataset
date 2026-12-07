# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink en formato MLX 4-bit es una conversión para Apple Silicon del modelo afinado por thiagovelsa a partir de thinkingmachines/Inkling-2-Mini. La publica el usuario fritskarl como cuantización MLX (4-bit, con etiquetas que mencionan también 8-bit) en el layout de runtime que usa oMLX para Inkling 2, y que Splash 1.7.3 o superior también puede cargar. El modelo base es un MoE de 26.388.641.280 parámetros totales según los safetensors del repositorio (16,9 GB de peso en disco).

El finetune conserva tres componentes del modelo de origen: los pesos Lucebox *Fast*, que acortan el razonamiento; la fusión *Unbound v2.1*, que elimina la mayoría de rechazos (modelo sin censura); y el pulido *Anti-Overthinking* sobre `output.weight`. Está pensado para ejecución local en Macs con chip de Apple, con decodificación especulativa mediante el drafter DFlash2 y un contexto máximo configurable de 131.072 tokens.

Es relevante ahora porque su propio autor lo marca como **superseded**: en pruebas de bucle agéntico con el agente pi registró un bucle de 286 llamadas idénticas a herramientas en una de dos ejecuciones y se detuvo a mitad de tarea en la otra. El repositorio se mantiene solo por reproducibilidad, y el autor recomienda migrar a las variantes Unbound v3 + Fast + pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según etiquetas del repo; detalles de capas y atención no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (`max_context_window` recomendado) |
| Tipos de cuantizacion | 4-bit (MLX); el repo incluye etiqueta 8-bit; origen GGUF IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; origen GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de aproximadamente 26,4 mil millones de parámetros totales, aunque no se dispone del número de parámetros activos por token ni del detalle de capas, cabezas de atención o dimensión oculta. El pipeline es text-generation con etiqueta conversacional, y el runtime declarado es `inkling2_loop` sobre MLX, con soporte de decodificación especulativa mediante drafter (DFlash2 en Splash, DSpark MTP en el motor propio de oMLX).

El entrenamiento del modelo de origen no está documentado en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se describe es la composición del finetune: pesos Lucebox *Fast* para razonamiento más corto, fusión *Unbound v2.1* que retira la mayoría de rechazos y un ajuste *Anti-Overthinking* aplicado específicamente sobre la capa `output.weight`. La conversión a MLX 4-bit parte del fichero IQ4_NL del repositorio GGUF de thiagovelsa.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 131.072 tokens.
- Razonamiento con esfuerzo configurable (`high` por defecto, `low` también validado por el autor).
- Generación de código: en las pruebas de velocidad se usaron prompts de prosa de unas 200 palabras y de una función Python con tests.
- Uso de herramientas (tool calling) en bucles agénticos: probado con el agente pi, con resultados problemáticos (ver limitaciones).
- Decodificación especulativa con drafter DFlash2 en Splash y DSpark MTP en el motor de oMLX.
- Caché de prompt persistente: el system prompt de pi de unos 9.100 tokens se reutilizó a 9.088/9.100 tokens entre sesiones.
- Modelo sin censura: la fusión Unbound elimina la mayoría de rechazos.
- Capacidades multilingües: no disponibles.
- Visión: no disponible en esta build; el autor la menciona solo en la variante de reemplazo v3.

## Casos de uso

- Generación de prosa y texto largo en local sobre Mac: el modelo rinde a 59,4 tok/s en un M3 Max con Splash y DFlash2, suficiente para redacción interactiva sin depender de la nube.
- Asistencia de código en el editor: con prompts de función Python y tests, el modelo genera código a velocidad interactiva; encaja en flujos donde la latencia importa más que el razonamiento profundo.
- Experimentación con decodificación especulativa: sirve para comparar DFlash2 frente a DSpark MTP y medir aceptación de tokens por ciclo de draft (3,4–4,8 en Splash).
- Evaluación de caché de prompt en agentes: útil para reproducir el escenario de system prompt de 9,1K tokens reutilizado entre sesiones, con primer token en 0,06 s frente a 14,6 s en frío.
- Investigación sobre alineación y rechazos: al ser un modelo sin censura, permite estudiar el comportamiento de un modelo con los rechazos retirados, siempre con las salvaguardas adecuadas en la aplicación.
- Reproducción de resultados: el repositorio se conserva para reproducir las mediciones publicadas de velocidad y del set de 12 preguntas.
- Prototipado de agentes con contexto largo: con 131K de ventana se pueden cargar repositorios o documentación extensa, aunque con la advertencia de los bucles de tool calling observados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta un set de sanity de 12 preguntas (12/12 en todas las configuraciones) y mediciones de velocidad en un MacBook Pro M3 Max (GPU de 40 núcleos, 128 GB de memoria unificada, 400 GB/s), con decodificación greedy y una petición a la vez:

| Motor y modelo | Generación (tok/s) | Set de 12 preguntas | Tokens de razonamiento |
|---|---:|---:|---:|
| oMLX 0.8.4 → Splash 1.7.3, este MLX 4-bit + DFlash2 | 59,4 | 12/12 | 641 |
| Splash 1.7.3, GGUF IQ4_NL de origen + DFlash2 | 50,7 | 12/12 | 642 |
| Splash 1.7.3, GGUF IQ4_NL-16GB + DFlash2 | 50,9 | 12/12 | 693 |
| oMLX 0.8.4 motor propio, DSpark MTP activado | 38,2 | 12/12 | 568 |
| oMLX 0.8.4 motor propio, DSpark MTP desactivado | 38,9 | 12/12 | 568 |
| oMLX 0.8.4 motor propio, MTP + LoopCD | 32,5 | 12/12 | 774 |

Conclusiones del autor: Splash es el motor más rápido para este modelo (17 % más que sobre el GGUF de origen y cerca del 55 % más que el motor propio de oMLX); el drafter DSpark no aporta ganancia en el motor propio; LoopCD resultó más lento y alargó el razonamiento un 35 %.

## Requisitos de hardware

- Memoria: el repositorio ocupa 16,9 GB en disco; se ejecuta en memoria unificada de Apple Silicon (probado con 128 GB, aunque el tamaño permite configuraciones menores).
- GPU: Apple Silicon exclusivamente (MLX); probado en MacBook Pro M3 Max con GPU de 40 núcleos.
- GPU de consumo NVIDIA: no soportado por esta conversión; el autor publica variantes GGUF para llama.cpp y LM Studio.
- Despliegue: oMLX 0.8.4 con Splash 1.7.3 o superior como motor externo (recomendado), o el motor propio de oMLX; el drafter incoai/Inkling-2-Mini-DFlash2 debe colocarse en un directorio de modelos de oMLX.
- Throughput: 59,4 tok/s en la configuración recomendada; 38,2–38,9 tok/s con el motor propio de oMLX.
- Caché: oMLX arranca Splash con `--persistent-cache`, `--idle-release off` y KV cache int8 por defecto; no pasa `--cached-states exact`.
- Contexto: mantener `max_context_window` en 131.072, ya que un fallo de caché a 128K implica minutos de re-prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | 26,4B totales (MoE) | 131.072 | 59,4 tok/s en M3 Max con Splash + DFlash2 | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB (GGUF) | mismo base | no disponible | 50,9 tok/s en la misma máquina | Apache 2.0 | Hugging Face, GGUF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e | mismo base | no disponible | no disponible (el autor reporta 3,9 min de media y 38 tool calls en 8 ejecuciones sin bucles) | Apache 2.0 | Hugging Face, Apple Silicon con visión |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M (GGUF) | mismo base | no disponible | no disponible | Apache 2.0 | Hugging Face, llama.cpp / LM Studio |

## Limitaciones y advertencias

- Modelo marcado como superseded por su propio autor: no se recomienda para uso nuevo; migrar a las variantes v3 + Fast + pi.
- Bucle de tool calling documentado: 286 llamadas idénticas consecutivas en una de dos ejecuciones con el agente pi; la otra se detuvo a mitad de tarea.
- Tendencia a tomar instrucciones de forma demasiado literal y a repetir llamadas a herramientas, según reportes de usuarios en pi.
- Modelo sin censura: la fusión Unbound retira la mayoría de rechazos; la responsabilidad de filtrado recae en la aplicación.
- Pruebas limitadas: una sola persona, un solo MacBook Pro M3 Max, un set de 12 preguntas y un benchmark corto de velocidad.
- Sin datos de sesgos, idiomas soportados ni evaluación de alucinación en la información disponible.
- Coste de caché: un fallo de caché a 128K implica minutos de re-prefill.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del finetune sin censura y los bucles agénticos exigen validación propia antes de producción.
- Exclusivo de Apple Silicon en este formato; para otras plataformas hay que usar las variantes GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit
- Modelo base GGUF de origen: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF IQ4_NL-16GB: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Reemplazo recomendado Apple Silicon con visión: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Reemplazo recomendado GGUF 16 GB a 128K: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Reemplazo recomendado GGUF IQ3_M: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime oMLX: https://github.com/jundot/omlx
- Motor Splash: https://github.com/incoai/splash
