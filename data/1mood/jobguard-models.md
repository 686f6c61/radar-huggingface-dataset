# 1Mood/jobguard-models

## Resumen

JobGuard models es un conjunto de artefactos publicados por 1Mood (proyecto academico de curso en Vizja University, autoria de Berke Arda Turk) para la deteccion de ofertas de empleo fraudulentas en ingles. No es un modelo generativo ni un LLM conversacional: agrupa un clasificador DistilBERT afinado, un pipeline clasico de scikit-learn (TF-IDF con n-gramas de 1 a 2 mas regresion logistica) y un fichero de umbrales que combina las probabilidades de ambos. El sistema produce una puntuacion de riesgo agregada (media de las probabilidades de "falso" de los dos modelos) y la traduce a tres estados: riesgo bajo, riesgo alto y "no seguro".

El modelo base es `distilbert-base-uncased`, un transformer encoder de 6 capas y unos 66 millones de parametros, con una ventana efectiva de 512 tokens. El contexto aqui no es una ventana de conversacion sino la longitud maxima del texto de la oferta que el encoder procesa; el pipeline TF-IDF, en cambio, consume el documento completo. El repositorio ocupa 0,3 GB e incluye ademas un indice de validacion cruzada con embeddings de all-MiniLM-L6-v2 y puntuaciones de riesgo para 4.689 ofertas.

Su relevancia es practica y acotada: demuestra como combinar un encoder pequeno y barato con un baseline lineal para mejorar la deteccion de fraude en un dominio con fuerte desbalanceo de clases (866 ofertas falsas sobre 17.880). La licencia MIT y el formato joblib/safetensors facilitan su reutilizacion, aunque los resultados en test (PR-AUC 0,630 para el ensemble) indican que debe usarse como senal de apoyo a revision humana, no como decision automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) + pipeline TF-IDF (1-2 gramas) con regresion logistica |
| Parametros totales | Aproximadamente 66 millones en DistilBERT; el baseline es un modelo lineal disperso (no disponible el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens para DistilBERT; el TF-IDF procesa el documento completo |
| Tipos de cuantizacion | No disponible (pesos en safetensors y joblib; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (DistilBERT), joblib (baseline) y JSON (umbrales) |

## Arquitectura y entrenamiento

El componente principal es un `distilbert-base-uncased` afinado para clasificacion binaria (real, falso) sobre texto de ofertas de empleo. El texto se construye concatenando campos con marcadores en un orden fijo (`[TITLE]`, `[COMPANY]`, `[REQUIREMENTS]`, `[BENEFITS]`, `[DESCRIPTION]`), con `[EMPTY]` para campos vacios y normalizacion de URLs, correos y telefonos a `[URL]`, `[EMAIL]` y `[PHONE]`. El entrenamiento uso 3 epocas, batch de 16, AdamW con learning rate 2e-5 y weight decay 0,01, calentamiento lineal del 10 por ciento seguido de decaimiento lineal, entropia cruzada ponderada (peso de la clase falsa de aproximadamente 11), maximo de 512 tokens, bfloat16 y semilla 42, conservando la epoca con mejor PR-AUC de validacion. El coste fue de unos 8 minutos en una RTX 4060.

Los datos provienen del Employment Scam Aegean Dataset (EMSCAD): 17.880 ofertas en ingles, de las cuales 866 son fraudulentas, con licencia CC0. Se eliminaron duplicados exactos y se agruparon near-duplicates y ofertas de la misma empresa en un mismo split, resultando en una particion 70/15/15 por grupo (10.965 / 2.344 / 2.345). El baseline TF-IDF mas regresion logistica se entrena sobre el mismo corpus y se combina con DistilBERT promediando las probabilidades de fraude. No se documenta RLHF, DPO ni decodificacion especulativa, ya que no es un modelo generativo.

## Capacidades

- Clasificacion binaria de ofertas de empleo en real o fraudulenta, en ingles.
- Puntuacion de riesgo agregada mediante la media de las probabilidades de los dos clasificadores.
- Segmentacion en tres niveles (riesgo bajo, no seguro, riesgo alto) a partir de umbrales calibrados en validacion.
- Extraccion de senales de fraude a partir de campos estructurados de la oferta (titulo, empresa, requisitos, beneficios, descripcion).
- Normalizacion de entidades sensibles (URL, email, telefono) antes de la clasificacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- Incluye un indice de validacion cruzada con embeddings de all-MiniLM-L6-v2 y puntuaciones para busqueda de casos similares.

## Casos de uso

- Moderacion de portales de empleo: integrar el clasificador en el flujo de publicacion para marcar ofertas sospechosas antes de su aprobacion, usando el estado "riesgo alto" como cola de revision prioritaria y el estado "no seguro" como segunda cola.
- Filtro previo en agregadores y bolsas de trabajo: aplicar el modelo sobre el texto normalizado de cada oferta para reducir el volumen que llega a los moderadores humanos, con un coste de inferencia muy bajo al ser un encoder de 66 millones de parametros.
- Alerta al candidato en interfaces de busqueda: mostrar un aviso de riesgo en la ficha de la oferta cuando la puntuacion supera el umbral alto, con la precision de 0,75 documentada en test como referencia.
- Investigacion academica sobre fraude laboral: reutilizar el split agrupado, los umbrales y el indice de validacion cruzada para reproducir o comparar metodos de deteccion con un baseline lineal y un encoder afinado.
- Analisis retrospectivo de campanas de fraude: procesar lotes historicos de ofertas y ordenar por riesgo agregado para identificar patrones de empresas o estilos de redaccion recurrentes.
- Enriquecimiento de pipelines de threat intelligence: combinar la puntuacion del modelo con los embeddings de all-MiniLM-L6-v2 del indice para agrupar ofertas similares y detectar campanas coordinadas.
- Prototipado rapido en Streamlit: desplegar la aplicacion de demostracion o una variante propia con el pipeline joblib y el modelo safetensors sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card. Validacion: 2.344 ofertas, 103 fraudulentas. Test: 2.345 ofertas, 104 fraudulentas, evaluado una sola vez.

| Evaluador | PR-AUC validacion | PR-AUC test |
|---|---|---|
| TF-IDF + regresion logistica | 0,676 | 0,595 |
| DistilBERT | 0,713 | 0,604 |
| Media (usada por la app) | 0,744 | 0,630 |

Rendimiento operativo con los umbrales de validacion:

| Metrica | Validacion | Test |
|---|---|---|
| Fraudulentas en zona de riesgo alto | 64 por ciento (precision 0,80) | 49 por ciento (precision 0,75) |
| Fraudulentas por encima del umbral de riesgo bajo | No disponible | 84,6 por ciento |
| Ofertas en estado "no seguro" | 13 por ciento | 13,5 por ciento |
| Fraudulentas en zona de riesgo bajo | 15 de 103 | No disponible |

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en fp32 para DistilBERT (66 millones de parametros, aproximadamente 260 MB de pesos) mas overhead de activaciones; el baseline joblib se ejecuta en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento documentado se completo en una RTX 4060 en unos 8 minutos.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch con Transformers para el encoder, scikit-learn con joblib para el baseline, y Streamlit para la demo; no se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama, que no aplican a un encoder de clasificacion.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo y la longitud maxima de 512 tokens, se espera un throughput alto en GPU y aceptable en CPU por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JobGuard (este) | Aproximadamente 66 M (DistilBERT) + baseline lineal | 512 tokens (encoder) | Clasificacion de fraude en ofertas de empleo | MIT | Hugging Face, 0 descargas |
| DistilBERT base sin afinar | Aproximadamente 66 M | 512 tokens | Clasificacion generica (requiere afinado) | Apache 2.0 | Ampliamente disponible |
| TF-IDF + regresion logistica (baseline incluido) | Modelo lineal disperso | Documento completo | Clasificacion de texto | MIT (en este repo) | Incluido en el repositorio |
| all-MiniLM-L6-v2 (usado en el indice CV) | Aproximadamente 22 M | 256 tokens | Embeddings de frases | Apache 2.0 | Ampliamente disponible |

No se dispone de comparaciones publicadas frente a otros detectores especificos de fraude laboral en la informacion proporcionada.

## Limitaciones y advertencias

- Las ofertas fraudulentas con un perfil de empresa creible y completo son el caso mas dificil: PR-AUC de validacion de 0,17 en ese subconjunto frente a 0,90 cuando el perfil de empresa esta vacio.
- Entrenado con ofertas en ingles de 2012-2014; los estilos de fraude mas recientes pueden diferir y degradar el rendimiento.
- DistilBERT solo lee los primeros 512 tokens; el pipeline TF-IDF si procesa el documento completo, lo que genera asimetria entre ambos evaluadores.
- El rendimiento cae de validacion a test (PR-AUC 0,744 frente a 0,630), lo que sugiere cierta sobreoptimizacion de los umbrales en validacion.
- Es una estimacion de riesgo para revision humana, no un sistema de decision automatica; no debe usarse para rechazar ofertas sin intervencion.
- Solo soporta ingles; no se documenta comportamiento en otros idiomas.
- Sesgos no documentados: no se detalla analisis de sesgo por sector, geografia o tipo de empresa.
- Licencia MIT permite uso comercial, pero el dataset EMSCAD es de 2012-2014 y la calidad en dominios actuales no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1Mood/jobguard-models
- Aplicacion web (Streamlit): https://berketurk-jobguard-fake-jobs.streamlit.app
- Repositorio de codigo y metodo: https://github.com/BerkeArdaTurk21/jobguard
- Dataset EMSCAD (University of the Aegean): no disponible enlace directo en la informacion proporcionada
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
