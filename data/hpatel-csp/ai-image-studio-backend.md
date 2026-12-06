# hpatel-csp/ai-image-studio-backend

## Resumen

El repositorio `hpatel-csp/ai-image-studio-backend` no es un modelo de IA, sino el backend de una aplicación de generación de imágenes. Se trata de un servicio escrito en Python con FastAPI que actúa como capa de orquestación entre una aplicación Android y proveedores externos de generación de imágenes (OpenAI y Gemini). El autor es el usuario de Hugging Face `hpatel-csp` y el repositorio se creó el 6 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

El servicio implementa autenticación, motores de intención y de construcción de prompts, adaptadores de proveedor, gestión de trabajos con cancelación y reembolso, proyectos y versiones, sistema de créditos, URLs de descarga firmadas, limitación de tasa, retención de datos y un panel de administración en `/admin`. No contiene pesos, arquitectura de red neuronal ni dataset de entrenamiento: es infraestructura de aplicación.

Dado que no se trata de un modelo de lenguaje o generativo propio, esta ficha documenta el repositorio como lo que es, indicando explícitamente "no disponible" en todos los campos propios de un modelo (parámetros, contexto, cuantización, benchmarks) y detallando en su lugar las especificaciones técnicas del backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un backend FastAPI en Python) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código fuente Python y configuración Docker) |

Especificaciones del backend (sustituyen a las de un modelo):

| Parametro | Valor |
|---|---|
| Framework | FastAPI (Python), servidor Uvicorn en puerto 8000 |
| Base de datos | PostgreSQL |
| Despliegue | Docker Compose (`docker compose up -d --build`) o ejecución directa con `uvicorn app.main:app --port 8000` |
| Autenticación | Email + contraseña con JWT; endpoint adicional de Firebase (`/v1/auth/firebase`, requiere `FIREBASE_PROJECT_ID`) |
| Proveedores integrados | OpenAI y Gemini (adaptadores configurables) |
| Almacenamiento | Disco local (`STORAGE_DIR`), sustituible por S3 |
| Limitación de tasa | En proceso, por servidor |
| Panel de administración | `/admin` (proveedores, precios, configuración en runtime) |
| Tests | 28 tests con pytest (`python -m pytest -q tests`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. La arquitectura del software es una API REST construida con FastAPI que expone endpoints para autenticación, gestión de trabajos de generación de imágenes, proyectos y versiones, créditos y descargas firmadas. Los trabajos se ejecutan en proceso mediante asyncio y se registran en la base de datos; los trabajos interrumpidos por un reinicio se marcan como fallidos y se reembolsan los créditos correspondientes. La configuración de proveedores (IDs de modelo y precios) se define por defecto en `app/config.py` y puede modificarse en caliente desde el panel de administración.

Como innovaciones técnicas del backend destacan: adaptadores de proveedor intercambiables (OpenAI, Gemini), sistema de créditos con reembolso automático ante fallo, URLs de descarga firmadas con `URL_SIGNING_SECRET`, control de retención de datos y limitación de tasa por servidor. El propio autor advierte que para escalar a muchos usuarios en varios servidores conviene migrar `jobs.run` a Celery + Redis (la función es autocontenida) y sustituir `storage.py` por S3.

## Capacidades

- Orquestación de generación de imágenes delegando en proveedores externos (OpenAI, Gemini).
- Motor de intención y motor de construcción de prompts para transformar la petición del usuario en prompts adecuados.
- Gestión de trabajos asíncronos con cancelación y reembolso de créditos.
- Organización de proyectos y versiones de imágenes generadas.
- Autenticación por email y contraseña con JWT, más endpoint de Firebase.
- URLs de descarga firmadas y políticas de retención.
- Limitación de tasa por servidor.
- Panel de administración para configurar proveedores y precios en runtime.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio por sí mismo: esas capacidades dependen de los proveedores externos que consume.

## Casos de uso

- Backend para aplicación móvil de generación de imágenes: sirve como API central para una app Android que necesita autenticación, envío de trabajos y descarga de resultados, abstrayendo los proveedores subyacentes.
- Capa de abstracción multi-proveedor: permite alternar entre OpenAI y Gemini mediante adaptadores configurables, útil para comparar costes o calidades sin cambiar el cliente.
- Gestión de créditos y facturación básica: el sistema de créditos con reembolso automático en caso de fallo encaja en productos de pago por uso.
- Control de acceso y administración: el panel `/admin` y el registro de administradores vía `ADMIN_EMAILS` permiten operar el servicio sin tocar código.
- Prototipado rápido de producto: con Docker Compose y Postgres se levanta un entorno completo en un solo comando, adecuado para validar una idea antes de invertir en infraestructura.
- Despliegue autoalojado con HTTPS: pensado para ponerse detrás de Caddy o nginx, útil para equipos que quieren controlar sus datos y no depender de un SaaS de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica (no ejecuta inferencia local; delega en APIs externas de OpenAI y Gemini).
- GPU: no requiere GPU propia; el cuello de botella es la latencia de los proveedores externos.
- CPU y RAM: suficientes para un servicio FastAPI y PostgreSQL; el autor no publica cifras concretas.
- Cabe en cualquier máquina capaz de ejecutar Docker y Postgres, incluidos portátiles de desarrollo.
- Opciones de despliegue: Docker Compose (API + Postgres) o ejecución directa con Uvicorn; se recomienda ponerlo detrás de Caddy o nginx con TLS.
- Latencia y throughput: no disponibles; dependen enteramente de los proveedores externos y de la configuración de rate limiting en proceso.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no procede compararlo con modelos de lenguaje o generativos. Como referencia de categoría (backends de orquestación de generación de imágenes autoalojados) no se dispone de datos en la información proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No es un modelo de IA: no genera imágenes ni texto por sí mismo; toda la capacidad generativa proviene de OpenAI y Gemini.
- Licencia no especificada en el repositorio: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Sin descargas ni likes registrados: proyecto sin validación comunitaria aparente.
- Los trabajos se ejecutan en proceso (asyncio); el autor recomienda migrar a Celery + Redis para despliegues multi-servidor.
- El rate limiting es en proceso y por servidor, no distribuido.
- El almacenamiento es disco local por defecto; requiere sustituir `storage.py` por S3 para escalar.
- Requiere claves de API de OpenAI y/o Gemini, con los costes asociados que ello implica.
- Los trabajos interrumpidos por reinicio se marcan como fallidos y se reembolsan, lo que puede provocar pérdida de trabajo en curso.
- El endpoint de Firebase existe pero la app usa actualmente email + contraseña; funcionalidad parcial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hpatel-csp/ai-image-studio-backend
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
