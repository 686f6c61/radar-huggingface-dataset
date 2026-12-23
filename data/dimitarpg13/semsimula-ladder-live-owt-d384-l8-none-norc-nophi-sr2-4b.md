# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b` (SR2-NP-L8-4B) es un modelo de lenguaje de investigacion de 76,6 millones de parametros desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: es un modelo conservativo basado en potencial escalar y mecanica lagrangiana, sin bloque de atencion, con un integrador exacto tipo BAOAB y potencial gaussiano anisotropo. Se entrena sobre OpenWebText y forma parte de un estudio escalonado ("ladder") con experimentos pre-registrados y ablaciones de mecanismo.

El modelo es la version de 4.260 millones de tokens de la arquitectura SR2-NP-L8 (ocho capas, sin fuerza de pares), continuando el checkpoint de la variante de 2,13B tokens desde el paso 82.500. Su resultado principal es una perplejidad de validacion de 37,10 en bloques de 512 tokens, un 4,6 % inferior a la del modelo de 2B (38,90) y un 24,7 % inferior a la de 0,53B (49,27). Es relevante como evidencia empirica de que una arquitectura no-transformer y completamente conservativa puede escalar en tokens con ganancias sostenidas de perplejidad.

El proyecto esta en fase de investigacion activa: la comparacion a igual presupuesto de tokens contra un GPT-2 con el mismo numero de parametros (FF14) aun no esta disponible, y las celdas de diagnostico del cuaderno del ladder no se han ejecutado sobre este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo conservativo con potencial escalar, mecanica lagrangiana, integrador exacto BAOAB, potencial gaussiano anisotropo, espacio de Fock, sin bloque de atencion |
| Parametros totales | 76.594.057 (76,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo de ocho capas sin atencion. El potencial escalar, los canales de contexto y los embeddings se comparten a lo largo de la profundidad; las ocho capas solo difieren en sus codigos de profundidad y compuertas de registro (que no tienen camino hacia los tokens con el canal inverso desactivado). El modelo emplea mecanica lagrangiana con un integrador exacto BAOAB, un potencial gaussiano anisotropo y geometria riemanniana con geodesicas y metrica de Jacobi. La variante "none" indica ausencia de fuerza de pares.

El entrenamiento cubre exactamente 4.259.840.000 tokens (260.000 pasos x 32 x 512), unos 56 tokens por parametro, sobre un pool de OpenWebText de 4.000 millones de tokens (el pool de 2B de ejecuciones anteriores mas 2.000 millones adicionales del mismo flujo, con el conjunto de validacion recortado). Los pasos 1 a 82.500 provienen del checkpoint completo de SR2-NP-L8-2B (modelo, estado de AdamW y muestreador de lotes), de modo que los lotes continuan como en una ejecucion ininterrumpida. La ejecucion se realizo en una A100 80 GB alquilada durante 113,4 horas (unos 2,30 s por paso con reparto 16 x 2, pico de memoria de entrenamiento de 44,2 GB), sin pasos omitidos ni activaciones de watchdog. Se realizaron 36 auditorias de fuga (SCAF) cada 5.000 pasos entre 85.000 y 260.000.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad en bloques de 512 tokens.
- Capacidad de investigacion: ablaciones de mecanismo y estudio escalonado de tokens con experimentos pre-registrados.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como punto de comparacion controlado frente a GPT-2 de igual numero de parametros (FF14) para medir si un modelo conservativo sin atencion iguala o supera a un transformer a igual presupuesto de tokens.
- Estudios de escalado en tokens: al existir variantes a 0,53B, 2,13B y 4,26B tokens con la misma arquitectura, permite ajustar curvas de perplejidad frente a tokens y estimar la tasa de mejora por duplicacion de datos.
- Validacion de integradores y mecanica lagrangiana en modelos de lenguaje: el uso de BAOAB y potencial gaussiano anisotropo permite estudiar estabilidad numerica y conservacion de energia en redes generativas de texto.
- Ablaciones de mecanismo: la variante "no-pair-force" y las compuertas de registro permiten aislar el efecto de componentes concretos sobre la perplejidad, con protocolo pre-registrado.
- Reproducibilidad de experimentos: el checkpoint completo (incluido estado de AdamW) y la documentacion de auditorias de fuga facilitan replicar el entrenamiento y verificar la ausencia de contaminacion con validacion.
- Generacion de texto experimental en ingles: puede usarse para explorar la calidad cualitativa de las muestras de un modelo conservativo de 76,6M de parametros, aunque no esta pensado para produccion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Tokens | Parametros | Perplejidad (bloque 512) | Diferencia vs. este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-4B (este modelo) | 4,26B | 76,6M | 37,10 | - |
| SR2-NP-L8-2B | 2,13B | 76,6M | 38,90 | -4,6 % |
| SR2-NP-L8 | 0,53B | 76,6M | 49,27 | -24,7 % |
| GPT-2 emparejado en profundidad (G2B) | 2,13B | 33,7M | 42,69 | -13,1 % |
| FF14 (GPT-2 emparejado en parametros) | 0,53B | 76,6M | 44,07 | -15,8 % |
| FF14 a 2,13B y 4,26B | - | 76,6M | no entrenado aun | - |

- Perplejidad "settled" de 37,10: media de las tres ultimas evaluaciones (36,53, 37,29, 37,47). Mejor valor 35,65 en el paso 254.500; final 37,47.
- Evaluacion sobre el archivo de validacion propio del ladder en OpenWebText, bloques de 512 tokens.
- No hay filas que comparen modelos a igual numero de tokens; la comparacion decisiva (FF14-4B) esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 0,6 GB, lo que sugiere que el modelo en precision de entrenamiento cabe comodamente en GPU de consumo, aunque no se documentan requisitos de inferencia.
- GPU recomendadas: no disponible para inferencia. Para entrenamiento se uso una A100 80 GB con pico de 44,2 GB.
- GPU de consumo: no confirmado explicitamente; por tamano (76,6M de parametros, 0,6 GB de repo) es plausible que quepa en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: no disponible; la libreria declarada es PyTorch, sin mencion a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, unos 2,30 s por paso con reparto 16 x 2 en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-4B (este) | 76,6M | no disponible | 37,10 (4,26B tokens) | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-2B | 76,6M | no disponible | 38,90 (2,13B tokens) | CC-BY-4.0 | Hugging Face |
| FF14 (GPT-2 emparejado) | 76,6M | no disponible | 44,07 (0,53B tokens) | no disponible | Hugging Face |
| G2B (GPT-2 8 capas) | 33,7M | no disponible | 42,69 (2,13B tokens) | no disponible | Hugging Face |

La comparacion a igual presupuesto de tokens con FF14-4B no esta disponible todavia. No se dispone de datos de perplejidad de GPT-2 estandar de 124M sobre el mismo archivo de validacion en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento; no apto para aplicaciones de produccion.
- Solo ingles: no hay capacidades multilingues.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible; al entrenarse sobre OpenWebText, hereda los sesgos del corpus web.
- Contexto: no se documenta la longitud maxima de contexto; las evaluaciones se hacen en bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo es experimental y no se han verificado sus resultados (benchmarks marcados como `verified: false`).
- Comparacion incompleta: no existe aun una comparacion a igual numero de tokens frente al transformer emparejado (FF14-4B); las conclusiones sobre superioridad o paridad no estan cerradas.
- Diagnostico pendiente: las celdas de diagnostico del cuaderno del ladder no se han ejecutado sobre este checkpoint.
- Entrenamiento en una sola sesion con reanudacion desde checkpoint; aunque el autor documenta salud de la ejecucion y auditorias de fuga, se trata de resultados autoinformados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b
- SR2-NP-L8 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP-L8-2B (2,13B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 emparejado en profundidad (G2B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14 (GPT-2 emparejado en parametros): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Coleccion 4B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-4b-training-tokens-6b2b0988de0f4ed00b82b3fd
- Coleccion 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
