# doth4580/Inkling-2-Mini-DotH-DWarp-v1

## Resumen
Inkling-2-Mini DotH-DWarp-v1 es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por el usuario doth4580 sobre el framework DWarp, diseñado para acelerar la inferencia de `thinkingmachines/Inkling-2-Mini`. No es un modelo de lenguaje autónomo: se acopla al modelo objetivo congelado dentro de un runtime de decodificación especulativa para proponer hasta 15 tokens borrador por pasada paralela (B = 16), que el modelo objetivo verifica en paralelo. Cada token propuesto pasa por una verificación exacta contra el objetivo, de modo que la decodificación es matemáticamente sin pérdida y preserva la distribución de salida exacta de Inkling-2-Mini.

El modelo emplea una arquitectura MoE con atención block-diffusion y un mecanismo propio denominado DWarp, con dos checkpoints publicados: uno canónico en BF16 de 418,96 millones de parámetros (800 MiB) y otro pre-cuantizado en NVFP4 con esquema Four Over Six (4/6-MSE) de 321 MiB. Incorpora una lista corta Top-64 residente en L1 de 32 KB y una edición Carry-Over con compuerta de plausibilidad (q >= 0,05).

Su relevancia radica en las ganancias medidas sobre el DSpark incluido de serie en Inkling-2-Mini: entre +29,6% y +37,7% de mediana de decodificación y entre -8,5% y -20,3% de TPOT en configuraciones TP=1, TP=2 y TP=4 sobre NVIDIA DGX Spark (GB10). Además, resuelve el colapso de aceptación en prosa creativa de alta entropía, donde el DSpark de serie cae al 1-12% de aceptación mientras DWarp-v1 sostiene un 22-44%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención block-diffusion (framework DWarp) |
| Parametros totales | 418,96 M (checkpoint BF16 canónico) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y NVFP4 (esquema Four Over Six, 4/6-MSE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y NVFP4 pre-cuantizado) |

## Arquitectura y entrenamiento
DWarp-v1 es un modelo borrador de decodificación especulativa multi-régimen construido sobre el framework DWarp. Su arquitectura combina un backbone MoE con atención block-diffusion y un bucle Markov Top-64 residente en L1 de 32 KB con CUDA graphs, junto con una edición Carry-Over con compuerta de plausibilidad. El checkpoint canónico contiene 101 tensores y 418,96 M de parámetros en BF16; el checkpoint NVFP4 aplica cuantización Four Over Six (4/6-MSE) a 36 proyecciones del backbone y mantiene 65 tensores sensibles en BF16, con un RMSE relativo medio del 8,65%.

El modelo se entrena como adaptador (*adapter*) sobre `thinkingmachines/Inkling-2-Mini` congelado, no como modelo independiente. La innovación principal es la propuesta de hasta 15 tokens por pasada paralela (B = 16) con verificación exacta por parte del objetivo: exactitud greedy a T = 0 y rechazo de residuo disperso exacto a T > 0. La lista corta Top-64 residente en L1 retiene el 99,94% de la aceptación greedy con vocabulario completo y supera a este último a T = 0,85 (4,312 frente a 4,276 tokens por paso de verificación). No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades
- Generación de tokens borrador para decodificación especulativa sobre Inkling-2-Mini, con hasta 15 tokens por pasada paralela.
- Verificación sin pérdida: preserva la distribución de salida exacta del modelo objetivo (greedy exacto a T = 0, rechazo de residuo exacto a T > 0).
- Aceptación sostenida en cinco regímenes: código, contexto largo, matemáticas, prosa y herramientas (480 bloques por régimen).
- Rendimiento estable en prosa creativa de alta entropía: 22-44% de aceptación frente al 1-12% del DSpark de serie.
- Soporte de despliegue multi-nodo: TP1-TP8 con *cluster serving* en el runtime veloGB10.
- Compatibilidad con kernels NVFP4 del backbone y con el bucle Markov Top-64 en L1.
- No es un modelo de chat ni de instrucciones: no genera respuestas de forma autónoma, no soporta tool calling propio ni razonamiento multi-paso independiente.

## Casos de uso
- Aceleración de servidores de inferencia para Inkling-2-Mini: sustituir el DSpark de serie por DWarp-v1 en el runtime veloGB10 para elevar la mediana de decodificación de 56,8 a 73,6 tok/s en TP=1 y de 80,6 a 111 tok/s en TP=2.
- Despliegue en DGX Spark (GB10): el checkpoint NVFP4 de 321 MiB y la lista Top-64 de 32 KB encajan en la memoria unificada LPDDR5X del dispositivo, permitiendo servir el modelo con menor huella.
- Generación de código en producción: el régimen `code` alcanza 94,2 tok/s en TP=1 (frente a 64,3 del DSpark), adecuado para autocompletado y asistentes de programación de baja latencia.
- Escritura creativa y prosa larga: la aceptación sostenida del 22-44% evita el colapso del DSpark de serie y mantiene 78,6 tok/s en TP=2 y 165 tok/s en TP=4 en el régimen `Story`.
- Reducción de latencia de primera salida: la mejora del suelo de throughput en 12 de 12 turnos reduce la latencia de primera salida visible entre un 41,7% y un 61,1%.
- Investigación en decodificación especulativa: el código de referencia PyTorch en `reference/` permite reproducir el borrador, la evaluación por regímenes y la cuantización NVFP4 para experimentos propios.
- Servicio multi-nodo con TP=2: DWarp-v1 en TP=2 (111 tok/s) se aproxima al DSpark de serie en TP=4 (122 tok/s) con la mitad de nodos, reduciendo coste de infraestructura.

## Benchmarks y rendimiento

Comparativa de servicio en NVIDIA DGX Spark (GB10, sm_121a) con VeloBenchmark 0.4.2, `1_DECODE_TEST`, frente al DSpark de serie (`mtp.safetensors`):

| Topologia | Borrador | Mediana decode | TPOT | Ansi C (med) | Python (med) | Philosophy (med) | Story (med / aceptación) |
|---|---|---|---|---|---|---|---|
| TP=1 | Stock DSpark | 56,8 tok/s | 19,9 ms | 64,3 tok/s | 88,1 tok/s | 51,8 tok/s | 41,7 tok/s (12%) |
| TP=1 | DWarp-v1 | 73,6 tok/s (+29,6%) | 18,2 ms (-8,5%) | 94,2 tok/s (+46,5%) | 91,7 tok/s (+4,1%) | 56,4 tok/s (+8,9%) | 43,5 tok/s (+4,3%) / 22% |
| TP=2 | Stock DSpark | 80,6 tok/s | 14,8 ms | 131 tok/s | 137 tok/s | 65,3 tok/s | 65,6 tok/s (1%) |
| TP=2 | DWarp-v1 | 111 tok/s (+37,7%) | 11,8 ms (-20,3%) | 135 tok/s (+3,1%) | 151 tok/s (+10,2%) | 88,9 tok/s (+36,1%) | 78,6 tok/s (+19,8%) / 44% |

Resultados offline en 5 regímenes retenidos (480 bloques por régimen, B = 16, Top-64 en L1):

| Metrica | Valor |
|---|---|
| Ganancia de aceptación greedy | +43,4% |
| Ganancia de aceptación con muestreo | +30,8% |
| Retención de aceptación greedy con Top-64 frente a vocabulario completo | 99,94% |
| Tokens por paso de verificación a T = 0,85 (Top-64 frente a vocabulario completo) | 4,312 frente a 4,276 |
| Mejora del suelo de throughput | +2,4% a +50,1% en 12/12 turnos |
| Reducción de latencia de primera salida visible | -41,7% a -61,1% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que DWarp-v1 no es un modelo de lenguaje evaluable de forma autónoma.

## Requisitos de hardware
- VRAM estimada: 800 MiB para el checkpoint BF16 y 321 MiB para el checkpoint NVFP4, más la memoria del modelo objetivo Inkling-2-Mini y del runtime.
- GPU validadas: NVIDIA DGX Spark (GB10, sm_121a) con memoria unificada LPDDR5X; soporte nativo CUDA/Rust para sm_121a en veloGB10.
- Cabe en GPU de consumo: no hay datos publicados sobre GPUs de consumo; el runtime documentado está orientado a GB10 y despliegues multi-nodo TP1-TP8.
- Opciones de despliegue: runtime veloGB10 (CUDA/Rust) y código de referencia PyTorch en `reference/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TPOT de 18,2 ms en TP=1 y 11,8 ms en TP=2; mediana de decodificación de 73,6 tok/s en TP=1 y 111 tok/s en TP=2; picos de 128 tok/s en TP=2 y 165 tok/s en TP=4 en el régimen `Story`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWarp-v1 (este modelo) | 418,96 M | no disponible | 73,6 tok/s (TP=1), 111 tok/s (TP=2); aceptación Story 22-44% | Apache 2.0 | Hugging Face, 1,2 GB de repo |
| Stock DSpark (`mtp.safetensors`) de Inkling-2-Mini | no disponible | no disponible | 56,8 tok/s (TP=1), 80,6 tok/s (TP=2); aceptación Story 1-12% | la del modelo base | incluido con Inkling-2-Mini |
| Otros borradores de decodificación especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo de lenguaje autónomo: requiere el modelo objetivo `thinkingmachines/Inkling-2-Mini` congelado y un runtime de decodificación especulativa compatible.
- El soporte nativo completo está ligado a sm_121a (GB10) y al runtime veloGB10; el código PyTorch de `reference/` es de referencia, no un motor de producción.
- La model card marca `inference: false` en los metadatos de la librería safetensors.
- No hay información publicada sobre sesgos, idiomas soportados ni riesgo de alucinación; al preservar la distribución del objetivo, hereda los sesgos y alucinaciones de Inkling-2-Mini.
- La latencia y el throughput medidos corresponden exclusivamente a DGX Spark (GB10); no se garantizan en otras GPUs.
- El checkpoint NVFP4 introduce un error de cuantización con RMSE relativo medio del 8,65% en el backbone, aunque la verificación del objetivo mantiene la salida sin pérdida.
- Licencia Apache 2.0 para los pesos del borrador; el uso comercial del sistema completo depende también de la licencia de Inkling-2-Mini.
- No se dispone de datos sobre longitud de contexto, composición del dataset de entrenamiento ni proceso de alineación (RLHF/DPO).

## Enlaces
- [Hugging Face: doth4580/Inkling-2-Mini-DotH-DWarp-v1](https://huggingface.co/doth4580/Inkling-2-Mini-DotH-DWarp-v1)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Runtime veloGB10](https://github.com/sf-stav/veloGB10)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- Referencias arXiv citadas en los tags: arXiv:2602.06036, arXiv:2606.02091, arXiv:2607.05147, arXiv:2609.22098, arXiv:2610.20175, arXiv:2408.08696, arXiv:2609.14717, arXiv:2512.02010, arXiv:1503.02531, arXiv:2211.17192, arXiv:2302.01318, arXiv:2305.09781, arXiv:2402.12374
