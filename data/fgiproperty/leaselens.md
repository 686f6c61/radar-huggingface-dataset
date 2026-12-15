# FGIProperty/leaselens

## Resumen

LeaseLens es un repositorio publicado en Hugging Face bajo el identificador `FGIProperty/leaselens` que, segun su model card, no contiene un modelo de lenguaje entrenado, sino el codigo fuente completo de una aplicacion web de revision de contratos de alquiler para propietarios, agentes inmobiliarios y gestores de propiedades en Sudafrica. La aplicacion permite subir un contrato de arrendamiento residencial en PDF, Word o texto plano y obtener en segundos los terminos clave, una lista de comprobacion de clausulas y fragmentos de redaccion sospechosos.

El sistema combina un motor de reglas determinista (gratuito, ejecutado en CPU) con una revision por IA clausula a clausula para usuarios de pago, delegada en un modelo de codigo abierto servido a traves de Hugging Face Inference Providers. La arquitectura es una aplicacion FastAPI empaquetada en Docker y desplegada en Render, con SQLite como base de datos, Paystack como pasarela de pago principal y Stripe como alternativa opcional.

Su relevancia actual es la de un ejemplo de producto SaaS vertical que integra inferencia de LLM de terceros como funcionalidad premium, con separacion explicita entre coste de servicio del nivel gratuito (nulo) y coste de inferencia del nivel de pago. No se publica informacion sobre el modelo concreto utilizado para la revision por IA, ni sobre parametros, arquitectura o licencia del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene una aplicacion FastAPI, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se distribuyen pesos; el repositorio contiene codigo de aplicacion) |

## Arquitectura y entrenamiento

El repositorio describe una arquitectura de aplicacion web, no de modelo. El componente principal es un servidor FastAPI (`app/main.py`) ejecutado en un contenedor Docker sobre el servicio web gratuito de Render. Expone las rutas `/` (pagina de aterrizaje con SEO y precios), `/app` (herramienta de subida, escaneo e informe), `/api/*` (registro, escaneo, pago y gestion de suscripciones), `/paystack/webhook` (eventos firmados de Paystack que actualizan planes e ingresos), `/billing/callback` (activacion inmediata de Pro tras el pago), `/stripe/webhook` (pasarela alternativa opcional), `/admin` (panel de operador con autenticacion HTTP Basic mediante `ADMIN_PASSWORD`) y `/health` (sonda de disponibilidad).

El analisis se reparte entre `app/analyzer.py`, que contiene el motor de reglas gratuito y la revision mediante LLM de Hugging Face para el nivel Pro con respaldo automatico, y `app/payments/`, que implementa las pasarelas Paystack y Stripe sobre una logica de facturacion compartida e idempotente. `app/tasks.py` gestiona latidos, comprobaciones de dependencias, copias de seguridad disparadas por cambios hacia un dataset privado de Hugging Face y purga de datos. `app/db.py` usa SQLite para cuentas, contadores, registros y eventos de facturacion, y segun la model card nunca almacena documentos.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, porque el repositorio no entrena ningun modelo. La unica innovacion tecnica descrita es la separacion entre motor de reglas y revision por LLM, con respaldo automatico cuando la inferencia no esta disponible, y el modelo de negocio asociado: el nivel gratuito (10 escaneos rapidos al mes) no consume creditos de inferencia, mientras que el nivel Pro (escaneos ilimitados y 100 revisiones por IA al mes) es el unico que incurre en coste de inferencia.

## Capacidades

- Revision de contratos de arrendamiento residencial en formato PDF, Word o texto plano.
- Extraccion de terminos clave del contrato.
- Generacion de una lista de comprobacion de clausulas.
- Deteccion de redaccion sospechosa o clausulas que requieren revision.
- Revision clausula a clausula mediante un modelo de codigo abierto servido por Hugging Face Inference Providers, exclusiva del nivel Pro.
- Motor de reglas determinista para el nivel gratuito, ejecutado en CPU.
- Respaldo automatico a un motor alternativo si la inferencia por IA falla.
- Gestion de cuentas, cuotas mensuales y suscripciones con Paystack y Stripe.
- Panel de administracion con autenticacion HTTP Basic.
- Copias de seguridad privadas en un dataset de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Revision rapida de contratos para propietarios: el propietario sube el contrato en PDF y obtiene en segundos los terminos clave y las clausulas marcadas para revisar, sin coste de inferencia en el nivel gratuito.
- Revision clausula a clausula para agentes inmobiliarios: con el plan Pro, el agente obtiene un analisis detallado de cada clausula generado por un LLM, util para preparar respuestas a inquilinos antes de firmar.
- Deteccion de clausulas abusivas o sospechosas: el motor de reglas y la revision por IA senalan redacciones que requieren atencion, lo que reduce el tiempo de revision manual de contratos largos.
- Gestion de cartera de alquileres para property managers: el gestor procesa contratos de varios inmuebles con cuotas mensuales controladas por cuenta y un panel de administracion para supervisar uso.
- Producto SaaS de pago por suscripcion: el repositorio sirve como plantilla de negocio con nivel gratuito sin coste de servicio y nivel Pro con inferencia de LLM facturada por uso.
- Integracion de pagos en un flujo de suscripcion: la logica de Paystack y Stripe con webhooks firmados e idempotencia sirve de referencia para cobrar por funcionalidades de IA.
- Despliegue de bajo coste en Render: la aplicacion cabe en el servicio web gratuito con SQLite, lo que permite lanzar un MVP sin infraestructura dedicada.
- Pruebas automaticas de un flujo de facturacion e inferencia: los 14 tests incluidos cubren escaneo, cuotas, ciclos de vida de Paystack y Stripe, MRR, autenticacion de administracion y respaldo de IA, utiles como base para CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo concreto usado para la revision por IA no se identifica en la model card).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: aplicacion FastAPI en Docker, desplegada en el servicio web gratuito de Render; inferencia delegada en Hugging Face Inference Providers.
- Latencia y throughput estimados: no disponible; la model card solo indica que el escaneo rapido devuelve resultados "en segundos" y que cada revision por IA cuesta "unos pocos centimos" de inferencia.
- Almacenamiento: SQLite para cuentas, contadores, registros y eventos de facturacion; copias de seguridad en un dataset privado de Hugging Face.
- Dependencias de ejecucion local: `requirements-dev.txt`, `uvicorn` en el puerto 7860 y variables `ADMIN_PASSWORD`, `PAYSTACK_SECRET_KEY` y `PAYSTACK_PLAN_CODE`.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo propio y no se identifican alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje entrenado; es codigo de aplicacion, por lo que no puede evaluarse como modelo en terminos de parametros, contexto o rendimiento.
- La model card advierte explicitamente de que LeaseLens senala problemas para revision y no constituye asesoramiento legal.
- No se especifica que modelo de codigo abierto se usa en el nivel Pro, ni su version, licencia o condiciones de uso comercial.
- La licencia del propio repositorio no esta disponible, lo que impide determinar si se permite su uso comercial o su redistribucion.
- No se declaran idiomas soportados; el producto esta orientado al mercado sudafricano y a contratos de arrendamiento residencial.
- El motor de reglas del nivel gratuito puede pasar por alto clausulas que no coincidan con los patrones definidos, de modo que la ausencia de avisos no garantiza que el contrato sea correcto.
- La revision por IA depende de un proveedor externo de inferencia; la model card menciona un respaldo automatico, pero no detalla su comportamiento ni la calidad del resultado en ese modo.
- La base de datos SQLite y el despliegue en el nivel gratuito de Render limitan la concurrencia y la escalabilidad horizontal.
- La gestion de pagos depende de Paystack como pasarela principal; Stripe se ofrece como alternativa opcional y no se detalla su cobertura.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad del analisis juridico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FGIProperty/leaselens
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
