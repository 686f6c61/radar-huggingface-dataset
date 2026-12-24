# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el autor de Hugging Face `dimitarpg13` dentro de su estudio preinscrito *SemSimula ladder*. Se trata de un modelo de generacion de texto en ingles para codigo Python (entrenado con el corpus CodeParrot clean) que no emplea atencion ni bloques transformer tradicionales, sino un potencial escalar con dos pozos de modo Poisson integrado en una formulacion de mecanica lagrangiana de primer orden con cinetica Riemanniana (metrica de Jacobi).

El modelo tiene 76.435.083 parametros y se entrenó con 315.392.000 tokens en una sola sesion, con un contexto de bloques de 512 tokens (la ventana maxima operativa del run). Su relevancia es fundamentalmente cientifica: forma parte de una ablacion emparejada a tres bandas (variantes con fuerza de pares enrutada por score head, con mezcla completa y sin fuerza de pares) que mide cuanto aporta cada mecanismo al rendimiento final, con predicciones preinscritas y verificacion posterior.

El checkpoint corresponde a la rama *sin fuerza de pares* denominada FO-b-PM2-CODE-NP (Gen 3). Segun la model card, obtiene una perplejidad de validacion asentada de 5,6783 en bloques de 512 tokens, un 1,0% por encima del run enrutado (5,62) y un 0,24% por debajo de la variante con mezcla (5,69); un GPT-2 emparejado de 8 capas sobre los mismos tokens alcanza 4,96. La muestra es una sola semilla, no es un modelo listo para produccion y requiere evaluacion en codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar anisotropo gaussiano, modos Poisson, formulacion lagrangiana de primer orden con metrica de Jacobi (geodesicas riemannianas), integrador BAOAB con cfc, espacio de Fock |
| Parametros totales | 76.435.083 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible en la informacion proporcionada (libreria `pytorch`; repositorio de 0,3 GB) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia SemSimula, una linea de modelos de lenguaje no transformer basados en formulaciones fisicas: un potencial escalar (anisotropo gaussiano) con pozos de modo Poisson y dinamica conservativa de primer orden, sin fuerza de pares (no Vφ, no score head, no escala por capa). La evaluacion se corresponde con la cinetica de Jacobi sobre geodesicas riemannianas, con integracion tipo BAOAB y cfc, y registros en espacio de Fock. Se trata, por tanto, de un mecanismo de atencion alternativo basado en interacciones potenciales, no de un attention block.

El entrenamiento cubre exactamente 315.392.000 tokens (19.250 pasos x 32 x 512) sobre `codeparrot/codeparrot-clean-train`, con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales en su tasa de aprendizaje minima, en una unica sesion de 4,0 horas sobre A100 80 GB. Se parte del paso 0 con semilla 0 sobre los mismos batches que el run enrutado FO-b-PM2-CODE y el run con mezcla FO-b-PM2-CODE-mix, lo que permite emparejar las evaluaciones paso a paso. No se indica uso de RLHF ni DPO; el proceso es de preentrenamiento supervisado autoregresivo estandar.

La poda de la fuerza de pares respecto a FO-b-PM2-CODE elimina 137.803 parametros (cuatro cabezas, score head y escala por capa). En desempeno, el paso mediano es de 0,72 s y el pico de memoria registrado es de 15,6 GB, frente a 0,80 s y 18,9 GB de la variante con mezcla en el mismo tipo de GPU. El run completo registra 19.250 pasos sin reinicios ni pasos omitidos; la norma de gradiente supera 1,0 en 86 de 385 pasos registrados, 78 de ellos en los primeros 5.000.

## Capacidades
- Generacion autoregresiva de texto en ingles (pipeline `text-generation`), orientada a codigo Python por los datos de entrenamiento.
- Modelado de lenguaje puro a nivel de token; no se documentan modos de razonamiento explicito, thinking mode, ni capacidades de vision o audio.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso.
- Multilingue no: solo ingles segun la metadata.
- Capacidades fisico-matematicas: es un banco de pruebas de modelos de lenguaje conservativos, con eliminacion de mecanismos (no pair force, sin atencion) como propiedad observable.
- No se documenta uso de decodificacion especulativa ni instrucciones de chat.

## Casos de uso
- Investigacion en modelado de lenguaje alternativo a transformers: reproduccion de la ablacion emparejada entre las variantes sin par force, con score head y con mezcla completa para medir el efecto aislado de cada mecanismo en perplejidad.
- Estudio de dinamica fisica en NLP: evaluacion de modelos conservativos con potencial escalar, geodesicas riemannianas y espacio de Fock, usando el checkpoint como punto de partida documentado en la escalera SemSimula.
- Analisis de eficiencia de mecanismos: medir coste de entrenamiento y de memoria (0,72 s/paso y pico de 15,6 GB en A100 80 GB) frente a variantes con cabezas de atencion o score head.
- Adelanto de modelos de codigo en tamano reducido para tareas de investigacion: completado de fragmentos de funcion en Python con ventana de 512 tokens, empleando el corpus CodeParrot clean; el modelo es util para estudiar scales de parametros en el rango 70-80M.
- Ablaciones de diseno con un seed: comparar variantes de la misma arquitectura sin reentrenar los datos, gracias a que comparten batches y semilla con los checkpoints emparejados publicados.
- Reproducibilidad y verificacion de hipotesis preinscritas: la ficha de la model card documenta CN1/CN2 (confirmadas) y CX2/CX3 (falladas del run con mezcla), por lo que el checkpoint sirve como control reproducible de estudio.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados externamente) sobre CodeParrot clean (Python), split de validacion, en bloques de 512 tokens, perplejidad con la media de las ultimas tres evaluaciones de 500 pasos:

| Modelo | Fuerza de pares | Parametros | PPL asentada (bloque 512) | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| Este modelo (FO-b-PM2-CODE-NP) | ninguna | 76.435.083 | 5,68 | — |
| FO-b-PM2-CODE | enrutada: 16 tokens previos por score head | 76.572.886 | 5,62 | +1,02% |
| FO-b-PM2-CODE-mix | mezcla sobre todos los tokens previos | 76.586.366 | 5,69 | −0,24% |
| GPT-2 emparejado (L=8, mismo presupuesto de tokens, no en el Hub) | transformer | no disponible | 4,96 | +14,48% |

Evaluaciones individuales asentadas: 5,58 en el paso 18.000, 5,69 en el 18.500 y 5,77 en el 19.000 (mejor 5,58). El run enrutado obtiene mejor 5,52 y la mezcla mejor 5,59 en el mismo paso. No se publican otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el autor documenta un pico de entrenamiento de 15,6 GB en A100 80 GB, por lo que la inferencia en fp32 deberia situarse en el rango de 10-20 GB, pero no hay cifras medidas publicadas en la informacion proporcionada.
- GPU recomendadas: el autor usa A100 80 GB (Colab) para entrenar; no se documenta la inferencia.
- Uso en consumer GPU: no disponible de forma explicita; por tamano (76M parametros) cabe con holgura en GPUs consumer con 8-24 GB si se cuantiza, pero no se ha verificado.
- Opciones de despliegue: solo se indica `pytorch`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Velocidad: mediana de 0,72 s por paso de entrenamiento (32 x 512 tokens) en A100 80 GB; memoria pico registrada de 15,6 GB. Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (CodeParrot clean val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-CODE-NP) | 76,43M | 512 | 5,68 | CC-BY-4.0 | Hub (repo 0,3 GB) |
| FO-b-PM2-CODE | 76,57M | 512 | 5,62 | no disponible en la informacion | Hub |
| FO-b-PM2-CODE-mix | 76,59M | 512 | 5,69 | no disponible en la informacion | Hub |
| GPT-2 emparejado (L=8, mismo presupuesto) | no disponible | 512 | 4,96 | — | No en el Hub (solo citado en la model card) |

No se aportan otras comparativas de modelos del mismo rango (por ejemplo GPT-2 124M o TinyLlama) en la informacion proporcionada.

## Limitaciones y advertencias
- Una sola semilla por modelo: los runes no miden la varianza de la semilla de entrenamiento. La ganancia del 1,0% de la fuerza enrutada esta en el borde de lo que una semilla resuelve, y la diferencia de 0,24% con la mezcla queda dentro de ese ruido.
- Modelo puramente de investigacion: no es un asistente de chat, no ha recibido RLHF/DPO y no tiene instrucciones de seguridad.
- Solo ingles y solo codigo Python en los datos; capacidades en otros lenguajes o dominios no evaluadas y probablemente pobres.
- Ventana de contexto maxima de 512 tokens, muy corta para aplicaciones reales de codigo o multi-turno.
- Riesgo de alucinacion: como todo LM autoregresivo, y con datos limitados a Python, puede generar APIs o fragmentos plausibles pero incorrectos.
- Rendimiento 14,48% por debajo de un transformer GPT-2 emparejado en perplejidad; no es competitivo en calidad frente a arquitecturas estandar de su tamano.
- Licencia CC-BY-4.0: uso comercial permitido con atribucion, pero el checkpoint no cumple requisitos de produccion y los autores no ofrecen garantias.
- Formato de pesos, cuantizacion y soporte de despliegue no documentados; se asume carga via `pytorch` y requiere codigo del autor.
- Los datos de benchmark provienen del model-index del propio autor y estan marcados como `verified: false`: no hay verificacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Variante con fuerza enrutada (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante con mezcla: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Coleccion "Semantic Simulation Gen 3 - mean field pair force": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota metodologica del brazo con mezcla (repositorio de la linea de investigacion): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Datasets usados: `codeparrot/codeparrot-clean-train` y `codeparrot/codeparrot-clean-valid`
