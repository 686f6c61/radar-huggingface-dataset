# linsha1/flatlay-price-predictor

## Resumen

Flat-lay price predictor (SGN-017) es un sistema de estimación de precios de prendas de vestir desarrollado por el usuario linsha1 (equipo SGN-017) y publicado en Hugging Face. A partir de una única fotografía frontal de una prenda colocada en plano (flat-lay), y opcionalmente el nombre de la marca, el modelo devuelve un precio de lista en USD junto con un intervalo de confianza del 80 %. No es un modelo de lenguaje ni una red neuronal de propósito general: es un pipeline de stacking tabular sobre características extraídas de la imagen, empaquetado con pesos en formato joblib.

La versión 1.1 integra dos contribuciones de compañeros de equipo: catálogos externos de precios de marcas (Wai Han) para marcas sin historial propio, y un narrador basado en SmolVLM-256M (Jintong Hou) que genera explicaciones en inglés verificadas contra un "recibo matemático" de descomposición del precio. El sistema cubre cinco tipos de prenda (chaqueta, camisa, pantalón, pantalón corto y vestido) y se distribuye con licencia research-only, lo que restringe su uso comercial.

Su relevancia radica en la combinación de estimación de precios con explicabilidad auditable: cada predicción se descompone en líneas en dólares que suman exactamente el precio final mediante TreeSHAP y un reparto de Shapley, algo poco habitual en sistemas de visión aplicada a moda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de stacking tabular sobre características visuales extraídas de imagen (no es un transformer de lenguaje) |
| Parametros totales | No disponible (pesos en joblib; el componente narrador usa SmolVLM-256M, 256 M de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: una imagen y metadatos de marca/tipo de prenda) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la narración se genera en inglés) |
| Licencia | research-only (license: other) |
| Formato de pesos | joblib, empaquetado en repositorio de 2,9 GB |

## Arquitectura y entrenamiento

El sistema combina un extractor de características visuales con un conjunto de modelos "expertos" tabulares y un combinador (stacking). El predictor selecciona uno de tres regímenes según la entrada: `photo + brand` (marca entre las 1.977 familias de marca vistas en entrenamiento, usando historial de precios propio y listados de Farfetch), `photo + named brand, other shops' prices` (marca presente en los catálogos externos de 2.289 claves de marca) y `photo` (sin marca o marca desconocida, solo la imagen). Los expertos, el combinador y los modelos de rango se entrenaron de forma anidada en validación cruzada de 5 pliegues sobre 71.515 ítems, agrupados por producto para evitar fuga entre variantes de color.

La explicabilidad se construye con TreeSHAP exacto sobre el combinador del régimen y un reparto de Shapley en dólares, de modo que las líneas del recibo suman el precio predicho al céntimo. Se añaden etiquetas visuales (36 etiquetas de corte, material y decoración) mediante una sonda lineal con probabilidad calibrada, y un "logo tax" opcional comparando la foto original con una copia con los logotipos grisados. El narrador (SmolVLM-256M) responde cuatro preguntas sobre corte, sastrería, herrajes y superficie usando la imagen con logos grisados para que no pueda leer la marca. No se dispone de datos sobre el número de tokens ni sobre técnicas de RLHF/DPO, que no aplican a este tipo de sistema.

## Capacidades

- Estimación de precio de lista en USD a partir de una foto flat-lay frontal de una prenda sobre fondo plano.
- Intervalo de precio del 80 % junto al precio puntual.
- Selección automática de régimen según disponibilidad de marca e historial de precios.
- Descomposición del precio en líneas en dólares que suman exactamente el total (recibo matemático).
- Explicación en inglés verificada frase a frase contra el recibo.
- Cálculo opcional del "logo tax" comparando imagen original y con logos grisados.
- 36 etiquetas visuales de corte, material y decoración con probabilidad calibrada.
- Integración con catálogos externos de precios de marcas no vistas en entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés en la narración.

## Casos de uso

- Tasación automática en marketplaces de segunda mano: el modelo estima el precio de lista original de una prenda a partir de la foto del vendedor, con un intervalo del 80 % que ayuda a fijar el precio de venta de forma informada.
- Control de precios en retail online: comparar el precio publicado de un producto con la estimación del modelo para detectar anomalías o errores de etiquetado en catálogos de gran volumen.
- Auditoría de explicabilidad en seguros o devoluciones: el recibo matemático desglosa en dólares cuánto aporta la marca, el tipo de prenda y las señales visuales, útil para justificar valoraciones ante reclamaciones.
- Análisis de posicionamiento de marca: usar el modo `photo + named brand` con catálogos externos para estimar cómo se sitúa una marca desconocida frente a su historial de precios en otras tiendas.
- Etiquetado automático de atributos de moda: las 36 etiquetas visuales con probabilidad calibrada permiten enriquecer fichas de producto (cuero, acolchado, blazer) sin anotación manual.
- Investigación en visión aplicada a moda: el pipeline sirve como referencia reproducible para estudiar stacking tabular, calibración de intervalos y explicabilidad con TreeSHAP en tareas de regresión.
- Detección de la contribución del logotipo: comparar la predicción con y sin logos grisados cuantifica el "logo tax" de una marca, útil en estudios de percepción de valor.

## Benchmarks y rendimiento

Los datos de precisión publicados en la model card se expresan como error simétrico mediano (MdSA) y cobertura dentro de umbrales:

| Régimen | Prueba | Error típico (MdSA) | Dentro de ±20 % | Dentro de ±50 % | Dentro de 2× | Cobertura del rango 80 % | Anchura mediana del rango |
|---|---|---:|---:|---:|---:|---:|---:|
| photo | marcas conocidas, productos nuevos | 22,7 % | 45,9 % | 75,2 % | 90,2 % | 80,5 % | 2,46× |
| photo + brand | marcas conocidas, productos nuevos | 16,7 % | 56,5 % | 86,8 % | 97,0 % | 80,0 % | 1,90× |
| photo + named brand, other shops' prices | marcas no vistas en entrenamiento | 22,4 % | 45,9 % | 80,2 % | 95,3 % | 80,4 % | 2,24× |

En el régimen de marca nombrada con catálogos externos, el error típico baja del 42,3 % al 23,0 % respecto al enfoque anterior que tasaba solo con la foto. Las marcas que no aparecen en ninguna de las dos listas se tasan solo con la imagen, con un coste de aproximadamente 40-48 % en pruebas con marcas reservadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,9 GB en disco y la model card recomienda GPU, aunque indica que `device="cpu"` funciona lentamente.
- GPU recomendadas: no se especifican modelos concretos; el componente narrador (SmolVLM-256M) es ligero y puede ejecutarse en GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con varios GB de VRAM, aunque no se detalla el mínimo.
- Opciones de despliegue: carga directa mediante `snapshot_download` de `huggingface_hub` e importación del paquete `sgnprice`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline joblib.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. El sistema es un pipeline propietario de estimación de precios de moda con stacking tabular y explicabilidad Shapley; no se han identificado alternativas directas en la model card ni en los metadatos del repositorio.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flatlay-price-predictor | no disponible (joblib) | no aplica | MdSA 16,7-22,7 % según régimen | research-only | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está restringido; cualquier despliegue en producción requiere autorización explícita del autor.
- Solo acepta una prenda por foto, en vista frontal, colocada en plano sobre fondo liso, como una foto de producto de retail; fotos de personas, fondos complejos o varias prendas quedan fuera de dominio.
- Cubre únicamente cinco tipos de prenda: chaqueta, camisa, pantalón, pantalón corto y vestido.
- Las marcas que no aparecen ni en las 1.977 familias de entrenamiento ni en los 2.289 catálogos externos se tasan solo con la imagen, con un error típico del 40-48 %.
- El error típico del 16,7-22,7 % implica que aproximadamente la mitad de las predicciones se desvían más de un 17-23 % del precio real; no es apto para tasaciones de precisión sin revisión humana.
- El narrador genera explicaciones en inglés y depende de SmolVLM-256M; puede producir descripciones imprecisas aunque las frases se verifiquen contra el recibo.
- Riesgo de sesgo por la composición del dataset de entrenamiento (71.515 ítems, precios de Farfetch y catálogos externos), que puede infrarrepresentar marcas, rangos de precio o regiones geográficas concretas.
- El "logo tax" puede ser negativo, lo que debe interpretarse con cautela en contextos de marca.
- No se dispone de información sobre sesgos demográficos ni sobre robustez frente a imágenes degradadas o con iluminación adversa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linsha1/flatlay-price-predictor
- Catálogos externos de precios (Wai Han): https://huggingface.co/waihan/garment-pricing-artifacts
- Código del motor de precios (Wai Han): https://github.com/waihankan/garment-pricing-engine
- Narrador de precios de prendas (Jintong Hou): https://huggingface.co/Jintong11221177/garment-price-narrator
