# moamenaltanahy/hisabati-pro

## Resumen

Hisabati Pro (حساباتي برو) no es un modelo de inteligencia artificial, sino una aplicacion web de contabilidad para pequenos comercios, publicada en Hugging Face bajo el identificador `moamenaltanahy/hisabati-pro`. El autor, `moamenaltanahy`, la describe explicitamente como un proyecto de practica full stack y no como software contable certificado. La aplicacion gestiona facturas de venta y compra con IVA del 14%, pagos totales o parciales, un libro diario por partida doble, un balance de comprobacion y el calculo de beneficio neto excluyendo el IVA.

El repositorio actua como fuente de despliegue de una aplicacion en vivo y no contiene secretos: la configuracion se inyecta mediante variables de entorno. La pila tecnica es FastAPI para la API, SQLite en desarrollo y Postgres en produccion, y una interfaz de pagina unica servida desde `static/index.html`. El importe monetario se almacena como enteros en piastras para evitar errores de coma flotante.

La relevancia de esta ficha es limitada en el contexto de evaluacion de modelos: no hay pesos, no hay arquitectura neuronal, no hay tokenizador ni ventana de contexto. Se documenta aqui como artefacto de software, senalando de forma explicita que las secciones de especificaciones de modelo, benchmarks de IA y requisitos de hardware de GPU no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion web: FastAPI + SQLite/Postgres + SPA en HTML estatico |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible en la informacion; la interfaz y los datos de ejemplo usan arabe (etiqueta "تجريبي") |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene codigo fuente Python y HTML, no safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento ni modelo estadistico. La arquitectura es una aplicacion cliente-servidor: `app/main.py` expone rutas FastAPI con autenticacion por cookie de sesion, validacion, limitacion de tasa y ejemplos OpenAPI; `app/accounting.py` concentra la logica de IVA, asientos de diario, balance de comprobacion y cifras de beneficio; `app/db.py` abstrae SQLite y Postgres mediante la variable `DATABASE_URL`. Todo el SQL usa parametros `?`, sin formateo de cadenas.

El modelo de datos se organiza en `users`, `parties` (clientes y proveedores), `invoices`, `payments`, `expenses`, `journal_entries` y `journal_lines`. Cada evento genera un asiento equilibrado segun un plan de cuentas fijo: 1010 caja, 1020 cuentas por cobrar, 1030 IVA soportado, 2010 cuentas por pagar, 2020 IVA repercutido, 4010 ventas, 5010 compras y 5020 gastos operativos. El beneficio neto se define como 4010 − 5010 − 5020, tratando el IVA como partida de paso que nunca entra en el resultado.

## Capacidades

- Registro e inicio de sesion con aislamiento estricto por usuario: cada consulta se filtra por identificador de usuario, con prueba automatizada que lo verifica.
- Gestion de clientes y proveedores con saldos derivados de las facturas.
- Facturas de venta y compra con IVA del 14% calculado en piastras enteras con redondeo half-up.
- Registro de pagos totales o parciales, rechazando importes superiores al saldo pendiente.
- Contabilidad por partida doble: cada factura, pago y gasto genera un asiento equilibrado.
- Balance de comprobacion construido desde el diario, con verificacion de que debe y haber coinciden.
- Panel con ingresos, gastos, beneficio neto, caja, grafico mensual y deudas abiertas.
- Informes de cuenta de resultados, IVA a ingresar y balance de comprobacion.
- Exportacion a CSV y JSON.
- Carga opcional de datos de ejemplo etiquetados como "تجريبي", solo en cuentas vacias.
- Documentacion interactiva OpenAPI en `/docs` y JSON en `/openapi.json`.
- Limitacion de tasa: 60 escrituras por minuto por sesion y 10 intentos de login o registro por minuto por IP, con respuesta 429 y cabecera `Retry-After`.
- Errores siempre en JSON con estructura `{"error", "message", "details"}`.

## Casos de uso

- Contabilidad basica de una tienda pequena: registrar facturas de venta y compra con IVA del 14% y obtener el IVA a ingresar sin calculos manuales en hoja de calculo.
- Seguimiento de deudas de clientes: consultar cuentas por cobrar por cliente y por factura a traves de `GET /api/parties` y `GET /api/invoices`.
- Control de pagos a proveedores: registrar pagos parciales y consultar el saldo pendiente, con rechazo automatico de pagos que exceden el saldo.
- Generacion de informes periodicos: exportar cuenta de resultados y balance de comprobacion a CSV o JSON para su analisis externo o presentacion al gestor.
- Verificacion de integridad contable: usar el balance de comprobacion para confirmar que debe y haber coinciden tras cada operacion.
- Integracion con herramientas externas: consumir la API OpenAPI desde un script o un panel propio para automatizar la creacion de facturas y gastos.
- Demostracion docente de una pila full stack: el repositorio sirve como ejemplo de FastAPI, autenticacion por sesion, partida doble y pruebas automatizadas en SQLite y Postgres.

## Benchmarks y rendimiento

Los datos publicados corresponden a latencia HTTP, no a benchmarks de modelos. Entorno: un nucleo de CPU, SQLite, cliente en la misma maquina, base de datos con 2.000 facturas (la mitad con un pago), 60 peticiones por prueba y 20 para el diario.

| Peticion (2.000 facturas) | Mediana | Percentil 95 |
|---|---|---|
| `GET /api/trial-balance` | 3,4 ms | 3,5 a 3,6 ms |
| `GET` (resto de rutas medidas) | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks de modelos de IA en la informacion disponible, porque el artefacto no es un modelo.

## Requisitos de hardware

- No requiere GPU. La aplicacion se ejecuta en CPU.
- VRAM estimada: no aplica.
- Entorno de ejecucion: Python con `pip install -r requirements.txt` y `uvicorn app.main:app --reload`, escuchando en `http://127.0.0.1:8000` con SQLite en `data/hisabati.db`.
- Base de datos: SQLite para desarrollo; Postgres configurando `DATABASE_URL`.
- Contenedor: `docker build -t hisabati-pro .` y `docker run -p 10000:10000 hisabati-pro`.
- Pruebas: `pytest -q`, 17 pruebas que cubren redondeo del IVA, partida doble, validacion, aislamiento por usuario, limitacion de tasa, cadenas de inyeccion SQL almacenadas como texto plano y documentacion OpenAPI; la misma suite pasa en SQLite y en Postgres.
- Alojamiento: la demo en vivo corre en hosting gratuito, por lo que puede tardar en la primera peticion tras un periodo de inactividad.
- Latencia y throughput: segun la tabla de rendimiento medida, del orden de milisegundos por peticion en el entorno descrito; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Hisabati Pro | Aplicacion web contable | no aplica | no aplica | no disponible | Proyecto de practica, no certificado |
| Modelos de IA open source | Modelos de lenguaje | no disponible | no disponible | no disponible | No comparables: categoria distinta |
| Software contable comercial | Aplicacion de escritorio o SaaS | no aplica | no aplica | propietaria | No comparable en parametros ni contexto |

No disponible: no se conocen en la informacion proporcionada modelos de IA comparables, porque Hisabati Pro no es un modelo de lenguaje ni un modelo neuronal.

## Limitaciones y advertencias

- No es software contable certificado; el propio autor lo declara proyecto de practica y no debe usarse como libro oficial sin validacion profesional.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas no declarados; la interfaz y los datos de ejemplo estan en arabe, y no hay confirmacion de soporte de otros idiomas.
- La demo en vivo usa hosting gratuito y puede presentar latencia elevada tras periodos de inactividad.
- El calculo del IVA esta fijado al 14%, lo que limita su uso en jurisdicciones con otros tipos.
- La base de datos local es SQLite por defecto; para produccion se requiere configurar `DATABASE_URL` con Postgres.
- No hay datos publicados sobre sesgos, alucinacion ni comportamiento de modelo, porque no es un modelo de IA.
- El repositorio contiene el codigo fuente de despliegue, pero no incluye secretos; la configuracion depende de variables de entorno no documentadas en detalle en el extracto.

## Enlaces

- Hugging Face: https://huggingface.co/moamenaltanahy/hisabati-pro
- Aplicacion en vivo: LIVE_URL_PLACEHOLDER (marcador sin resolver en la model card)
- Documentacion de la API (Swagger/OpenAPI): LIVE_URL_PLACEHOLDER/docs
- OpenAPI JSON: `/openapi.json` en la instancia desplegada
- Diagrama de arquitectura: `docs/architecture.png` dentro del repositorio
- Resultados de benchmark: `docs/benchmark-run1.json` y `docs/benchmark-run2.json`
- Script de benchmark: `scripts/benchmark.py`
- Configuracion de ejemplo: `.env.example`
