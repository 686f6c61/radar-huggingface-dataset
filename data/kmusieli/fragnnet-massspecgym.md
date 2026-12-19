# kmusieli/FraGNNet-MassSpecGym

## Resumen

FraGNNet-MassSpecGym es un checkpoint de FraGNNet, un modelo de red neuronal de grafos (GNN) orientado a la prediccion de espectros de masas en tandem. Lo publica el usuario kmusieli en Hugging Face y se ha entrenado exclusivamente con el split de entrenamiento del dataset MassSpecGym 1.5, desarrollado por roman-bushuiev. El modelo no es un LLM: es un simulador quimico que predice los picos de fragmentacion en modo positivo [M+H]+ a partir de moleculas neutras representadas como grafos.

Con 1.600.550 parametros, es un modelo muy pequeno y especializado, pensado para integrarse en el pipeline AURIC, donde se usa para simular espectros de masas en tandem en el contexto del trabajo *One Bond Away*. Su relevancia radica en que permite generar espectros sinteticos de forma rapida y reproducible, lo que resulta util para aumentar datasets de espectrometria de masas o para tareas de identificacion estructural de moleculas pequenas.

El repositorio incluye pesos en safetensors, config.json y un fichero SHA256SUMS para verificacion de integridad. No se proporcionan datos sobre licencia del modelo, idiomas ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fragmentation Graph Neural Network (FraGNNet), red neuronal de grafos |
| Parametros totales | 1.600.550 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de grafos, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada: moleculas/SMILES) |
| Licencia | no disponible para el checkpoint; BSD 2-Clause para el software upstream FraGNNet |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

FraGNNet es una red neuronal de grafos disenada para predecir patrones de fragmentacion de moleculas pequenas en espectrometria de masas en tandem. El modelo toma moleculas neutras representadas como grafos de fragmentacion sin informacion estereoquimica (SMILES sin estereo) y predice los picos de fragmentos en modo positivo [M+H]+. El checkpoint se ha entrenado unicamente sobre el split de entrenamiento de MassSpecGym 1.5, un dataset de referencia para espectrometria de masas en tandem.

No se dispone de informacion sobre el numero de tokens o ejemplos de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables en este dominio). El modelo se integra en AURIC mediante un checkpoint en safetensors y un directorio de codigo fuente de una revision fijada de FraGNNet en GitHub.

## Capacidades

- Prediccion de picos de fragmentacion en modo positivo [M+H]+ a partir de moleculas neutras.
- Simulacion de espectros de masas en tandem para colecciones moleculares.
- Procesamiento de moleculas pequenas representadas como grafos de fragmentacion (SMILES sin estereo).
- Integracion con el pipeline AURIC para indexado y prediccion por lotes.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling, capacidades de agentes ni modo thinking.
- No tiene capacidades multilingues (su entrada no es texto natural).

## Casos de uso

- Simulacion de espectros de masas en tandem para aumento de datos: el modelo genera espectros sinteticos [M+H]+ a partir de moleculas neutras, lo que permite ampliar datasets de espectrometria de masas cuando faltan espectros experimentales.
- Integracion en el pipeline AURIC: mediante los comandos `auric index work FraGNNet` y `auric predict work FraGNNet --config config.toml`, el modelo se usa para indexar y predecir espectros sobre colecciones moleculares preparadas y filtradas.
- Investigacion en identificacion estructural de moleculas pequenas: los espectros simulados pueden servir como referencia para entrenar o evaluar modelos de identificacion estructural.
- Reproduccion de experimentos de *One Bond Away*: el checkpoint se uso para simular espectros en ese trabajo, por lo que permite reproducir sus resultados.
- Validacion de metodologias de fragmentacion: al predecir patrones de fragmentacion a partir de grafos neutros, el modelo puede usarse para estudiar la cobertura de fragmentacion y la elegibilidad de precursores.
- Generacion de datos para benchmarking en espectrometria de masas: los espectros sinteticos pueden complementar conjuntos de prueba en tareas de prediccion de espectros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado el tamano del modelo (1.600.550 parametros). En precision completa (fp32) serian aproximadamente 6,4 MB de pesos; en fp16, unos 3,2 MB. No se dispone de datos oficiales de VRAM.
- GPU recomendadas: no se especifican. Por el tamano del modelo, es viable en cualquier GPU consumer e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: el modelo se ejecuta dentro del entorno de FraGNNet/AURIC, no mediante servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama (no aplicables a un modelo de grafos).
- Latencia y throughput estimados: no disponibles. La model card advierte de que distintos hardware o tamanos de batch pueden producir diferencias numericas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. FraGNNet es un modelo especializado de grafos para espectrometria de masas, una categoria distinta de los LLM y de los modelos de vision, por lo que no hay alternativas directamente comparables en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FraGNNet-MassSpecGym | 1.600.550 | no aplica | no disponible | no disponible (checkpoint); BSD 2-Clause (software upstream) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia del checkpoint no esta especificada; solo se indica que la licencia BSD 2-Clause aplica al software upstream FraGNNet. Antes de un uso comercial del checkpoint conviene aclarar la licencia con el autor.
- El modelo solo predice fragmentos en modo positivo [M+H]+; no cubre modos de ionizacion negativa ni otros aductos.
- Usa SMILES sin informacion estereoquimica y grafos de fragmentacion neutros, por lo que no modela estereoisomeria.
- Los fallos de fragmentacion y la elegibilidad de precursores limitan la cobertura de las predicciones.
- Distintos hardware o tamanos de batch pueden producir diferencias numericas en la salida.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible.
- Riesgo de sesgo y de alucinacion: no aplica en el sentido habitual de un LLM, pero las predicciones pueden ser inexactas para moleculas fuera de la distribucion de MassSpecGym.
- El modelo depende de una revision fijada de FraGNNet y de un entorno de ejecucion especifico (AURIC), lo que limita su portabilidad.
- No dispone de datos de idiomas ni de pipeline de Hugging Face; no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/kmusieli/FraGNNet-MassSpecGym
- Dataset MassSpecGym 1.5: https://huggingface.co/datasets/roman-bushuiev/MassSpecGym/tree/29f9ee1934d952a788cc09300a74940dd1a54ea1/data
- Dataset AURIC: https://huggingface.co/datasets/kmusieli/AURIC
- Revision fijada de FraGNNet en GitHub: https://github.com/FraGNNet/fragnnet/tree/1ebbe0fadc93483c2ae2e10f26e699e98e5eccfb
- Licencia BSD 2-Clause del software upstream: FraGNNet-LICENSE (incluida en el repositorio)
