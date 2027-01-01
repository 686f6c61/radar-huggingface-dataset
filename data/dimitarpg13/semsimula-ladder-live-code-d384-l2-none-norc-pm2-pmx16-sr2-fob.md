# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13 bajo el marco de investigación Semantic Simulation (generación 3). No utiliza arquitectura transformer ni bloques de atención: su núcleo es un campo escalar de potencial con dinámica de primer orden (flujo de gradiente puro, sin velocidad ni inercia), con pozos de modo de Poisson (2 pozos, 16 modos) y fuerzas de par en espacio de Fock. Está especializado en generación de código Python y se entrenó sobre CodeParrot clean con un presupuesto de 315 millones de tokens.

El modelo forma parte de un estudio emparejado ("ladder study") pre-registrado que compara sistemáticamente modelos de primer orden frente a sus gemelos de segundo orden manteniendo todo lo demás constante. Este checkpoint concreto ("FO-b-PM2-CODE") parte del modelo PM2-CODE de segundo orden y lo reentrena como flujo de gradiente de primer orden verdadero. El resultado principal es que el modelo de primer orden supera en un 1,6 % a su gemelo de segundo orden en perplejidad de validación sobre código (5,62 frente a 5,71), cerrando la brecha que exhibía el modelo de primer orden sin pozos (9,2 % peor sobre código).

Es relevante ahora porque explora una pregunta arquitectónica de fondo —si la dinámica de segundo orden (inercia) es imprescindible en los núcleos conservativos de los modelos de lenguaje— y documenta que, con pozos de modo activados, el flujo de gradiente de primer orden puede igualar o batir a la dinámica inercial, con implicaciones de eficiencia en inferencia y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer (sin bloques de atencion), campo escalar de potencial con flujo de gradiente de primer orden, pozos de modo de Poisson (pm2-pmx16), espacio de Fock, metricas de Riemann-Jacobi (no disponible el detalle completo de capas) |
| Parametros totales | no disponible (dimension de embedding d384; el repo pesa 0,3 GB) |
| Parametros activos | no aplica (no es MoE; no disponible el detalle de enrutado) |
| Longitud de contexto | 512 (bloque de evaluacion); contexto maximo no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; formato exacto de ficheros no disponible) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Semantic Simulation, que sustituye el bloque de atención por un mecanismo conservativo: un potencial escalar definido sobre un espacio de Fock con pozos de modo de Poisson (2 pozos, 16 modos en esta variante). La dinámica es un flujo de gradiente de primer orden puro: no existe variable de velocidad ni término inercial, a diferencia de los gemelos de segundo orden que integran un esquema tipo BAOAB o cfc. El potencial es totalmente conservativo, con un potencial gaussiano anisotrópico, y la geometría subyacente se modela con métricas de Riemann-Jacobi y geodésicas riemannianas.

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` (Python, presupuesto de 315M tokens) con evaluación en `codeparrot/codeparrot-clean-valid`, dentro de un estudio pre-registrado de comparación de mecanismos con gradientes en vivo. El sufijo "fob" indica "first-order-b" (flujo de primer orden con muelle congelado y modos rígidos relajados exactamente) y "norc" indica que no hay reinserción de contexto. No consta uso de RLHF ni de DPO. La innovación técnica destacable es que, en esta variante con pozos de modo, el orden de la dinámica deja de ser determinante: en código el primer orden aventaja al segundo en 5,62 frente a 5,71 (perplejidad de validación), mientras que sin pozos el primer orden cae un 9,2 % por detrás.

## Capacidades
- Generacion de codigo Python: objeto principal del entrenamiento (dataset CodeParrot clean).
- Modelado de lenguaje autoregresivo de grano fino con perplejidad de validacion medida de 5,62 sobre codigo.
- Razonamiento de tipo conservativo: la generacion emerge de relajacion de un potencial escalar, no de atencion.
- Soporte de tool calling y function calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible / no documentado.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: modo think no mencionado; sin vision ni audio; modelo experimental de investigacion sin API conversacional documentada.

## Casos de uso
- Investigacion en arquitecturas no-transformer: uso como referencia empirica para comparar la necesidad de dinamica de segundo orden en nucleos conservativos, gracias a que el checkpoint forma parte de un estudio pre-registrado con gemelos emparejados.
- Estudio de ablacion de mecanismos: evaluacion de pozos de modo de Poisson (pm2-pmx16) frente a variantes sin pozos (sr2, fob) manteniendo presupuesto de tokens constante, mediante las evaluaciones ya documentadas en la model card.
- Generacion de codigo Python a nivel de investigacion: modelo de 315M tokens de entrenamiento adecuado para experimentos de completado de codigo y analisis de perplejidad en pipelines academicos.
- Reproduccion de resultados: el autor publica pares de checkpoints (segundo orden frente a primero, con y sin pozos, a 0,53B y 2,13B tokens) que permiten replicar y verificar las conclusiones del ladder study.
- Generacion experimental en entornos de investigacion locales: con 0,3 GB de repo, puede cargarse y ejecutarse en hardware modesto para pruebas de mecanismos de relajacion de potencial.
- Base para variantes con fuerza de par: el mismo recipe existe con mezcla sin enrutador (FO-b-PM2-CODE-mix) y sin fuerza de par (FO-b-PM2-CODE-NP), sirviendo de control experimental en estudio comparativo.

## Benchmarks y rendimiento

| Modelo (par emparejado) | Corpus, tokens | Perplejidad validacion | Primer orden frente a segundo |
|---|---:|---:|---:|
| PM2-CODE (segundo orden, 2 pozos) | Python, 315M | 5,71 | — |
| **FO-b-PM2-CODE (este modelo, primer orden, 2 pozos)** | **Python, 315M** | **5,6209** | **−1,6 %** |
| SO-CODE (segundo orden, sin pozos) | Python, 315M | 6,00 | — |
| FO-b-CODE (primer orden, sin pozos) | Python, 315M | 6,55 | +9,2 % |
| PM2-PMX16 (OWT, segundo orden, 2 pozos) | OpenWebText, 532,5M | 54,71 | — |
| FO-b-PM2-PMX16 (OWT, primer orden, 2 pozos) | OpenWebText, 532,5M | 53,81 | −1,6 % |
| SR2 (OWT, sin pozos, segundo orden) | OpenWebText, 532,5M | 58,32 | — |
| FO-b-OWT (OWT, sin pozos, primer orden) | OpenWebText, 532,5M | 61,16 | +4,9 % |

La metrica de este checkpoint es perplejidad de validacion en bloque 512, asentada (media de las ultimas tres evaluaciones de 500 pasos), con valor 5,6209 declarado por el autor (no verificado). No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con un repo de 0,3 GB y dimension de embedding 384, la huella en precision completa es relativamente pequena y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no disponibles en la model card; por tamano de repo, cualquier GPU moderna de consumo e incluso CPU deberia poder cargar el modelo en PyTorch.
- Cabe en consumer GPU: si, previsiblemente (el repo pesa 0,3 GB); GPU concretas no documentadas.
- Opciones de despliegue: PyTorch (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados y, al ser no-transformer, la compatibilidad con esas herramientas es incierta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad (codigo, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FO-b-PM2-CODE (este modelo) | Conservativa, primer orden, 2 pozos | no disponible (d384) | 512 | 5,62 | CC-BY-4.0 | Hugging Face |
| PM2-CODE (gemelo segundo orden) | Conservativa, segundo orden, 2 pozos | no disponible (d384) | 512 | 5,71 | CC-BY-4.0 | Hugging Face |
| FO-b-CODE | Conservativa, primer orden, sin pozos | no disponible (d384) | 512 | 6,55 | CC-BY-4.0 | Hugging Face |
| SO-CODE | Conservativa, segundo orden, sin pozos | no disponible (d384) | 512 | 6,00 | CC-BY-4.0 | Hugging Face |

Comparables de la misma familia estan enlazados en la model card; no se dispone de comparacion con modelos transformer estandar en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion pre-registrado: disenado para ablaciones de mecanismo, no para produccion ni uso general.
- Sesgos conocidos: no documentados; entrenado solo con CodeParrot clean (Python), por lo que su dominio linguistico es muy restringido.
- Riesgo de alucinacion: alto en generacion libre fuera de Python; la perplejidad se evalua solo sobre codigo.
- Limitacion de idioma: unicamente ingles (en).
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo no esta documentado para despliegue productivo.
- Caveat de produccion: al ser un modelo no-transformer sin tool calling ni agentes documentados, su integracion en stacks de inferencia habituales (vLLM, TGI) no esta garantizada; la metrica principal (perplejidad 5,62) es declarada por el autor y no verificada.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces
- Modelo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo segundo orden (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante con mezcla sin enrutador (FO-b-PM2-CODE-mix): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Variante sin fuerza de par (FO-b-PM2-CODE-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
