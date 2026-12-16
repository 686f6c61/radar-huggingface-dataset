# Boehringer-Ingelheim/seismiq

## Resumen

SEISMiQ es un modelo generativo desarrollado por Boehringer Ingelheim que propone estructuras de moleculas pequenas a partir de datos de espectrometria de masas en tandem (MS/MS). El modelo resuelve el problema de la elucidacion estructural *de novo*: dado un espectro de fragmentacion y una formula molecular suma, genera candidatos estructurales en formato SMILES. Su caso de uso principal es la identificacion de impurezas desconocidas formadas durante la sintesis de principios activos farmaceuticos.

Tecnicamente es un Transformer encoder-decoder autorregresivo de aproximadamente 493 millones de parametros, con 16 capas en encoder y decoder, 16 cabezas de atencion y dimension oculta de 1.024. El encoder procesa representaciones numericas de picos y perdidas neutras, mientras que el decoder genera tokens SMILES condicionado por informacion de atomos restantes derivada de la formula molecular. Ademas, acepta opcionalmente un prefijo SMILES para generar estructuras condicionadas a un fragmento conocido.

La relevancia del modelo radica en su enfoque especializado: no es un modelo de proposito general, sino una herramienta cientifica entrenada sobre espectros sinteticos y publicos, con licencia CC BY 4.0 y codigo de entrenamiento disponible, lo que facilita la reproducibilidad y la adaptacion a dominios quimicos relacionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder autorregresivo |
| Parametros totales | Aproximadamente 493 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo especializado en quimica, no de texto general) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoint PyTorch (`weights/seismiq.ckpt`) con adaptador `AutoModel` de Transformers |

## Arquitectura y entrenamiento

SEISMiQ emplea un Transformer encoder-decoder con 16 capas en cada componente, 16 cabezas de atencion, dimension oculta de 1.024 y dimension feed-forward de 4.096. El vocabulario del checkpoint comprende 305 tokens de salida. El encoder procesa representaciones numericas de picos del espectro MS/MS y perdidas neutras; el decoder autorregresivo genera tokens SMILES recibiendo informacion de composicion elemental restante derivada de la formula molecular proporcionada. La decodificacion se realiza mediante busqueda por haces (beam search).

El modelo fue preentrenado sobre espectros sinteticos y espectros publicamente disponibles, segun se detalla en la publicacion asociada (*Digital Discovery*, 2025). El repositorio de Hugging Face incluye codigo de inferencia y un checkpoint, pero no el harness de entrenamiento Lightning ni los datasets de entrenamiento, que se distribuyen por separado en Zenodo. Existe una variante ajustada (fine-tuned) sobre el conjunto CASMI, disponible en un repositorio separado del Hub con la misma estructura de archivos pero distinto contenido en `weights/seismiq.ckpt`. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de estructuras moleculares candidatas en formato SMILES a partir de espectros MS/MS y formula molecular suma.
- Generacion condicionada a fragmento mediante prefijo SMILES opcional (`smiles_prefix`).
- Soporte de desplazamiento de aducto configurable (`adduct_shift`, valor por defecto 1.007825032).
- Calculo de similitud de Tanimoto frente a una estructura de referencia (`true_smiles`) cuando se proporciona.
- Salida con puntuacion de perplejidad por candidato, numero de generaciones de la estructura canonica y similitud de Tanimoto.
- Generacion con busqueda por haces configurable (`--num-beams`) y pasos maximos de muestreo (`max_sampling_steps`).
- Tolerancia a ruido en m/z de picos configurable (`--peak-mz-noise`).
- Capacidad de adaptacion por transferencia a dominios quimicos relacionados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de texto de proposito general.

## Casos de uso

- Identificacion de impurezas farmaceuticas: dado el espectro MS/MS de una impureza desconocida generada durante la sintesis de un principio activo y su formula molecular, SEISMiQ propone candidatos estructurales que el quimico analitico puede evaluar y confirmar experimentalmente. Su entrenamiento con foco en este escenario lo hace adecuado para el flujo de trabajo de desarrollo de farmacos.
- Elucidacion estructural *de novo* en metabolomica computacional: el modelo genera hipotesis estructurales para metabolitos desconocidos a partir de espectros experimentales, acelerando la anotacion en estudios metabolomicos.
- Generacion restringida por subestructura conocida: cuando se conoce un fragmento de la molecula (por ejemplo, un grupo funcional identificado por otra tecnica), el prefijo SMILES permite guiar la generacion hacia estructuras compatibles, reduciendo el espacio de busqueda.
- Analisis de espectros en quimica analitica de rutina: el CLI procesa lotes de desafios en JSON y produce un CSV con candidatos, perplejidad y similitud de Tanimoto, integrable en pipelines de analisis de laboratorio.
- Investigacion en aprendizaje espectro-a-estructura: el modelo sirve como base para estudiar transferencia entre espectros simulados y experimentales, y para desarrollar metodos de generacion molecular condicionada.
- Evaluacion comparativa en competiciones de elucidacion estructural: la variante ajustada sobre CASMI permite participar en retos de identificacion estructural y comparar estrategias de generacion.
- Exploracion de adaptacion a dominios relacionados: el codigo de entrenamiento y los checkpoints publicados permiten reentrenar o ajustar el modelo a otras clases de moleculas o condiciones instrumentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` oficial declara el modelo SEISMiQ con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 493 millones de parametros, el checkpoint en precision completa (FP32) ocuparia aproximadamente 2 GB de pesos, y en FP16/BF16 alrededor de 1 GB, mas overhead de activaciones y busqueda por haces.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer de gama alta (por ejemplo RTX 4090) deberia ser suficiente para inferencia; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: el repositorio proporciona un CLI (`predict.py`) y un adaptador `AutoModel` de Transformers, con dependencias fijadas en `pyproject.toml` y `poetry.lock`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para establecer una comparativa con alternativas de la misma categoria (modelos de elucidacion estructural desde MS/MS). No disponible.

## Limitaciones y advertencias

- Las predicciones son hipotesis, no identificaciones experimentales; requieren revision quimica y analitica independiente.
- No esta disenado para secuenciacion de proteinas o peptidos, biomoleculas grandes, asignacion estereoquimica directa, prediccion de actividad biologica o toxicidad, prediccion de resultados de reaccion ni determinacion cuantitativa de impurezas.
- No es un sistema autonomo para decisiones reguladas de control de calidad o seguridad.
- El flujo de trabajo publicado se desarrollo principalmente para espectros en modo ion positivo.
- La perplejidad devuelta no es una probabilidad calibrada.
- El prefijo SMILES debe usar tokens disponibles en el checkpoint (vocabulario de 305 tokens de salida).
- Los repositorios de Hugging Face no incluyen el harness de entrenamiento ni los datasets; estos se distribuyen por separado en Zenodo.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el modelo no debe emplearse como sistema autonomo en contextos regulados.
- No se dispone de informacion sobre sesgos, cobertura de idiomas (no aplica) ni comportamiento fuera del dominio de moleculas pequenas.

## Enlaces

- Hugging Face: https://huggingface.co/Boehringer-Ingelheim/seismiq
- Publicacion: https://doi.org/10.1039/D5DD00115C
- Codigo de entrenamiento y fine-tuning: https://github.com/Boehringer-Ingelheim/seismiq
- Zenodo (checkpoints, tokenizer, datos y resultados suplementarios): https://doi.org/10.5281/zenodo.15790300
