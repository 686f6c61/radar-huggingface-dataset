# BowenD-UCB/CHGNet-PES-MatPES-PBE-1M-2026.9

## Resumen

CHGNet-PES-MatPES-PBE-1M-2026.9 es un potencial interatómico de aprendizaje automático (MLIP) de tipo universal, construido sobre la arquitectura CHGNet y entrenado desde cero para el backend PyTorch Geometric de la librería MatGL. Lo desarrolla BowenD-UCB y está pensado para predecir energías, fuerzas, tensiones y momentos magnéticos de estructuras cristalinas con una fidelidad cercana a la del funcional PBE de la teoría del funcional de la densidad, pero a una fracción del coste computacional.

El modelo es deliberadamente compacto: 1.083.842 parámetros (~1M), dimensión de embedding 128, cuatro bloques de interacción y un único tamaño oculto de convolución de 64. Emplea un cutoff radial de 6,0 Å y un cutoff de tres cuerpos de 3,0 Å, con cálculo de tres cuerpos continuo mediante autograd. Se entrena sobre MatPES PBE 2025.2, un conjunto de superficies de energía potencial derivado de Materials Project con 391.374 estructuras de entrenamiento.

Su relevancia actual reside en dos factores. Por un lado, incorpora la corrección de invariancia periódica del line-graph de supercelda (PR #839), que garantiza que las predicciones no cambien según la representación de la celda o sus autoimágenes. Por otro, demuestra que un MLIP de un millón de parámetros puede alcanzar errores de fuerza en torno a 110 meV/Å en test, lo que lo hace viable para cribado de materiales y relajaciones estructurales a gran escala en CPU y GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CHGNet (red neuronal de grafos con convoluciones de tres cuerpos), backend PyTorch Geometric |
| Parametros totales | 1.083.842 (~1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de estructura atomica, no de texto); cutoff radial 6,0 A, cutoff tres cuerpos 3,0 A |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de materiales, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,0 GB; se carga via `matgl.load_model` desde el Hub) |

## Arquitectura y entrenamiento

CHGNet es una red neuronal de grafos que representa cada estructura cristalina como un grafo atomico con aristas radiales y angulares. En esta configuracion concreta, el modelo usa una dimension de embedding de 128, cuatro bloques de interaccion y una unica capa convolucional oculta de 64 dimensiones. El calculo de tres cuerpos se realiza de forma continua mediante diferenciacion automatica (autograd), lo que evita discretizaciones y permite gradientes suaves respecto a las posiciones atomicas. El cutoff radial de 6,0 A define el vecindario de cada atomo, mientras que el cutoff de tres cuerpos de 3,0 A limita el coste del termino angular.

El entrenamiento parte de cero (no es un fine-tuning) sobre MatPES PBE 2025.2, el conjunto de superficies de energia potencial publicado por Materials Project y descrito en el paper arXiv:2503.04070. Los splits oficiales son 391.374 estructuras de entrenamiento, 21.743 de validacion y 21.660 de test. La funcion de perdida supervisa energia, fuerzas, tensiones y momentos magneticos, ya que las metricas reportadas incluyen las cuatro magnitudes. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de potencial interatomico.

La innovacion tecnica destacada de esta release es la correccion de invariancia periodica del line-graph de supercelda (PR #839). En la practica, esto asegura que la energia y las fuerzas predichas para una misma estructura fisica sean identicas independientemente de si se representa como celda primitiva, celda convencional o supercelda, y de como se construyan las autoimagenes periodicas. Esta propiedad es critica para simulaciones de dinamica molecular y relajaciones estructurales, donde artefactos de borde pueden propagarse.

## Capacidades

- Prediccion de energia potencial de estructuras cristalinas con error de validacion de 25,60 meV/atom y de test de 26,72 meV/atom.
- Prediccion de fuerzas atomicas con MAE de 111,00 meV/Å en validacion y 110,53 meV/Å en test.
- Prediccion de tensor de tensiones con MAE de 0,6060 GPa en validacion y 0,6010 GPa en test.
- Prediccion de momentos magneticos por atomo con MAE de 0,0840 μ_B en validacion y 0,0877 μ_B en test.
- Invariancia estricta frente a representaciones de supercelda y autoimagenes periodicas gracias a la correccion #839.
- Integracion con pymatgen para construir estructuras y con ASE mediante `PESCalculator` para calculos de energia y fuerzas.
- Capacidad de actuar como potencial universal para relajacion estructural, calculo de ecuaciones de estado y dinamica molecular.
- Soporte de calculo de tres cuerpos continuo mediante autograd, sin discretizacion angular.
- No dispone de tool calling, function calling, capacidades de agente ni procesamiento de lenguaje natural: es un modelo numerico de fisica de materiales.

## Casos de uso

- Cribado de materiales a gran escala: dado un catalogo de miles de estructuras candidatas, el modelo calcula energia y fuerzas en milisegundos por estructura, permitiendo descartar fases inestables antes de recurrir a DFT. Su error de 26,72 meV/atom en test es suficiente para ranking grueso.
- Relajacion estructural previa a DFT: se usa como preoptimizador de geometrias con `PESCalculator` de ASE; las estructuras relajadas con CHGNet sirven como punto de partida para calculos PBE mas caros, reduciendo el numero de pasos de optimizacion DFT.
- Dinamica molecular de baja escala: con 1M de parametros y cutoff de 6,0 A, permite simulaciones de decenas de picosegundos en sistemas de cientos a miles de atomos en una sola GPU, algo inviable con AIMD.
- Calculo de ecuaciones de estado y propiedades elasticas: las tensiones predichas con MAE de 0,60 GPa permiten estimar modulos volumetricos y constantes elasticas de forma aproximada para familias de materiales.
- Estimacion de momentos magneticos: la prediccion de magmom con MAE de 0,0877 μ_B permite clasificar materiales magneticos y ordenar candidatos antes de calculos de espin polarizado.
- Generacion de datos de entrenamiento sinteticos: el modelo puede etiquetar grandes volumentes de configuraciones (energia, fuerza, tension) para entrenar modelos mas pequenos o destilados, o para aumentar datasets existentes.
- Validacion de pipelines de MLIP: al ser un modelo compacto y con invariancia periodica corregida, es util como caso de prueba en CI para verificar que un pipeline de MatGL produce resultados consistentes entre representaciones de celda.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre MatPES 2025.2 (funcional PBE):

| Split | Estructuras | Energy MAE (meV/atom) | Force MAE (meV/Å) | Stress MAE (GPa) | Magmom MAE (μ_B) |
|---|---:|---:|---:|---:|---:|
| Train | 391.374 | 22,58 | 86,75 | 0,4852 | 0,0805 |
| Validation | 21.743 | 25,60 | 111,00 | 0,6060 | 0,0840 |
| Test | 21.660 | 26,72 | 110,53 | 0,6010 | 0,0877 |

No se han publicado en la informacion disponible comparaciones con otros MLIP (MACE, CHGNet original, M3GNet, Orb, SevenNet) ni resultados en benchmarks externos como el Materials Project test set completo o el benchmark de Matbench.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en si (1,08M de parametros en float32 ocupan ~4,3 MB); el consumo real lo domina el grafo atomico y el tamano del sistema simulado, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para sistemas de miles de atomos; RTX 3060/4060, RTX 4090, A100 y H100 son validas. Para sistemas muy grandes (decenas de miles de atomos) conviene A100/H100 por memoria y ancho de banda.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con 8 GB o mas, e incluso en CPU para estructuras pequenas y medianas.
- Opciones de despliegue: libreria MatGL con backend PyG (`matgl.set_backend("PyG")` y `matgl.load_model`), integracion con ASE mediante `matgl.ext.ase.PESCalculator`. No se documentan opciones de despliegue via vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y los cutoffs, se espera un coste dominado por la construccion del grafo de vecinos y el numero de atomos, no por el forward pass.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos con otros potenciales interatomicos universales. Como referencia cualitativa de categoria, los candidatos habituales serian CHGNet original (MatGL/Materialyze), M3GNet, MACE-MP-0 y Orb, pero no se han publicado en esta ficha sus metricas sobre MatPES 2025.2 ni una comparacion directa, por lo que la comparativa cuantitativa se marca como no disponible.

| Modelo | Parametros | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| CHGNet-PES-MatPES-PBE-1M-2026.9 | ~1,08M | MatPES PBE 2025.2 | no disponible | Hugging Face (MatGL) |
| CHGNet original | no disponible | MPtrj | no disponible | MatGL / GitHub |
| M3GNet | no disponible | MPF | no disponible | MatGL / GitHub |
| MACE-MP-0 | no disponible | Materials Project | no disponible | GitHub / HF |

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente sobre MatPES PBE 2025.2, el modelo hereda la cobertura quimica y estructural de ese dataset; es probable un rendimiento degradado en composiciones o fases poco representadas (p. ej. sistemas moleculares, superficies con adsorbatos exoticos o materiales fuera del dominio de Materials Project).
- Riesgo de extrapolacion: como todo MLIP, puede producir energias y fuerzas fisicamente implausibles en configuraciones muy alejadas de la distribucion de entrenamiento; no debe usarse sin validacion DFT en sistemas nuevos.
- Error de fuerzas: un MAE de ~110 meV/Å en test es adecuado para cribado y preoptimizacion, pero puede ser insuficiente para frecuencias vibracionales de alta precision o barreras de reaccion finas.
- Limitaciones de contexto: no aplica ventana de contexto linguistica; la limitacion practica es el cutoff de 6,0 A, que puede ser corto para interacciones de largo alcance (van der Waals, electrostaticas) no capturadas explicitamente.
- Licencia: no disponible en la informacion proporcionada; antes de uso comercial es imprescindible verificar los terminos en el repositorio de Hugging Face.
- Formato de pesos y cuantizacion: no documentados; la carga se realiza a traves de la API de MatGL, lo que limita el control sobre precision numerica y despliegue fuera de ese ecosistema.
- Dependencia de backend: requiere PyTorch Geometric y la version de MatGL que incluya la correccion #839; versiones anteriores pueden reproducir la no invariancia de supercelda.
- Madurez: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BowenD-UCB/CHGNet-PES-MatPES-PBE-1M-2026.9
- Paper MatPES (arXiv:2503.04070): https://doi.org/10.48550/arXiv.2503.04070
- Dataset MatPES: https://huggingface.co/datasets/materialyze/matpes
- Repositorio MatGL: https://github.com/materialyzeai/matgl
