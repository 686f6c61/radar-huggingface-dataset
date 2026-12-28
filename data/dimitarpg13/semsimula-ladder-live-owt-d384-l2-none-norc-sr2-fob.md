# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob

## Resumen
semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula (Semantic Simulation), un linaje de modelos conservativos de tipo energy-based que sustituyen el bloque de atención por dinámica lagrangiana sobre un potencial escalar. Este checkpoint concreto es la variante de "primer orden verdadero" (FO-b) del modelo SR2, entrenada sobre OpenWebText con 532,5 millones de tokens, y sirve como brazo de control en un estudio pre-registrado que compara dinámica de primer orden frente a segundo orden.

El modelo resuelve una pregunta metodológica acotada: si el núcleo conservativo de SemSimula necesita dinámica de segundo orden (velocidad e inercia) o si un flujo de gradiente de primer orden entrenado de forma idéntica rinde igual. El resultado declarado es que el segundo orden gana un 4,9 % en perplejidad (58,32 frente a 61,16 en el bloque 512 de validación de OpenWebText). Es relevante ahora porque documenta una ablación mecanicista con presupuesto de tokens emparejado y predicciones pre-registradas, un formato poco habitual en modelos de lenguaje de código abierto.

Con etiqueta d384 (dimensión 384), 2 capas y arquitectura sin bloque de atención, es un modelo pequeño de 0,3 GB de repositorio, orientado a investigación reproducible más que a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar y flujo de gradiente de primer orden (etiqueta "no-attention-block", "non-transformer") |
| Parametros totales | No disponible (la etiqueta d384-l2 indica dimension 384 y 2 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan con bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | Pesos PyTorch (libreria pytorch; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento
La arquitectura pertenece a SemSimula, una familia de modelos de lenguaje conservativos ("conservative-language-model") basada en un potencial escalar y mecánica lagrangiana en lugar de atención por softmax. El checkpoint corresponde a la configuración d384-l2-none-norc-sr2 con la variante "fob" (first-order, punto b): un flujo de gradiente de primer orden verdadero, es decir, sin variable de velocidad ni inercia. Las etiquetas del repositorio mencionan un potencial gaussiano anisotrópico, geometría riemanniana con geodésicas y métrica de Jacobi, y espacio de Fock, así como integradores tipo BAOAB y "cfc", aunque la model card no detalla qué componentes están activos en esta variante concreta.

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), el mismo presupuesto y calendario que la escalera Gen 3, lo que permite comparar directamente con el gemelo de segundo orden SR2. No se documenta en la información disponible el uso de RLHF o DPO; el modelo se presenta como una ablación mecanicista pre-registrada con predicciones sobre el resultado (FB2 y FB4), donde el autor declara un HIT en FB2 y un MISS en FB4.

## Capacidades
- Generacion de texto autoregresiva en ingles (pipeline text-generation).
- Modelado de lenguaje y evaluacion por perplejidad sobre OpenWebText.
- Ablacion mecanistica de primer frente a segundo orden con presupuesto de tokens emparejado.
- Participacion en estudios de escalera ("ladder-study") y comparaciones entre variantes con y sin pozos de modo Poisson.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo "thinking".
- Capacidades multilingues no disponibles: solo ingles.

## Casos de uso
- Investigacion en modelos conservativos: servir como brazo de control de primer orden para medir el coste real de eliminar la inercia en un modelo lagrangiano, gracias a su presupuesto de tokens idéntico al de SR2.
- Reproduccion de resultados pre-registrados: validar la prediccion FB2 (segundo orden gana al menos un 3 % en OpenWebText) ejecutando la evaluacion sobre el bloque 512 de validacion.
- Estudios de ablacion de mecanismos: comparar esta variante con las variantes PM2/PM16/PM64 para aislar el efecto de los pozos de modo Poisson.
- Docencia y divulgacion de dinamica de gradiente: ilustrar con un modelo real y pequeno la diferencia entre flujo de primer orden y dinamica de segundo orden.
- Analisis de trayectorias de entrenamiento: el autor reporta que el modelo de primer orden lidera el primer tercio del entrenamiento y luego queda por detras, lo que permite estudiar regimenes de convergencia.
- Experimentacion de bajo coste: con 0,3 GB de repositorio es viable ejecutar evaluaciones de perplejidad en hardware modesta para validar hipotesis antes de escalar.
- Base para transferencia o inicializacion en estudios de escalera con otros corpus (TinyStories, codigo Python), donde el autor compara variantes equivalentes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Dataset / tarea | Metrica | Valor |
|---|---|---|
| OpenWebText, validacion, bloque 512, "settled" (media de las tres ultimas evaluaciones de 500 pasos) | Perplejidad | 61,16 |
| OpenWebText, bloque 512, mejor valor (paso 31.000) | Perplejidad | 59,51 |

Comparacion declarada con el gemelo de segundo orden SR2 (misma configuracion y presupuesto de 532,5M tokens):

| Par | Segundo orden | Primer orden (este modelo) | Diferencia |
|---|---:|---:|---:|
| OpenWebText | 58,32 | 61,16 | +4,9 % |

Otras filas de la tabla del autor, a modo de contexto del estudio (no son benchmarks de este checkpoint): TinyStories FO-b 5,28 frente a 5,16 (−0,6 % en la variante FO-a); Python FO-b-CODE 6,55 frente a 6,00 (+9,2 %); variantes con pozos Poisson entre −1,6 % y −0,5 %. No hay datos publicados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con repositorio de 0,3 GB y configuración d384-l2, la inferencia en fp32 cabe holgadamente en cualquier GPU consumer de gama media.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier RTX 3060 o superior es suficiente, y también CPU.
- Cabe en GPU consumer: previsiblemente sí, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: la model card indica librería PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni existencia de pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob (este) | d384, l2 (total no disponible) | No disponible | 61,16 (settled) | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 | d384, l2 (total no disponible) | No disponible | 58,32 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob | d384, l2 (total no disponible) | No disponible | 53,81 | CC BY 4.0 | Hugging Face |
| Modelos transformer equivalentes de ~d384 | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables de fuera de la familia SemSimula con datos en la información proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion: no esta verificado por terceros (metrica marcada como "verified: false") y no ha sido validado en tareas de generacion abierta, razonamiento o codigo.
- Solo ingles: no soporta otros idiomas.
- Perplejidad de 61,16 en OpenWebText, muy por encima de lo que cabria esperar de transformers pequenos bien entrenados, por lo que no es apto para uso en produccion.
- Riesgo de alucinacion no medido: no hay evaluaciones de fidelidad, toxicidad ni robustez.
- Arquitectura experimental sin bloque de atencion: no hay soporte documentado de tool calling, agentes ni contexto largo.
- El estudio del que forma parte incluye un MISS en la prediccion FB4 (el flujo de gradiente refinado supero el limite previsto y el flujo por capas no converge), lo que conviene tener en cuenta al interpretar el marco teorico.
- Licencia CC BY 4.0: permite uso comercial y derivados con atribucion; no obstante, al tratarse de un checkpoint de investigacion sin garantias de calidad, su uso comercial no es recomendable.
- No hay datos de cuantizacion, latencia, throughput ni de despliegue en servidores de inferencia.
- El enlace de busqueda web devuelto no es relevante ni fiable; se descarta como fuente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Coleccion first vs second order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3 (cfc, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas pre-registradas de la serie First vs Second Order: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Notas sobre experimentos de refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Test de flujo por capas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
