# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final es una cuantización GGUF IQ3_M del modelo Inkling-2-Mini, un transformer de tipo mixture-of-experts (MoE) de 26.070 millones de parámetros totales desarrollado originalmente por Thinking Machines. Esta versión concreta la publica el usuario fritskarl como un derivado apilado sobre cuatro modelos base: la variante Unbound v3 de nokeepai (que elimina los rechazos), el ajuste Fast de Lucebox (razonamiento más conciso), el adaptador pi de harness-hub (entrenado con RL para el agente de código pi) y el Inkling-2-Mini original.

El resultado es un modelo orientado a funcionar como agente de código local en tarjetas de 16 GB de VRAM, con un fichero de 12.0 GiB en cuantización IQ3_M y un contexto máximo recomendado de 64K tokens en llama.cpp. La relevancia actual reside en que empaqueta tres modificaciones independientes (eliminación de rechazos, razonamiento abreviado y adaptación a un arnés de agente concreto) en un único GGUF listo para llama.cpp, LM Studio o Splash.

La model card advierte explícitamente de que se trata de un modelo sin censura ("uncensored") y de que las pruebas realizadas sobre esta cuantización se limitan a la calidad de cuantización; las pruebas de agente y API se ejecutaron sobre la build oQ4e MLX, no sobre este GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (layout `inkling2_loop`), atención BF16 con expertos NVFP4/MXFP8 en el modelo origen |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 64K recomendado en llama.cpp con tarjeta de 16 GB; hasta 128K en Splash |
| Tipos de cuantización | IQ3_M (12.0 GiB); existe build oQ4e MLX separada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal) + `mtp.safetensors` (drafter DSpark) + imatrix GGUF |
| Tamaño del repositorio | 13.6 GB |
| Fichero principal | `Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M.gguf`, 12.894.497.024 B (12.0 GiB) |
| SHA-256 del GGUF | `262364a7a178fbabfc5c36ac305e04f622cb1f46bfb103d1e6489c18c2c12f33` |
| Cuantizado por | fritskarl |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26,07 B de parámetros totales, en el layout propietario `inkling2_loop` que leen llama.cpp, LM Studio y Splash. En el checkpoint original de Thinking Machines los expertos están en NVFP4/MXFP8 y la atención en BF16; el add-on "Prime" de Unbound v3 va fusionado y actúa sobre atención y expertos. El número de parámetros activos por token no se detalla en la información disponible.

La receta de apilado consta de tres pasos documentados. Primero se parte de nokeepai/Inkling-2-Mini-Unbound v3 (revisión `14d5c3e`), que elimina los rechazos y añade Prime para que el modelo deje de deliberar y actúe. Después se fusiona el adaptador pi final de harness-hub (`Inkling-2-Mini-pi-adapted-lora-F16.gguf`, revisión `610e917`, rango 32, alpha 64) mediante la fórmula `W + (α/r)·B·A` sobre los 96 tensores de atención q/k/v/o; este adaptador se entrenó con RL para el agente de código pi con esfuerzo de razonamiento `high`, y harness-hub midió +12,7 puntos en Terminal-Bench 2.1 con límite de una hora y entre un 38 % y un 40 % menos de tokens de salida por tarea resuelta. Por último se aplica el delta "Fast" de Lucebox sobre `attn.wo_ud` en las 24 capas, que reduce aproximadamente a la mitad los tokens de pensamiento. La cuantización IQ3_M se generó con imatrix propia (`imatrix-v3-fast-pi-final.gguf`, 86 MiB).

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento configurable por petición (`reasoning_effort: high`).
- Generación de código y uso como agente de codificación dentro del arnés pi, con soporte de tool calling (llamada bien formada 10/10 en la prueba del checkpoint).
- Razonamiento multi-paso y bucles de agente largos: la prueba de galería de fotos completó 10/10 en dos ejecuciones con 38 y 40 llamadas a herramientas, sin bucles.
- Razonamiento conciso gracias al ajuste Fast (aproximadamente la mitad de tokens de pensamiento).
- Sin rechazos por diseño (Unbound v3), lo que incluye seguir instrucciones dañinas.
- Solo texto: esta build no incluye visión (la visión solo está en la build oQ4e MLX para Apple Silicon).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de código local en estación de trabajo: con 12 GiB de pesos y 64K de contexto en una GPU de 16 GB, se puede ejecutar pi contra un `llama-server` local usando `"api": "openai-completions"` y `contextWindow` igual al valor de `-c`, de modo que el agente compacte a tiempo.
- Automatización de tareas de terminal: el adaptador pi se entrenó específicamente para Terminal-Bench 2.1 con esfuerzo `high`, por lo que encaja en flujos de resolución de tareas de shell con múltiples llamadas a herramientas.
- Refactorización y edición de repositorios medianos: el contexto de 64K permite cargar varios ficheros y el historial de herramientas en una sola sesión sin salir de la VRAM de una tarjeta de consumo.
- Generación de código en pipelines de CI/CD: al exponer una API compatible con OpenAI Completions mediante `llama-server --jinja`, se puede integrar como servicio interno de generación o revisión de parches.
- Experimentación en investigación sobre alineamiento y rechazos: la variante Unbound permite estudiar el comportamiento del modelo sin capas de negativa, útil para analizar sesgos y modos de fallo en entornos controlados.
- Despliegue en Apple Silicon con decodificación especulativa: en Splash, con el drafter DSpark (`mtp.safetensors` o `incoai/Inkling-2-Mini-DFlash2`) y `--max-context 128K`, para sesiones de agente más largas en Mac.
- Prototipado de asistentes conversacionales sin filtros en entornos de test aislados, donde se requiere evaluar la respuesta del modelo ante instrucciones que otros modelos rechazarían.

## Benchmarks y rendimiento

Calidad de cuantización medida con `llama.cpp --kl-divergence` sobre 60 secuencias de 512 tokens de código y documentación reservados, comparando contra el GGUF BF16 de origen de su propio checkpoint:

| Build | Tamaño | KL media | KL percentil 99 | Mismo top-1 | PPL vs origen |
|---|---:|---:|---:|---:|---:|
| Este IQ3_M (pi final) | 12.0 GiB | 0.0231 | 0.285 | 96.3 % | +0.78 % |
| IQ3_M anterior (pi preview), misma receta | 12.0 GiB | 0.0227 | 0.307 | 96.4 % | +0.83 % |

Pruebas del checkpoint con adaptador final (build oQ4e MLX, M3 Max, no este GGUF):

| Prueba | Resultado |
|---|---|
| Galería de fotos con pi en Orca, thinking `high` | 2 ejecuciones, 10/10 ambas, sin bucles, 38 y 40 llamadas a herramientas, 2,7 y 2,4 min (la build anterior tardó 3,3 y 3,7 min) |
| Comprobación de tool call | Llamada bien formada 10/10 |
| Terminal-Bench 2.1 (medido por harness-hub con el adaptador) | +12,7 puntos con límite de 1 hora; 38–40 % menos tokens de salida por tarea resuelta |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12.0 GiB de pesos; con contexto de 64K y caché KV en `q8_0` (`-ctk q8_0 -ctv q8_0`) cabe en una tarjeta NVIDIA de 16 GB sin pantalla, usando `-ub 128`. Con el `-ub 512` por defecto el modelo se sale de la VRAM.
- GPU recomendadas: NVIDIA de 16 GB (por ejemplo RTX 4080, RTX 4060 Ti 16 GB, A4000) para el contexto de 64K; en Apple Silicon funciona vía Splash con hasta 128K de contexto.
- Cabe en GPU de consumo: sí, en modelos de 16 GB de VRAM con la configuración indicada.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (lee el layout `inkling2_loop`), Splash en Mac con drafter DSpark, y el build oQ4e MLX para Apple Silicon. No se mencionan vLLM ni TGI.
- Comando de referencia en llama.cpp: `llama-server -m <gguf> -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -b 512 -c 65536 -np 1 --jinja --temp 0.6 --top-p 1.0`.
- Muestreo: `temperature 0.6`, `top_p 1.0`; no usar temperatura 0 porque nokeep reporta bucles de pensamiento a 0.
- Latencia y throughput: no disponibles de forma agregada; las pruebas de agente reportan 2,4–2,7 minutos por tarea de 38–40 llamadas a herramientas en un M3 Max con la build oQ4e.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Inkling-2-Mini-Unbound-v3-Fast-pi-final IQ3_M) | 26,07 B (MoE) | 64K (llama.cpp, 16 GB); 128K en Splash | IQ3_M, 12.0 GiB | Apache 2.0 | Sin rechazos, adaptado al agente pi, razonamiento abreviado |
| Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M (preview) | 26,07 B (MoE) | 64K | IQ3_M, 12.0 GiB | Apache 2.0 | Misma receta con adaptador pi preview; KL media 0.0227 |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final oQ4e (MLX) | 26,07 B (MoE) | no disponible | oQ4e MLX | Apache 2.0 | Añade visión en Apple Silicon; base de las pruebas de agente |
| thinkingmachines/Inkling-2-Mini (original) | 26,07 B (MoE) | no disponible | BF16 y otras | no disponible en esta ficha | Modelo base sin modificaciones de rechazo ni adaptadores |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound elimina los rechazos y sigue instrucciones dañinas. La responsabilidad de uso y del filtrado en la aplicación recae en el desplegador.
- Pruebas limitadas sobre este GGUF: solo se ha verificado la calidad de cuantización; las pruebas de agente y API se hicieron sobre la build oQ4e MLX.
- Riesgo de bucles de pensamiento con temperatura 0; el autor recomienda explícitamente no usarla.
- El adaptador pi no se entrenó con la Responses API: debe usarse `"api": "openai-completions"`.
- Solo texto en esta build; la visión solo existe en la variante oQ4e MLX.
- Idiomas soportados no documentados; no hay garantías de calidad multilingüe.
- En llama.cpp con 16 GB de VRAM hay que ajustar `-ub 128` para que el contexto de 64K no desborde la VRAM.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de plataformas o normativa aplicable según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build oQ4e MLX del mismo checkpoint: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- IQ3_M anterior (pi preview): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Modelo base Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Ajuste Fast de Lucebox: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi de harness-hub: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Adaptador pi en GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Utilidad pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
