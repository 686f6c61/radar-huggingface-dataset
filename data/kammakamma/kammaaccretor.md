# kammakamma/KammaAccretor

## Resumen

KammaAccretor (`KAMMA-XRY-01`) es un modelo de clasificacion tabular desarrollado por kammakamma que determina que tipo de fuente alimenta una fuente de rayos X duros: agujero negro, estrella de neutrones, enana blanca o cumulo de galaxias. Se entrena sobre 1.359 fuentes identificadas del sondeo Swift-BAT de 105 meses, cruzadas con los catalogos WISE, radio, ROSAT y Fermi.

Tecnicamente es un ensamblado promedio de varios conjuntos de arboles con gradient boosting, entrenados de forma diversa, incluyendo copias con entradas ausentes y ruidosas para mejorar la robustez. No es una red neuronal ni un modelo de lenguaje: es un clasificador tabular ligero que necesita NumPy y `huggingface_hub`, y se ejecuta en CPU sin ficheros pickle.

Su relevancia es de nicho pero concreta: automatiza la identificacion de la naturaleza de fuentes de rayos X duros en catalogos astronomicos, alcanzando un AUC medio entre clases de 0,954 en la version publicada, con un 54 % de fuentes detectadas a un 1 % de falsas alarmas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de arboles con gradient boosting (media de varios ensembles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (documentacion); entradas numericas y categorias tabulares |
| Licencia | CC BY 4.0 (pesos y textos); MIT (codigo) |
| Formato de pesos | no disponible (distribuido via `snapshot_download`; legible sin pickle) |

## Arquitectura y entrenamiento

El modelo es un ensamblado promedio de varios conjuntos de arboles con gradient boosting, cada uno entrenado con configuraciones distintas. Adicionalmente se entrena sobre copias de los datos con entradas ausentes y con ruido, lo que explica la mejora de robustez frente al modelo simple (AUC de 0,927 frente a 0,884 cuando faltan o se degradan entradas).

Los datos de entrenamiento son 1.359 fuentes identificadas del Swift-BAT 105-month survey, cruzadas con AllWISE, NVSS y SUMSS, 2RXS y Fermi LAT 4FGL-DR4. Las metricas publicadas provienen de validacion cruzada con todos los pasos de entrenamiento dentro de cada fold; la version publicada se reentrena despues con todos los objetos. No se documenta uso de RLHF ni DPO, al tratarse de un problema de clasificacion supervisada.

## Capacidades

- Clasificacion de fuentes de rayos X duros en cuatro clases: agujero negro, estrella de neutrones, enana blanca y cumulo de galaxias.
- Entrada tabular con variables de flujo BAT, relacion senal-ruido, indice de fotones con limites, chi-cuadrado, coordenadas galacticas y magnitudes WISE con `ext_flg`.
- Entradas opcionales: `radio_mjy` a 1,4 GHz dentro de 30 arcsec, `rosat_likelihood` (2RXS) dentro de 60 arcsec y `gamma_energy_flux` (Fermi) dentro de 0,15 grados.
- Prediccion probabilistica por clase via `m.predict([...])`.
- Robustez documentada ante entradas parcialmente ausentes o con mayor ruido.
- No soporta tool calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Clasificacion automatica de fuentes en catalogos Swift-BAT: aplicar el modelo sobre las variables tabulares de cada fuente para separar agujeros negros de estrellas de neutrones, enanas blancas y cumulos sin revision manual caso por caso.
- Triaje en estudios de rayos X duros: priorizar fuentes con mayor probabilidad de ser agujeros negros para seguimiento con telescopios opticos o de rayos X.
- Integracion en pipelines astronomicos de Python: el modelo se carga con `snapshot_download` y `from kamma_models import load`, y se ejecuta en CPU, por lo que encaja en scripts de reduccion y catalogacion existentes.
- Analisis de jets apuntando hacia nosotros: la documentacion reporta un 66 % de deteccion a un 1 % de falsas alarmas en esta poblacion, util para filtrar blazares.
- Validacion cruzada de clasificaciones existentes: usar las probabilidades del modelo como segunda opinion frente a etiquetas de catalogos ya publicados.
- Experimentos de robustez de datos: como el ensamblado tolera entradas faltantes o ruidosas, sirve para procesar fuentes con cobertura incompleta en radio, ROSAT o Fermi.

## Benchmarks y rendimiento

| Metrica | Version publicada | Version simple |
|---|---|---|
| Exactitud media entre clases (CV) | 73 % | no disponible |
| Exactitud global (CV) | 77 % | no disponible |
| AUC medio entre clases | 0,954 | 0,949 |
| Fuentes detectadas a 1 % de falsas alarmas | 54 % | 50 % |
| AUC con entradas ausentes o ruidosas | 0,927 | 0,884 |
| Jets apuntando hacia nosotros a 1 % de falsas alarmas | no disponible | 66 % |
| Exactitud en cumulos de galaxias (n=26) | 65 % | no disponible |
| Exactitud en pulsares (n=32) | 56 % | no disponible |

## Requisitos de hardware

- Inferencia en CPU: la documentacion indica explicitamente que se ejecuta en CPU.
- VRAM estimada: no disponible (no requiere GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: si, dado que no usa aceleracion por GPU.
- Dependencias: NumPy y `huggingface_hub`.
- Opciones de despliegue: carga directa con `snapshot_download` y `kamma_models.load`; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion disponible. Se trata de un clasificador tabular especifico para identificacion de fuentes de rayos X duros y no se proporcionan alternativas de la misma categoria.

## Limitaciones y advertencias

- Clases minoritarias: solo 26 cumulos de galaxias y 32 pulsares en entrenamiento; la exactitud en esas clases es del 65 % y 56 % respectivamente.
- Dependencia de la posicion galactica: la posicion en la Galaxia es una variable de entrada, por lo que fuentes en zonas poco habituales producen respuestas erroneas.
- Degradacion de rendimiento con entradas ausentes o ruidosas: el AUC baja de 0,954 a 0,927.
- Tasa de deteccion moderada a umbral estricto: solo el 54 % de las fuentes se detectan a un 1 % de falsas alarmas.
- Idioma: documentacion y catalogo en ingles; las variables son numericas.
- Licencia: pesos y textos bajo CC BY 4.0 y codigo bajo MIT; la atribucion es requerida y el autor proporciona un texto de credito.
- Caveat de produccion: el autor indica que el modelo se creo con ayuda de IA (Claude); no se documenta versionado de dependencias ni reproducibilidad completa fuera del repositorio GitHub.

## Enlaces

- [Hugging Face - kammakamma/KammaAccretor](https://huggingface.co/kammakamma/KammaAccretor)
- [GitHub - KammaKamma/kamma-models](https://github.com/KammaKamma/kamma-models)
- [HEASARC (Swift-BAT 105-month survey)](https://heasarc.gsfc.nasa.gov/)
- Referencias citadas en la model card: Oh et al. 2018 (Swift-BAT 105m), Condon et al. 1998 (NVSS), Mauch et al. 2003 (SUMSS), Boller et al. 2016 (2RXS), Ballet et al. 2023 (Fermi LAT 4FGL-DR4); no se proporcionan URLs directas para estos articulos.
