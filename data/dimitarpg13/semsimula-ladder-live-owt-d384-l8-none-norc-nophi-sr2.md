# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2` (abreviado SR2-NP-L8) es un modelo de lenguaje de 76,6 millones de parametros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto de investigacion SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, entrenado con integracion BAOAB y gradientes vivos, sin bloque de atencion ni fuerza de pares enrutada.

El modelo es la variante de ocho capas de la serie de profundidad de plantillas semanticas: mantiene el tiempo total de integracion (T = L·Δt = 8) respecto a su gemelo de dos capas, de modo que cada capa aplica un paso cuatro veces menor (Δt = 1 frente a 4). Con los mismos datos, calendario, lotes, tasa de aprendizaje y semilla que SR2-NP, reduce la perplejidad de validacion de 58,51 a 49,27 (-15,8%) sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

Su relevancia es fundamentalmente investigadora: sirve como ablacion controlada de profundidad y como contraste frente a un GPT-2 de igual profundidad y anchura, para evaluar si una formulacion fisica conservativa puede competir con la atencion estandar a igual presupuesto de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo con potencial escalar anisótropo gaussiano y mecanica lagrangiana, integracion BAOAB, sin bloque de atencion |
| Parametros totales | 76.594.057 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (library_name: pytorch); tamano del repositorio 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque de atencion por una dinamica conservativa en espacio de Fock: un potencial escalar compartido entre capas, canales de contexto y embeddings compartidos a lo largo de la profundidad, con codigos de profundidad por capa (11.520 parametros en total, los unicos pesos por capa del potencial) y compuertas de destruccion de registros (148.230 parametros) sin camino hacia los tokens cuando el canal inverso esta desactivado. El modelo incorpora geometria riemanniana (geodesicas riemannianas, metrica de Jacobi) y una formulacion de potencial gaussiano anisótropo; la variante "none" indica ausencia de fuerza de pares enrutada y "norc" ausencia de canal inverso.

El entrenamiento se realizo desde cero sobre Skylion007/openwebtext con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), identico al del resto de la escalera de profundidad. Se indica un reinicio desde el paso 23.365 con el muestreador de lotes restaurado, sin pasos saltados ni disparos de watchdog o de picos, y con norma de gradiente global por debajo de 1,0 en los 661 pasos registrados. No se documenta RLHF ni DPO. La innovacion tecnica destacable es el propio mecanismo: un flujo amortiguado de modos rigidos con integracion BAOAB y gradientes vivos, que sustituye la atencion por una simulacion fisica de la interaccion entre tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con evaluacion de perplejidad sobre OpenWebText.
- Investigacion de mecanismos: ablacion de profundidad, de fuerza de pares y de canal inverso dentro de una escalera controlada.
- Entrenamiento y evaluacion con presupuesto de tokens emparejado frente a lineas base GPT-2.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling, function calling ni modo de pensamiento.

## Casos de uso

- Investigacion academica sobre alternativas a la atencion: el modelo permite estudiar si una dinamica conservativa con potencial escalar iguala o supera a un transformer de igual profundidad y anchura bajo el mismo presupuesto de tokens, gracias a que comparte corpus, tokenizador y lotes de validacion con las lineas base.
- Ablacion controlada de profundidad: al comparar SR2-NP-L8 con SR2-NP (dos capas) manteniendo T = 8 y todos los hiperparametros, se aislа el efecto de repartir el tiempo de integracion en mas capas (Δt = 1 frente a 4).
- Estudio de la fuerza de pares enrutada: la variante "none" sirve como control frente a SR2, que incluye dicha fuerza, para medir su contribucion a la perplejidad (58,51 frente a 58,32 en la configuracion de dos capas).
- Reproduccion de experimentos en hardware modesto: con 76,6 millones de parametros y un repositorio de 0,9 GB, el modelo es viable para laboratorios con una sola GPU de consumo, lo que facilita replicar la escalera completa.
- Analisis de geometria riemanniana en modelos de lenguaje: la metrica de Jacobi y las geodesicas riemannianas permiten estudiar trayectorias de estado y su relacion con la calidad de la prediccion.
- Docencia y divulgacion: como ejemplo funcional de modelo de lenguaje no transformer basado en mecanica lagrangiana, resulta util para explicar energy-based models y modelos fisicamente informados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validacion, perplejidad con bloque de 512:

| Modelo | Capas | Parametros | PPL asentada | Diferencia |
|---|---:|---:|---:|---:|
| SR2-NP-L8 (este modelo) | 8 | 76.594.057 | 49,27 | — |
| SR2-NP | 2 | 76.434.307 | 58,51 | -15,8% |
| SR2 (con fuerza de pares) | 2 | 76.572.110 | 58,32 | -15,5% |
| GPT-2 FF14 emparejado | 8 | 76.614.144 | 44,07 | +11,8% |
| GPT-2 W2 emparejado | 8 | 33.691.776 | 48,37 | +1,9% |
| Brazo gpt2-matched | 8 | 33.691.776 | 49,81 | -1,1% |

La PPL asentada es la media de las tres ultimas evaluaciones (49,25; 49,36; 49,19). El mejor valor registrado fue 47,43 en el paso 31.000, que el autor atribuye a que ese lote de evaluacion resulta facil para todas las ejecuciones de la escalera. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 0,31 GB solo de pesos (76,6 M × 4 bytes), mas estados de la dinamica y buffers; el repositorio completo ocupa 0,9 GB.
- En FP16/BF16 los pesos ocupan unos 0,15 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision reducida; para reentrenar con el presupuesto de 532,48 millones de tokens conviene una GPU de gama alta (A100, H100 o RTX 4090), aunque no se proporcionan cifras de tiempo.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) sin problemas de memoria.
- Opciones de despliegue: al ser un modelo PyTorch no transformer, no es compatible con vLLM, TGI ni llama.cpp; el despliegue requiere el codigo propio del proyecto SemSimula.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia |
|---|---:|---:|---|---:|---|
| SR2-NP-L8 | 8 | 76,59 M | No disponible | 49,27 | CC-BY-4.0 |
| SR2-NP | 2 | 76,43 M | No disponible | 58,51 | CC-BY-4.0 |
| GPT-2 FF14 emparejado | 8 | 76,61 M | No disponible | 44,07 | No disponible |
| GPT-2 W2 emparejado | 8 | 33,69 M | No disponible | 48,37 | No disponible |
| GPT-2 (124 M estandar) | 12 | 124 M | 1.024 | No comparable en esta escalera | MIT |

La comparacion relevante es interna a la escalera del autor: frente a su gemelo de dos capas gana un 15,8% de perplejidad, frente al GPT-2 de igual profundidad y anchura pierde un 11,8%, y frente al GPT-2 W2 de menor numero de parametros pierde un 1,9%.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento solo con OpenWebText en ingles hereda los sesgos de ese corpus.
- Riesgo de alucinacion: es un modelo de 76,6 millones de parametros entrenado con 532 millones de tokens; su calidad de generacion libre es limitada y no debe usarse en produccion sin validacion.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto maxima no esta documentada y las evaluaciones se realizan con bloques de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es de investigacion y no incluye garantias.
- Caveats para produccion: no hay soporte en motores de inferencia estandar (vLLM, TGI, llama.cpp, Ollama); los resultados de benchmarks estan marcados como no verificados; las comparaciones con GPT-2 se hacen sobre lotes de evaluacion distintos, por lo que solo son validos los valores asentados; el autor atribuye parte de la mejora del GPT-2 FF14 en la fase de decaimiento a la tasa de aprendizaje y no a la arquitectura.
- El modelo no es un transformer, por lo que las herramientas y expectativas habituales de despliegue no aplican directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (gemelo de dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 W2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion de plantillas semanticas: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Nota de comparacion con GPT-2 emparejado en parametros: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
