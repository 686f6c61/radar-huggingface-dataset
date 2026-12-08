# alu123123/mlbb_analysis

## Resumen

`alu123123/mlbb_analysis` es un repositorio de Hugging Face que no contiene un modelo de lenguaje en sentido estricto, sino un conjunto de artefactos de un proyecto de analisis tactico offline para el videojuego Mobile Legends: Bang Bang (MLBB). El unico artefacto con formato de modelo es `models/win_model.joblib`, un clasificador de regresion logistica L2 entrenado sobre aproximadamente 13.000 drafts de torneo extraidos de Liquipedia, que estima la probabilidad de victoria de un draft dado. El repositorio incluye tambien catalogos JSON de heroes e items, relaciones minadas de co-picks y enfrentamientos, un dataset de vision de heroes y skins, y una aplicacion Android de asistencia al draft.

El proyecto lo desarrolla el usuario `alu123123` y se distribuye como herramienta de asistencia al entrenador (coach-assist), sin lectura de memoria del juego ni automatizacion de entradas. La relevancia actual es limitada desde el punto de vista de IA generativa: no hay transformer, no hay pesos en safetensors ni GGUF, y el rendimiento predictivo del clasificador es marginal. El autor reporta una precision en test retenido de aproximadamente 53,9 % frente a una linea base mayoritaria de 50,0 %, y reconoce que el log-loss queda cerca del azar tras el barrido del hiperparametro C, por lo que la API oculta la estimacion numerica de victoria.

El interes tecnico del repositorio esta en su ingenieria de datos y en el pipeline completo: construccion de catalogos desde CSV y APIs, minado de relaciones entre heroes, generacion de un dataset de vision con plantillas y estructura YOLO, y una app Android con overlay. No obstante, la licencia no esta declarada, el tamano del repo figura como 0.0 GB y no hay benchmarks publicados del modelo predictivo mas alla de la cifra citada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica L2 (clasificador lineal) sobre caracteristicas one-hot de heroes y pares; no es un modelo neuronal |
| Parametros totales | no disponible (coeficientes de regresion logistica; numero no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (formato joblib, no cuantizable como LLM) |
| Idiomas soportados | no disponible (la interfaz y los datos estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | joblib (`models/win_model.joblib`) y esquema JSON (`models/win_model_schema.json`) |

## Arquitectura y entrenamiento

El componente predictivo es un clasificador de regresion logistica con regularizacion L2 entrenado con `scripts/train_win_model.py`. Las filas se construyen por perspectiva de lado (cada draft genera filas desde el punto de vista de cada equipo), con one-hot de heroes y caracteristicas de pares de heroes, aplicando un umbral `MIN_PAIR_COUNT=40` para incluir un par. La particion train/test se agrupa por torneo, no por filas aleatorias, lo que evita fuga de informacion entre drafts del mismo evento. Los artefactos resultantes son `models/win_model.joblib` y `models/win_model_schema.json`, consumidos por `core/win_model.py` mediante la funcion `score_draft()`, que devuelve probabilidad de victoria, contribuciones por heroe y por par, y marcas de `low_confidence`.

El resto del repositorio no es un modelo entrenado sino un sistema de reglas y heuristicas: `core/draft_analyzer.py` puntua sinergias, counters, huecos de composicion y condiciones de victoria; `core/item_analyzer.py` sugiere items de contra; `core/rules.py` aplica heuristicas de oro, KDA y temporizador. El dataset de torneo procede de Liquipedia (aproximadamente 13.000 partidas) y los catalogos se generan con `scripts/build_heroes_catalog.py` (mas de 114 heroes) y `scripts/build_items_catalog.py` (89 items desde MLBB-API). El minado de relaciones se realiza con `scripts/mine_hero_relations.py`, que escribe `data/hero_relations.json` y lo fusiona en `heroes.json`. No se documenta uso de RLHF, DPO ni ajuste fino de ningun modelo de lenguaje.

## Capacidades

- Prediccion de probabilidad de victoria de un draft mediante regresion logistica, con contribuciones desglosadas por heroe y por par de heroes.
- Puntuacion de sinergias, counters, huecos de composicion y condiciones de victoria en `core/draft_analyzer.py`.
- Sugerencia de items de contra y de anti-curacion a partir de un catalogo de 89 items.
- Analisis de meta Ban/Pick/Win sobre aproximadamente 13.000 partidas de torneo, con filtros por torneo, tier, fase y fechas, tarjetas KPI, grafico Plotly, tabla BPW y exportacion CSV.
- Motor de consejo en vivo (`core/live_coach.py`) para ban, pick, sinergia e items, expuesto como pestana "Live Overlay Coach" en Streamlit.
- Vision por plantillas (OpenCV) y estructura de dataset YOLO para reconocimiento de heroes y skins; el escaneo en Android captura una unica captura de pantalla aprobada por el usuario.
- API FastAPI con endpoint `/draft-advice` que devuelve recomendaciones, procedencia de datos y sugerencias de items, ocultando la estimacion numerica de victoria mientras el log-loss retenido no supere la linea base.
- Aplicacion Android en Kotlin (minSdk 26) con overlay SYSTEM_ALERT_WINDOW, servicio en primer plano y entrada manual de picks y bans.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento generativo ni capacidades multilingues propias de un LLM.

## Casos de uso

- Asistencia al draft en torneos amateur: el clasificador y las heuristicas puntuan una composicion completa y senalan sinergias y counters, util para equipos sin analista dedicado que preparan picks antes de la partida.
- Analisis de meta post-torneo: la pestana BPW permite filtrar por torneo y fase para extraer tasas de ban, pick y win, y exportar CSV para informes de rendimiento de equipos.
- Sugerencia de items en tiempo real durante la partida: `item_analyzer` recomienda items de contra y anti-curacion segun la composicion enemiga, integrable en un HUD de escritorio.
- Construccion de un dataset de vision propio: el scraper de heroes y skins genera plantillas, retratos e iconos de marcador con estructura YOLO, reutilizable para investigacion de reconocimiento de elementos de interfaz en videojuegos.
- Prototipo de overlay movil: la app Android demuestra un flujo de captura de una sola captura aprobada por el usuario y confirmacion manual de cada heroe sugerido, valido como referencia de diseno de asistentes respetuosos con los terminos de servicio.
- Analisis de relaciones entre heroes: el minado de co-picks y enfrentamientos directos produce tasas de victoria por par que pueden alimentar estudios de balance o contenido editorial.
- Docencia de pipelines de datos: el repositorio ilustra un flujo completo de scraping, construccion de catalogos, entrenamiento de un modelo simple, API y cliente movil, con tests unitarios para draft, items y replay.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test retenido (particion agrupada por torneo) | ~53,9 % |
| Linea base mayoritaria | ~50,0 % |
| Diferencia | +3,8 puntos porcentuales |
| Log-loss | aproximadamente el de una moneda tras el barrido de C (no supera la linea base) |
| Tamano del dataset de entrenamiento | ~13.000 drafts de torneo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia del clasificador: requisitos minimos; el modelo joblib se carga en CPU y la inferencia es practicamente instantanea para un draft individual.
- GPU: no necesaria para el clasificador ni para las heuristicas. El entrenamiento de YOLO sobre el dataset de vision, si se aborda, requeriria GPU (por ejemplo, RTX 3060 o superior para lotes pequenos).
- Memoria: el cuello de botella es el dataset de imagenes de heroes y skins, que el autor mantiene fuera del repositorio por `.gitignore`; conviene planificar almacenamiento local para regenerarlo con el scraper.
- Despliegue: Streamlit (`streamlit run app.py`), FastAPI (`api_server.py`) y la app Android (minSdk 26) con overlay. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no haber pesos de un LLM.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alu123123/mlbb_analysis | Regresion logistica + heuristicas + vision | no disponible | no aplica | ~53,9 % de precision en test retenido | no disponible | Hugging Face |
| Modelos de prediccion de resultados en esports (genericos) | Gradiente boosting / redes tabulares | no disponible | no aplica | variable segun dataset | variable | no disponible |
| LLM generalistas para analisis de texto de esports | Transformer decoder | miles de millones | miles de tokens | no comparable en esta tarea | variable | no disponible |

No se dispone de una comparativa directa con alternativas equivalentes en la informacion proporcionada; las filas de alternativas se indican como referencia cualitativa y sus datos no estan verificados.

## Limitaciones y advertencias

- El clasificador de victoria apenas supera la linea base mayoritaria y su log-loss no supera la comprobacion de referencia, por lo que la API oculta la estimacion numerica; no debe usarse como unica fuente de decision.
- El entrenamiento se realiza sobre drafts de torneo, no sobre ranked; el autor advierte de esta diferencia en cada tarjeta de consejo de la app Android.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial es posible; debe contactarse con el autor antes de cualquier despliegue productivo.
- El dataset de torneo procede de Liquipedia y los catalogos de APIs no oficiales (MLBB-API, OpenMLBB, Fandom); la cobertura y actualizacion dependen de terceros y pueden quedar desactualizadas.
- El reconocimiento visual por plantillas es fragil ante cambios de interfaz, resolucion o skins no incluidas; el recorte de la ranura del marcador (ROI) y el entrenamiento de deteccion YOLO estan pendientes.
- El escaneo en Android se limita a una unica captura aprobada por el usuario y requiere confirmacion manual de cada heroe; no hay lectura de memoria ni automatizacion de entradas, pero el uso de overlays puede vulnerar los terminos de servicio de Moonton y debe revisarse.
- No hay soporte multilingue declarado ni documentacion de sesgos; al ser un sistema de reglas y un modelo lineal, sus recomendaciones heredan los sesgos de los datos de torneo y de las heuristicas codificadas.
- El repositorio figura con 0.0 GB y las carpetas grandes de imagenes estan excluidas, por lo que una instalacion limpia no incluye el dataset de vision y requiere regenerarlo localmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alu123123/mlbb_analysis
- Referencia oficial de rangos: https://www.mobilelegends.com/rank
- Referencia oficial de heroes: https://www.mobilelegends.com/hero
- Wiki de skins (Fandom): https://mobile-legends.fandom.com/wiki/Category:Skins
