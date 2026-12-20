# alllwang/affine-sn120-r000289-ifrl-pg5

## Resumen

Affine-I-9B es un modelo de lenguaje de 9.409.813.744 parametros derivado de `alllwang/affine-sn120-r000289` (denominado "r289" en la documentacion), un head de la subred 120 de Bittensor. El autor, `alllwang`, lo ha entrenado adicionalmente mediante GRPO offline con LoRA (posteriormente fusionado en pesos bf16 completos) sobre tres frentes: instruction following verificable, el protocolo de envio de agentes SWE y replay de matematicas. La arquitectura, el tokenizador y la plantilla de chat son identicos a los de r289, que a su vez se etiqueta con la arquitectura `qwen3_5`.

El modelo esta orientado a tareas de agente de ingenieria de software y a instruction following estricto. Su resultado mas destacado es SWE-bench Verified en modo estricto: 343/489 (70,1%), frente a 247/489 (50,5%) de Qwen3.5-9B y 199/489 (40,7%) de MiMo-V2.6-Distill-Qwen-9B. Tambien mejora a su base r289 en IFEval (84,5 frente a 76,9 en prompt-strict) y en Terminal-Bench 2.1 (60,2 frente a 57,3), aunque retrocede ligeramente en varios benchmarks de matematicas.

Su relevancia actual radica en que demuestra que un ajuste de RL con GRPO sobre un modelo de ~9B puede cerrar una brecha de casi 20 puntos porcentuales en SWE-bench Verified respecto a un modelo generalista del mismo tamano, con licencia MIT y pesos en safetensors, lo que facilita su evaluacion y reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia `qwen3_5` (sin cambios respecto a r289) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K en modo agente; limite de salida de 64K en matematicas |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 18,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | alllwang/affine-sn120-r000289 |
| Etiquetas | affine, bittensor-sn120, instruction-following, swe-bench, grpo |
| Descargas / likes | 136 / 0 |

## Arquitectura y entrenamiento

La model card indica que la arquitectura, el tokenizador y la plantilla de chat no se modifican respecto a r289, por lo que las innovaciones tecnicas provienen del etapa de entrenamiento posterior. El proceso descrito es un GRPO offline con adaptadores LoRA que despues se fusionan en pesos bf16 completos. El entrenamiento se organiza en tres componentes: instruction following verificable (tareas con comprobacion automatica de restricciones), el protocolo de envio del agente SWE (formato de parche y flujo de submission) y replay de matematicas para evitar el olvido catastrofico en razonamiento numerico.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. Tampoco se detalla el mecanismo de atencion ni si el modelo emplea decodificacion especulativa. La evaluacion se realizo con el modo de razonamiento activado ("thinking on"), con etiquetas think en la plantilla de chat heredada de r289.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con ventana de contexto de 128K en tareas de agente.
- Resolucion de tareas de ingenieria de software: localizacion de fallos, edicion de codigo y generacion de parches evaluables por el harness de SWE-bench.
- Uso de agentes multi-paso: el protocolo de SWE-bench se ejecuta con `mini-swe-agent 2.4.6` y tool calling, con hasta 250 pasos y 32K tokens por turno.
- Instruction following verificable: restricciones de formato y contenido evaluadas con IFEval e IFBench.
- Razonamiento matematico: AIME 2026, HMMT, BeyondAIME y MATH-500, con limite de salida de 64K tokens.
- Integracion con Claude Code 2.1.126 a traves de la API Anthropic Messages de vLLM (usada en Terminal-Bench 2.1).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Resolucion automatica de incidencias en repositorios Python: el modelo puede recibir un issue y un checkout, explorar el codigo con tool calling y emitir un parche en el formato que espera el harness de SWE-bench. Su 70,1% en SWE-bench Verified (estricto) lo hace adecuado como primer filtro antes de revision humana.
- Agente de terminal para tareas de sistema: Terminal-Bench 2.1 con Claude Code como driver obtiene 60,2, por encima de Qwen3.5-9B (26,1), lo que permite automatizar tareas de configuracion, instalacion y diagnostico en contenedores.
- Generacion de codigo con restricciones estrictas de formato: IFEval prompt-strict de 84,5 y prompt-loose de 87,8 permiten usarlo en pipelines donde la salida debe cumplir un esquema o un numero exacto de secciones.
- Asistente de matematicas competitivas: AIME 2026 con 90,8 y HMMT Nov 2025 con 83,8, con hasta 64K tokens de salida para cadenas de razonamiento largas.
- Evaluacion comparativa de politicas de RL: al publicarse con el protocolo completo (mini-swe-agent, vLLM 0.35, harness 4.1.0, control de fugas y doble puntuacion), sirve como referencia reproducible para medir el efecto de GRPO sobre un modelo base de 9B.
- Despliegue en infraestructura propia: al publicarse en safetensors con licencia MIT, puede servirse con vLLM (version usada en la evaluacion: 0.35) y adaptarse a flujos internos sin restricciones de licencia comercial.
- Investigacion sobre instruction following verificable: la mejora de r289 a Affine-I-9B en IFEval (+7,6 puntos en prompt-strict) y IFBench (+6,1) permite estudiar que componentes del entrenamiento afectan a la adherencia a instrucciones.

## Benchmarks y rendimiento

Los datos provienen de la model card. Todos los modelos se evaluaron con thinking activado; en matematicas, con limite de salida de 64K y reportando el mejor resultado de cada modelo (propio o del servicio de benchmark de Affine, marcado con ‡). En instruction following se reporta la mejor de dos configuraciones de muestreo por modelo; † indica la configuracion recomendada por Qwen3.5 (T 1,0, presence_penalty 1,5, hasta 81.920 tokens).

| Benchmark | Affine-I-9B | r289 | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B |
|---|---|---|---|---|
| SWE-bench Verified (estricto, 489 tareas) | 343/489 (70,1%) | no evaluado | 247/489 (50,5%) | 199/489 (40,7%) |
| SWE-bench Verified (harness oficial, 500 tareas) | 343/500 (68,6%) | no evaluado | 247/500 (49,4%) | 199/500 (39,8%) |
| Terminal-Bench 2.1 (Claude Code) | 60,2 | 57,3 | 26,1 | 38,7 |
| AIME 2026 | 90,8 | 90,4 | 85,8 | 59,2 |
| HMMT Feb 2025 | 80,4 | 80,8 | 78,8‡ | 52,9 |
| HMMT Nov 2025 | 83,8 | 82,1 | 80,4‡ | 54,6‡ |
| BeyondAIME | 65,3 | 67,5 | 62,4‡ | 36,4‡ |
| MATH-500 | 98,2 | 98,8 | 97,6 | 95,4 |
| IFEval (prompt-strict) | 84,5 | 76,9 | 91,8† | 68,5 |
| IFEval (prompt-loose) | 87,8 | 80,4 | 94,3† | 72,5 |
| IFBench (prompt-strict) | 49,8 | 43,7 | 64,8† | 26,2† |

Detalles metodologicos relevantes de SWE-bench Verified: se excluyeron 11 tareas cuyo parche gold no resuelve o es inestable en imagenes limpias (requests, astropy, django y scikit-learn); el sandbox corrio sin red (`--network none`) y con el historial git posterior al `base_commit` eliminado; cada prediccion se puntuo dos veces de forma independiente y solo cuenta como resuelta si ambas ejecuciones la resuelven. Tareas terminadas con parche vacio: Affine-I-9B 13, Qwen3.5-9B 87, MiMo-V2.6-Distill-Qwen-9B 213. Parches que no aplican: 4, 39 y 7 respectivamente.

En Terminal-Bench 2.1 se usaron 89 tareas x 5 ensayos, 4 h de timeout por agente, 32 CPU y 48 GB por tarea, autocompact al 45% y 32K tokens de salida por turno. Affine-I-9B obtuvo 268/445 = 60,2%, con un rango del 90% para ejecuciones unicas de 55,1-65,2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano, los pesos completos en bf16 suman aproximadamente 18,8 GB (coincide con el tamano del repo), por lo que en bf16 se necesita al menos esa cifra mas el overhead de KV cache.
- Con contexto de 128K y 32K tokens de salida por turno (configuracion usada en evaluacion), el consumo de memoria para KV cache puede ser sustancial; no se publican cifras concretas.
- GPU recomendadas: no disponible. La evaluacion se ejecuto con vLLM 0.35 y una configuracion de 32 CPU / 48 GB por tarea, pero no se especifica el modelo de GPU.
- Cabe en GPU consumer: no disponible; no se indica.
- Opciones de despliegue: vLLM 0.35 (verificado en la evaluacion, con API Anthropic Messages para Claude Code). Otras opciones como llama.cpp, Ollama o TGI no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified (estricto) | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Affine-I-9B | 9,4B | 128K en agente | 70,1% (343/489) | 60,2 | MIT | Hugging Face, 136 descargas |
| Qwen3.5-9B | no disponible | no disponible | 50,5% (247/489) | 26,1 | no disponible | no disponible |
| MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | 40,7% (199/489) | 38,7 | no disponible | no disponible |
| r289 (modelo base) | 9,4B (heredado) | no disponible | no evaluado | 57,3 | MIT (heredada) | Hugging Face |

Affine-I-9B supera a Qwen3.5-9B en 19,6 puntos en SWE-bench Verified y en 34,1 puntos en Terminal-Bench 2.1, pero queda por debajo en instruction following (IFEval prompt-strict 84,5 frente a 91,8 y IFBench 49,8 frente a 64,8) y en algunos benchmarks de matematicas (HMMT Feb 2025 y BeyondAIME). Frente a MiMo-V2.6-Distill-Qwen-9B, la ventaja es amplia en todas las categorias salvo en HMMT, donde la diferencia se reduce.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Riesgo de alucinacion: no se aportan tasas de alucinacion; en tareas de agente se observaron 13 tareas con parche vacio y 4 parches que no aplican, lo que indica fallos de finalizacion.
- Limitaciones de idioma: no se especifican los idiomas soportados; toda la evaluacion reportada es en ingles y en tareas de codigo.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial. No obstante, el modelo deriva de r289, cuya procedencia y licencia subyacente no se detallan mas alla de la etiqueta MIT.
- Contexto: 128K solo se documenta para agentes; en matematicas el limite de salida es de 64K, y en instruction following el muestreo recomendado por Qwen3.5 usa hasta 81.920 tokens.
- Caveat de evaluacion: los resultados de SWE-bench Verified excluyen 11 tareas y usan una puntuacion doble; las cifras no son directamente comparables con las de evaluaciones de terceros que usen el conjunto completo de 500 tareas sin exclusiones.
- El modelo r289 no fue evaluado en SWE-bench Verified bajo el protocolo final limpio, por lo que no hay comparacion directa en esa tarea frente a su base.
- En Terminal-Bench 2.1, los ensayos que fallaron al instalar el agente se repitieron con un timeout de setup 3x, lo que introduce una ligera heterogeneidad en la metodologia.
- No hay informacion sobre cuantizaciones publicadas ni sobre el rendimiento con pesos reducidos, por lo que el despliegue en GPU de menor capacidad requeriria cuantizacion propia y reevaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/alllwang/affine-sn120-r000289-ifrl-pg5
- Modelo base: https://huggingface.co/alllwang/affine-sn120-r000289
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
