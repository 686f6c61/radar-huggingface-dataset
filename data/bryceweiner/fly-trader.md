# bryceweiner/fly-trader

## Resumen

`fly-trader` (ID de Hugging Face: `bryceweiner/fly-trader`) es un sistema de trading automatico de criptomonedas que combina un modelo de red neuronal inspirado en el conectoma de la mosca de la fruta (*Drosophila melanogaster*) con un motor de ejecucion de operaciones en Solana y, de forma opcional, en Robinhood Chain y Elysium. Lo desarrolla el usuario `bryceweiner` y se publica bajo licencia MIT, con la etiqueta de pipeline `reinforcement-learning` y la libreria `pytorch`.

El componente de IA no es un transformer de lenguaje, sino una red de tasa construida sobre el conectoma del cerebro central de FlyWire (41.756 neuronas) con sus sinapsis con signo reales. Cada minuto puntua los tokens que se han graduado en pump.fun (y, si se activa, en Pons o Montra) prediciendo el retorno neto, y los cuerpos fungiformes (sinapsis KC→MBON) aprenden de las recompensas realizadas para ajustar y vetar entradas. El repositorio pesa 1,3 GB e incluye el motor de trading, una consola web, los modelos entrenados y el conectoma.

Su relevancia es doble: por un lado, es un ejemplo poco comun de aplicacion de neurociencia computacional (conectomica) a un problema de decision en tiempo real; por el otro, es un caso de estudio de riesgos, ya que el software firma transacciones reales con una cartera financiada por el usuario en un mercado adversarial como el de las memecoins.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de tasa sobre conectoma biologico (cerebro central de *Drosophila*, 41.756 neuronas, sinapsis con signo de FlyWire); aprendizaje por refuerzo en sinapsis KC→MBON del cuerpo fungiforme |
| Parametros totales | No disponible (el repositorio pesa 1,3 GB; no se detalla el numero de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (libreria declarada: PyTorch; no se especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

La arquitectura se describe como una red de tasa que opera sobre el conectoma del cerebro central de FlyWire, con 41.756 neuronas y conexiones sinápticas con signo real extraidas del conectoma de *Drosophila melanogaster*. Sobre esa estructura se anade un mecanismo de aprendizaje por refuerzo localizado en las sinapsis KC→MBON del cuerpo fungiforme (mushroom body), que se actualiza con las recompensas realizadas de cada operacion para modular las puntuaciones y vetar entradas.

El sistema evalua cada minuto todos los tokens elegibles graduados al menos seis horas antes, usando velas de un minuto en vivo, y el selector predice el retorno neto esperado de cada token. El entrenamiento se realizo sobre datos historicos; la model card no especifica numero de tokens, composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El aprendizaje se produce en produccion mediante la actualizacion de las sinapsis a partir de recompensas reales de trading.

## Capacidades

- Puntuacion automatica de tokens cada minuto a partir de velas de un minuto en vivo, con prediccion de retorno neto mediante el selector.
- Aprendizaje por refuerzo en linea sobre sinapsis KC→MBON para ajustar y vetar entradas segun recompensas realizadas.
- Ejecucion de operaciones en Solana mediante rutas Jupiter Metis exclusivamente, con simulacion previa a la firma.
- Verificacion de cada transaccion antes de firmarla: rechazo de debitos, destinatarios y cambios de holdings inesperados, y aplicacion de limites por operacion, diarios y por minuto.
- Gestion de riesgo integrada: interruptor de emergencia con liquidacion al superar un 20 % de drawdown desde el pico, cortacircuitos por fallos repetidos de transacciones y bloqueo de entradas cuando las fuentes de datos estan obsoletas.
- Operacion en modo papel mientras la cartera del bot este vacia y paso automatico a operacion real cuando se financia, dentro del margen de riesgo configurado.
- Soporte multicadena opcional: Solana por defecto y, previa activacion, Robinhood Chain (Pons) y Elysium (Montra), ambas con Elysium y Robinhood Chain desactivadas por defecto.
- Visualizacion 3D del cerebro de la mosca iluminado por la puntuacion del minuto y las actualizaciones de sinapsis aprendidas.
- No se documentan capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multietapa en el sentido de un LLM.

## Casos de uso

- Trading sistematico de memecoins en Solana: el sistema puntua cada minuto los tokens graduados en pump.fun con al menos seis horas de antiguedad, ejecuta compras mediante Jupiter Metis y mantiene las posiciones durante horas antes de vender, aplicando limites de riesgo configurables.
- Investigacion en neurociencia computacional aplicada: sirve como banco de pruebas para estudiar como un conectoma biologico real y reglas de aprendizaje localizadas (KC→MBON) se comportan en una tarea de decision financiera ruidosa y adversarial.
- Evaluacion de agentes de refuerzo en entornos reales: el sistema permite comparar modos papel y real con las mismas puntuaciones, aislando el efecto de la ejecucion y del slippage sobre el rendimiento del agente.
- Monitorizacion y auditoria de operaciones: el panel web en `http://127.0.0.1:8501` muestra operaciones en vivo, PnL, estado de riesgo y cartera, util para revisar decisiones y depurar el comportamiento del modelo.
- Prototipado de estrategias con limites de riesgo estrictos: los controles por operacion, diarios y por minuto, el interruptor por drawdown y el cortacircuitos permiten probar estrategias con una exposicion acotada.
- Operacion multicadena con control de proveedor de datos: al activar Robinhood Chain o Elysium con un token de Envio HyperSync se puede replicar la logica de puntuacion en otros mercados, compartiendo presupuesto de tasa de peticiones.
- Despliegue domestico autogestionado: las guias de instalacion con Docker Compose, WSL 2 y el lanzador de escritorio permiten ejecutar el sistema en un equipo con 16 GB de RAM y 5 GB de disco (40 GB si se activan cadenas adicionales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no detalla requisitos de GPU ni memoria de video.
- GPU recomendadas: no disponible; no se menciona ninguna GPU concreta (A100, H100, RTX 4090 u otras).
- Ejecucion en GPU de consumo: no disponible; el despliegue documentado se basa en Docker y no especifica aceleracion por GPU.
- Memoria RAM: 16 GB recomendados.
- Disco: 5 GB o mas libres solo para Solana; 40 GB o mas si se activa Robinhood Chain.
- Opciones de despliegue: Docker con Compose v2 (Desktop en macOS y Windows, Engine en Linux), script `./install.sh`, lanzador de escritorio firmado y notarizado para macOS (DMG) y Windows (EXE), y consola web en el puerto 8501.
- Dependencias externas: clave de API de Helius (el plan gratuito sirve), clave de API de Jupiter, RPC secundario opcional de Solana (`SIGNER_RPC_URL`) y token de API de Envio HyperSync si se activan Robinhood Chain o Elysium.
- Latencia y throughput estimados: no disponibles; la cadencia documentada es de puntuacion cada minuto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / escala | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `bryceweiner/fly-trader` | Red de tasa sobre conectoma + RL | 41.756 neuronas (conectoma FlyWire); parametros no disponibles | No disponible | No disponible (sin benchmarks publicados) | MIT | Hugging Face y GitHub |
| Bots de trading de memecoins en Solana (Jupiter, pump.fun) | Sistemas heuristicos o de reglas | No aplica | No aplica | No disponible | Variable | Repositorios publicos y servicios comerciales |
| Agentes RL para trading cripto (entornos tipo Gym) | Redes neuronales convencionales (MLP/transformer) | Depende del modelo | Variable | No disponible | Variable | Papers y repositorios abiertos |
| Modelos fundacionales de conectoma de *Drosophila* (p. ej. redes sobre el conectoma completo) | Modelos de conectomica | Millones de conexiones | No aplica | No disponible | Variable | Publicaciones y repositorios academicos |

No se dispone de modelos directamente comparables con datos verificables de rendimiento; la comparativa anterior es cualitativa y se basa en categorias de sistemas, no en mediciones conjuntas.

## Limitaciones y advertencias

- Riesgo financiero grave: el software firma transacciones reales desde una cartera que el usuario financia; la propia model card advierte de que se puede perder todo el saldo de esa cartera rapidamente. El mercado es adversarial y cambiante, y el modelo se entreno con datos historicos.
- No es asesoramiento financiero ni promesa de rentabilidad. Debe ejecutarse solo con dinero que se pueda perder por completo y en una cartera dedicada exclusivamente a este fin.
- La operacion en vivo esta activada por defecto (`LIVE_ENABLED=1` y `LIVE_WITHOUT_HANDOVER=1`): con la cartera vacia se opera en papel, pero al financiarla se pasa automaticamente a operacion real dentro de los limites de riesgo configurados.
- Interruptor de emergencia por drawdown del 20 % desde el pico, con liquidacion de posiciones abiertas por defecto (`KILL_SWITCH_LIQUIDATE=1`); los fallos repetidos de transacciones activan un cortacircuitos y las fuentes de datos obsoletas bloquean entradas.
- Gestion de claves criticada: la clave privada de la cartera se guarda en `.env`, y la documentacion pide copia de seguridad en USB sin conexion o gestor de contrasenas, evitando servicios en la nube (OneDrive, iCloud, Dropbox).
- Sesgos conocidos: no disponibles; no se documentan sesgos del modelo ni su comportamiento en distribuciones de mercado distintas a las del entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de un modelo de lenguaje, pero si existe un riesgo analogo de sobreajuste a patrones historicos de pump.fun que no se generalicen a mercados futuros.
- Limitaciones de contexto o idioma: no disponibles; no se documentan ventanas de contexto, idiomas ni cobertura geografica.
- Licencia MIT sin garantia de ningun tipo; permite uso comercial, pero el usuario asume toda la responsabilidad legal y financiera.
- Dependencias operativas: se necesitan claves de API de Helius y Jupiter, y el precio de estas, los limites de tasa y la continuidad de los proveedores pueden afectar al funcionamiento. Robinhood Chain y Elysium estan desactivadas por defecto y requieren un token de Envio HyperSync; ambas comparten presupuesto de tasa de peticiones.
- El repositorio ocupa 1,3 GB y el despliegue recomendado exige 16 GB de RAM, lo que puede ser restrictivo en equipos modestos.
- No se documentan benchmarks, parametros exactos, cuantizaciones ni formatos de pesos, lo que dificulta evaluar el modelo de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bryceweiner/fly-trader
- Sitio del proyecto: https://fly-trader.app
- Descargas e instalacion paso a paso: https://fly-trader.app/downloads.html
- Comunidad en X: https://x.com/i/communities/2038854012578173030
- Guia de configuracion y cuentas: `docs/SETUP_GUIDE.md` (en el repositorio)
- Guia de instalacion en Windows con WSL 2: `INSTALL.md` (en el repositorio)
- Consola de la aplicacion (`launcher/`): `launcher/README.md` (en el repositorio)
- Repositorio en GitHub (rama `distribution`): https://github.com/bryceweiner/fly-trader
- Releases de GitHub: https://github.com/bryceweiner/fly-trader/releases/latest
- Panel de Helius: https://dashboard.helius.dev
- Portal de Jupiter: https://portal.jup.ag
- Panel de tokens de API de Envio: https://envio.dev/app/api-tokens
