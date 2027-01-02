# kammakamma/KammaDim

## Resumen

KammaDim (KAMMA-GAL-04) es un modelo de clasificación tabular desarrollado por KammaKamma para astronomía de radio, orientado a detectar nubes de gas (hidrógeno neutro) que podrían corresponder a galaxias oscuras, es decir, galaxias sin contrapartida óptica visible. El modelo toma como entrada columnas derivadas del catálogo ALFALFA junto con características de fuentes vecinas (distancia, masa y diferencia de velocidad del vecino más cercano, el quinto más cercano y el más masivo de los cinco) y produce una puntuación de clasificación.

Técnicamente es un ensamblado promedio de varios modelos de árboles con boosting de gradiente entrenados de forma diversa, incluyendo copias con entradas ausentes y ruidosas para mejorar la robustez. Se entrenó sobre 25.434 fuentes de radio de ALFALFA, de las cuales 344 carecen de contrapartida óptica. El modelo es relevante porque aborda un problema de astronomía de radio con datos tabulares reales, ofrece robustez ante entradas incompletas y se distribuye con una licencia permisiva (CC BY 4.0 para pesos y textos, MIT para el código), lo que permite su reutilización y auditoría.

No es un modelo de lenguaje: su pipeline es `tabular-classification` y su tamaño de repositorio es de 0,0 GB, coherente con un conjunto de árboles de boosting de tamaño reducido que se ejecuta en CPU con NumPy, sin ficheros pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado promedio de modelos de árboles con boosting de gradiente (gradient-boosted trees) |
| Parametros totales | No disponible (modelo tabular de árboles; no se publica recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de una fila por fuente; 14 columnas en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (no aplica a modelos de árboles; el autor indica que no usa ficheros pickle) |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | Artefactos del repositorio de Hugging Face cargados mediante `kamma_models.load`; requiere `numpy` y `huggingface_hub`; no usa pickle |

## Arquitectura y entrenamiento

KAMMA-GAL-04 es un ensamblado que promedia varios modelos de árboles con boosting de gradiente entrenados de manera distinta. Además, el entrenamiento incluyó copias de los datos con entradas ausentes y con ruido, de modo que el modelo aprende a mantener el rendimiento cuando parte de las variables de entrada no está disponible o es más imprecisa. Las figuras publicadas provienen de validación cruzada con todos los pasos de entrenamiento dentro de cada pliegue; el fichero publicado se entrenó después sobre todos los objetos.

El conjunto de datos son 25.434 fuentes de radio del catálogo ALFALFA (Haynes et al. 2018), de las cuales 344 no tienen contrapartida óptica. Las variables de entrada son columnas de ALFALFA —en el ejemplo: `hi_flux`, `w50`, `w20`, `w50_error`, `snr`, `log_mhi`, `distance_mpc`, `v_helio`, `rms`— más características de vecinos: `neighbour1_mpc`, `neighbour5_mpc`, `neighbour1_log_mhi`, `neighbour1_dv` y `max_neighbour_log_mhi`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo que no aplica a este tipo de modelo.

## Capacidades

- Clasificación tabular binaria orientada a identificar candidatos a galaxias oscuras a partir de observaciones de radio de hidrógeno neutro.
- Integración de características contextuales de vecinos (distancias, masas y diferencias de velocidad) en la decisión.
- Robustez ante entradas ausentes o más ruidosas: el AUC baja de 0,848 a 0,818, frente a 0,760 en la versión simple del mismo modelo.
- Ejecución en CPU con dependencias mínimas (`numpy` y `huggingface_hub`), sin ficheros pickle.
- No dispone de generación de texto, razonamiento conversacional, visión, audio, tool calling ni capacidades de agentes.
- Capacidades multilingües no disponibles: el modelo es tabular y su etiqueta de idioma es únicamente `en`.

## Casos de uso

- Triaje de candidatos en catálogos de radio: aplicar el modelo sobre las 25.434 fuentes de ALFALFA para priorizar fuentes con alta probabilidad de carecer de contrapartida óptica y reducir el número de observaciones de seguimiento necesarias.
- Selección de objetivos para seguimiento óptico profundo: usar la puntuación del modelo para decidir qué fuentes sin contrapartida conocida merecen tiempo de telescopio, con la advertencia de que la tasa de falsos positivos a bajo umbral es alta.
- Control de calidad de catálogos en pipelines de radioastronomía: integrar el modelo como filtro previo en un flujo que procese volcados de ALFALFA y marque fuentes atípicas para revisión humana.
- Detección de gas tidal frente a galaxias oscuras: gracias a las variables de vecinos (distancia al vecino más cercano, masa y diferencia de velocidad), el modelo ayuda a separar nubes de gas asociadas a interacciones con galaxias cercanas de candidatos más aislados.
- Estudios de robustez con datos incompletos: el modelo entrenado con entradas ausentes y ruidosas sirve para escenarios donde algunas columnas del catálogo faltan o tienen mayor incertidumbre, con un AUC de 0,818 frente a 0,760 de la versión simple.
- Reproducción y auditoría científica: al publicarse pesos, textos y código con licencias permisivas (CC BY 4.0 y MIT), el modelo puede reentrenarse o verificarse en estudios de reproducibilidad sobre ALFALFA.
- Docencia y prototipado en astronomía computacional: ejemplo ligero de clasificación tabular con árboles de boosting que se ejecuta en CPU y se carga con pocas líneas de Python.

## Benchmarks y rendimiento

| Metrica | KAMMA-GAL-04 | Version simple del mismo modelo |
|---|---|---|
| AUC en validación cruzada por región del cielo | 0,848 | No disponible |
| AUC con parte de las entradas ausentes o más ruidosas | 0,818 | 0,760 |
| Fuentes encontradas con 1 % de falsas alarmas | 23 % | No disponible |
| Fuentes encontradas con 5 % de falsas alarmas | 48 % | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de clasificación tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica que el modelo se ejecuta en CPU y el tamaño del repositorio es de 0,0 GB, por lo que no requiere GPU.
- GPU recomendadas: no aplica; no se especifica ninguna GPU en la información disponible.
- Compatibilidad con GPU de consumo: no es necesaria; el modelo funciona en CPU.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` y la función `kamma_models.load`, con dependencias `numpy` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | AUC documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaDim (KAMMA-GAL-04) | Ensamblado de árboles con boosting de gradiente | 25.434 fuentes de ALFALFA (344 sin contrapartida óptica) | 0,848 (CV por región); 0,818 con entradas ausentes o ruidosas | CC BY 4.0 (pesos y textos), MIT (código) | Hugging Face y GitHub |
| Versión simple del mismo modelo | Modelo de árboles sin las mejoras de robustez | Mismo conjunto | 0,760 con entradas ausentes o ruidosas | No disponible por separado | Referenciada por el autor |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos públicos comparables para la misma tarea (detección de galaxias oscuras en datos de radio de ALFALFA).

## Limitaciones y advertencias

- El propio autor califica el modelo de "débil": la mayoría de las sugerencias son galaxias ordinarias, no galaxias oscuras.
- Muchas fuentes sin contrapartida óptica son gas tidal cerca de una galaxia vecina, no galaxias oscuras: 127 de las 344 tienen un vecino a menos de 0,3 Mpc.
- Tasa de falsos positivos alta a umbrales bajos: solo se encuentra el 23 % de los casos a un 1 % de falsas alarmas y el 48 % a un 5 %.
- Dependencia del catálogo ALFALFA: las variables de entrada son columnas de ALFALFA y características de vecinos, por lo que el modelo no es directamente transferible a otros catálogos sin reentrenamiento.
- Idioma: etiqueta `en` únicamente; no hay soporte multilingüe ni procesamiento de texto libre.
- Uso comercial: los pesos y textos están bajo CC BY 4.0 (permitido con atribución) y el código bajo MIT; el autor pide citar el modelo en el crédito con la frase indicada en la model card.
- Reproducibilidad: las métricas publicadas provienen de validación cruzada por región del cielo, pero el fichero publicado se entrenó sobre todos los objetos, por lo que las cifras de CV no equivalen a una evaluación en datos nuevos completamente independientes.
- El modelo se desarrolló con ayuda de IA (Claude), según indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaDim
- Repositorio de código, tests y exclusiones: https://github.com/KammaKamma/kamma-models
- Crédito sugerido por el autor: "Found with the help of KammaDim v1.0 (KAMMA-GAL-04) by KammaKamma, https://github.com/KammaKamma/kamma-models"
- Fuente de datos citada: ALFALFA, Haynes et al. 2018 (no se incluye URL en la información disponible)
