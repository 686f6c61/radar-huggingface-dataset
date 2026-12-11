# Membrizard/ml_conformer_generator

## Resumen

ML Conformer Generator (MLConfGen) es un modelo de generación de moléculas en 3D condicionado por forma, desarrollado por Denis Sapegin y colaboradores bajo el paraguas del proyecto Membrizard. Combina un modelo de difusión equivariante (EDM, Equivariant Diffusion Model) para la generación de coordenadas y tipos atómicos con una red convolucional de grafos (GCN) que predice la matriz de adyacencia, es decir, los enlaces químicos. El resultado se post-procesa con RDKit para imponer valencias, sanear la molécula y optimizar la geometría con MMFF94.

El modelo resuelve un problema concreto de química computacional: generar conformeros tridimensionales químicamente válidos y geométricamente alineados con una forma de referencia. Se entrenó sobre 1,6 millones de compuestos de ChEMBL filtrados al rango de 15 a 39 átomos pesados, y está pensado para investigación no comercial en descubrimiento de fármacos, química médica y diseño molecular guiado por forma.

Es relevante por su enfoque de descriptor de forma basado en el momento de inercia (MOI), publicado en Digital Discovery en 2025, que simplifica el condicionamiento por forma frente a alternativas más costosas computacionalmente. La librería de inferencia se distribuye como paquete `mlconfgen` y los pesos están disponibles tanto en PyTorch como en ONNX, con licencia Apache 2.0 pero con acceso condicionado a la aceptación de términos de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión equivariante (EDM) + red convolucional de grafos (GCN) para adyacencia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 con acceso restringido (gated) y cláusula de uso no comercial en los términos |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El modelo se compone de dos redes acopladas. La primera es un modelo de difusión equivariante (EDM) que genera de forma iterativa las coordenadas 3D y los tipos atómicos bajo una restricción de forma derivada del momento de inercia de una referencia. La segunda es una GCN denominada `adj_mat_seer`, que predice la matriz de adyacencia para establecer los enlaces entre los átomos generados. Posteriormente, un pipeline determinista en RDKit estandariza la molécula, impone valencias, ejecuta el saneamiento y optimiza la geometría con MMFF94 restringido.

El entrenamiento se realizó sobre 1,6 millones de compuestos de ChEMBL, filtrados para moléculas con entre 15 y 39 átomos pesados. No se especifica en la información disponible el número total de tokens ni pasos de entrenamiento, ni si hubo fases de RLHF o DPO, algo por otra parte esperable en un modelo de difusión molecular. La innovación técnica destacable es el uso del momento de inercia como descriptor de forma simple para el condicionamiento, publicado en Digital Discovery (DOI 10.1039/D5DD00318K).

## Capacidades

- Generación de conformeros 3D de moléculas con validez química tras estandarización con RDKit.
- Generación condicionada por forma: produce moléculas alineadas con un conformero de referencia o con una forma arbitraria.
- Predicción de enlaces mediante GCN sobre la nube de átomos generada.
- Generación de moléculas novedosas con alta unicidad y novedad química declaradas.
- Soporte de elementos limitado a H, C, N, O, F, P, S, Cl y Br.
- Generación de moléculas de hasta 42 átomos pesados por diseño arquitectónico.
- Inferencia por lotes con control de varianza y número de muestras (`n_samples`, `variance`).
- Exportación a ONNX para despliegue sin dependencia de PyTorch.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Diseño de moléculas guiado por forma en química médica: dado un conformero de referencia de un ligando conocido, el modelo genera moléculas novedosas con una forma 3D similar, útil para explorar bioisósteros y scaffolds alternativos manteniendo la complementariedad con el bolsillo de un receptor.
- Búsqueda de reemplazos de scaffolds: a partir de una molécula bioactiva, se generan análogos con alta novedad química (99,84 % declarada) que conservan la forma global, acelerando la exploración de espacio químico en programas de hit-to-lead.
- Generación de conformeros para cribado virtual: los conformeros generados y optimizados con MMFF94 pueden alimentar pipelines de docking o de comparación de formas (shape screening) en etapas tempranas de descubrimiento.
- Aumento de datos para modelos de química computacional: generar lotes de moléculas válidas y únicas (99,94 % declaradas) para entrenar o validar modelos predictivos de propiedades, con la cautela de que la validez tras estandarización varía entre el 48 % y el 93 %.
- Investigación académica en generación molecular: el paquete `mlconfgen` y los pesos en PyTorch/ONNX permiten reproducir experimentos y comparar el condicionamiento por momento de inercia con otros descriptores de forma.
- Prototipado en entornos sin GPU de altísima gama: con un consumo de hasta 4,0 GB de memoria por hilo y soporte ONNX, puede ejecutarse en estaciones de trabajo con GPU de consumo para experimentos de pequeño volumen, aunque el throughput declarado de 4,18 moléculas válidas por segundo se midió en una NVIDIA H100.
- Enseñanza de modelos de difusión aplicados a química: el código abierto en GitHub y la separación clara entre EDM, GCN y post-proceso RDKit lo convierten en un caso didáctico de pipeline generativo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (100.000 muestras solicitadas, 100 pasos de denoising). Ninguno está verificado de forma independiente.

| Metrica | Valor | Verificado |
|---|---|---|
| Moleculas validas (post-estandarizacion, % sobre solicitadas) | 48 % - 93 % | No |
| Novedad quimica | 99,84 % | No |
| Shape Tanimoto Similarity (media) | 53,32 % - 69,97 % (IFM) | No |
| Shape Tanimoto Similarity (maxima) | 99,69 % | No |
| Moleculas unicas | 99,94 % | No |
| Fréchet Fingerprint Distance (respecto a ChEMBL) | 4,13 | No |
| Average Synthesis Access score | 3,18 | No |
| Velocidad de generacion | 4,18 moleculas validas/s (NVIDIA H100) | No |
| Memoria por hilo | hasta 4,0 GB | No |

No se han publicado en la información disponible resultados comparativos con otros modelos de generación conformacional (por ejemplo, GeoDiff, torsional diffusion o DiffSBDD) bajo el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: hasta 4,0 GB de memoria por hilo según el autor, lo que sugiere que el modelo cabe holgadamente en GPU de consumo.
- GPU recomendadas: NVIDIA H100 para el throughput declarado de 4,18 moléculas válidas/s; cualquier GPU con al menos 6-8 GB de VRAM debería permitir inferencia en lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores, dado el consumo declarado por hilo.
- Opciones de despliegue: paquete Python `mlconfgen` con pesos PyTorch (`.pt`) o runtime ONNX (`.onnx`); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 4,18 moléculas válidas por segundo en H100 con 100 pasos de difusión; la latencia por lote no se detalla.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con modelos de la misma categoría (generación conformacional 3D condicionada por forma, como GeoDiff, torsional diffusion o DiffSBDD). La siguiente tabla recoge únicamente los datos del modelo evaluado; las columnas de alternativas quedan como "no disponible".

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| ML Conformer Generator | no disponible | no aplica | EDM + GCN + RDKit, condicionado por MOI | Apache 2.0 (gated, no comercial) | Validez 48-93 %, novedad 99,84 %, Tanimoto medio 53-70 % |
| Alternativas de generación conformacional 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente con ChEMBL, por lo que los resultados estarán sesgados hacia moléculas drug-like y químicas presentes en esa base de datos.
- Elementos limitados: solo genera H, C, N, O, F, P, S, Cl y Br; no cubre metales ni elementos menos frecuentes.
- Tamaño molecular restringido: entrenado en el rango de 15 a 39 átomos pesados y limitado por diseño a un máximo de 42 átomos pesados.
- Validez variable: la tasa de moléculas válidas tras estandarización oscila entre el 48 % y el 93 %, lo que implica que una fracción significativa de las muestras debe descartarse en producción.
- Licencia: aunque los metadatos indican Apache 2.0, el acceso está condicionado (gated) y los términos incluyen la aceptación explícita de no usar el modelo con fines comerciales ni de lucro, además de la prohibición de experimentos que puedan causar daño a sujetos humanos o animales. Conviene revisar los términos antes de cualquier uso en producción.
- Rendimiento no verificado: todos los benchmarks son declarados por el autor y no han sido validados de forma independiente.
- Sin capacidades de lenguaje: no es un modelo de texto, por lo que no admite tool calling, agentes ni conversación; cualquier integración debe hacerse a través de su API Python.
- Riesgo de artefactos químicos: aunque el post-proceso RDKit impone valencias y sanea, las moléculas generadas pueden presentar problemas de estabilidad o sintetizabilidad; el SA score medio de 3,18 sugiere dificultad sintética moderada.
- Dependencia de RDKit y MMFF94: el pipeline de post-proceso es parte esencial del resultado; omitirlo degrada la calidad de las moléculas generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Membrizard/ml_conformer_generator
- Repositorio GitHub (paquete e inferencia): https://github.com/Membrizard/ml_conformer_generator
- Paper (Digital Discovery, 2025): https://doi.org/10.1039/D5DD00318K
- DOI del modelo en Hugging Face: https://doi.org/10.57967/hf/5165
- Paquete PyPI: `pip install mlconfgen`
