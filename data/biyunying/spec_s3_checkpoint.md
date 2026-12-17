# biyunying/spec_s3_checkpoint

## Resumen

Spec-S³ es un modelo fundacional multimodal centrado en espectros para la generación composicional de moléculas, desarrollado por el usuario biyunying. Aprende representaciones moleculares a partir de espectros UV-Vis, IR y Raman y las alinea con cadenas SMILES y estructuras 3D, lo que permite predecir propiedades, inferir estructuras, editar moléculas preservando su respuesta espectral y generar moléculas de forma composicional.

El repositorio publicado en Hugging Face, `biyunying/spec_s3_checkpoint`, contiene un checkpoint de 0,7 GB bajo licencia Apache 2.0. La arquitectura combina un codificador espectral jerárquico con atención bidireccional IR-Raman y fusión entre espectros, un codificador 3D basado en TorchMD-Net (inicializado con pesos de PCQM4Mv2), un codificador de SMILES basado en ChemBERTa (inicializado con pesos de PubChem) y un decodificador generativo autorregresivo condicional para generar SMILES a partir de espectros.

Su relevancia radica en que aborda un problema poco cubierto por los modelos de lenguaje molecular habituales: la generación de moléculas condicionada por espectros experimentales o calculados, lo que tiene aplicaciones directas en química analítica, descubrimiento de fármacos y diseño de materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador espectral jerárquico (Transformer con atención bidireccional IR-Raman), codificador 3D TorchMD-Net, codificador SMILES ChemBERTa y decodificador autorregresivo condicional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada espectral de 601 puntos UV-Vis y 3.501 puntos por espectro IR y Raman) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento

Spec-S³ se compone de cuatro módulos principales. El codificador espectral utiliza encoders Transformer específicos por modalidad con atención bidireccional entre IR y Raman y fusión entre espectros. El codificador 3D emplea TorchMD-Net inicializado con pesos preentrenados en PCQM4Mv2, y el codificador de SMILES usa ChemBERTa inicializado con pesos de PubChem. El decodificador generativo es un Transformer autorregresivo condicional que produce SMILES a partir de espectros.

El entrenamiento se realiza en dos etapas. La etapa I (pretraining nativo de espectros) aprende representaciones espectrales mediante aumento tipo DFT, enmascaramiento consciente de picos y reconstrucción espectral multiescala. La etapa II (alineamiento entre modalidades) alinea las representaciones espectrales, 3D y de SMILES mediante aprendizaje contrastivo, preservando la información espectral y geométrica. Los datos de entrenamiento son USTC-FG26 (238.869 moléculas con espectros multimodales calculados por DFT) y QM9S (133.885 moléculas pequeñas con espectros multimodales, estructuras 3D y etiquetas de propiedades).

## Capacidades

- Predicción de propiedades moleculares a partir de espectros.
- Inferencia de estructura molecular (espectros a SMILES).
- Edición molecular preservando la respuesta espectral.
- Generación composicional de moléculas condicionada por espectros.
- Alineamiento multimodal entre espectros UV-Vis, IR y Raman, SMILES y estructuras 3D.
- Codificación de estructuras 3D mediante TorchMD-Net.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe de lenguaje natural.

## Casos de uso

- Identificación de compuestos desconocidos: dado un conjunto de espectros UV-Vis, IR y Raman, el modelo infiere la estructura SMILES correspondiente mediante el decodificador espectros-a-SMILES, útil en laboratorios de química analítica.
- Diseño de moléculas guiado por espectros objetivo: el modelo genera moléculas composicionales condicionadas por un espectro deseado, aplicable al diseño de materiales con propiedades ópticas o vibracionales específicas.
- Edición molecular con preservación de respuesta: permite modificar una molécula manteniendo su firma espectral, relevante en optimización de fármacos donde ciertas propiedades espectroscópicas deben conservarse.
- Predicción de propiedades moleculares: el codificador espectral combinado con el codificador 3D permite estimar propiedades a partir de espectros y geometría, útil en cribado virtual.
- Análisis de datos espectroscópicos en pipelines de química computacional: el modelo puede integrarse como módulo de representación para tareas downstream sobre datasets propios.
- Verificación cruzada espectro-estructura: validar si una estructura 3D o SMILES propuesta es coherente con los espectros observados mediante el alineamiento contrastivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del checkpoint ocupa 0,7 GB, lo que sugiere que la inferencia es viable en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090) para el tamaño de pesos publicado.
- No se dispone de datos sobre VRAM exacta, GPUs recomendadas, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput.
- Al tratarse de un modelo de dominio químico con entrada espectral de hasta 3.501 puntos por espectro, el coste de memoria depende del tamaño de lote y de la longitud de las secuencias espectrales, datos no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de lenguaje molecular habituales (por ejemplo, basados en SMILES o grafos) no cubren la generación condicionada por espectros multimodales, pero no se aportan datos cuantitativos para una comparativa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos ni sobre riesgo de alucinación en la generación de SMILES.
- El modelo está entrenado con datasets de moléculas pequeñas (USTC-FG26 y QM9S); su generalización a moléculas grandes o fuera de dominio no está documentada.
- No se dispone de información sobre el rendimiento en idiomas naturales, ya que el modelo no es de lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento (USTC-FG26 y QM9S), cuyas licencias deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y la model card no incluye métricas de evaluación ni instrucciones de uso; debe considerarse un checkpoint de investigación sin validación pública.
- No se dispone de información sobre formatos de cuantización ni sobre el pipeline de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/biyunying/spec_s3_checkpoint
- Dataset USTC-FG26: https://huggingface.co/datasets/csllpr/USTC-FG26
- Dataset QM9S: https://doi.org/10.6084/m9.figshare.24235333
