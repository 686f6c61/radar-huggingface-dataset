# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-sr2` (tambien conocido como SO-CODE) es un modelo de lenguaje de investigacion desarrollado por dimitarpg13 dentro del proyecto Semantic Simulation (semsimula). No es un transformer: es un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, con dinamica de segundo orden (velocidad e inercia), sin bloques de atencion. Se entrena sobre codigo Python del dataset CodeParrot clean y su proposito principal es servir como pieza de un estudio controlado (ladder study, preregistrado) para medir si la dinamica de segundo orden aporta ventajas frente a una variante de primer orden con el mismo presupuesto de tokens.

El modelo tiene una dimension d=384, dos capas (L2) y se ha entrenado con exactamente 315.392.000 tokens en una sola sesion, con un schedule WSD seguido de 3.000 pasos a la tasa de aprendizaje minima. Su resultado principal es una perplejidad de validacion de 6,00 (mejor 5,87 en el paso 18.000) en bloques de 512 tokens, frente a 6,55 de su gemelo de primer orden (FO-b-CODE), lo que representa una ventaja del 9,2 %, la mayor observada en el estudio.

La relevancia actual es metodologica: el modelo forma parte de una coleccion de pares primer orden/segundo orden en tres corpus (TinyStories, OpenWebText y codigo Python) y actua como linea base en experimentos de ablacion adicionales (dead-wells y depth-on-code). Es un artefacto de investigacion reproducido con checkpoint publico, no un modelo destinado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo (potential-based, lagrangiana, segundo orden), con geometria riemanniana (metricas de Jacobi) y potencial gaussiano anisotropo, integrado con BAOAB |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, codigo Python) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pytorch (tamano de repo 0,3 GB) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia de modelos de lenguaje conservativos de Semantic Simulation: en lugar de atencion multicabeza, define un potencial escalar (V_theta) y evoluciona los estados mediante dinamica lagrangiana de segundo orden con integrador BAOAB sobre una metrica de Jacobi (geodesicas riemannianas). El potencial empleado es un potencial gaussiano anisotropo. La configuracion de este checkpoint es d=384, L=2 (dos capas equivalentes de integracion), sin canales adicionales de contexto ("none") y sin relajacion de radio de curvatura ("norc"), con dinamica de segundo orden ("sr2"). No hay bloque de atencion ni mecanismo transformer estandar.

El entrenamiento se realizo sobre codigo Python de `codeparrot/codeparrot-clean-train` (validacion sobre `codeparrot/codeparrot-clean-valid`), con cada nivel de indentacion de cuatro espacios codificado como un tabulador. El presupuesto es de exactamente 315.392.000 tokens: 19.250 pasos x 32 de batch x 512 de contexto, repartidos en un schedule WSD de 16.250 pasos seguido de 3.000 pasos a la tasa de aprendizaje minima, usando la curva de learning rate de TinyStories. El gemelo de primer orden (FO-b-CODE) se entrena con los mismos lotes, mismo seed 0 y mismo presupuesto de tokens, garantizando comparacion controlada. No se menciona RLHF, DPO ni instruccion-tuning.

## Capacidades
- Modelado de lenguaje autoregresivo y generacion de texto y codigo Python (pipeline `text-generation`).
- Modelado de dependencias de largo alcance en codigo, especialmente identificadores; el autor reporta que la dinamica de segundo orden supera a la de primer orden precisamente en identificadores cuyo uso previo esta mas lejos en la secuencia.
- Evaluacion por perplejidad en ventanas de 512 tokens.
- Capacidad experimental: sirve como configuracion de referencia para ablaciones (dead-wells, depth-on-code).
- No se reportan capacidades de tool calling, function calling, agentes, razonamiento encadenado, vision, audio ni modo thinking.
- Multilingue: no; solo ingles y codigo Python.

## Casos de uso
- Estudio comparativo de arquitecturas: utilizarlo como brazo de segundo orden en experimentos controlados frente a su gemelo de primer orden (FO-b-CODE) para replicar o ampliar la conclusion del autor (ventaja del 9,2 % en codigo Python).
- Investigacion en modelos de lenguaje no transformer: referencia publica para comparar mecanismos conservativos frente a transformers con presupuesto de tokens identico.
- Ablaciones de arquitectura (dead-wells): punto de partida para reproducir la coleccion dead-wells, donde se anade un sexto canal de contexto (XI6-CODE) y se mide el impacto de las "wells" muertas sobre la perplejidad.
- Estudio de profundidad (depth-on-code): base para dividir el modelo en 4 u 8 capas al mismo tiempo de integracion (L4-CODE, L8-CODE) y medir la mejora de perplejidad.
- Evaluacion de metricas fisicas en modelos de lenguaje: util para probar la hipotesis de que la inercia (segundo orden) captura dependencias de identificadores a larga distancia.
- Docencia y formacion: ejemplo ejecutable y ligero (repo 0,3 GB) para ilustrar modelos lagrangianos y metodos de integracion BAOAB aplicados a text-generation.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Verificado |
|---|---|---:|---|
| CodeParrot clean (Python), validacion | Perplejidad a bloque 512, asentada (media de las tres evaluaciones de 500 pasos) | 5,9951 | No (datos del autor) |

Resultados comparativos declarados en la model card (misma metodologia, perplejidad):

| Par | Segundo orden | Primer orden | Margen |
|---|---:|---:|---:|
| Python code, 315M tokens, sin wells | **6,00** (mejor 5,87) | 6,55 | +9,2 % |
| OpenWebText, 532,5M tokens, sin wells | 58,32 | 61,16 | +4,9 % |
| TinyStories, 315M tokens, sin wells | 5,16 | 5,28 | +2,3 % |
| Python code, con 2 wells Poisson | 5,71 | 5,62 | -1,6 % |

Ablaciones reportadas por el autor sobre este modelo base: XI6-CODE (sexto canal de contexto) cae a 8,55 (+43 %); con tasa de aprendizaje de V_theta x0,25 se asienta en 5,98; con entrada normalizada unitaria en el banco de V_theta, en 5,95. La especializacion en profundidad: L4-CODE 5,48 (-8,5 %) y L8-CODE 5,35 (-10,7 %).

## Requisitos de hardware
- No se publican cifras de VRAM ni GPU recomendadas por el autor.
- Por el tamano del repositorio (0,3 GB en pytorch) y contexto de 512 tokens, la inferencia es viable en GPU consumer (p. ej. RTX 4090, RTX 3080 o inferiores), aunque no se especifica de forma explicita.
- Opciones de despliegue: los pesos estan en formato pytorch; no se reporta soporte para vLLM, llama.cpp, Ollama ni TGI. Es un modelo no transformer, por lo que la compatibilidad con esos runtimes no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Perplejidad (code) | Licencia |
|---|---|---|---:|---:|---|
| SO-CODE (este) | semsimula, 2.º orden | no disponible (d=384, L2) | 512 | 6,00 | cc-by-4.0 |
| FO-b-CODE | semsimula, 1.er orden | no disponible | 512 | 6,55 | cc-by-4.0 |
| XI6-CODE | semsimula + 6 canales | no disponible | 512 | 8,55 | cc-by-4.0 |
| L4-CODE | semsimula, 4 capas | no disponible | 512 | 5,48 | cc-by-4.0 |

Comparativa con transformers de tamano equivalente en tokens de entrenamiento: no disponible en la informacion suministrada (la model card menciona un transformer emparejado pero el texto esta truncado).

## Limitaciones y advertencias
- Modelo de investigacion: no es un LM de proposito general; la model card lo enmarca en un estudio de ablacion y no declara rendimiento en tareas downstream estandar (MMLU, HumanEval, GSM8K).
- Perplejidad elevada en OpenWebText (58,32) frente a code (6,00), reflejo del dominio de entrenamiento y de la dificultad del corpus; no es adecuado como modelo generalista.
- Computo limitado: 315M tokens de entrenamiento y contexto binario de 512 tokens, insuficiente para uso en produccion con dialogos o documentos largos.
- Solo entrenado en ingles y codigo Python: no hay cobertura multilingue.
- La evaluacion de perplejidad es de un split a nivel de fichero de CodeParrot, sin validacion independiente verificada ("verified": false en el model-index).
- Las conclusiones sobre la ventaja del segundo orden no se mantienen con 2 wells Poisson en codigo (el primer orden gana por 1,6 %); conviene leerlos como resultado condicionado al setup.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero no se han documentado evaluaciones de seguridad, sesgos ni riesgos de alucinacion del modelo.
- La implementacion depende de dinamicas fisicas (BAOAB, metrica de Jacobi) y de codigo de terceros; la reproducibilidad exige exactamente las mismas dependencias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante con wells (XI6-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante con wells y primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante 4 capas (L4-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante 8 capas (L8-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Coleccion primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion dead-wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Coleccion depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Repositorio del paper/notas: https://github.com/dimitarpg13/semsimula-paper
- Nota tecnica sobre dead wells: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
