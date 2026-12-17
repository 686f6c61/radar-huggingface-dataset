# Boehringer-Ingelheim/seismiq_pretrained

## Resumen

SEISMiQ es un modelo generativo desarrollado por Boehringer Ingelheim para la elucidacion estructural *de novo* de moleculas pequenas a partir de espectros de masas en tandem (MS/MS). El modelo propone estructuras candidatas en formato SMILES condicionadas por una lista de picos MS/MS y una formula molecular suma, con la opcion de aportar un prefijo SMILES para restringir la generacion a una subestructura conocida. Su caso de uso principal es la identificacion de impurezas desconocidas generadas durante la sintesis de farmacos.

Arquitectonicamente es un Transformer encoder-decoder autorregresivo de aproximadamente 493 millones de parametros, con 16 capas en encoder y decoder, 16 cabezas de atencion y dimension oculta de 1024. El encoder procesa representaciones numericas de picos y perdidas neutras, mientras que el decoder genera tokens SMILES recibiendo informacion de atomos restantes derivada de la formula molecular. La decodificacion se realiza mediante beam search.

Es relevante porque aborda un cuello de botella real en quimica analitica farmaceutica: la identificacion de impurezas requiere expertos y es costosa, y este modelo ofrece hipotesis estructuradas que aceleran el analisis. Se distribuye con licencia CC BY 4.0 y codigo de inferencia y fine-tuning publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder autorregresivo |
| Parametros totales | ~493 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo cientifico, no de texto general) |
| Licencia | CC BY 4.0 |
| Formato de pesos | checkpoint PyTorch (`.ckpt`), con adaptador `AutoModel` de Transformers |

Configuracion de la arquitectura:

| Componente | Configuracion |
|---|---|
| Capas del encoder | 16 |
| Capas del decoder | 16 |
| Cabezas de atencion | 16 |
| Dimension oculta | 1.024 |
| Dimension feed-forward | 4.096 |
| Vocabulario del checkpoint | 305 tokens de salida |

## Arquitectura y entrenamiento

SEISMiQ emplea un Transformer encoder-decoder. El encoder consume representaciones numericas de los picos del espectro y de las perdidas neutras; el decoder autorregresivo genera tokens SMILES y recibe informacion de atomos restantes calculada a partir de la formula molecular suministrada, lo que guia la composicion elemental de la estructura generada. La decodificacion se realiza con beam search.

El checkpoint publicado esta preentrenado sobre espectros sinteticos y publicamente disponibles (los detalles completos se remiten a la publicacion en *Digital Discovery*, 2025). El repositorio de Hugging Face incluye codigo de inferencia y un checkpoint, pero no el harness de entrenamiento Lightning ni los datasets de entrenamiento, que se distribuyen por separado en Zenodo. El modelo esta pensado para transfer learning hacia dominios quimicos relacionados, con un checkpoint adicional ajustado sobre CASMI disponible en otro repositorio del Hub con el mismo layout de ficheros.

## Capacidades

- Generacion de estructuras candidatas en SMILES a partir de espectros MS/MS y formula molecular suma.
- Generacion condicionada por prefijo SMILES para restringir la salida a una subestructura conocida (generacion condicionada por fragmento).
- Soporte de `adduct_shift` configurable para ajustar el desplazamiento de masa segun el aducto (valor por defecto 1.007825032).
- Calculo de similitud Tanimoto frente a una estructura de referencia (`true_smiles`) en los resultados devueltos.
- Salida con multiples candidatos, cada uno con `pred_smiles`, `perplexity`, `generation_count` y `tanimoto`.
- Opciones de CLI: `--num-beams`, `--max-sampling-steps`, `--peak-mz-noise` y `--device`.
- No es un modelo de texto general: no soporta tool calling, agentes, vision, audio ni conversacion multilingue.

## Casos de uso

- Identificacion de impurezas farmaceuticas desconocidas: dado el espectro MS/MS de una impureza y su formula molecular, el modelo propone estructuras candidatas que el quimico analitico revisa y valida. Es el caso de uso disenado por el autor.
- Elucidacion estructural en metabolomica computacional: para moleculas pequenas con espectro experimental, generar hipotesis estructurales que se contrastan con bases de datos y estandares.
- Generacion condicionada por fragmento conocido: cuando se sospecha una subestructura (por ejemplo, un farmacoforo), se pasa como `smiles_prefix` para restringir el espacio de busqueda.
- Exploracion de transfer learning a dominios quimicos relacionados: reentrenar o ajustar el checkpoint preentrenado sobre espectros de una clase quimica concreta.
- Analisis de espectros positivos en workflows de quimica analitica: el flujo liberado se desarrollo principalmente para espectros en modo ion positivo.
- Generacion de candidatos con ranking por similitud: usando `true_smiles` cuando se dispone de una estructura de referencia, el campo `tanimoto` permite ordenar candidatos en pipelines de evaluacion.
- Investigacion en aprendizaje espectro-a-estructura: estudio de la transferencia entre espectros simulados y experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara el modelo SEISMiQ con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con ~493 millones de parametros, la inferencia en precision completa requiere del orden de 2 GB solo para pesos, mas memoria para activaciones y beam search; el repositorio ocupa 5,9 GB.
- GPU recomendadas: no disponible. El CLI acepta `--device`, por lo que puede ejecutarse en GPU o CPU.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia via `predict.py` del repositorio (PyTorch y Transformers con adaptador `AutoModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (elucidacion estructural MS/MS a estructura).

## Limitaciones y advertencias

- Las predicciones son hipotesis, no identificaciones experimentales; requieren revision quimica y analitica independiente.
- No esta disenado para secuenciacion de proteinas o peptidos, biomoleculas grandes, asignacion estereoquimica directa, prediccion de actividad biologica o toxicidad, prediccion de resultados de reaccion ni determinacion cuantitativa de impurezas.
- No es un sistema autonomo para decisiones reguladas de control de calidad o seguridad.
- El flujo liberado se desarrollo principalmente para espectros en modo ion positivo.
- El prefijo SMILES debe usar tokens disponibles en el vocabulario del checkpoint (305 tokens de salida).
- `perplexity` es una puntuacion de generacion, no una probabilidad calibrada.
- El repositorio de Hugging Face no incluye el harness de entrenamiento ni los datasets; estos estan en Zenodo.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene verificar los terminos del registro de Zenodo para los checkpoints.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Boehringer-Ingelheim/seismiq_pretrained
- Publicacion (Digital Discovery, 2025): https://doi.org/10.1039/D5DD00115C
- Codigo de entrenamiento y fine-tuning: https://github.com/Boehringer-Ingelheim/seismiq
- Release en Zenodo (checkpoints, tokenizer, datos y resultados suplementarios): https://doi.org/10.5281/zenodo.15790300
- Boehringer Ingelheim: https://www.boehringer-ingelheim.com/
