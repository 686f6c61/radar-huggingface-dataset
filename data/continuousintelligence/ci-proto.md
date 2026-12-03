# ContinuousIntelligence/ci-proto

## Resumen

ci-proto es un modelo fundacional de series temporales desarrollado por Continuous Intelligence Limited, disenado para realizar pronosticos probabilisticos zero-shot. A diferencia de los modelos de lenguaje, su entrada son series temporales (una o varias) y su salida son nueve cuantiles entre 0,1 y 0,9 para cada paso de pronostico, lo que permite cuantificar la incertidumbre de forma nativa. El modelo se presenta como el numero uno en fev-bench, un benchmark de 100 tareas de pronostico evaluadas con scaled quantile loss.

El modelo tiene 167 millones de parametros y destaca por una ventana de contexto de mas de 2 millones de pasos temporales, lo que segun el autor supone 64 veces mas historia que cualquier otro modelo fundacional de series temporales. Soporta pronostico multivariante, covariables pasadas y futuras, marcas temporales y series relacionadas, y puede ejecutarse tanto en CPU como en GPU a traves de una misma API de Python.

Es relevante porque ataca un problema recurrente en la practica del pronostico industrial y financiero: la necesidad de reentrenar modelos especificos por serie. ci-proto apuesta por el paradigma fundacional (un modelo, muchas series, sin ajuste fino) combinado con pronostico probabilistico y contextos muy largos, lo que lo posiciona para casos donde la historia disponible es extensa y la incertidumbre debe comunicarse de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles de arquitectura no publicados) |
| Parametros totales | 167M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | mas de 2 millones de pasos temporales (checkpoints para hasta 16.384 pasos y para historias mas largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales; no procesa texto) |
| Licencia | ci-proto Code and Model Licence (licencia propia, categorizada como "other") |
| Formato de pesos | `model.ckpt`, `model-long.ckpt` (checkpoints), mas `tta.json` y `config.json` |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna (tipo de transformer, mecanismos de atencion, diseno del encoder de series o del cabezal de cuantiles). La model card solo indica que se trata de un modelo fundacional preentrenado para pronostico probabilistico zero-shot. Si se explicita que el modelo maneja entradas compuestas por una o varias series objetivo, covariables pasadas y futuras, marcas temporales y series relacionadas, y que produce nueve cuantiles (0,1 a 0,9) por cada objetivo y paso de pronostico.

El entrenamiento se realizo sobre "un corpus amplio de series temporales reales y sinteticas", sin especificar numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento (concepto, por otra parte, poco aplicable a este dominio). La evaluacion se hizo en modo zero-shot sobre las 100 tareas de fev-bench, aplicando el preprocesado y la calibracion liberados en `tta.json` y midiendo con scaled quantile loss. El repositorio incluye dos checkpoints: `model.ckpt` para historias de hasta 16.384 pasos y `model-long.ckpt` para historias mas largas, seleccionado automaticamente por la libreria.

## Capacidades

- Pronostico probabilistico zero-shot: genera nueve cuantiles (0,1 a 0,9) por paso de pronostico, lo que permite construir intervalos de confianza y bandas de incertidumbre anidadas.
- Pronostico multivariante: modela relaciones entre multiples senales para mejorar la precision del pronostico.
- Contexto muy largo: procesa historias de mas de 2 millones de pasos temporales, con un checkpoint especifico para historias superiores a 16.384 pasos.
- Covariables: admite covariables pasadas y futuras, entradas categoricas, marcas temporales y series relacionadas.
- Manejo de datos faltantes: el notebook de ejemplo documenta el pronostico a traves de datos ausentes.
- Ejecucion en CPU y GPU mediante la misma API de Python.
- No soporta generacion de texto, codigo, vision ni tool calling: es un modelo estrictamente numerico para series temporales.

## Casos de uso

- Planificacion de demanda energetica: dado el historial horario de consumo de un edificio o de una subestacion (potencialmente anos de datos gracias al contexto de mas de 2 millones de pasos), el modelo genera bandas de incertidumbre para las proximas horas o dias, utiles para dimensionar reservas y compras en mercados mayoristas.
- Gestion de inventario y cadena de suministro: pronostico de ventas por producto con covariables como promociones, festivos y precios futuros; los cuantiles permiten fijar niveles de stock de seguridad en funcion del coste de rotura.
- Prediccion de trafico y movilidad: el ejemplo de la model card (alquiler de bicicletas en Washington D.C.) es directamente extrapolable a conteos de trafico, afluencia en transporte publico o uso de flotas, con horizonte horario y bandas de confianza.
- Monitorizacion industrial y mantenimiento predictivo: pronostico multivariante de sensores (temperatura, vibracion, presion) para detectar desviaciones respecto a la banda esperada y disparar alertas antes de una averia.
- Pronostico financiero y de riesgo: proyeccion de series de volatilidad, volumen o indicadores macro con intervalos cuantilicos, adecuado para escenarios de stress donde importa la cola de la distribucion.
- Planificacion de capacidad en infraestructura TI: prevision de peticiones por servicio o consumo de recursos con series relacionadas (por ejemplo, latencia y trafico), aprovechando el soporte multivariante para capturar correlaciones.
- Investigacion en series temporales: uso como baseline fundacional zero-shot frente a modelos ajustados por tarea, gracias a la evaluacion publicada en fev-bench y a la API de Python.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| fev-bench (100 tareas, zero-shot) | Numero 1 segun el autor | Metrica: scaled quantile loss; evaluacion con preprocesado y calibracion de `tta.json` |
| Valores numericos por tarea | no disponible | La model card solo muestra una grafica comparativa sin cifras en texto |

No se han publicado en la informacion disponible los valores numericos concretos de scaled quantile loss ni comparaciones tabuladas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; con 167M de parametros, los pesos en precision completa rondan los 0,67 GB, y el repositorio completo ocupa 1,3 GB (incluye dos checkpoints y ficheros auxiliares).
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia poder alojar el modelo; el checkpoint largo y contextos de millones de pasos pueden elevar el consumo de memoria por activaciones.
- CPU: soportada oficialmente mediante la misma API de Python, segun la model card.
- Opciones de despliegue: libreria propia `continuousintelligence` (instalable con `pip install continuousintelligence`, Python 3.10 a 3.14). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ci-proto | 167M | mas de 2 millones de pasos | Fundacional, probabilistico, multivariante | ci-proto Code and Model Licence | Hugging Face, 7.143 descargas |
| Otros modelos fundacionales de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que ci-proto lidera fev-bench y que su contexto es 64 veces mayor que el de cualquier otro modelo fundacional de series temporales, pero no nombra ni tabula los modelos comparados. No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Sesgos: no documentados. Al entrenarse con series reales, puede heredar sesgos de los dominios sobrerrepresentados en el corpus (no se detalla su composicion).
- Alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir pronosticos poco fiables en regimenes sin precedente en entrenamiento (cambios estructurales, eventos extremos).
- Calibracion: los resultados publicados dependen del preprocesado y la calibracion de `tta.json`; usos sin ese pipeline pueden degradar la calidad de los cuantiles.
- Contexto e idioma: no procesa texto ni idiomas; la limitacion relevante es la longitud de la historia y la disponibilidad de covariables futuras.
- Licencia: se trata de una licencia propia ("ci-proto Code and Model Licence"), no una licencia open source estandar. Es imprescindible revisar el fichero `LICENCE` antes de cualquier uso comercial; la informacion disponible no detalla condiciones de redistribucion ni de uso en produccion.
- Documentacion tecnica escasa: no se publican detalles de arquitectura, datos de entrenamiento ni cifras de benchmarks, lo que dificulta la reproducibilidad y la auditoria.
- Madurez: el modelo se presenta como "un primer vistazo" al enfoque del autor, con una proxima version anunciada; conviene tratarlo como tecnologia emergente en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ContinuousIntelligence/ci-proto
- Licencia: https://huggingface.co/ContinuousIntelligence/ci-proto/blob/main/LICENCE
- Repositorio y documentacion de uso: https://github.com/continuousintelligence/ci
- Notebook de ejemplo (walkthrough): https://github.com/continuousintelligence/ci/blob/main/examples/walkthrough.ipynb
- Leaderboard de fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Lista de espera del proximo release: https://www.continuousintelligence.co.uk/waitlist
- Programa Design Partner: https://docs.google.com/forms/d/e/1FAIpQLSdn59prmnz5KpJtVQlyo1FFGLA_YgIB93Z5E5pVIvpTYBnFuw/viewform
- Dataset de ejemplo (Bike Sharing, UCI): https://doi.org/10.24432/C5W894
