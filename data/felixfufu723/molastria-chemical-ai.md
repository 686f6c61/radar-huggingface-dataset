# felixfufu723/MolAstria-Chemical-AI

## Resumen

MolAstria Chemical AI 1.4 es un sistema de predicción de propiedades moleculares centrado en la solubilidad acuosa a partir de una cadena SMILES, desarrollado por FelixJiashengFu (usuario felixfufu723). No es un transformer generativo, sino un ensamblaje de modelos de regresión tabular (redes en PyTorch y modelos CatBoost) alimentados con descriptores químicos calculados con RDKit. El objetivo es estimar log₁₀(mol/L) de solubilidad en agua, con seis vistas convencionales (solubilidad acuosa general, agua, literatura con condiciones no especificadas, tampón casi neutro, S₀ intrínseca y solubilidad cinética), además de dos modos adicionales: probabilidad de superar un cribado a 10 mg/L en pH 7.4 y tendencias de temperatura en agua entre 10 y 60 °C.

La versión 1.4 amplía el conjunto a 55.368 estructuras conectadas ajustadas (35.355 añadidas respecto a 1.3) e incluye una distribución lista para Windows x64 con entorno de CPU embebido. Su relevancia práctica radica en que permite hacer cribados de solubilidad de forma local y offline sobre moléculas orgánicas neutras pequeñas, con estimaciones calibradas y vecinos experimentales de referencia. El repositorio ocupa 0,7 GB e incluye 72 artefactos principales más 19 archivos adicionales, entre código de inferencia y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de modelos tabulares: redes neuronales en PyTorch (seis redes en continuacion y seis redes especificas de ensayo para el modo de cribado) y modelos gradient boosting CatBoost sobre descriptores RDKit |
| Parametros totales | No disponible (no se publica un recuento de parametros; el modelo no es un transformer con tamano definido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (cada inferencia procesa una molecula descrita por un SMILES; no gestiona secuencias) |
| Tipos de cuantizacion | No disponible (se ejecuta en PyTorch en CPU, sin cuantizacion publicada) |
| Idiomas soportados | zh, en (documentacion e interfaz; las entradas son SMILES) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch y modelos CatBoost empaquetados en el snapshot de Hugging Face (v1.4.0). No se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

MolAstria combina dos familias de modelos supervisados. Por un lado, redes neuronales implementadas en PyTorch que reciben representaciones tabulares derivadas de RDKit y producen estimaciones de logS para cada vista de solubilidad. Por otro, modelos CatBoost sobre descriptores tabulares. Para el modo de cribado a pH 7.4 colaboran seis redes de continuacion, seis redes entrenadas solo con datos de ensayo y un ajuste sobre logits centrales. El conjunto de datos de entrenamiento asciende a 55.368 estructuras conectadas en la versión 1.4, de las que 35.355 son nuevas respecto a la 1.3; se apoya en mediciones experimentales y referencias etiquetadas con procedencia trazada.

La calibración juega un papel importante. Los intervalos nominales del 90 % para Q se validan con una cobertura de 92,5 % en el protocolo original y del 86,1 % en un conjunto externo de NCATS. El modo de cribado corresponde a condiciones concretas (AID 1996, PBS a pH 7.4 con 2 % DMSO) y solo se admite para moléculas orgánicas neutras que contengan nitrógeno. El modo de temperatura estima cambios desde 25 °C usando como referencia una o dos mediciones experimentales de la misma serie de agua, con una pendiente poblacional compartida cuando solo hay una observación y una secante en kelvin recíproco cuando hay dos separadas al menos 10 °C. No se menciona RLHF ni DPO.

## Capacidades

- Prediccion de solubilidad acuosa (logS) para seis vistas convencionales: general acuosa, agua, literatura con condiciones no especificadas, tampon casi neutro, S0 intrinseca y solubilidad cinetica. Cada vista devuelve log10(mol/L), mol/L, mg/L, un intervalo nominal del 90 % y vecinos coincidentes por medicion.
- Modo de cribado a pH 7.4 que estima la probabilidad de superar 10 mg/L en el ensayo AID 1996 (PBS, 2 % DMSO).
- Estimacion de tendencias de temperatura en agua entre 10 y 60 °C, con o sin referencias experimentales.
- Soporte para ejecucion offline en CPU tras la descarga, tanto en Python (API Predictor) como en CLI (python -m molsol.cli).
- Interfaz de escritorio para Windows x64, con entorno de CPU embebido, ejecutable sin instalacion.
- Entrada exclusivamente en SMILES y salida numerica: no es un modelo conversacional, no genera texto ni tiene modo de tool calling ni razonamiento multi-paso.

## Casos de uso

- Filtrado preliminar en descubrimiento temprano de farmacos: aplicar el modo de cribado a pH 7.4 sobre librerias de moleculas neutras con nitrogeno para priorizar candidatos con solubilidad probable por encima de 10 mg/L antes de ensayos experimentales. El AUROC de 0,925 en AID 1996 respalda su uso como filtro de primera etapa.
- Chequeo de solubilidad durante la optimizacion de compuestos lider: obtener las seis vistas (acuosa general, agua, tampon casi neutro, S0, cinetica) para un SMILES concreto y comprobar si la solubilidad empeora tras un cambio estructural.
- Informes farmacocineticos internos: estimar mg/L y mol/L con intervalo del 90 % para incluir en fichas de compuestos internas, con vecinos experimentales como referencia trazable.
- Sensibilidad a temperatura en formulaciones acuosas: usar el modo de temperatura para explorar el cambio de logS entre 10 y 60 °C cuando existen una o dos mediciones de referencia de la misma serie de agua.
- Validacion interna de modelos QSAR propios: emplear MolAstria como linea base tabular (CatBoost + redes PyTorch sobre descriptores RDKit) y comparar el MAE obtenido contra una linea base publicada (0,696 en el panel retrospectivo de literatura reciente).
- Despliegue en entornos sin GPU ni conexion a internet: ejecutar la version Windows x64 o la CLI en un equipo de investigacion para evaluaciones confidenciales, ya que la inferencia funciona offline en CPU.
- Investigacion academica en quimica computacional: uso como herramienta auxiliar en articulos y cursos sobre solubilidad acuosa, siempre que se cite la procedencia y se respeten las limitaciones de dominio (moleculas neutras de 3 a 70 atomos pesados).

## Benchmarks y rendimiento

Datos de benchmark publicados en la model card (comparados con linea base 1.3 en los modos de cribado y de temperatura):

| Comparacion en held-out | Tamano | Linea base | 1.4 |
|---|---:|---:|---:|
| AID 1996, AUROC a 10 mg/L | 4.368 | 0,838 | 0,925 |
| NCATS, AUROC a 10 mg/L | 2.239 con puntuacion | 0,856 | 0,886 |
| AID 1996, MAE de respuesta acotada | 4.368 | 0,351 | 0,224 |
| Agua, una referencia medida, MAE de cambio | 435 moleculas | 0,255 | 0,100 |
| Agua, dos referencias medidas, MAE de cambio | 435 moleculas | 0,087 | 0,028 |

Resultados menos favorables a tener en cuenta:

- LogS convencional (panel retrospectivo de literatura reciente): MAE automatico de 0,696 frente a 0,694 en 1.3.
- Opcion literatura experimental solo: MAE de 0,840 frente a 0,789 de la estimacion automatica antigua sobre 356 registros.
- Intervalos de temperatura: calibrados con 14 moleculas; sin observacion de referencia el MAE absoluto es 0,926 logS con anchura media de intervalo de 9,67.
- Cobertura empirica del intervalo nominal 90 % para Q: 92,5 % en el protocolo original y 86,1 % en NCATS externo.
- Bootstrap emparejado por esqueleto: ganancia de AUROC de +0,073 a +0,103 en AID 1996 y de +0,016 a +0,046 en NCATS. Los controles de reinicializacion emparejada no demostraron que la ganancia venga solo de los warm starts.

## Requisitos de hardware

- VRAM estimada: no disponible, pero el sistema esta pensado para ejecucion en CPU. El paquete de inferencia PyTorch mas CatBoost y descriptores RDKit cabe en el ordenador de sobremesa; el snapshot de Hugging Face ocupa 0,7 GB.
- GPU recomendadas: ninguna obligatoria. No se publican requisitos ni aceleraciones especificas para GPU (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: irrelevante; se puede ejecutar en CPU sin problemas. La distribucion Windows x64 incluye un entorno de CPU embebido.
- Opciones de despliegue: Python 3.12 con PyTorch compatible, CLI del paquete molsol (python -m molsol.cli), API Python (Predictor.latest), snapshot fijado a la revision v1.4.0 en Hugging Face, y aplicacion de escritorio Windows x64 sin instalacion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La inferencia es por molecula y se ejecuta en CPU.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otras herramientas de prediccion de solubilidad (por ejemplo, modelos QSAR publicos como AqSolDB, ESOL o DeepSol), solo con su propia version 1.3.

## Limitaciones y advertencias

- Dominio restringido: solo moleculas organicas neutras de 3 a 70 atomos pesados. El modo de cribado a pH 7.4 exige ademas carga neta cero y al menos un nitrogeno en la molecula.
- La ionizacion, la forma cristalina, los metodos de ensayo y la muy baja solubilidad afectan significativamente la precision.
- El modo de cribado acota la lectura al rango 3-140 µmol/L (como logaritmo decimal de Q). Los objetivos fuera de rango en 1, 10 y 30 mg/L quedan en blanco. No es un sustituto de la solubilidad de equilibrio.
- El rendimiento de logS convencional es mixto: el MAE modelado (0,696 o 0,840 segun la vista) es peor que el de la version 1.3 en algunos paneles, por lo que conviene contrastar con medidas experimentales antes de decisiones criticas.
- Los intervalos de temperatura se calibraron con solo 14 moleculas y asumen referencias experimentales precisas; sin observacion, la incertidumbre es alta (MAE 0,926 logS).
- Un solo resultado de referencia en agua obliga a usar una pendiente poblacional compartida; con dos observaciones separadas al menos 10 °C se usa una secante en kelvin reciproco.
- La licencia no esta indicada; debe revisarse el archivo ATTRIBUTION.md del repositorio junto con los terminos de los componentes upstream antes de uso comercial.
- Los archivos de ensayo originales, los registros privados de calibracion y los resultados por molecula no se publican.
- Es un modelo tabular, no un LLM: no tiene capacidad de dialogar, razonar en lenguaje natural, ejecutar tool calling ni comprender instrucciones en texto.
- Sesgos y alucinacion: sin datos publicados sobre sesgos quimicos especificos; en el terreno tabular, el equivalente al riesgo de alucinacion es predijo una solubilidad fuera del dominio de validez con intervalos mas estrechos de lo razonable.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI
- Snapshot v1.4.0: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/tree/v1.4.0/v14
- Version anterior 1.3: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/tree/v1.3.0
- Repositorio GitHub y release v1.4.0: https://github.com/FelixJiashengFu/MolAstria-Chemical-AI/releases/tag/v1.4.0
- Estudio de entrenamiento v1.4: https://github.com/FelixJiashengFu/MolAstria-Chemical-AI/tree/v1.4.0/research/v14
- Distribucion Windows x64: https://github.com/FelixJiashengFu/MolAstria-Chemical-AI/releases/download/v1.4.0/MolAstria-Chemical-AI-1.4.0-Windows-x64.zip
- Informe de validacion: https://github.com/FelixJiashengFu/MolAstria-Chemical-AI/releases/download/v1.4.0/MolAstria-Chemical-AI-1.4.0-validation.zh-CN.html
- Guia en chino (README.zh-CN.md) y guia en ingles (README.en.md) en el propio repositorio
- Metodos: docs/METHODS-1.4.zh-CN.md dentro del repositorio
- Calibracion: results/v14/thresholds.csv; estimaciones convencionales: results/v14/traditional.csv; temperatura: results/v14/temperature.csv
- Ensayo AID 1996 en PubChem: https://pubchem.ncbi.nlm.nih.gov/bioassay/1996
- Ensayo de validacion NCATS en PubChem: https://pubchem.ncbi.nlm.nih.gov/bioassay/1645848
