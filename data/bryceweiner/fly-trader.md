# bryceweiner/fly-trader

## Resumen

fly-trader es un sistema de trading automatico de memecoins desarrollado por bryceweiner que combina un modelo de red neuronal basado en el conectoma del cerebro central de la mosca de la fruta (*Drosophila melanogaster*, dataset FlyWire, 41.756 neuronas) con un selector de gradient boosting que actua como profesor. El modelo opera en Solana (y opcionalmente en Robinhood Chain) comprando tokens que han graduado de pump.fun al menos seis horas antes, manteniendolos entre dos y cuatro horas y vendiendolos. No es un modelo de lenguaje: es un agente de reinforcement learning aplicado a mercados financieros adversarios.

La arquitectura es una red de tasa (rate network) sobre las sinapsis reales con signo del conectoma, donde el cuerpo de hongo (mushroom body) aprende una correccion sobre la prediccion del selector mediante las recompensas de las operaciones, pudiendo vetar compras que ha aprendido a desconfiar. El repositorio ocupa 1,3 GB e incluye el motor de trading, su consola, el modelo entrenado, el selector docente y el conectoma subyacente.

Su relevancia actual es doble: por un lado, demuestra el uso de conectomas biologicos como sustrato computacional en produccion; por otro, ilustra los riesgos de los agentes autonomos que firman transacciones reales, con salvaguardas explicitas (simulacion previa, limites por operacion, dia y minuto, kill switch al 20 % de drawdown, circuit breaker tras tres fallos consecutivos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de tasa sobre conectoma FlyWire de *Drosophila* (cerebro central, 41.756 neuronas) con sinapsis reales con signo; selector docente de gradient boosting |
| Parametros totales | no disponible (el conectoma incluye del orden de un millon de sinapsis segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre ventanas de velas de 1 minuto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio PyTorch de 1,3 GB; pesos descargados durante la instalacion) |

## Arquitectura y entrenamiento

El nucleo es una red de tasa construida sobre el conectoma del cerebro central de la mosca de la fruta publicado por FlyWire, con 41.756 neuronas y sus sinapsis reales con signo. El modelo arranca como el selector de gradient boosting que lo entreno: puntua cada token con la prediccion del selector sobre su retorno neto. A partir de ahi, las sinapsis KC→MBON del cuerpo de hongo se ajustan con las recompensas de las operaciones reales, aprendiendo una correccion sobre esa prediccion y pudiendo vetar compras que el selector propone pero que la mosca ha aprendido a desconfiar.

El entrenamiento del selector se realizo sobre unos pocos meses de datos, segun la propia model card. El forward pass de la mosca es un scatter ligado a memoria sobre aproximadamente un millon de sinapsis, por lo que rinde de forma similar con 16 hilos de CPU que con GPU. El sistema incluye un modo paper (simulado) que se activa por defecto hasta acumular 20 operaciones cerradas, momento en el que pasa a operar con la cartera real si esta financiada y las claves estan presentes.

## Capacidades

- Puntuacion por minuto de todos los tokens de PumpSwap graduados de pump.fun con al menos seis horas de historial, a partir de velas de 1 minuto en vivo.
- Seleccion de compras segun la estrategia, linea de compra y filtros del selector docente.
- Dimensionamiento de posicion identico al del selector: un cuarto de la apuesta de crecimiento optimo para su banda de puntuacion, con tope.
- Aprendizaje en linea de una correccion sobre la prediccion del selector a partir de las recompensas de las operaciones, con capacidad de veto.
- Ejecucion de swaps exclusivamente a traves de rutas propias de Jupiter, con simulacion previa de cada transaccion.
- Verificacion previa a la firma: rechazo si la operacion gastaria mas de lo ordenado, entregaria el token fuera de la cartera, tocaria otra posicion o devolveria mucho menos valor del que cuesta.
- Limites de compra por operacion, por dia y por minuto.
- Salvaguardas operativas: kill switch al 20 % por debajo del pico de la cartera, circuit breaker tras tres transacciones fallidas consecutivas, parada de entradas con feed de mercado obsoleto y pausa si las ejecuciones reales se desvian mas de 2 puntos por operacion respecto al espejo paper en 50 operaciones.
- Modo paper automatico hasta 20 operaciones cerradas y cuando la cartera no esta financiada o falta una clave.
- Visualizacion 3D del cerebro de la mosca en la consola: neuronas iluminadas por la puntuacion del minuto y sinapsis modificadas por aprendizaje dibujadas como lineas.
- Soporte opcional de Robinhood Chain mediante Envio HyperSync.

## Casos de uso

- Trading automatizado de memecoins en Solana: el sistema puntua cada minuto los tokens graduados de pump.fun con historial suficiente y ejecuta compras y ventas segun la estrategia del selector, con posiciones de dos a cuatro horas. Adecuado para experimentacion controlada con capital acotado (0,5 SOL en la configuracion recomendada).
- Investigacion sobre conectomas como sustrato computacional: permite observar como un circuito biologico real aprende correcciones sobre un predictor supervisado en un entorno adversarial, con la visualizacion 3D como herramienta de inspeccion.
- Estudio de salvaguardas en agentes autonomos financieros: el codigo del firmante implementa simulacion previa, verificacion de destinatario y limites de gasto, un caso practico para disenar pipelines de firma segura.
- Despliegue en infraestructura de bajo coste: al ser un scatter ligado a memoria, rinde de forma comparable en 16 hilos de CPU y en GPU, lo que permite ejecutarlo en un servidor sin acelerador dedicado.
- Evaluacion de estrategias en modo paper: el modo simulado por defecto y el espejo paper permiten medir la estrategia antes de arriesgar capital, comparando llenados reales frente a simulados.
- Monitorizacion y operacion multi-cadena: con Robinhood Chain activado mediante token de Envio, el mismo motor puede operar en dos redes, util para estudiar diferencias de liquidez y microestructura entre ambas.
- Docencia sobre riesgo financiero: el aviso explicito de perdida total y los topes de capital lo convierten en un ejemplo didactico de agente con limites duros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el forward pass es un scatter ligado a memoria y la model card no publica cifras de VRAM.
- CPU: cualquier CPU de 64 bits; el modelo puntua de forma aproximadamente equivalente con 16 hilos de CPU que con GPU.
- GPU: se usa NVIDIA o AMD cuando se arranca con el override de CUDA o ROCm. Las GPU de Apple no son accesibles desde dentro de Docker.
- Almacenamiento: unos 2 GB para la imagen y la base de datos; Robinhood Chain anade unos 30 GB para su historial completo.
- Despliegue: Docker (Desktop en macOS y Windows, Engine con Compose v2 en Linux); en Windows se requiere WSL 2 segun INSTALL.md.
- Dependencias externas: clave de API de Helius (el nivel gratuito basta) y clave de API de Jupiter; opcionalmente un segundo RPC de Solana como `SIGNER_RPC_URL`. Para Robinhood Chain, token de API de Envio HyperSync.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes de trading basados en conectomas o sistemas de trading automatico de memecoins con sustrato biologico).

## Limitaciones y advertencias

- Riesgo de perdida total: el software firma transacciones reales desde una cartera financiada y puede perder todo su contenido rapidamente, segun advierte el propio autor.
- Entrenamiento con pocos meses de datos en un mercado adversarial y cambiante; el rendimiento pasado no garantiza resultados futuros.
- No es asesoramiento financiero ni una promesa de rentabilidad.
- Debe ejecutarse solo con dinero que se pueda perder por completo y en una cartera dedicada exclusivamente a ello.
- La licencia MIT no ofrece garantia de ningun tipo.
- Dependencia de servicios externos (Helius, Jupiter, Envio) cuyas condiciones, cuotas y disponibilidad pueden cambiar.
- La clave privada se guarda en el archivo `.env`, que es la unica copia; su perdida o filtracion compromete la cartera.
- Robinhood Chain esta desactivado por defecto y su indexacion requiere un token de Envio; el RPC publico de esa cadena es demasiado lento para indexar su historial.
- El paso a operaciones reales es automatico tras 20 operaciones cerradas en paper si la cartera esta financiada, lo que exige supervision humana durante la fase inicial.
- Sesgos conocidos y tasas de alucinacion: no disponibles en el contexto de este sistema.
- Limitaciones de idioma: no aplica, al no ser un modelo linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bryceweiner/fly-trader
- Repositorio (rama distribution): https://github.com/bryceweiner/fly-trader
- Panel de Helius: https://dashboard.helius.dev
- Portal de Jupiter: https://portal.jup.ag
- Panel de tokens de Envio: https://envio.dev/app/api-tokens
- Precios de Envio HyperSync: https://envio.dev/pricing/hypersync
