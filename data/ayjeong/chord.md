# ayjeong/CHORD

## Resumen

CHORD es un modelo fundacional (foundation model) de codificadores preentrenados para senales EEG, desarrollado por Ah-Yeong Jeong y Heung-Il Suk y publicado en AAAI 2027. Su propuesta principal es un modelo de espacio de estados (state-space model) con acoplamiento entre canales de rango bajo, disenado para aprender representaciones generalistas del electroencefalograma y reutilizarlas mediante fine-tuning en tareas clinicas y de neurociencia.

El modelo se distribuye en cuatro checkpoints safetensors: dos variantes de tamano (base y large) para la version original CHORD (AAAI 2027) y las equivalentes para CHORD-v2, que refina el objetivo de preentrenamiento. El repositorio ocupa 0,3 GB y se publica bajo licencia MIT, lo que facilita su uso comercial y academico.

Su relevancia radica en la escasez de modelos fundacionales de EEG abiertos con codigo, scripts de preprocesado e instrucciones de fine-tuning reproducibles, y en la adopcion de una arquitectura de espacio de estados en lugar de un transformer estandar para series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de espacio de estados con acoplamiento entre canales de rango bajo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (el modelo opera sobre senales EEG, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CHORD emplea una columna vertebral de espacio de estados como codificador de series temporales multicanal, con un mecanismo de acoplamiento de rango bajo entre los distintos canales del EEG. El objetio es capturar tanto dependencias temporales de larga duracion como correlaciones intercanal sin el coste cuadratico tipico de la autoatencion.

La model card distingue dos versiones: CHORD (AAAI 2027) y CHORD-v2, que refina el objetivo de preentrenamiento del anterior. No se especifican el numero de tokens o registros de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste por refuerzo; estos datos no estan disponibles en la informacion proporcionada. Los codificadores se distribuyen preentrenados y estan pensados para ser refinados con el codigo de `main.py` en datasets como TUEV.

## Capacidades

- Codificacion de senales EEG multicanal en representaciones latentes reutilizables para downstream.
- Clasificacion de tareas EEG tras fine-tuning (p. ej. el dataset TUEV se emplea como ejemplo en las instrucciones).
- Adaptacion a distintos conjuntos mediante un script de fine-tuning comun (`main.py --dataset ...`).
- Aprendizaje de correlaciones entre canales gracias al acoplamiento de rango bajo.
- Procesamiento de series temporales de larga duracion propia de la arquitectura de espacio de estados.
- No dispone de generacion de texto, capacidades multilingues, vision ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Deteccion de eventos epilepticos y otras anomalias EEG: el codificador preentrenado se afina sobre datasets etiquetados de registros intracraneanos o de cuero cabelludo, aprovechando la representacion temporal de largo alcance para localizar eventos en ventanas prolongadas.
- Clasificacion de estados cognitivos en interfaces cerebro-computador (BCI): se utiliza como extractor de caracteristicas fijo o afinado para tareas como imagineria motora, con la ventaja de partir de pesos preentrenados en lugar de entrenar desde cero.
- Monitorizacion de sueno (estadificacion): el acoplamiento intercanal permite explotar configuraciones multisensor habituales en polisomnografia al afinar el modelo sobre poligrafias.
- Investigacion en neurociencia computacional: los embeddings latentes sirven para estudiar representaciones compartidas entre sujetos y tareas, o para agrupar registros por condiciones experimentales.
- Deteccion de artefactos y calidad de senal: se puede afinar para discriminar tramos limpios de tramos contaminados por movimiento o parpadeo antes de otros analisis.
- Reproduccion academica y baseline: al publicarse codigo, scripts de preprocesado y checkpoints con identificador de version (v1 y v2), sirve como linea base reproducible en comparativas de modelos de EEG.
- Prediccion de patologia neurologica en cohortes clinicas: afinar el codificador sobre registros etiquetados por diagnostico, aprovechando la licencia MIT para integrarlo en pipelines de investigacion sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 0,3 GB, lo que sugiere que cualquiera de las dos variantes cabe con holgura en GPU de consumo, aunque el tamano exacto por checkpoint no se detalla.
- GPU recomendadas: no disponibles en la documentacion proporcionada; por el tamano del repositorio, GPU consumer como RTX 3090/4090 son suficientes, y A100/H100 quedarian sobredimensionadas para inferencia.
- Cabe en GPU de consumo: previsiblemente si, pero el dato no esta confirmado de forma explicita.
- Opciones de despliegue: inferencia con PyTorch a traves de `main.py` del repositorio de codigo; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables, al no ser un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni especificaciones comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa fiable con otros modelos fundacionales de EEG.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CHORD (base/large, v1 y v2) | no disponible | no disponible | MIT | Hugging Face + GitHub |
| Alternativas de modelos fundacionales de EEG | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero los modelos entrenados con registros EEG clinicos pueden heredar sesgos de las cohortes de origen (edad, sexo, tipo de equipo).
- Riesgo de alucinacion no aplicable en el sentido de modelos de lenguaje; si es relevante el sobreajuste a los sujetos o datasets de preentrenamiento.
- No hay informacion sobre idiomas ni sobre el rango de senales o montajes EEG soportados; el resultado del fine-tuning depende criticamente del preprocesado, que debe seguir los scripts del repositorio.
- No se especifican el numero de parametros ni la longitud de contexto de la arquitectura, lo que dificulta estimar costes de inferencia con precision.
- Licencia MIT: permite uso comercial y modificaciones, pero conviene revisar los terminos de los datasets de preentrenamiento originales, no documentados en la model card.
- La version CHORD-v2 modifica el objetivo de preentrenamiento respecto a la v1; los resultados no son intercambiables y el flag `--size` debe coincidir con el checkpoint cargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayjeong/CHORD
- Paper (arXiv): https://arxiv.org/abs/2612.26484
- Codigo, preprocesado y fine-tuning: https://github.com/ku-milab/CHORD
- Detalles de CHORD-v2: https://github.com/ku-milab/CHORD#chord-v2
