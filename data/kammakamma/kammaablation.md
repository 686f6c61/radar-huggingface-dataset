# kammakamma/KammaAblation

## Resumen
KammaAblation (`KAMMA-MET-02`) es un modelo de regresión tabular basado en LightGBM desarrollado por el usuario kammakamma. Su propósito es predecir dos parámetros físicos de la ablación de meteoros a partir de sus condiciones de entrada atmosférica: la altura final de ablación (en kilómetros) y el logaritmo natural del coeficiente de ablación efectivo (en s²/m²). No es un modelo de lenguaje ni una red neuronal profunda, sino un conjunto de árboles de decisión potenciados por gradiente (gradient boosted decision trees) entrenado sobre datos observacionales reales.

El modelo se entrenó con 46.682 trayectorias de la Global Meteor Network y se evaluó sobre 11.653 casos reservados aleatoriamente. Ofrece predicciones cuantiladas (10%, 50% y 90%) para ambos objetivos, lo que permite cuantificar la incertidumbre de cada estimación. Su relevancia radica en que mejora de forma sustancial a los modelos físicos clásicos que asumen un coeficiente de ablación fijo: el error medio en altura final baja de 3,04 km a 1,63 km.

Es un modelo ligero, ejecutable en CPU, sin dependencias de GPU ni ficheros pickle, orientado a investigadores en física atmosférica y astronomía de meteoros que necesiten estimaciones rápidas y calibradas de la ablación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosted decision trees (LightGBM), regresión cuantilada con cuantiles 10/50/90 para dos objetivos |
| Parametros totales | no disponible (modelo de árboles; no se reporta recuento de parámetros ni número de árboles) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (entrada tabular de 6 características) |
| Tipos de cuantizacion | no aplica (modelo de árboles, no requiere cuantización de pesos) |
| Idiomas soportados | inglés (documentación y metadatos); las variables de entrada son numéricas |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | no disponible (se distribuye mediante `snapshot_download` con código Python; no usa ficheros pickle) |

## Arquitectura y entrenamiento
El modelo es un regresor tabular implementado con LightGBM. Toma seis variables de entrada: velocidad de entrada (`v_init_kms`, en km/s), inclinación sobre el horizonte (`neigung_grad`, en grados), logaritmo natural de la masa inicial (`ln_m0`, en kg), altura inicial (`h_anf_km`, en km), magnitud de pico (`peak_mag`) e indicador de meteoro esporádico (`sporadisch`, 1 si no pertenece a ninguna lluvia). Predice dos objetivos simultáneamente: la altura final de ablación en km y el logaritmo natural del coeficiente de ablación efectivo en s²/m². Para cada objetivo genera tres cuantiles (10%, 50% y 90%) que acotan la incertidumbre de la predicción.

El entrenamiento utilizó 46.682 trayectorias de la Global Meteor Network, con un conjunto de test de 11.653 trayectorias reservadas de forma aleatoria. No se reporta el uso de refinamiento por retroalimentación humana (RLHF) ni ajuste por preferencias (DPO), algo esperable en un modelo de regresión tabular. La innovación principal es el uso de regresión cuantilada para ofrecer intervalos de confianza calibrados: según el autor, las bandas del 10% y del 90% se cumplen en la práctica, con un 14% de casos por debajo y un 14% por encima.

## Capacidades
- Predicción de la altura final de ablación de un meteoro (en km) a partir de sus condiciones de entrada.
- Predicción del logaritmo natural del coeficiente de ablación efectivo (en s²/m²).
- Estimación de incertidumbre mediante cuantiles 10%, 50% y 90% para ambos objetivos.
- Inferencia sobre CPU sin necesidad de GPU.
- Ejecución sin ficheros pickle, con carga mediante `huggingface_hub` y código Python del propio autor.
- Entrada tabular de seis características numéricas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso
- **Análisis de mortalidad de meteoros**: calcular la altura final esperada de una trayectoria observada para estimar si el meteoroide podría haber producido meteoritos residuales, usando los cuantiles para priorizar los casos de mayor probabilidad.
- **Validación de modelos físicos**: comparar la predicción del modelo LightGBM con el modelo físico de coeficiente fijo (error medio 3,04 km frente a 1,63 km) en campañas de observación.
- **Procesado de redes de cámaras**: integrar el modelo en pipelines de la Global Meteor Network para enriquecer cada trayectoria con una estimación rápida de su coeficiente de ablación, sin coste de GPU.
- **Inferencia en tiempo real en estaciones modestas**: el modelo se ejecuta en CPU, lo que permite desplegarlo en equipos de aficionados o estaciones remotas con recursos limitados.
- **Clasificación de lluvias frente a esporádicos**: usar la variable `sporadisch` y la predicción de altura final para discriminar meteoros esporádicos de los pertenecientes a lluvias conocidas.
- **Filtrado previo a estudios de detección de meteoritos**: descartar trayectorias con baja probabilidad de sobrevivir a la ablación completa antes de aplicar métodos de búsqueda más costosos.
- **Investigación sobre incertidumbre de modelos**: emplear las bandas cuantiladas como referencia para calibrar otros estimadores de altura de ablación.

## Benchmarks y rendimiento
Los datos disponibles en la model card son los siguientes:

| Metrica | Resultado |
|---|---|
| Error medio en altura final (test de 11.653 trayectorias) | 1,63 km |
| Error medio del modelo físico con coeficiente fijo (sobre 4.000 meteoros) | 3,04 km |
| Error medio en ln del coeficiente de ablación | 0,31 |
| Cobertura de la banda del 10% | 14% por debajo |
| Cobertura de la banda del 90% | 14% por encima |
| Error en meteoros mundiales (octubre–diciembre de 2026) | 1,5–1,6 km |
| Error en meteoros por debajo de 50 km (global) | 7,6–12,9 km |
| Error en meteoros profundos (<50 km, 42 casos de test) | 6,1 km |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Inferencia en CPU: el autor indica explícitamente que el modelo funciona en CPU sin GPU.
- VRAM estimada: no aplica; no requiere memoria de GPU.
- GPU recomendadas: ninguna; el modelo es de árboles y no se beneficia de aceleración gráfica.
- Requisitos de software: numpy, lightgbm y huggingface_hub.
- Opciones de despliegue: carga directa mediante `snapshot_download` y la función `load` del módulo `kamma_models`; no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaAblation (`KAMMA-MET-02`) | LightGBM cuantilado | 6 variables tabulares | Error 1,63 km en altura final; 0,31 en ln del coeficiente | CC BY 4.0 (pesos) / MIT (código) | Hugging Face y GitHub |
| Modelo físico con coeficiente de ablación fijo | Modelo analítico | Variables físicas de entrada | Error 3,04 km en altura final (4.000 meteoros) | No disponible | No disponible como artefacto descargable |
| Otros modelos de la familia KAMMA | No disponible | No disponible | No disponible | No disponible | Listados en GitHub del autor |

No se dispone de información sobre otros modelos comparables en la misma categoría (regresión tabular de ablación de meteoros) dentro de la información proporcionada.

## Limitaciones y advertencias
- **Pobre rendimiento en meteoros profundos**: por debajo de 50 km el error medio asciende a 6,1 km (42 casos de test), precisamente los casos más relevantes para la detección de meteoritos residuales.
- **Deriva en datos no vistos**: en meteoros de todo el mundo de octubre a diciembre de 2026 el error fue de 1,5 a 1,6 km, pero por debajo de 50 km subió a 7,6–12,9 km.
- **Fuga potencial en la partición del test**: la división fue aleatoria, de modo que meteoros de la misma noche pueden aparecer tanto en entrenamiento como en test, lo que puede inflar ligeramente las métricas reportadas.
- **Sesgo de fuente de datos**: el entrenamiento proviene exclusivamente de la Global Meteor Network, lo que puede introducir sesgos propios de la instrumentación y de la cobertura geográfica de esa red.
- **Alcance limitado de idioma y formato**: metadatos solo en inglés; el modelo no procesa texto ni imágenes.
- **Licencia**: CC BY 4.0 en pesos y textos (permite uso comercial con atribución); MIT para el código. El autor solicita una cita concreta al utilizar el modelo.
- **Desarrollo asistido por IA**: el autor indica que el modelo se elaboró con ayuda de IA (Claude), lo que conviene tener presente al auditar su fiabilidad.
- **Sin información sobre cuantiles extremos**: solo se reporta calibración empírica de las bandas del 10% y del 90%; no hay datos sobre cuantiles más extremos.

## Enlaces
- Hugging Face: https://huggingface.co/kammakamma/KammaAblation
- Repositorio GitHub del autor: https://github.com/KammaKamma/kamma-models
- Global Meteor Network (datos de entrenamiento): https://globalmeteornetwork.org/data/
- Publicaciones de referencia sobre la Global Meteor Network: Vida et al. 2020, 2021 (citadas en la model card; enlaces directos no disponibles)
