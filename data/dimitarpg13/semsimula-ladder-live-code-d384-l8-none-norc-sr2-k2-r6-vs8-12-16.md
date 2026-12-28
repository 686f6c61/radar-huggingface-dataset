# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16

## Resumen

K2-L8-R6-VS-CODE es un modelo de lenguaje experimental de tipo conservativo (energy-based, sin atención) desarrollado por el usuario dimitarpg13 dentro del proyecto de investigación semsimula. No es un transformer: cada fuerza que actúa sobre un token es el gradiente de un potencial aprendido a contexto fijo, con ocho capas y dos "pozos" de rango 6, y no contiene bloque de atención, camino de registro ni campo de intercambio. Se entrenó sobre código Python del dataset CodeParrot con 315.392.000 tokens y 53.115.092 parámetros.

La relevancia del modelo es metodológica: es la variante entrenada con el número de pasos de integración N sorteado en cada actualización del optimizador entre {8, 12, 16} sobre un tiempo de integración fijo T = 8, manteniendo constante el resto del diseño respecto de su modelo padre K2-L8-R6-CODE. El objetivo declarado es estudiar si la pila completa de capas se refina (es decir, si al subdividir las capas en más pasos más pequeños se aproxima un flujo continuo) de forma cualificada. En validación a bloque 512 alcanza una perplejidad de 5,6506, un 13,9 % por detrás de un GPT-2 emparejado en presupuesto de tokens (4,96).

Se trata, por tanto, de un artefacto de investigación pre-registrada, no de un modelo pensado para producción. Su interés reside en la ablación de mecanismos y en la reproducibilidad del entrenamiento (gradientes activos, auditorías de fuga del monitor SCAF sin incidencias, ningún paso descartado en los 385 registrados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer (sin bloque de atencion), potencial escalar lagrangiano con dos pozos de rango 6, integracion tipo BAOAB con paso variable |
| Parametros totales | 53.115.092 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (libreria declarada: pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por una dinamica fisica: las fuerzas sobre cada token derivan de un potencial escalar aprendido con la metrica de Jacobi, resuelto mediante geodesicas riemannianas e integrado con el esquema BAOAB. El contexto es fijo y el potencial anisotropo gaussiano se organiza en dos pozos de rango 6 a lo largo de ocho capas. El autor declara una unica excepcion al caracter completamente conservativo: el termino straight-through de la seleccion top-k de la fuente del potencial de pares, que puede omitirse en evaluacion a un coste de 0,0006 nats. El espacio de Fock y las etiquetas parflm/cfc aparecen asociados al proyecto, sin detalle adicional en la informacion disponible.

El entrenamiento consumio exactamente 315.392.000 tokens (19.250 pasos de 32 secuencias por 512 tokens) sobre los mismos lotes que K2-L8-R6-CODE, con N = 8, 12 y 16 sorteado en 6.525, 6.416 y 6.309 pasos respectivamente. No se menciona RLHF ni DPO. La ejecucion se relanzo desde el paso 500 de un primer intento y se repartio en dos sesiones de Colab (pasos 501-16.050 y 15.501-19.250, con evaluacion repetida en el paso 16.000 hasta 0,0002 nats de diferencia). Tiempo por paso: 5,5 s con el checkpoint de fuerza V_φ y sin checkpointing de capas; memoria maxima 63,6 GB en entrenamiento (caminos de 16 pasos) y 55,4 GB en evaluacion. Norma de gradiente mediana de 0,41 tras el paso 2.000, un pico de 3,97 en el paso 12.000 (grupo V_φ, recortado, con descenso posterior de la perdida) y ningun paso omitido.

## Capacidades

- Generacion de texto autoregresiva en ingles, con el pipeline text-generation declarado.
- Modelado de codigo Python: el entrenamiento y la evaluacion se realizan sobre CodeParrot clean, por lo que su competencia principal es continuacion y modelado probabilistico de codigo.
- No dispone de bloque de atencion, por lo que no hay mecanismo de recuperacion selectiva de contexto largo mas alla del contexto fijo de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: entrenamiento con profundidad variable (N en {8, 12, 16}) sobre tiempo de integracion fijo, lo que permite ejecutar la misma pila con distintos recuentos de pasos con degradacion controlada.

## Casos de uso

- Investigacion sobre modelos conservativos y energy-based: el modelo permite reproducir y extender las pruebas de refinamiento de la pila (Gate 3), comparando la perplejidad a distintos N con el flujo continuo subyacente.
- Ablacion de mecanismos frente a transformers: sirve como punto de comparacion controlado (mismo presupuesto de 315,4 M de tokens) frente a un GPT-2 emparejado para cuantificar el coste de eliminar la atencion (13,9 % de perplejidad).
- Estudios de estabilidad de integracion numerica: el esquema BAOAB con paso variable permite analizar sensibilidad al numero de pasos, con datos publicados a N = 4, 6, 9, 10, 11, 12, 13, 14, 15, 16, 24 y 32.
- Modelado probabilistico de codigo Python para analisis de perplejidad: util en investigacion sobre deteccion de anomalias o estimacion de verosimilitud en fragmentos de codigo, dentro de un entorno de evaluacion controlado.
- Banco de pruebas para entrenamiento pre-registrado y monitorizacion de gradientes: la model card documenta el protocolo completo (relanzamientos, auditorias SCAF, normas de gradiente), lo que lo convierte en material de referencia metodologico.
- Docencia y divulgacion sobre modelos no transformer: su arquitectura diferenciada (potencial escalar, metricas de Jacobi, geodesicas riemannianas) resulta util para explicar alternativas a la atencion con un caso empirico con numeros concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (perplejidad de validacion a bloque 512, N = 8, sobre los primeros 2 M de tokens de la validacion de CodeParrot):

| Metrica | Valor | Verificado |
|---|---|---|
| Perplejidad de validacion a bloque 512, asentada (media de las ultimas tres evaluaciones de 500 pasos) | 5,6506 | No |

Comparativa interna declarada en la model card (perplejidad asentada frente al GPT-2 emparejado de 8 capas, 4,96):

| Modelo | Capas | Pozos | Rango | Entrenado a N | Perplejidad asentada | Frente al GPT-2 emparejado |
|---|---:|---:|---:|---|---:|---:|
| L8-CODE | 8 | 8 | 4 | 8 | 5,35 | +8,0 % |
| K2-L8-CODE | 8 | 2 | 4 | 8 | 5,67 | +14,3 % |
| K2-L8-R6-CODE | 8 | 2 | 6 | 8 | 5,54 | +11,8 % |
| K2-L8-R6-VS-CODE (este modelo) | 8 | 2 | 6 | 8, 12, 16 | 5,65 | +13,9 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | — |

Detalle adicional reportado: perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000 de 5,56, 5,65 y 5,74 (mejor valor, 5,56 en el paso 18.000). La prueba de refinamiento reporta que la funcion se mantiene dentro de 0,01 nats para todo N entre 8 y 16 (incluidos seis N no vistos en entrenamiento) y dentro de 0,08 nats a N = 32, mientras que el modelo entrenado solo a N = 8 pierde 1,3 y 1,7 nats a N = 24 y 32. Los valores de la tabla completa de refinamiento no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el autor reporta un pico de 55,4 GB en evaluacion con 32 secuencias de 512 tokens sin cuantizar y sin checkpointing. Con 53,1 M de parametros, la inferencia a un unico lote deberia ser muy inferior, pero no se ha publicado esa cifra.
- GPU recomendadas: no disponible. El propio autor entrenó en sesiones de Colab con picos de 63,6 GB, lo que exige aceleradores de gama alta (clase A100 80 GB o superior) para replicar el entrenamiento segun los datos disponibles.
- Cabe en GPU de consumo: plausible por tamano de parametros (unos 106 MB en FP16 y unos 53 MB en FP32 solo de pesos), pero no hay medicion publicada de memoria de inferencia ni de compatibilidad con GPUs de consumo.
- Opciones de despliegue: no disponibles. La unica libreria declarada es PyTorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI. El peso total del repositorio es de 0,2 GB.
- Latencia y throughput: no disponible para inferencia. En entrenamiento se registran 5,5 s por paso con el checkpoint de fuerza V_φ y sin checkpointing de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-L8-R6-VS-CODE (este) | 53.115.092 | No disponible | 5,65 (asentada) | CC BY 4.0 | Hugging Face, autor dimitarpg13 |
| K2-L8-R6-CODE | 53.115.092 | No disponible | 5,54 | No indicada en la informacion | Hugging Face, mismo autor |
| K2-L8-CODE | No disponible | No disponible | 5,67 | No indicada en la informacion | Hugging Face, mismo autor |
| L8-CODE | No disponible | No disponible | 5,35 | No indicada en la informacion | Hugging Face, mismo autor |
| GPT-2 emparejado (8 capas) | 14,5 M fuera de embeddings (el modelo declara 14,2 M fuera de embeddings) | No disponible | 4,96 | No disponible | No esta en el Hub |

## Limitaciones y advertencias

- Perplejidad un 13,9 % peor que un GPT-2 emparejado en presupuesto de tokens: el modelo no es competitivo en calidad de modelado frente a arquitecturas con atencion.
- Elimina por completo la atencion: no hay recuperacion selectiva de contexto; la longitud de contexto efectiva no esta publicada y la evaluacion se limita a bloques de 512 tokens.
- No es completamente conservativo: la seleccion top-k de la fuente del potencial de pares introduce un termino straight-through (coste de 0,0006 nats al omitirlo en evaluacion), segun declara el propio autor.
- Solo ingles y orientado a codigo Python de CodeParrot clean; no hay evidencia de generalizacion a otros lenguajes o dominios.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es un artefacto de investigacion sin alineamiento documentado (no se menciona RLHF ni DPO).
- El resultado de perplejidad declarado en el model-index esta marcado como no verificado.
- Frente al modelo padre K2-L8-R6-CODE, el entrenamiento con paso variable empeora ligeramente la perplejidad asentada (5,65 frente a 5,54): el beneficio se obtiene en robustez al recuento de pasos, no en calidad base.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el modelo no esta disenado para produccion y carece de garantias de robustez o seguridad.
- El coste de reproducir el entrenamiento es alto (63,6 GB de pico en entrenamiento, 5,5 s por paso, ejecucion partida en varias sesiones de Colab con relanzamientos).
- La model card informa de un pico de norma de gradiente de 3,97 en el paso 12.000 (grupo V_φ, recortado), lo que indica inestabilidad puntual del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16
- Modelo padre K2-L8-R6-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Modelo K2-L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Modelo L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Coleccion "depth on code" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas sobre experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas diagnosticas de la escalera de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
