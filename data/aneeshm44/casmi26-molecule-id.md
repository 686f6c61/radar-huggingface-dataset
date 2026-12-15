# aneeshm44/casmi26-molecule-id

## Resumen

`aneeshm44/casmi26-molecule-id` es un repositorio de codigo (no un modelo de lenguaje) que contiene el pipeline desarrollado por el usuario aneeshm44 para la competicion de Kaggle "Enveda CASMI 2026 – Molecule ID From Mass Spectra". El objetivo de la tarea es, dada una molecula de test con varios espectros MS/MS, producir una lista ordenada de hasta 25 estructuras candidatas, evaluada mediante la metrica MRR@25 (Mean Reciprocal Rank truncado a 25).

El repositorio agrupa un cuaderno de Kaggle con 31 celdas de codigo, un re-ranker cross-encoder condicionado por formula molecular, un generador de SMILES condicionado por formula y huella dactilar, un motor propio de generacion de candidatos y un worker de fondo que explora candidatos fuera de las bases de datos mediante transformaciones dirigidas por masa. La submission final del autor obtuvo un MRR@25 de 0,386 en la tabla de clasificacion privada, con puesto 253 de 7.425 participantes.

Su relevancia es acotada: se trata de una solucion de competicion reproducible parcialmente, con licencia Apache-2.0 para el codigo propio, pero sin pesos de modelo ni datos incluidos, por lo que no es un artefacto directamente desplegable como modelo de inferencia. Los tags de Hugging Face (chemistry, mass-spectrometry, metabolomics, natural-products, kaggle) reflejan el dominio de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa: generador de SMILES condicionado (language model), cross-encoder de re-ranking, motor de candidatos propio y worker de transformaciones dirigidas por masa |
| Parametros totales | No disponible (los pesos no se distribuyen en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; opera sobre SMILES y espectros MS/MS) |
| Licencia | Apache-2.0 para el codigo propio; el codigo de terceros mantiene las condiciones de sus autores |
| Formato de pesos | No disponible (los checkpoints del cross-encoder, tres en total, no estan incluidos) |

## Arquitectura y entrenamiento

El pipeline combina varias etapas. Por un lado, un generador de SMILES condicionado por formula molecular y huella dactilar, con sampler, seleccion y vocabulario propios. Por otro, un cross-encoder de re-ranking con condicionamiento por formula (same-formula cross-encoder) que reordena las listas de candidatos; su codigo de modelo y featurizacion proviene del codigo publico de heliosli (`rr_model.py`, `rr_frag.py`, `rr_data.py`, `rr_graph_cache.py`, `rr_deploy.py`), mientras que el entrenamiento y los pesos son del autor. Se anaden un motor de candidatos propio ejecutado como segunda opinion y fusionado con las listas base, y un worker en segundo plano que genera candidatos mas alla de las bases de datos mediante padres analogos y transformaciones dirigidas por masa.

El cuaderno de Kaggle esta disenado para ejecutarse en 2 x T4 con limite de 9 horas y sin acceso a internet, lo que condiciona el diseno del pipeline. El repositorio incluye codigo de entrenamiento para el cross-encoder y para los dos modelos de lenguaje del generador, asi como paneles de evaluacion held-out con construccion, puntuacion, comparacion emparejada y emulacion del cuaderno. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de estructuras candidatas (SMILES) condicionadas por formula molecular y huella dactilar.
- Re-ranking de listas de candidatos mediante un cross-encoder especifico de misma formula.
- Fusion de listas de candidatos procedentes de multiples motores (motor propio y listas base).
- Generacion de candidatos fuera de las bases de datos mediante padres analogos y transformaciones dirigidas por masa.
- Evaluacion con la metrica MRR@25 sobre paneles held-out.
- Ejecucion en entorno Kaggle restringido (2 x T4, 9 horas, sin internet).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al no tratarse de un modelo de lenguaje conversacional.

## Casos de uso

- Identificacion de moleculas en metabolomica: dado un conjunto de espectros MS/MS de una muestra, el pipeline devuelve hasta 25 estructuras candidatas ordenadas, lo que permite priorizar la validacion experimental en laboratorio.
- Descubrimiento de productos naturales: el worker de transformaciones dirigidas por masa explora estructuras fuera de las bases de datos, util para moleculas novedosas no catalogadas en PubChem o MassBank.
- Replicacion de resultados de competicion: el cuaderno y los paneles de evaluacion permiten reproducir y comparar el rendimiento del pipeline frente a la submission publica de referencia.
- Desarrollo de motores de candidatos: el modulo `packages/own_engine/` sirve como segunda opinion fusionable con motores existentes (GLACIER, ICEBERG de ms-pred, busqueda en PubChem).
- Formacion y ajuste de re-rankers: el codigo de entrenamiento del cross-encoder permite adaptar el reordenador a nuevas bibliotecas espectrales o dominios quimicos.
- Analisis de espectros en entornos con recursos limitados: el diseno para 2 x T4 y 9 horas sin internet lo hace adecuado para ejecuciones en notebooks de Kaggle o entornos similares con GPU modesta.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| MRR@25 (leaderboard privado) | 0,386 | Submission final del autor, con una etapa adicional no incluida en el repositorio |
| Puesto en la competicion | 253 de 7.425 | Leaderboard privado de Enveda CASMI 2026 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el cuaderno esta disenado para ejecutarse en 2 x NVIDIA T4.
- GPU recomendadas: 2 x T4 segun el diseno del cuaderno de Kaggle; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el perfil 2 x T4 indicado por el autor; no se detalla el comportamiento en otras GPU consumer.
- Opciones de despliegue: ejecucion como cuaderno de Kaggle con las entradas publicas y privadas listadas en el README; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el limite de 9 horas del cuaderno es la unica referencia temporal.

## Comparativa con modelos similares

| Aspecto | casmi26-molecule-id | alexchilton/casmi26-lb-0-487-peaks-to-structures-scorer | Pipeline base con ms-pred (GLACIER/ICEBERG) |
|---|---|---|---|
| Tipo | Pipeline de codigo para identificacion de moleculas | Cuaderno publico de Kaggle extendido por el autor | Simuladores y motores de candidatos publicos |
| Parametros | No disponible (pesos no incluidos) | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | MRR@25 0,386 (privado) | Referencia publica LB 0,487 en el nombre del cuaderno | No disponible |
| Licencia | Apache-2.0 (codigo propio) | Condiciones del autor | Condiciones de coleygroup/ms-pred |
| Disponibilidad | Codigo publico, pesos y datos privados | Cuaderno publico en Kaggle | Repositorio publico en GitHub |

No se dispone de comparativas cuantitativas adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos de los modelos (tres checkpoints del cross-encoder, generador y modelos del worker) no estan incluidos en el repositorio, por lo que el pipeline no es ejecutable de extremo a extremo sin ellos.
- Doce datasets privados del autor son necesarios para ejecutar el cuaderno; sin ellos no es posible reproducir la submission.
- Las rutas del autor aparecen como `<PROJECT>`, `<SCRATCH>` y `<DATA>`, lo que requiere reconfiguracion manual.
- El resultado de 0,386 corresponde a una submission con una etapa adicional no incluida en el repositorio, por lo que el codigo publicado no reproduce exactamente ese rendimiento.
- El codigo de terceros (heliosli, coleygroup/ms-pred, taeyangg4, goodpjw2008, popwenman, alexchilton) mantiene las condiciones de sus autores, que pueden diferir de Apache-2.0.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje natural.
- El pipeline esta disenado para el dominio concreto de espectrometria de masas MS/MS y no se garantiza su generalizacion a otros tipos de datos quimicos.
- La fecha de creacion y actualizacion del repositorio (2026-12-15) y el contexto de competicion implican que el codigo puede depender de versiones concretas de paquetes (por ejemplo, la rueda `metric/rdkit-2026-3-3-wheel`).

## Enlaces

- Hugging Face: https://huggingface.co/aneeshm44/casmi26-molecule-id
- Competicion de Kaggle: https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra
- Repositorio ms-pred (coleygroup): https://github.com/coleygroup/ms-pred
