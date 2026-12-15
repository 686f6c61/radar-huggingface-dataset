# Aliaitot98/ali-ai-code

## Resumen

ALI AI es un asistente personal en árabe distribuido como aplicación web instalable (PWA) y empaquetado en un repositorio de Hugging Face de 8,1 GB bajo el identificador `Aliaitot98/ali-ai-code`. No se trata de un modelo de lenguaje entrenado desde cero, sino de una aplicación completa (backend FastAPI, frontend estático, herramientas de agente y capa de proveedores) que se conecta a cualquier API compatible con OpenAI: Pollinations, Groq, Google Gemini, OpenRouter u Ollama en local. El autor lo describe como un asistente "abierto al 100%" y desacoplado de cualquier suscripción a una plataforma concreta.

El valor diferencial no está en los pesos, sino en la orquestación: un bucle de agente que alterna entre modelo, herramientas y resultado, con conmutación automática entre proveedores si uno falla, memoria persistente en SQLite, tareas programadas con notificaciones de Telegram y un conjunto amplio de utilidades (generación de documentos Word/PDF/Excel/PowerPoint, sitios web, bots, identidad visual, paquete KDP para Amazon). Todo ello con interfaz en árabe y despliegue contemplado en Render, Hugging Face Spaces, Oracle Cloud Always Free o cualquier VPS.

La relevancia actual es acotada: el proyecto no publica arquitectura de red neuronal, número de parámetros ni datos de entrenamiento, por lo que debe evaluarse como software de aplicación y no como modelo fundacional. Su interés radica en servir de plantilla de agente multiuso en árabe con proveedores intercambiables y despliegue de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicación de agente; no se publica arquitectura de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del proveedor LLM configurado) |
| Tipos de cuantizacion | No disponible (depende del proveedor; el README sugiere `qwen2.5:7b` en Ollama) |
| Idiomas soportados | Árabe como idioma principal de interfaz y prompts; traducción árabe-inglés declarada; no disponible el resto |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene código y paquete de aplicación, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento de un modelo propio: el repositorio no contiene pesos ni documentación de dataset, tokens de entrenamiento o fases de RLHF/DPO. Lo que sí describe el README es la arquitectura del sistema: un servidor FastAPI (`app/main.py`) con módulos separados para el bucle de agente (`agent.py`), la capa de proveedores (`llm.py`), los prompts por "centro" de funcionalidad (`prompts.py`), la planificación de tareas (`scheduler.py` mediante APScheduler), persistencia en SQLite (`db.py`), autenticación y sesiones (`auth.py`) y cifrado de claves API (`secrets_store.py`).

El bucle de agente sigue el patrón modelo → herramientas → resultado, con un modo JSON para proveedores que no soportan tool calling nativo. La capa de proveedores abstrae cualquier API compatible con OpenAI y añade conmutación automática entre proveedores ante fallo. Las herramientas se agrupan en `files` (Word, PDF, Excel, PowerPoint, lectura y conversión), `data` (análisis, gráficos, cálculo), `web` (búsqueda y lectura de páginas), `studio` (sitios web, bots, identidad visual) y `memory` (memoria y programación). El frontend es estático (`index.html`, `app.css`, `app.js`) sin herramientas de compilación, con manifiesto PWA. No se documenta decodificación especulativa, atención lineal ni innovaciones de inferencia.

## Capacidades

- Conversación en árabe con memoria persistente y gestión de proyectos.
- Escritura y edición: artículos, investigaciones, libros, novelas, guiones, correspondencia formal, revisión y reescritura.
- Traducción árabe-inglés en dominios jurídico, académico y comercial, con revisión de traducciones y traducción de archivos.
- Procesamiento de archivos: lectura de PDF, Word, Excel, PowerPoint y CSV; creación de Word, PDF en árabe, Excel y PowerPoint; conversión entre formatos.
- Análisis de datos: tablas de Excel con formatos, análisis estadístico, gráficos PNG y cálculos.
- Generación de sitios web responsivos y aplicaciones PWA con código completo, vista previa y ZIP listo para desplegar.
- Generación de proyectos de bots para Telegram y Discord con README de claves.
- Búsqueda en internet, lectura de páginas, informes con fuentes y tareas programadas con aviso por Telegram.
- Estudio de libros para Amazon KDP: EPUB para Kindle, DOCX y PDF con tamaño de impresión, cubierta de 1600×2560 y cubierta completa con cálculo de lomo, metadatos y guía de subida.
- Identidad visual: nombres, colores, tipografías, logotipo SVG, publicaciones para redes y guía de marca.
- Soporte de tool calling cuando el proveedor lo permite; en caso contrario, modo JSON.
- Conmutación automática entre múltiples proveedores configurados.

## Casos de uso

- Asistencia personal en árabe desde el móvil: instalación como PWA en Chrome para Android, sesión con contraseña única y memoria persistente entre conversaciones, adecuada para usuarios que trabajan íntegramente en árabe y necesitan un asistente siempre disponible.
- Redacción y edición de documentos largos: el módulo de escritura y el procesamiento de archivos permiten pasar de un borrador en Word o PDF a una versión revisada y exportada en el mismo formato, integrando la traducción cuando el destino es un lector angloparlante.
- Análisis de datos tabulares: lectura de CSV y Excel, cálculo y generación de gráficos PNG; útil para informes periódicos donde no se quiere depender de un cuaderno de análisis dedicado.
- Publicación de libros en Amazon KDP: desde una idea o manuscrito hasta el paquete completo (EPUB, DOCX, PDF con tamaño de imprenta, cubiertas y metadatos), con la salvedad de que la subida y publicación son manuales porque KDP no ofrece API.
- Generación rápida de sitios y bots: creación de landings responsivas, PWA y proyectos de bot de Telegram o Discord con vista previa y paquete ZIP, orientado a prototipos de cliente sin equipo de desarrollo.
- Automatización de tareas programadas: ejecución periódica de búsquedas y generación de informes con notificación por Telegram, útil para seguimiento de temas o alertas de datos.
- Traducción jurídica o académica asistida: con prompts específicos por dominio y revisión de traducción, para documentos que requieren terminología estable y trazabilidad de cambios.
- Despliegue de bajo coste: instalación en Oracle Cloud Always Free (4 núcleos y 24 GB de RAM ARM) o en un VPS de unos 4 USD al mes, con sincronización de datos en un Dataset de Hugging Face cuando el disco es efímero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El proyecto no ejecuta inferencia propia: la VRAM depende del proveedor configurado.
- Con Groq, Gemini u OpenRouter, el consumo local es mínimo (un contenedor Python con FastAPI y SQLite); basta 1 GB de RAM para el servicio.
- Con Ollama local, el README sugiere `qwen2.5:7b`; en cuantización Q4_K_M serían aproximadamente 4-5 GB de VRAM, apto para RTX 3060 12 GB, RTX 4070 o superiores; no se aportan cifras oficiales.
- Opciones de despliegue documentadas: `./run.sh`, Docker Compose, Render (plan gratuito, con suspensión a los 15 minutos), Hugging Face Spaces (Docker en el puerto 7860, requiere PRO en cpu-basic desde 2026), Oracle Cloud Always Free, VPS de pago, y túneles `./tunnel.sh` o Cloudflare Named Tunnel.
- Latencia y throughput: no disponibles. El README advierte que el proveedor gratuito Pollinations es "más lento y débil" y no apto para datos sensibles.
- Almacenamiento: el repositorio ocupa 8,1 GB; los datos se guardan en SQLite y se sincronizan con el Dataset privado `Aliaitot98/ali-ai-data`.

## Comparativa con modelos similares

| Aspecto | ALI AI | Open WebUI | LibreChat | Dify |
|---|---|---|---|---|
| Tipo | Aplicación de agente en árabe | Interfaz para LLM locales y API | Interfaz multi-proveedor | Plataforma de aplicaciones LLM |
| Licencia | MIT | No disponible en la información | No disponible en la información | No disponible en la información |
| Modelo propio | No | No | No | No |
| Idiomas de interfaz | Árabe | No disponible | No disponible | No disponible |
| Tool calling y agentes | Sí, con modo JSON de respaldo | No disponible | No disponible | No disponible |
| Generación de documentos ofimáticos | Sí (Word, PDF, Excel, PowerPoint) | No disponible | No disponible | No disponible |
| Paquete KDP para Amazon | Sí | No | No | No |
| Despliegue gratuito documentado | Render, HF Spaces, Oracle Always Free | No disponible | No disponible | No disponible |

La comparación es aproximada: las alternativas se citan por categoría de producto, no por datos verificados en esta búsqueda. No se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- No se publica arquitectura de modelo, parámetros, contexto ni datos de entrenamiento; cualquier evaluación de calidad lingüística depende exclusivamente del proveedor LLM que se configure.
- El repositorio pesa 8,1 GB, lo que sugiere un paquete de dependencias o recursos empaquetados; conviene auditar su contenido antes de desplegarlo.
- El plan gratuito de Render suspende el servicio tras 15 minutos sin uso y el README advierte de que la base de datos puede perderse al reiniciar en Render o Railway gratuitos.
- Los Hugging Face Spaces con Docker en cpu-basic requieren suscripción PRO desde 2026; el disco de la capa gratuita es efímero y depende de la sincronización periódica con un Dataset privado.
- El proveedor por defecto (Pollinations) es lento, de menor calidad y no adecuado para datos sensibles; el README lo restringe a pruebas.
- La generación de sitios web se muestra en un sandbox aislado, pero no se detallan los mecanismos de aislamiento ni las garantías de seguridad más allá de la mención.
- Las claves API se almacenan cifradas y se envían enmascaradas al navegador, pero no se especifica el algoritmo de cifrado.
- La autenticación es de contraseña única para un solo propietario; no hay roles ni multiusuario.
- No se documentan sesgos, tasas de alucinación ni cobertura de idiomas más allá del árabe y el inglés.
- La licencia MIT permite uso comercial, pero el software no incluye modelos: las condiciones del proveedor LLM elegido son las que aplican.
- El proyecto no tiene descargas ni "likes" registrados en Hugging Face en la fecha de la ficha, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Aliaitot98/ali-ai-code
- Aplicación en Render: https://ali-ai-6gve.onrender.com
- Space en Hugging Face: https://aliaitot98-ali-ai.hf.space
- Dataset de datos: https://huggingface.co/datasets/Aliaitot98/ali-ai-data
- Claves de Groq: https://console.groq.com/keys
- Claves de Google AI Studio: https://aistudio.google.com/apikey
- OpenRouter: https://openrouter.ai
- Ollama: https://ollama.com
