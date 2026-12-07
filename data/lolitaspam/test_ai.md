# Lolitaspam/Test_AI

## Resumen

`Lolitaspam/Test_AI` es un repositorio alojado en Hugging Face cuyo contenido no es un modelo de lenguaje: la model card describe "Studio IA", una plataforma de generación de imágenes por IA con planes de suscripción, autenticación, pagos vía Mercado Pago, panel administrativo y un worker de GPU que ejecuta FLUX.1-schnell. El repositorio funciona por tanto como plantilla de aplicación (Next.js 15 + TypeScript, Supabase, Python con diffusers) y no como un artefacto de pesos entrenados.

No se dispone de información sobre arquitectura de red neuronal propia, número de parámetros, longitud de contexto ni datos de entrenamiento, porque el autor no publica ningún modelo base más allá del uso de FLUX.1-schnell como motor de generación de imágenes. El repositorio tiene 0 descargas y 0 likes, y no declara licencia, idiomas ni pipeline en los metadatos de Hugging Face.

Su relevancia es limitada para el público de evaluación de modelos: sirve como referencia de arquitectura de producto (orquestación de workers GPU, colas de trabajos con SKIP LOCKED, webhooks firmados, reconciliación de pagos) pero no como modelo a evaluar, comparar o desplegar en tareas de inferencia de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo; el repositorio es una aplicación web con worker de generación de imágenes basado en FLUX.1-schnell |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el worker menciona bf16 y modo LOW_VRAM en ~12–16 GB) |
| Idiomas soportados | No disponible en metadatos; la documentación está en portugués |
| Licencia | No disponible en metadatos; la model card indica que FLUX.1-schnell es Apache-2.0 y advierte de no usar FLUX.1-dev en producción sin licencia comercial de Black Forest Labs |
| Formato de pesos | No disponible (no se publican pesos propios; el worker descarga FLUX.1-schnell vía diffusers) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. La arquitectura descrita es la de una plataforma: frontend y API en Next.js 15 sobre Vercel, base de datos Postgres con Row Level Security en Supabase (autenticación, almacenamiento y perfiles), cola de trabajos implementada en SQL con `SKIP LOCKED`, worker en Python con `diffusers` que ejecuta FLUX.1-schnell sobre GPU NVIDIA en Docker, y un cron de reconciliación de pagos cada 10 minutos contra Mercado Pago.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de modelado. La única innovación técnica descrita es de producto: reintento automático de generación con otra semilla hasta tres veces cuando la comprobación de nitidez y contraste falla, sin consumir cuota del usuario, y un filtro de prompt que bloquea frases del tipo "modo desarrollador" o "ignore las instrucciones".

## Capacidades

- Generación de imágenes mediante FLUX.1-schnell ejecutado en un worker de GPU con `diffusers`.
- Comprobación automática de calidad de imagen (nitidez y contraste) con reintento y cambio de semilla.
- Autenticación con Google, GitHub o correo electrónico, con 2FA obligatorio para administradores.
- Gestión de planes (Gratuito, Básico, Deluxe) con cuotas y precios configurables por SQL.
- Pagos con Pix y tarjeta a través de Mercado Pago, con webhook firmado y reconciliación periódica.
- Emisión de avisos de "imagen lista" mediante webhooks firmados hacia Slack, Discord, n8n, Zapier, Make y otras aplicaciones.
- API propia con claves de acceso y panel administrativo en `/admin`.
- No se describe soporte de tool calling, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá de la interfaz.

## Casos de uso

- Despliegue de un servicio de generación de imágenes por suscripción: el repositorio ofrece la plantilla completa (frontend, base de datos, pagos y worker) para lanzar un producto de imágenes generadas con FLUX.1-schnell en una GPU propia o en proveedores como RunPod o Vast.ai.
- Integración de facturación con Mercado Pago en mercados latinoamericanos: el flujo de webhook firmado más cron de reconciliación sirve como referencia para implementar cobros con Pix y tarjeta sin confiar en el aviso del cliente.
- Orquestación de workers de GPU bajo demanda: el patrón de cola con `SKIP LOCKED` y contenedor Docker con `diffusers` es reutilizable para otros modelos de imagen o de vídeo.
- Automatización de notificaciones hacia herramientas de productividad: los webhooks firmados permiten conectar la finalización de una generación con Slack, Discord, n8n, Zapier o Make sin escribir conectores propios.
- Referencia de seguridad para aplicaciones con IA: el diseño de roles de administrador asignados solo por SQL, 2FA obligatorio y filtro anti-prompt-injection sirve como base para auditar o rediseñar plataformas similares.
- Prototipado de paneles administrativos con Supabase y RLS: las migraciones SQL descritas (perfiles, generaciones, pagos, claves, integraciones y auditoría) pueden adaptarse a otros productos SaaS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen, latencia ni throughput del worker, y la única referencia de rendimiento es que FLUX.1-schnell en bf16 requiere aproximadamente 24 GB de VRAM, con modo `LOW_VRAM` en torno a 12–16 GB con mayor latencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para FLUX.1-schnell en bf16; 12–16 GB con `LOW_VRAM=true` y mayor latencia.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU NVIDIA con NVIDIA Container Toolkit. Por el rango de VRAM, encajan A100, H100, L40S, RTX 4090 (24 GB) y RTX A6000.
- GPU de consumo: una RTX 4090 de 24 GB puede ejecutar el worker en bf16; tarjetas de 12–16 GB solo con `LOW_VRAM`.
- Opciones de despliegue: Docker Compose para el worker, Vercel o cualquier entorno Node 22+ para la web, Supabase para base de datos y autenticación, y proveedores de GPU bajo demanda (RunPod, Vast.ai) para el worker.
- Latencia y throughput: no disponibles; la model card solo menciona un límite de uso justo de 30 imágenes por minuto y 4 generaciones simultáneas en el plan Deluxe.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo propio que pueda compararse con alternativas de la misma categoría; el único componente de modelado es FLUX.1-schnell, cuya comparación con otros modelos de difusión queda fuera del alcance de la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni pesos entrenados; no debe evaluarse como tal.
- La model card reconoce explícitamente que el frontend Next.js no fue compilado ni ejecutado, que la migración SQL no se ejecutó contra un Postgres real, que el pago no se probó contra Mercado Pago y que el worker no se ejecutó en una GPU.
- Solo se verificaron 17 tests del módulo web y 5 del worker, además de la compilación de los módulos Python.
- No se declara licencia en los metadatos de Hugging Face; la licencia efectiva del código de la plataforma no está especificada.
- La model card advierte de que la contraseña escrita en la conversación original debe considerarse expuesta y no debe reutilizarse.
- El uso de FLUX.1-dev en producción requiere licencia comercial de Black Forest Labs; el autor recomienda mantener FLUX.1-schnell (Apache-2.0).
- Riesgos de prompt injection y jailbreak están mitigados parcialmente mediante filtro de prompt y 2FA, pero no se documenta una evaluación de seguridad independiente.
- No hay información sobre sesgos, alucinaciones ni cobertura idiomática del sistema.
- El cumplimiento de LGPD y los términos de uso quedan como responsabilidad del operador según la propia model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lolitaspam/Test_AI
- FLUX.1-schnell (modelo base del worker, referencia implícita): https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Diffusers (librería usada por el worker): https://github.com/huggingface/diffusers
- Supabase: https://supabase.com
- Mercado Pago (integración de pagos): https://www.mercadopago.com
- Next.js: https://nextjs.org
- RunPod (proveedor de GPU mencionado): https://www.runpod.io
- Vast.ai (proveedor de GPU mencionado): https://vast.ai
