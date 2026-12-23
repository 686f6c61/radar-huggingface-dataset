# domain-specific-clts/l1b-mathmix-fft-30m-l7

## Resumen

`l1b-mathmix-fft-30m-l7` es un cross-layer transcoder (CLT) para el modelo `meta-llama/Llama-3.2-1B`, desarrollado por la organizacion `domain-specific-clts`. No es un modelo generativo de proposito general, sino un artefacto de interpretabilidad mecanistica: una red de transcoders que aproxima la computacion interna de Llama-3.2-1B mediante features dispersas, permitiendo construir grafos de atribucion y analizar que circuitos internos se activan ante una entrada dada.

El artefacto se obtiene mediante ajuste fino completo del CLT base `mntss/clt-llama-3.2-1b-524k` sobre el dominio **mathmix**, una mezcla de datos matematicos (problemas de palabra, instrucciones matematicas y GSM8K) con una pequena proporcion de FineWeb-Edu. El entrenamiento consume 29.982.720 tokens en una epoca, con un coeficiente de dispersidad L0 de 7 y una tasa de aprendizaje de 2e-05, usando el framework CLT-Forge con ventanas de 64 tokens.

Su relevancia reside en que especializa la extraccion de features interpretables al dominio matematico: frente al CLT base, reduce el L0 agregado de 270 a 236, mejora la varianza explicada de 0,6198 a 0,7517 y reduce la divergencia KL de 2,4660 a 1,0699 al sustituir las activaciones del modelo original por las del transcoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre Llama-3.2-1B: 16 capas x 32.768 features, activacion JumpReLU, decodificadores cross-layer |
| Parametros totales | no disponible (repo de 20,4 GB en bfloat16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2-1B) |
| Licencia | no disponible |
| Formato de pesos | formato circuit-tracer, bfloat16 |

## Arquitectura y entrenamiento

El CLT sigue la arquitectura del base `mntss/clt-llama-3.2-1b-524k`: 16 capas con 32.768 features cada una, activacion JumpReLU y decodificadores cross-layer. Lee las activaciones en `hook_resid_mid` y escribe en `hook_mlp_out`, de modo que puede sustituir la computacion interna del transformer original y medirse frente a ella. Los parametros entrenables son `W_enc`, `b_enc`, `log_threshold`, `W_dec` y `b_dec`.

El ajuste fino es completo (todos los parametros entrenables, en fp32) sobre una mezcla de datos por cuota de tokens: `orca-math-word-problems-200k` 46 %, `OpenMathInstruct-2` 36 %, `fineweb-edu` 15 % y `gsm8k` 3 % (GSM8K se quedo 11,1 M de tokens por debajo de su cuota del 25 %). Se entrena una epoca de 29.982.720 tokens con muestreo aleatorio de documentos completos, coeficiente de dispersidad L0 de 7, tasa de aprendizaje 2e-05 y el trainer CLT-Forge con ventanas de 64 tokens.

## Capacidades

- Extraccion de features dispersas e interpretables de las activaciones internas de Llama-3.2-1B en el dominio matematico.
- Construccion de grafos de atribucion sobre prompts para identificar circuitos y features relevantes.
- Evaluacion de fidelidad de reemplazo: comparacion de la distribucion de siguiente token del modelo original frente al modelo con el CLT insertado (KL, top-1).
- Especializacion en dominio matematico (problemas de palabra, instrucciones matematicas, GSM8K) con menor L0 que el CLT base.
- No es un modelo de generacion de texto: no tiene capacidades de chat, tool calling, agentes ni vision por si mismo.
- Multilingue: no disponible (depende del modelo base).

## Casos de uso

- Analisis de circuitos matematicos: insertar el CLT mediante `ReplacementModel` y generar grafos de atribucion de 200 prompts para localizar que features y capas contribuyen a la resolucion de problemas aritmeticos.
- Investigacion de interpretabilidad comparada: medir la degradacion de fidelidad (KL, top-1) al sustituir activaciones del transformer por las del transcoder en tareas de matematicas, usando el CLT base como referencia.
- Auditoria de comportamiento en dominio: identificar features asociadas a errores de calculo o a atajos en problemas de palabra, aprovechando la mezcla de Orca-Math, OpenMathInstruct-2 y GSM8K.
- Desarrollo de tecnicas de edicion de activaciones: usar los decodificadores cross-layer para intervenir sobre features concretas y observar el efecto en la salida del modelo.
- Validacion de pipelines de interpretabilidad: servir como punto de control especializado para probar herramientas de circuit-tracer antes de desplegarlas sobre CLT generalistas.
- Estudio de la relacion entre dispersidad y fidelidad: comparar el L0 de 236 frente al 270 del baseline para calibrar coeficientes de dispersidad en nuevos entrenamientos.

## Benchmarks y rendimiento

Evaluacion sobre `mathmix/val` (2.048 documentos retenidos). El baseline es el CLT base `mntss/clt-llama-3.2-1b-524k`. L0 se suma sobre capas; EV es varianza explicada; KL y top-1 comparan la distribucion de siguiente token con el CLT insertado; las puntuaciones de grafo provienen de grafos de atribucion de 200 prompts.

| CLT | L0 sum | EV mean | KL | top-1 | output repl. score | graph repl. score | paired diff vs baseline | graph compl. |
|---|---|---|---|---|---|---|---|---|
| baseline | 270 | 0,6198 | 2,4660 | 0,3926 | 0,8094 | 0,6920 | - | 0,9073 |
| XS30L7 | 236 | 0,7517 | 1,0699 | 0,5911 | 0,9196 | 0,7433 | +0,0512 ± 0,0038 (175 / 200 ahead) | 0,9249 |

## Requisitos de hardware

- El repositorio ocupa 20,4 GB en bfloat16; la inferencia del CLT requiere cargar esos pesos junto con Llama-3.2-1B (aproximadamente 2,5 GB adicionales en bfloat16).
- VRAM estimada: no disponible de forma oficial; por el tamano del repo, se necesita al menos una GPU con 24 GB para cargar los pesos completos en bfloat16.
- GPU recomendadas: no disponible; por tamano, encaja en A100 40/80 GB, H100 y, con cuantizacion no documentada, en GPUs de 24 GB como RTX 4090.
- No cabe en GPUs consumer de gama media sin reducir precision, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: `circuit_tracer` (clase `ReplacementModel`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Features | L0 sum | EV mean | KL | Licencia |
|---|---|---|---|---|---|---|---|
| `domain-specific-clts/l1b-mathmix-fft-30m-l7` | CLT especializado en mathmix | Llama-3.2-1B | 16 x 32.768 | 236 | 0,7517 | 1,0699 | no disponible |
| `mntss/clt-llama-3.2-1b-524k` | CLT generalista | Llama-3.2-1B | 16 x 32.768 | 270 | 0,6198 | 2,4660 | no disponible |

No se dispone de otros CLT comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts por si mismo; su uso esta restringido a analisis de interpretabilidad con circuit-tracer.
- La mezcla de entrenamiento no cumplio la cuota de GSM8K (3 % frente al 25 % previsto, con 11,1 M de tokens de deficit), lo que puede sesgar la cobertura de ese subdominio.
- El entrenamiento usa ventanas de 64 tokens; el comportamiento en contextos mas largos no esta documentado.
- La licencia no esta disponible, lo que impide confirmar condiciones de uso comercial.
- La fidelidad de reemplazo no es perfecta: con el CLT insertado, el top-1 es 0,5911 y la KL 1,0699, por lo que las conclusiones extraidas de los grafos deben interpretarse como aproximaciones.
- Los datos de sesgo, alucinacion y multilingue no estan documentados; dependen del modelo base Llama-3.2-1B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-mathmix-fft-30m-l7
- CLT base: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo base Llama-3.2-1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset orca-math-word-problems-200k: no disponible (sin enlace en la informacion proporcionada)
- Dataset OpenMathInstruct-2: no disponible (sin enlace en la informacion proporcionada)
- Dataset GSM8K: no disponible (sin enlace en la informacion proporcionada)
- Dataset FineWeb-Edu: no disponible (sin enlace en la informacion proporcionada)
- Libreria circuit-tracer: no disponible (sin enlace en la informacion proporcionada)
