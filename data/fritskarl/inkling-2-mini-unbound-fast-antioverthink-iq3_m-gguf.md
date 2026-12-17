# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF es una cuantización en formato GGUF (tipo `IQ3_M`, 12,0 GiB) realizada por el usuario fritskarl sobre el modelo base `thinkingmachines/Inkling-2-Mini`, combinando tres derivados: el merge Unbound (que elimina la mayoría de rechazos), el ajuste LuceLoop Fast de Lucebox y un LoRA Anti-Overthinking. El resultado es un modelo de arquitectura MoE de 26.070.385.152 parámetros totales (unos 26B) orientado a generación de texto conversacional y uso como agente de código, con un layout de capas denominado `inkling2_loop` y soporte de decodificación especulativa mediante un drafter DSpark (`mtp.safetensors`).

Su relevancia práctica es acotada y muy específica: está diseñado para caber íntegro en una GPU NVIDIA de 16 GB (probado en RTX 5060 Ti) con 64K tokens de contexto sin spill, y para ser la variante más rápida en Mac con Splash (65,2 tok/s en un M3 Max). Sin embargo, el propio autor marca el repositorio como **superseded**: en una prueba con el agente de código pi el build AntiOverthink entró en un bucle de 286 llamadas idénticas a herramientas en una de sus dos ejecuciones y se detuvo a mitad de tarea en la otra. Recomienda sustituirlo por los builds Unbound v3 + Fast + pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (layout `inkling2_loop`, transformer con visitas de atención completa; el detalle de capas no está en la información disponible) |
| Parametros totales | 26.070.385.152 (≈26B, según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K sin spill en GPU de 16 GB con `-ub 128`; hasta 128K en Splash (Mac) |
| Tipos de cuantizacion | IQ3_M (este repo); el autor referencia también IQ4_NL (16,4 GiB) e IQ4_NL-16GB (14,0 GiB) |
| Idiomas soportados | no disponible en la información proporcionada (el repo no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Splash); incluye `mtp.safetensors` (DSpark drafter) e `imatrix-full-precision.gguf` |

## Arquitectura y entrenamiento

El modelo es un MoE de 26B parámetros totales con un layout de capas propio llamado `inkling2_loop`, que se describe como "8 visitas de atención completa" en el cálculo de la caché KV. No se dispone del número de parámetros activos, del número de expertos ni de la dimensión de las capas. El repo incluye un fichero de matriz de importancia (`imatrix-full-precision.gguf`, 86 MiB) calculado sobre el rebuild de precisión completa, lo que indica que la cuantización IQ3_M se generó con cuantización por importancia (imatrix) en lugar de una cuantización uniforme.

El entrenamiento original corresponde a `thinkingmachines/Inkling-2-Mini`, sobre el que se aplicaron sucesivamente el merge Unbound (eliminación de rechazos), el ajuste LuceLoop Fast de Lucebox y el LoRA Anti-Overthinking. No hay datos en la información disponible sobre número de tokens de entrenamiento, composición del dataset, RLHF ni DPO. La innovación técnica destacable es la decodificación especulativa mediante un drafter DSpark (`mtp.safetensors`, 607 MiB); no obstante, el autor advierte que llama.cpp no ejecuta drafter para este modelo, por lo que la aceleración especulativa solo está disponible en Splash.

## Capacidades

- Generación de texto conversacional en modo multi-turno, con etiquetas think para razonamiento explícito y un parámetro de esfuerzo de razonamiento (`high` por defecto; `low` también funcionó en una prueba pequeña).
- Generación de código: en el subconjunto fijo de 40 problemas de HumanEval el build obtiene 38/40 con ejecución real contra los tests.
- Uso como agente de código con tool calling: en la tarea del agente pi obtuvo 3/3, aunque con el caveat documentado de bucles de llamadas repetidas.
- Razonamiento multi-paso con caché persistente de estados (`--persistent-cache --cached-states exact` en Splash).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no soportada; el repo es solo texto ("Text only").
- Audio: no disponible.
- Modo sin censura (uncensored): el merge Unbound elimina la mayoría de rechazos, lo que traslada al usuario la responsabilidad del filtrado.

## Casos de uso

- Agente de código en local sobre GPU de 16 GB: con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -c 65536` el modelo cabe completo en una RTX 5060 Ti con 64K de contexto, lo que permite ejecutar tareas de edición de repositorios pequeños sin depender de la nube. Es el caso de uso principal declarado por el autor, aunque con la advertencia de bucles en el agente pi.
- Autocompletado y generación de funciones en pipelines de CI/CD: el modelo obtiene 38/40 en HumanEval ejecutado, por lo que es adecuado para generar tests o parches cortos en un paso de verificación previo a la revisión humana.
- Asistente conversacional sin filtros en entornos controlados: el merge Unbound suprime la mayoría de rechazos, útil para investigación sobre seguridad, red teaming o evaluación de sesgos, siempre que la aplicación añada su propia capa de filtrado.
- Inferencia rápida en Mac Apple Silicon con Splash: 65,2 tok/s en un M3 Max con contexto hasta 128K y decodificación especulativa DSpark, adecuado para prototipado interactivo en portátil.
- Servidor de desarrollo con llama.cpp (`llama-server`): compatible con endpoints y con LM Studio, sirve para montar una API local de chat con 64K de contexto en una máquina de 16 GB de VRAM.
- Evaluación comparativa de cuantizaciones: el repo publica KL-divergence frente al rebuild de precisión completa (KL medio 0,0223, 96,5 % de mismo top-1, +0,39 % de perplejidad), lo que lo convierte en un punto de referencia útil para calibrar el impacto de IQ3_M frente a IQ4_NL.
- Razonamiento con esfuerzo configurable: permite bajar a `low` para tareas cortas y subir a `high` para tareas de código, ajustando latencia y calidad en el mismo servidor.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Contexto |
|---|---|---|
| HumanEval (subconjunto fijo de 40 problemas, ejecutado) | 38/40 | Greedy, reasoning effort `high`, máx. 8.192 tokens por problema |
| Tarea del agente pi | 3/3 | Una sola tarea pequeña; en otra ejecución el build AntiOverthink entró en bucle (286 llamadas idénticas) |
| KL-divergence medio vs rebuild de precisión completa | 0,0223 | 60 × 512 tokens de código y documentación held-out |
| KL-divergence percentil 99 | 0,293 | Igual |
| Mismo top-1 | 96,5 % | Igual |
| Perplejidad vs referencia | +0,39 % | Igual |
| Throughput en RTX 5060 Ti | ~58-60 tok/s | Prompt corto, llama.cpp b12776 CUDA 13.5 |
| Throughput en M3 Max | 65,2 tok/s | Splash |

Comparación de cuantizaciones del mismo finetune publicada por el autor: IQ4_NL (16,4 GiB) obtiene KL medio 0,0082 y 97,9 % de mismo top-1; IQ4_NL-16GB (14,0 GiB) obtiene 0,0145 y 97,1 %; IQ3_M (12,0 GiB, este repo) obtiene 0,0223 y 96,5 %. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos; con caché KV a q8_0 (unos 40 KB por token según el autor) el total cabe en 16 GB con 64K de contexto usando `-ub 128`. Con el `-ub 512` por defecto hay spill ya a 64K; a 80K con `-ub 128` se derraman unos 0,4 GB.
- GPU recomendadas: RTX 5060 Ti de 16 GB (probada, sin spill a 64K); cualquier GPU NVIDIA de 16 GB o más; el build IQ4_NL-16GB (14 GiB) solo permite unos 24K de contexto en la misma tarjeta.
- Consumer GPU: sí, en tarjetas de 16 GB. No cabe en GPUs de 8 o 12 GB sin offload a RAM.
- Mac: M3 Max con Splash, hasta 128K de contexto con decodificación especulativa DSpark.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Splash (macOS con oMLX), PolyStrata (según la recomendación del autor para el build sustituto).
- Latencia y throughput: ~58-60 tok/s en RTX 5060 Ti con prompt corto; 65,2 tok/s en M3 Max con Splash. llama.cpp no ejecuta drafter para este modelo.
- Ajustes recomendados: `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -b 512 -c 65536 --jinja --temp 0.6 --top-p 0.95`. En Windows, configurar CUDA Sysmem Fallback Policy en "Prefer No Sysmem Fallback" para que el agotamiento de VRAM dé error en lugar de ralentizar silenciosamente.

## Comparativa con modelos similares

| Build | Tamano | KL medio | Mismo top-1 | PPL vs ref. | Contexto en 16 GB | Licencia |
|---|---:|---:|---:|---:|---|---|
| thiagovelsa IQ4_NL | 16,4 GiB | 0,0082 | 97,9 % | +0,29 % | no cabe completo en 16 GB | Apache 2.0 |
| IQ4_NL-16GB | 14,0 GiB | 0,0145 | 97,1 % | +1,04 % | ~24K | Apache 2.0 |
| IQ3_M (este repo) | 12,0 GiB | 0,0223 | 96,5 % | +0,39 % | 64K | Apache 2.0 |
| Unbound v3 + Fast + pi (sustituto recomendado) | no disponible | no disponible | no disponible | no disponible | 128K (build 16GB-128K) | Apache 2.0 |

La comparación con modelos de otras familias (por ejemplo, otros MoE de ~26B cuantizados a IQ3_M) no está disponible en la información proporcionada. El sustituto recomendado por el autor, `fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final`, se probó en 8 ejecuciones con thinking off/high sin bucles (racha idéntica más larga de 1), 3,9 minutos de media y 38 llamadas a herramientas, frente al fallo de bucle del build AntiOverthink.

## Limitaciones y advertencias

- **Repositorio superseded**: el autor recomienda explícitamente no usar este build y migrar a Unbound v3 + Fast + pi. Los ficheros se mantienen solo por reproducibilidad.
- **Bucles de llamadas a herramientas**: en una prueba con el agente pi se registraron 286 llamadas idénticas consecutivas antes de detenerlo; en la otra ejecución se detuvo a mitad de tarea. Usuarios reportaron además interpretación demasiado literal de instrucciones y repetición de llamadas.
- **Modelo sin censura**: el merge Unbound elimina la mayoría de rechazos; la aplicación debe implementar su propio filtrado y el usuario asume la responsabilidad del uso.
- **Pruebas muy limitadas**: un solo M3 Max, una sola RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una única tarea de agente pequeña. No hay validación en producción ni en otros idiomas.
- **Contexto efectivo**: la caché KV consume unos 40 KB por token a q8_0 (más de los 16 KB esperables de 8 visitas de atención completa), lo que limita el contexto real a 64K en 16 GB.
- **Muestreo**: usar `temperature 0.6` y `top_p 0.95`; el autor desaconseja DRY sampling. El modo `low` de esfuerzo de razonamiento no se probó en sesiones largas.
- **Solo texto**: no hay capacidades de visión ni audio.
- **Idiomas**: no declarados; no hay garantía de calidad multilingüe.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y los derivados deben verificarse individualmente por si arrastran restricciones adicionales no reflejadas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Derivado Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Ajuste LuceLoop Fast: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Rebuild AntiOverthink de thiagovelsa: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Sustituto recomendado (Apple Silicon, con visión): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Sustituto recomendado (16 GB, 128K, GGUF): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Sustituto recomendado (llama.cpp / LM Studio): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Drafter DSpark: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
