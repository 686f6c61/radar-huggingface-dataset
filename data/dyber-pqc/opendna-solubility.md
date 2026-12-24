# dyber-pqc/opendna-solubility

## Resumen

OpenDNA solubility head es una cabeza de regresion que predice la solubilidad de una proteina a partir de su secuencia. La desarrolla dyber-pqc como parte del proyecto OpenDNA, un binario en Rust para inferencia biologica sin dependencias de runtime, y se publica en Hugging Face como `dyber-pqc/opendna-solubility`. No es un modelo de lenguaje afinado: la model card indica explicitamente que se entreno una cabeza sobre los embeddings congelados de `facebook/esm2_t30_150M_UR50D`, de modo que el modelo de embeddings subyacente no se modifica.

El modelo resuelve un problema concreto de biologia computacional: estimar un porcentaje de solubilidad (escala eSOL de un sistema cell-free de *E. coli*) para cribar secuencias candidatas antes de experimentar. Es relevante porque su autor publica de forma transparente tanto los resultados de validacion y test como una comparacion honesta contra DeepSol que muestra un rendimiento debil (AUROC 0.5854), algo poco frecuente en tarjetas de modelos de este tipo.

La arquitectura de la cabeza no se detalla mas alla de que consume el embedding medio (mean-pooled) de 640 dimensiones de ESM-2 y devuelve un valor continuo. El contexto util esta limitado por la ventana de ESM-2 de 1024 residuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de regresion sobre embeddings congelados de ESM-2 (sin detalles de capas en la model card) |
| Parametros totales | No disponible (no se indica el tamano de la cabeza; el modelo base ESM-2 tiene 150M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 residuos (limite del modelo de embeddings) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | CC BY-SA 2.1 JP (share-alike) |
| Formato de pesos | Pesos propios de OpenDNA (no `transformers`/`safetensors`; no cargables con `AutoModel`) |

## Arquitectura y entrenamiento

La cabeza se entrena sobre el embedding medio de sequencia producido por `facebook/esm2_t30_150M_UR50D`, de 640 dimensiones, mantenido congelado. Segun la model card, el optimizador es AdamW con learning rate 0.001, batch size 256 y semilla 20260101. Se ejecutaron 45 epochs y se conservo el epoch 35, seleccionado por validacion.

El conjunto de datos es `dyber-pqc/opendna-solubility`, con particiones agrupadas por identidad de secuencia para evitar que proteinas casi identicas aparezcan en lados distintos: 2.501 proteinas de 2.144 grupos en entrenamiento, 313 de 284 en validacion y 313 de 255 en test. El autor advierte que el numero de filas no equivale al tamano de muestra y que no existe ningun benchmark externo que confirme el modelo. Los datos de solubilidad proceden de mediciones eSOL (Niwa et al. 2009) bajo CC BY-SA 2.1 JP, cruzadas con secuencias de UniProtKB (CC BY 4.0). No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de solubilidad proteica como valor continuo en porcentaje, en la escala del ensayo de origen (eSOL en sistema cell-free de *E. coli*).
- Regresion sobre secuencias FASTA por lotes via CLI (`opendna predict --task solubility`).
- Verificacion de integridad de pesos mediante digests (`opendna models`) y autoprueba (`opendna selftest`).
- Ejecucion offline tras `opendna stage`, sin descargas en tiempo de inferencia.
- Trazabilidad de inferencia: manifiesto JSON con digests de entrada y salida y comentarios con version de la cabeza, modelo de embeddings y limitaciones.
- No soporta tool calling, agentes, generacion de texto, vision ni audio.

## Casos de uso

- Cribado de librerias de secuencias candidatas: pasar un FASTA con cientos de proteinas por `opendna predict --task solubility` y ordenar por porcentaje estimado para priorizar que subconjunto se sintetiza y ensaya en laboratorio.
- Filtrado previo a expresion recombinante: descartar disenos con baja solubilidad estimada antes de clonar y producir, reduciendo coste experimental.
- Ingenieria de proteinas iterativa: puntuar variantes de una proteina parental y seleccionar mutaciones con mayor prediccion de solubilidad para la siguiente ronda.
- Validacion de pipelines bioinformaticos: usar `opendna selftest` en entornos de CI para comprobar que la instalacion de OpenDNA y las cabezas instaladas reproducen valores registrados.
- Analisis reproducible con trazabilidad: incorporar el manifiesto de digests a registros de experimentos para auditar que version de la cabeza y del embedding genero cada prediccion.
- Deteccion de secuencias fuera de rango: identificar proteinas de mas de 1024 residuos que la herramienta no puede puntuar (el autor reporta 19 casos de este tipo en el conjunto de DeepSol) para tratarlas por otra via.

## Benchmarks y rendimiento

| Metrica | Validacion | Test | Baseline (test) |
|---|---|---|---|
| MAE | 18.313 | 18.823 | 28.416 |
| Pearson r | 0.740 | 0.691 | no disponible |
| RMSE | 23.015 | 23.388 | 32.256 |
| Spearman rho | 0.737 | 0.701 | no disponible |

El baseline predice la media del conjunto de entrenamiento para toda proteina, por lo que las metricas de correlacion no estan definidas en esa columna.

Comparacion con DeepSol en el conjunto de test independiente de este (1.980 de 1.999 secuencias puntuadas; 993 solubles y 987 insolubles):

| Metrica | Esta cabeza | DeepSol (abstract) |
|---|---|---|
| AUROC | 0.5854 | no reportado |
| AUPRC | 0.5760 | no disponible |
| Accuracy con corte al 50% | 0.5626 | 0.77 |
| MCC con corte al 50% | +0.1256 | 0.55 |
| Accuracy en el mejor corte | 0.5697 | no disponible |

El autor senala que la comparacion no es equivalente (etiquetas continuas eSOL frente a etiquetas binarias de expresion recombinante de DeepSol) y que un AUROC de 0.5854 es debil incluso para la afirmacion mas modesta de que la cabeza ordena proteinas por una propiedad relacionada. La fila de mejor corte es un limite superior, no un resultado, porque el umbral se eligio conociendo las etiquetas. El baseline constante obtiene AUROC 0.500 y AUPRC 0.5015 en este balance.

## Requisitos de hardware

- VRAM estimada: no disponible; al usar el embedding de ESM-2 de 150M, la huella dominante es la del modelo base, pero la model card no publica cifras.
- GPU recomendadas: no disponibles. La model card no da recomendaciones de hardware.
- Cabida en GPU de consumo: no disponible.
- Despliegue: via el binario de OpenDNA desde su pagina de releases o compilado con `cargo build --release -p opendna-cli`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la model card indica que no se carga con `AutoModel`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0.0 GB segun Hugging Face; la primera ejecucion descarga el modelo de embeddings y `opendna stage` permite crear un directorio de trabajo sin red.

## Comparativa con modelos similares

| Aspecto | OpenDNA solubility | DeepSol | ESM-2 (base) |
|---|---|---|---|
| Parametros | no disponible (cabeza) | no disponible | 150M |
| Contexto | 1024 residuos | no disponible | 1024 residuos |
| Tarea | Regresion de solubilidad continua | Clasificacion binaria soluble/no soluble | Representaciones generales de proteina |
| Rendimiento | AUROC 0.5854 en test de DeepSol | Accuracy 0.77 y MCC 0.55 en su abstract | No aplica |
| Licencia | CC BY-SA 2.1 JP | no disponible | no disponible en esta ficha |
| Disponibilidad | OpenDNA y Hugging Face | no disponible aqui | Hugging Face (como dependencia congelada) |

No se han identificado otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento modesto: AUROC 0.5854 y MCC +0.1256 frente a DeepSol en el conjunto de test independiente, muy por encima de un clasificador aleatorio pero lejos de un uso en produccion sin validacion local.
- Sin benchmark externo que respalde las metricas de validacion y test; el autor lo declara explicitamente.
- Las predicciones no se recortan a la unidad de salida: en el conjunto de DeepSol se observan valores entre -21.7 y 116.6, aunque un porcentaje fuera de 0 a 100 carece de sentido. Cualquier uso debe aplicar un clamp propio.
- Limite de 1024 residuos: las secuencias mas largas no se pueden puntuar (19 de 1.999 en el test de DeepSol).
- Etiquetas medidas en un sistema cell-free de *E. coli* (eSOL); la transferencia a otros sistemas de expresion no esta validada.
- Licencia share-alike: los pesos se publican bajo CC BY-SA 2.1 JP, lo que impide relicenciarlos comercialmente de forma cerrada; la model card lo declara sin ambiguedad. Se puede redistribuir siempre que se conserven los mismos terminos.
- Los pesos no son compatibles con librerias `transformers`; requieren el binario OpenDNA.
- No hay informacion sobre sesgos ni sobre comportamiento fuera de la distribucion de proteinas de eSOL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dyber-pqc/opendna-solubility
- Dataset: https://huggingface.co/datasets/dyber-pqc/opendna-solubility
- Repositorio OpenDNA: https://github.com/dyber-pqc/OpenDNA
- Releases de OpenDNA: https://github.com/dyber-pqc/OpenDNA/releases
- Modelo base: https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Licencia: https://creativecommons.org/licenses/by-sa/2.1/jp/deed.en
