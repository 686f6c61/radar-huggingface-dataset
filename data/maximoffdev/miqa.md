# maximoffdev/MIQA

## Resumen

MIQA (machine-learned Interacting Quantum Atoms) es un conjunto de cuatro modelos de grafos neuronales desarrollados por maximoffdev que predicen la descomposicion energetica IQA (Interacting Quantum Atoms) de moleculas y proteinas. Para cada estructura devuelve cargas atomicas QTAIM y dipolos atomicos, la energia intraatomica de cada atomo y sus componentes, y la energia de interaccion por pares de atomos dentro de un corte de 6 A, separada en su parte clasica (V_cl) y de intercambio-correlacion (V_ee^X).

Los modelos emplean el backbone eSCN-MD de UMA (fairchem v2) con cabezas de salida especificas para IQA y se entrenaron desde cero sobre etiquetas DFT-IQA calculadas a nivel M06-2X/jun-cc-pVDZ con Gaussian 16 y AIMAll. El conjunto de entrenamiento contiene 131.265 estructuras (118.699 de entrenamiento, 866 de validacion y 11.700 de test).

Su relevancia radica en que aproxima un analisis cuantico de alta fidelidad a coste de inferencia de red neuronal, lo que permite aplicar descomposiciones IQA a moleculas y proteinas a escala mucho mayor que la DFT convencional. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network; backbone eSCN-MD de UMA con cabezas de salida IQA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; corte de grafo de 6 A para terminos de pares |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de quimica computacional) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`inference_ckpt.pt`), libreria `fairchem` |

## Arquitectura y entrenamiento

MIQA se compone de cuatro modelos independientes: dos modelos de carga (uno condicionado a la carga total para moleculas pequenas y otro no condicionado para peptidos y proteinas), un modelo de subtérminos que predice las componentes intraatomicas y por pares de la energia IQA, y un modelo de dipolos atomicos. Los modelos de subtérminos y dipolos reciben como entrada las cargas predichas, de modo que toda inferencia ejecuta primero un modelo de carga. El backbone es el eSCN-MD de UMA, una red de grafos con atencion triangular y actualizaciones de nodos y aristas, adaptada con cabezas de salida para cada magnitud IQA.

Las etiquetas de entrenamiento son DFT-IQA a nivel M06-2X/jun-cc-pVDZ, calculadas con Gaussian 16 y AIMAll. El conjunto de datos MIQA (publicado en Hugging Face como `maximoffdev/MIQA`) contiene 131.130 estructuras: 118.575 de entrenamiento, 866 de validacion y 11.689 de test, aunque el entrenamiento uso 118.699 y 11.700 respectivamente (135 estructuras de seis conjuntos BEGDB no se incluyeron en el dataset publicado). Los modelos se entrenaron desde cero, sin inicializacion desde pesos preentrenados de UMA.

## Capacidades

- Prediccion de cargas atomicas QTAIM q(A) en unidades de electron.
- Prediccion de dipolos atomicos.
- Prediccion de la energia intraatomica de cada atomo y sus componentes.
- Prediccion de la energia de interaccion E_inter por pares de atomos dentro de un corte de 6 A, descompuesta en V_cl y V_ee^X.
- Inferencia desde Python (API `MIQAPipeline`) y desde linea de comandos con ficheros `.xyz` o `.pdb`.
- Seleccion de modelo de carga segun el sistema: condicionado para moleculas pequenas con carga total conocida, no condicionado para peptidos y proteinas.
- Version en navegador disponible a traves de IQA Viewer.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis de interacciones no covalentes en diseno de farmacos: el modelo descompone la energia de interaccion entre pares de atomos (V_cl y V_ee^X) en moleculas pequenas, lo que permite identificar contactos dominantes en sitios de union sin ejecutar DFT-IQA para cada candidato.
- Estudio de peptidos y proteinas: el modelo de carga no condicionado procesa estructuras de mayor tamano y devuelve cargas QTAIM y terminos por pares, util para analizar redes de interaccion en biomoleculas.
- Cribado de bibliotecas quimicas: al sustituir el calculo AIMAll/Gaussian 16 por inferencia de red neuronal, se pueden evaluar miles de estructuras en tiempos muy inferiores a los de la DFT, manteniendo la descomposicion IQA completa.
- Analisis de aromaticidad y enlaces: las componentes intraatomicas y por pares permiten estudiar la naturaleza de enlaces C-N, C-O, etc. en moleculas organicas con los elementos soportados (H, C, N, O, F, P, S, Cl).
- Validacion de geometrias generadas por modelos de potencial: los modelos no optimizan geometrias, pero pueden evaluar estructuras producidas por UMA-s-1p1 o por estructuras cristalinas para obtener su descomposicion IQA.
- Docencia e investigacion en quimica cuantica: la version en navegador (IQA Viewer) permite inspeccionar cargas y terminos de interaccion sin instalar el stack de fairchem.
- Integracion en pipelines de quimica computacional: la API de Python y la CLI con entrada `.xyz`/`.pdb` facilitan incorporar la prediccion a flujos automatizados de analisis estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (Hoffmann, M. et al., 2026) para la precision en el split de test y en los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio completo ocupa 0,3 GB, por lo que los checkpoints individuales son ligeros.
- GPU recomendadas: no disponible; la API `MIQAPipeline` acepta `device="cpu"`, lo que indica que la inferencia es viable en CPU para estructuras individuales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,3 GB), aunque no se especifican requisitos concretos.
- Opciones de despliegue: libreria `fairchem` (fork de fairchem v2), API Python `MIQAPipeline` y script `inference/miqa_predict.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de descomposicion IQA con redes de grafos). Como referencia de la familia base, el backbone eSCN-MD de UMA (fairchem v2) es el modelo del que derivan estos pesos, pero no se ofrecen datos comparativos de rendimiento.

## Limitaciones y advertencias

- Elementos soportados: solo H, C, N, O, F, P, S y Cl. Las estructuras con otros elementos quedan fuera de alcance.
- Corte de pares: los terminos por pares solo se predicen dentro del corte de grafo de 6 A.
- Geometrias: los modelos no optimizan geometrias; en el paper las geometrias provienen de UMA-s-1p1 o de estructuras cristalinas.
- Precision: no se publican metricas en la model card; debe consultarse el paper para evaluar el error en test y benchmarks.
- Modelo de carga: es obligatorio ejecutar primero un modelo de carga; los modelos de subtérminos y dipolos dependen de las cargas predichas, por lo que errores en la carga se propagan.
- Seleccion de modelo: usar el modelo condicionado para moleculas pequenas con carga total conocida y el no condicionado para peptidos y proteinas; una eleccion incorrecta puede degradar la prediccion.
- Licencia MIT: permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (etiquetas DFT-IQA de Gaussian 16 y AIMAll).
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento simbolico ni capacidades conversacionales.
- Dataset publicado: faltan 135 estructuras de seis conjuntos BEGDB que si se usaron en entrenamiento y test, lo que puede afectar a la reproducibilidad exacta de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximoffdev/MIQA
- Dataset MIQA: https://huggingface.co/datasets/maximoffdev/MIQA
- Codigo (fork de fairchem v2): https://github.com/maximoffdev/MIQA
- IQA Viewer (version en navegador): https://iqa-viewer-lemon.vercel.app/
- Paper (preprint): https://doi.org/10.64898/2026.03.03.709242
- DOI del modelo: doi:10.57967/hf/12434
