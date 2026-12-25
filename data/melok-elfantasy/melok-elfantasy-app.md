# melok-elfantasy/melok-elfantasy-app

## Resumen

`melok-elfantasy/melok-elfantasy-app` no es un modelo de lenguaje, sino un repositorio de la plataforma Hugging Face que contiene una aplicación web completa (un prototipo de marcador y quiniela para la liga saudí Roshn, conocida como "ملوك الفانتزي السعودي"). El autor, `melok-elfantasy`, lo publica como código de servidor en Node.js, sin dependencias externas, con interfaz en árabe y diseño orientado a dispositivos móviles. La model card describe un backend HTTP que sirve una interfaz web y consume la API pública de fantasía de la liga saudí (`fantasy.spl.com.sa`) para obtener calendario, resultados y estado de los partidos.

El problema que resuelve es la gestión de una quiniela social de predicciones entre seguidores: registro con correo y contraseña, bloqueo automático de predicciones cinco minutos antes del inicio de cada partido, cálculo de puntos tras la finalización y rankings de temporada y de jornada, además de grupos privados con códigos de invitación y tarjetas de imagen para compartir resultados. Es relevante ahora, dentro de la categoría de aplicaciones de código abierto para comunidades deportivas, porque demuestra un backend autoalojado con automatización de bloqueo y puntuación sin pasos manuales, verificado con 20 pruebas de integración (`npm run test:auto`).

La información disponible no incluye parámetros de modelo, arquitectura de red neuronal, contexto, cuantización ni otros datos propios de un modelo de IA, por lo que esas filas se marcan como "no disponible". La ficha documenta, por tanto, la aplicación tal como se describe en la tarjeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | aplicación web cliente-servidor en Node.js (servidor HTTP propio, sin dependencias externas) |
| Parámetros totales | no disponible (no es un modelo de IA) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (interfaz RTL, árabe completo) |
| Licencia | no disponible |
| Formato de pesos | no disponible (código fuente JavaScript y archivos JSON en `data/`) |

## Arquitectura y entrenamiento

No aplica: no se trata de un modelo entrenado. El proyecto es una aplicación web con un servidor Node.js 18 o superior que expone una API HTTP y sirve una interfaz en árabe con orientación de derecha a izquierda, paleta negra y dorada, y soporte para instalación como aplicación en la pantalla de inicio del móvil. El servidor arranca con `node server.js` en el puerto 3000 (configurable con la variable `PORT`) y escucha peticiones de predicción, registro, inicio de sesión, grupos y clasificaciones.

El servidor lee periódicamente los datos de la fuente oficial de fantasía de la liga Roshn (`REFRESH_MS`, por defecto cada cinco minutos) y guarda una instantánea en `data/source-live.json`; si no hay red o el alojamiento bloquea las conexiones salientes, recurre a `data/source-snapshot.json`, que puede actualizarse con `npm run snapshot`. Los parámetros configurables incluyen `LOCK_MINUTES` (bloqueo previo a cada partido, por defecto 5 minutos), `FIRST_SCORING_GW` y `FIRST_DISPLAY_GW` (por defecto la jornada 18 inicia las predicciones puntuables y la 17 y anteriores solo se muestran). Existe un modo de demostración (`npm run seed` y `npm run demo`) con datos ficticios separados de la base real. Las contraseñas se almacenan en el servidor con hash scrypt. La verificación de la automatización se ejecuta con `npm run test:auto` y cubre aprobación de predicciones, rechazo con HTTP 403, ventana de cinco minutos, cierre de jornadas y cálculo automático de puntos.

## Capacidades

- Gestión de calendario de la liga Roshn (equipos, horarios, estado del partido y resultados) obtenidos de la API oficial de fantasía.
- Registro e inicio de sesión con correo, contraseña y nombre visible en la clasificación, con contraseñas protegidas mediante scrypt y sesión válida entre dispositivos.
- Predicción de marcador por partido con bloqueo automático en el servidor cinco minutos antes del inicio (rechazo con HTTP 403 aunque la petición se envíe directamente a la API).
- Cálculo automático de puntos al finalizar cada partido: 5 por marcador exacto, 3 por diferencia de goles correcta, 1 por dirección correcta y 0 en los demás casos.
- Clasificación de temporada y clasificación por jornada, con desempate por marcador exacto, diferencia de goles y orden alfabético.
- Determinación automática del campeón de jornada, del líder de temporada y del top 3 de temporada.
- Grupos privados con código de invitación y clasificación propia de temporada y de jornada.
- Tarjeta de imagen descargable y botón de copiar texto para compartir resultados en canales externos.
- Interfaz en árabe con diseño móvil primero, identidad negra y dorada, y opción de instalación en la pantalla de inicio.
- Página de premios con texto explícito sobre la ausencia de patrocinador y número de participantes actual.
- Automatización de bloqueo, puntuación y apertura de la jornada siguiente sin intervención manual.

## Casos de uso

- Comunidades de seguidores de la liga saudí que quieren organizar una quiniela entre miembros: el servidor autoalojado permite a un administrador desplegar la aplicación en un servidor propio y compartir la URL con los integrantes del canal de Telegram, sin depender de plataformas de terceros.
- Gestión de predicciones con reglas antifraude: el bloqueo en el servidor cinco minutos antes del inicio evita que se introduzcan pronósticos después de conocer la alineación o el estado del partido, incluso si alguien invoca la API directamente.
- Seguimiento de competiciones por jornadas: el cálculo automático de puntos y la clasificación de temporada y de jornada permiten mantener la tabla al día sin procesos manuales, con actualizaciones visibles en menos de un minuto.
- Publicación de resultados en redes: la tarjeta de imagen descargable y la función de copiar texto facilitan la difusión del campeón de jornada y del líder de temporada en canales de Telegram y grupos sociales.
- Grupos privados de amigos o seguidores: los códigos de invitación permiten crear competiciones paralelas con su propia clasificación, útil para ligas privadas dentro de la comunidad.
- Despliegue en entornos con conectividad restringida: el uso de una instantánea local (`source-snapshot.json`) y la actualización periódica permiten operar aunque el alojamiento no tenga salida a Internet o la API oficial no esté disponible temporalmente.
- Demostración y pruebas de integración: el modo de datos ficticios y la batería de 20 pruebas automáticas sirven para validar el comportamiento antes de abrir la aplicación a los participantes reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: es una aplicación Node.js que se ejecuta con Node.js 18 o superior.
- No requiere instalar dependencias externas (`npm install` no es necesario).
- Funciona en máquinas modestas, como un servidor pequeño o un contenedor, siempre que exponga un puerto HTTP (por defecto 3000, configurable con `PORT`).
- Despliegue mediante ejecución directa de `node server.js`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este proyecto.
- Actualización de datos cada cinco minutos (`REFRESH_MS`), con respaldo en instantánea local si no hay salida a Internet.
- Latencia y rendimiento: no disponibles; la model card indica que la interfaz se actualiza cada 60 segundos y comprueba el bloqueo localmente cada 20 segundos.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni otras aplicaciones de la misma categoría. Se indica únicamente que el proyecto compite, en la práctica, con plataformas cerradas de quinielas deportivas alojadas en servicios de terceros, sin datos comparativos publicados.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como modelo de lenguaje ni usarse como punto de comparación en fichas de modelos.
- La licencia no está especificada, por lo que no hay autorización explícita de uso comercial, redistribución ni modificación; conviene contactar con el autor antes de desplegar el código en producción.
- El soporte de idiomas solo se documenta para árabe; no se mencionan otras traducciones de la interfaz.
- La información depende de la API pública de fantasía de la liga Roshn; cambios o interrupciones del origen afectan a los datos y a la apertura de jornadas.
- Las predicciones puntuables comienzan en la jornada 18; las jornadas 17 y anteriores solo se muestran, lo que puede sorprender a usuarios de temporadas anteriores.
- El proyecto se describe como prototipo y trabajo personal del administrador del canal, sin patrocinador confirmado; no hay garantías de soporte ni de continuidad.
- No se documentan mecanismos de seguridad adicionales más allá del hash scrypt de contraseñas y del control de acceso de bloqueo por tiempo; no hay referencias a auditorías ni a protección ante ataques de fuerza bruta.
- No se publican cifras de rendimiento, capacidad de carga ni requisitos mínimos de memoria o CPU más allá de la versión de Node.js.

## Enlaces

- Repositorio en Hugging Face: <https://huggingface.co/melok-elfantasy/melok-elfantasy-app>
- Canal de Telegram del autor: <https://t.me/melok_elfantasy>
- API oficial de fantasía de la liga Roshn: <https://fantasy.spl.com.sa> (endpoints citados en la model card: `/api/fixtures/`, `/api/bootstrap-static/`, `/api/events/`)
