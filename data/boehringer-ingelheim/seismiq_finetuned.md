# Boehringer-Ingelheim/seismiq_finetuned

## Resumen

SEISMiQ es un modelo generativo desarrollado por Boehringer Ingelheim que propone estructuras de moleculas pequenas a partir de datos de espectrometria de masas en tandem (MS/MS). Su proposito principal es la elucidacion de estructuras de impurezas desconocidas generadas durante la sintesis de principios activos farmaceuticos. El modelo toma como entrada una lista de picos MS/MS y una formula molecular suma, y genera candidatos estructurales en formato SMILES, con la opcion de proporcionar un prefijo SMILES parcial como contexto estructural conocido.

La arquitectura es un Transformer encoder-decoder autorregresivo de aproximadamente 493 millones de parametros, con 16 capas en el encoder, 16 en el decoder, 16 cabezas de atencion y dimension oculta de 1.024. Esta finetuneado sobre los conjuntos de datos CASMI y se distribuye bajo licencia MIT en Hugging Face, con un checkpoint adicional bajo CC BY 4.0 en Zenodo. Es relevante ahora porque aborda un cuello de botella real en la industria farmaceutica: la identificacion de impurezas traza, un proceso tradicionalmente manual y lento que requiere experiencia experta en quimica analitica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder autorregresivo |
| Parametros totales | Aproximadamente 493 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo especializado en quimica, no en lenguaje natural) |
| Licencia | MIT (Hugging Face); CC BY 4.0 (checkpoint en Zenodo) |
| Formato de pesos | Checkpoint PyTorch (.ckpt) con adaptador `AutoModel` de Transformers |

## Arquitectura y entrenamiento

SEISMiQ emplea un Transformer encoder-decoder. El encoder procesa representaciones numericas de picos y perdidas neutras del espectro MS/MS. El decoder autorregresivo genera tokens SMILES y recibe informacion de atomos restantes derivada de la formula molecular suministrada. La configuracion concreta es: 16 capas de encoder, 16 capas de decoder, 16 cabezas de atencion, dimension oculta de 1.024, dimension feed-forward de 4.096 y un vocabulario de checkpoint de 305 tokens de salida.

El modelo esta finetuneado sobre los conjuntos de datos CASMI. La model card indica que el flujo de trabajo publicado se desarrollo principalmente para espectros en modo ion positivo. La decodificacion se realiza mediante beam search. El repositorio de Hugging Face proporciona codigo de inferencia y un checkpoint, pero no incluye el harness de entrenamiento Lightning ni los conjuntos de datos de entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de estructuras moleculares candidatas en formato SMILES a partir de espectros MS/MS y formula molecular suma.
- Generacion condicionada por prefijo SMILES parcial, lo que permite restringir la generacion a subestructuras conocidas.
- Calculo de similitud de Tanimoto frente a una estructura de referencia (`true_smiles`).
- Puntuacion de perplejidad por candidato generado (no es una probabilidad calibrada).
- Conteo de generaciones canonicas repetidas (`generation_count`) para priorizar candidatos.
- Ajuste de desplazamiento de aducto (`adduct_shift`) para adaptar la masa de entrada.
- Modo de generacion con beam search configurable (`--num-beams`, `--max-sampling-steps`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo de generacion de texto generalista.

## Casos de uso

- Elucidacion de impurezas farmaceuticas: dado un espectro MS/MS de una impureza desconocida y su formula molecular, SEISMiQ genera candidatos estructurales que un quimico analitico puede evaluar. Es adecuado porque fue disenado especificamente para este escenario en Boehringer Ingelheim.
- Metabolomica computacional: en estudios de metabolomica, el modelo puede proponer estructuras para compuestos no identificados a partir de datos MS/MS experimentales, acelerando la anotacion de metabolitos.
- Generacion condicionada por fragmento conocido: cuando se conoce una subestructura parcial (por ejemplo, un farmacoforo), el prefijo SMILES permite restringir el espacio de busqueda y generar candidatos coherentes con el contexto estructural.
- Adaptacion a dominios quimicos relacionados: el modelo puede servir como punto de partida para transfer learning hacia otras clases de moleculas o condiciones experimentales, gracias a su arquitectura y al codigo de finetuning disponible.
- Investigacion en aprendizaje espectro-a-estructura: util como base para estudiar la relacion entre representaciones de espectros y estructuras moleculares, y para investigar transferencia entre espectros simulados y experimentales.
- Analisis de aductos: el parametro `adduct_shift` permite adaptar la generacion a distintos aductos ionicos, util en flujos de analisis con diferentes condiciones de ionizacion.
- Priorizacion de candidatos en pipelines analiticos: el campo `generation_count` y la perplejidad permiten ordenar y filtrar candidatos antes de la revision experta, reduciendo el numero de estructuras a evaluar manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara el nombre "SEISMiQ" con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 493 millones de parametros, una estimacion orientativa en precision completa seria de aproximadamente 2 GB de pesos, mas memoria para el encoder, el beam search y los datos de entrada; esta cifra es una estimacion general y no un dato publicado por el autor.
- GPU recomendadas: no disponible. El modelo expone un parametro `--device` en la CLI, pero no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible de forma explicita; por el tamano de parametros es plausible en GPUs de consumo con VRAM suficiente, pero no hay confirmacion del autor.
- Opciones de despliegue: el repositorio proporciona una CLI (`predict.py`) y un adaptador `AutoModel` de Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. No es posible establecer una comparativa con alternativas de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Las predicciones son hipotesis, no identificaciones experimentales; requieren revision quimica y analitica independiente.
- No esta disenado para secuenciacion de proteinas o peptidos, biomoleculas grandes, asignacion estereoquimica directa, prediccion de actividad biologica o toxicidad, prediccion de resultados de reaccion ni determinacion cuantitativa de impurezas.
- No es un sistema autonomo para decisiones reguladas de control de calidad o seguridad.
- El flujo de trabajo publicado se desarrollo principalmente para espectros en modo ion positivo; el rendimiento en modo negativo no esta documentado.
- La perplejidad devuelta no es una probabilidad calibrada.
- El prefijo SMILES debe usar tokens disponibles en el vocabulario del checkpoint (305 tokens de salida).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion estructural, ni sobre el numero de tokens de entrenamiento o composicion del dataset.
- La licencia MIT del repositorio de Hugging Face y la licencia CC BY 4.0 del checkpoint en Zenodo deben verificarse para uso comercial; la model card no detalla restricciones adicionales.
- El repositorio de Hugging Face no incluye el harness de entrenamiento ni los datasets, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Boehringer-Ingelheim/seismiq_finetuned
- Publicacion: https://doi.org/10.1039/D5DD00115C
- Codigo de entrenamiento y finetuning: https://github.com/Boehringer-Ingelheim/seismiq
- Release en Zenodo (checkpoints, tokenizer, datos y resultados suplementarios): https://doi.org/10.5281/zenodo.15790300
