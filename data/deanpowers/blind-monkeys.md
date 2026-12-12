# deanpowers/blind-monkeys

## Resumen

Blind Monkeys es un repositorio alojado en Hugging Face bajo el identificador `deanpowers/blind-monkeys` que, segun su model card, no contiene un modelo de aprendizaje automatico sino una herramienta web de analisis de criptomonedas. La descripcion del autor indica que el proyecto escanea 100 criptomonedas mediante una puntuacion compuesta (Z-score, momentum, volatilidad, RSI) y muestra en tiempo real el rendimiento de un bot de futuros de Bybit. El servicio esta desplegado en blindmonkeys.org.

La implementacion descrita se basa en Python 3.9, Flask y gunicorn, con integraciones contra las API de Bybit v5, CoinGecko, FRED y alternative.me, y despliegue en Google Cloud Run con persistencia en Google Cloud Storage. No se declara ninguna arquitectura de red neuronal, ningun conjunto de pesos, ni ningun proceso de entrenamiento.

Dado que la ficha de Hugging Face no contiene pesos, tokenizador, configuracion de modelo ni pipeline asociado, los apartados tecnicos de esta ficha se limitan a reflejar la informacion disponible y a marcar como "no disponible" todo aquello que no consta. La relevancia de esta entrada, por tanto, es la de un proyecto de codigo (aplicacion de analisis financiero) publicado en un repositorio de modelos, no la de un modelo de lenguaje evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio describe una aplicacion web Flask, no una arquitectura de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | no disponible (no se publican pesos; el codigo se distribuye via repositorio git en sr.ht) |

## Arquitectura y entrenamiento

La model card no describe ninguna arquitectura de modelo ni proceso de entrenamiento. Lo que detalla es la arquitectura de un servicio web: una aplicacion Flask servida con gunicorn, desplegada en Google Cloud Run, que lee datos persistentes desde Google Cloud Storage. Un trabajo cron local basado en launchd, ejecutado en la maquina del operador, consulta cada cinco minutos la API v5 de Bybit y publica los resultados en el bucket de GCS; Cloud Run lee ese bucket en cada peticion. Las claves de la API de Bybit residen unicamente en la maquina del operador y nunca en la nube, segun el autor.

Las fuentes de datos externas son CoinGecko (metadatos y OHLC de criptomonedas), FRED (rendimientos del Tesoro y VIX) y alternative.me (indice Fear & Greed). La logica de seleccion se describe como una puntuacion compuesta que combina Z-score, momentum, volatilidad y RSI sobre un universo de 100 criptomonedas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO, porque no existe un modelo entrenado en el sentido habitual del termino.

## Capacidades

- Escaneo y ranking de 100 criptomonedas mediante puntuacion compuesta (Z-score, momentum, volatilidad, RSI), con marcado de candidatos de compra.
- Visualizacion de datos de mercado en vivo: precios, variacion a 24 horas, 7 dias y 30 dias, situaciones de contango y backwardation, e indicadores macro (bono del Tesoro a 10 anos, indice Fear & Greed, VIX).
- Seguimiento del rendimiento (P&L) de un bot de futuros de Bybit real, actualizado cada cinco minutos.
- Transparencia de datos: todos los visitantes ven las mismas cifras en tiempo real.
- Alertas opcionales por Telegram para los escaneos (variables `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID`).
- No ejecuta operaciones por cuenta del usuario, no custodia fondos y no constituye asesoramiento financiero, segun el propio autor.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Monitorizacion de mercado cripto: la aplicacion permite consultar un ranking de 100 monedas ordenado por una puntuacion compuesta, util para un analista que quiera filtrar rapidamente candidatos antes de un analisis manual mas profundo.
- Seguimiento de la estrategia de un bot de futuros: al publicar el P&L real de un bot de Bybit actualizado cada cinco minutos, sirve para auditar el comportamiento de una estrategia en produccion sin depender de capturas de pantalla del operador.
- Contexto macro en la toma de decisiones: la integracion con FRED (rendimiento del bono a 10 anos y VIX) y con el indice Fear & Greed permite situar las senales de criptomonedas en un marco de apetito de riesgo mas amplio.
- Alertas automatizadas: mediante la integracion con Telegram, un usuario puede recibir notificaciones de los escaneos periodicos en lugar de consultar la web manualmente.
- Despliegue de una instancia propia: al estar publicado el codigo y ser la licencia MIT, un desarrollador puede clonar el repositorio, configurar sus claves de FRED y ejecutarlo en local o en Cloud Run para uso personal o educativo.
- Material docente: el proyecto ilustra un patron de separacion de secretos (claves de API solo en local, datos publicados a traves de un bucket) que puede usarse como ejemplo en formacion sobre despliegue seguro de servicios con credenciales de terceros.
- Prototipado de paneles financieros: la combinacion Flask + gunicorn + Cloud Run + GCS sirve como plantilla para construir cuadros de mando con datos externos y actualizacion periodica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion de modelos (MMLU, HumanEval, GSM8K ni similares), coherente con el hecho de que el repositorio no contiene un modelo de aprendizaje automatico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, al no existir pesos de modelo que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Entorno de ejecucion descrito: Python 3.9 o superior, Flask, gunicorn y una clave gratuita de la API de FRED; el despliegue de referencia usa Google Cloud Run y Google Cloud Storage.
- Opciones de despliegue: ejecucion local mediante `./run_local.sh` (servicio en `http://localhost:8080`) o despliegue en Google Cloud Run. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no resultan aplicables.
- Latencia y throughput: no disponibles. La unica referencia temporal es la actualizacion de datos del bot cada cinco minutos y un trabajo de escaneo horario protegido por `CRON_SECRET`.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque el repositorio no contiene un modelo de aprendizaje automatico, sino una aplicacion web de analisis de criptomonedas; la comparacion con modelos de lenguaje u otros modelos de Hugging Face carece de sentido en estos terminos.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no procesa lenguaje natural; cualquier expectativa de uso como modelo de lenguaje es infundada.
- Riesgo financiero: la propia model card advierte de que la herramienta no es asesoramiento financiero, no garantiza beneficios y no se responsabiliza de perdidas; el trading de futuros con apalancamiento puede producir perdidas superiores al capital inicial.
- Dependencia de servicios de terceros: el funcionamiento requiere las API de Bybit, CoinGecko, FRED y alternative.me; una caida, un cambio de condiciones o un limite de cuota en cualquiera de ellas degrada la aplicacion.
- Exposicion de credenciales: el diseno mantiene las claves de Bybit solo en la maquina del operador, pero el resto de secretos (`FRED_API_KEY`, `FLASK_SECRET`, `TELEGRAM_BOT_TOKEN`, `CRON_SECRET`) deben gestionarse con cuidado; la model card advierte explicitamente de no commitear el fichero `.env`.
- Datos de Hugging Face incompletos: el campo de licencia, los idiomas y el pipeline figuran como no disponibles en la plataforma, aunque la model card declara licencia MIT; conviene verificar el fichero LICENSE del repositorio antes de reutilizar el codigo.
- Sin actividad comunitaria: cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks ni evaluaciones independientes; no hay evidencia externa sobre la calidad de las senales generadas.
- Fecha de creacion futura: los metadatos indican creacion en 2026-11-05 y actualizacion en 2026-11-07, lo que conviene contrastar con la fecha real de consulta.
- Ambito geografico y regulatorio: no se detalla el tratamiento regulatorio de las senales ni de los datos mostrados en distintas jurisdicciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deanpowers/blind-monkeys
- Sitio del proyecto: https://blindmonkeys.org
- Historial del bot: https://blindmonkeys.org/dart-performance
- Codigo fuente (git): https://git.sr.ht/~deanpowers/blind-monkeys
- Claves de la API de FRED: https://fredaccount.stlouisfed.org/apikeys
