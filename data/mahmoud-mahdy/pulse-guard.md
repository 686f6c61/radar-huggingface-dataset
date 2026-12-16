# mahmoud-mahdy/pulse-guard

## Resumen

Pulse Guard es un prototipo de consola de entrenamiento para academias y clubes deportivos juveniles, publicado por el usuario mahmoud-mahdy en Hugging Face bajo el identificador `mahmoud-mahdy/pulse-guard`. No es un modelo de inteligencia artificial: es una aplicacion web completa (servidor HTTP en Node.js, interfaz HTML/CSS/JavaScript y persistencia opcional en MySQL) que simula la monitorizacion en directo de atletas que llevan una pulsera llamada FinPulse. La consola convierte las senales de la pulsera en una vista unica para entrenadores: quien entrena, con que intensidad y que momentos requieren la atencion de un adulto.

El proyecto se presenta explicitamente como un prototipo conceptual de un trabajo universitario. Todos los datos de atletas, sesiones, lecturas y eventos son generados por el propio servidor como muestra sintetica, no provienen de hardware FinPulse real, y la consola no es un dispositivo medico ni sustituye la supervision de un adulto. La relevancia de la ficha es, por tanto, documentar un artefacto de software con fines academicos y no un modelo entrenado con pesos, arquitectura de red neuronal ni capacidades de inferencia.

La publicacion en Hugging Face no incluye pipeline, licencia, idiomas ni metadatos de modelo; el repositorio contiene unicamente el codigo de la aplicacion y su documentacion. Cualquier evaluacion tecnica debe hacerse sobre el codigo del servidor y de la interfaz, no sobre pesos ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion web cliente-servidor: servidor HTTP nativo de Node.js, frontend HTML/CSS/JavaScript, persistencia opcional en MySQL mediante `mysql2` |
| Parametros totales | no disponible (no es un modelo de aprendizaje automatico) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente, no pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El sistema se compone de un servidor HTTP escrito con el modulo nativo de Node.js que sirve los recursos estaticos de `public/`, expone una API JSON y mantiene un generador de datos de muestra. Cada tick de muestreo el servidor emite una instantanea completa (atletas, sesiones, telemetria y eventos) mediante Server-Sent Events a traves de `GET /api/stream`, de modo que todas las consolas abiertas reciben las mismas lecturas y marcas de tiempo desde el mismo proceso.

Los modulos principales son `server.js` (servidor, activos estaticos, API, generador y difusion SSE), `database.js` (datos semilla de plantilla y sesiones, esquema y persistencia MySQL opcional), `public/index.html`, `public/app.js` y `public/styles.css` (la consola) e `init-db.js` (preparacion explicita del esquema para una base de datos de demostracion aislada). El arranque nunca crea tablas ni inserta registros: si `DATABASE_URL` esta definida, se realiza una comprobacion de version de esquema en solo lectura y solo se usa la persistencia cuando el esquema ya existe; en caso contrario, las sesiones viven en memoria y se pierden al reiniciar el proceso.

El generador de muestras sigue una forma de sesion plausible: rampa de calentamiento, bloque de trabajo, una breve pausa de caminata en modo carrera, un ciclo de zambullida aproximadamente cada 46 segundos en natacion y picos de impacto entre muestras de baja carga en deportes de impacto. Los limites de profundidad se definen por atleta.

## Capacidades

- Tres modos deportivos sobre una misma interfaz: natacion (pulso, estimacion de oxigeno y profundidad de agua), carrera y deportes de campo (pulso, cadencia de zancada y deteccion de posible caida) y artes marciales y gimnasia (impacto y revision de movimiento inusual).
- Monitor de atletas en directo: plantilla de la academia con pulso actual, senal deportiva, estado de sesion y bateria de la pulsera; al seleccionar un atleta se fija su panel de detalle.
- Gestion de sesiones: inicio y fin por atleta; al cerrar una sesion se escribe un resumen (profundidad maxima, pico de impacto o pulso medio, mas el numero de alertas) en el registro de sesiones.
- Acciones de entrenador: cinco tipos de alerta (peticion de ayuda, posible caida, impacto, movimiento inusual y atencion en el agua) que asocian un evento a la sesion en curso y aparecen en el feed de eventos.
- Feed de revision: cada evento conserva marca de tiempo, atleta y sesion; la confirmacion lo marca como visto por un entrenador sin eliminarlo del registro.
- Panel de insights: sesiones completadas y duracion media de sesion en ventanas de 7, 30 o 90 dias, con grafico de barras semanal.
- Seccion "About" con el resumen del producto, lo que funciona en esta version y lo que faltaria para un despliegue real en una academia.
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni capacidades de agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Demostracion academica de un sistema de telemetria deportiva: el servidor genera lecturas sinteticas con forma de sesion realista (calentamiento, trabajo, pausa y zambullidas periodicas), lo que permite ensenar el flujo completo de monitorizacion en directo sin hardware fisico.
- Pruebas de interfaz para entrenadores: la consola permite validar con usuarios finales la organizacion de la plantilla, el panel de detalle por atleta y las alertas antes de invertir en sensores reales.
- Validacion de arquitectura de difusion en tiempo real: el uso de Server-Sent Events con una instantanea por tick sirve como referencia para disenar sistemas donde varias consolas deben ver exactamente las mismas lecturas y marcas de tiempo desde un unico proceso.
- Simulacion de flujos de emergencia: las cinco alertas (peticion de ayuda, posible caida, impacto, movimiento inusual, atencion en el agua) permiten ensayar el registro, la asignacion de marca de tiempo y la confirmacion por parte del entrenador dentro de una sesion activa.
- Evaluacion de persistencia opcional: el proyecto permite comparar el modo en memoria con el modo MySQL sobre una base de datos aislada preparada con `pnpm init:demo`, util para estudiar estrategias de arranque que no crean tablas ni insertan datos automaticamente.
- Despliegue en contenedor como ejemplo de buenas practicas: el `Dockerfile` de la raiz construye una imagen Node 22 Alpine con `pnpm@11.25.0`, usuario sin privilegios, `node server.js` como comando y el puerto 3000 expuesto, con credenciales de base de datos inyectadas en tiempo de ejecucion.
- Base para un panel de analitica deportiva: el calculo de sesiones completadas y duracion media en ventanas de 7, 30 y 90 dias con grafico semanal puede reutilizarse como punto de partida para metricas de carga de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el proyecto no ejecuta ningun modelo ni requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica; el requisito es un entorno con Node.js.
- Entorno de ejecucion: Node.js 22 Alpine en la imagen de contenedor, gestor de paquetes `pnpm@11.25.0` con el lockfile incluido en el repositorio, y `mysql2` como unica dependencia declarada.
- Opciones de despliegue: ejecucion directa con `pnpm install --frozen-lockfile`, `pnpm check` y `pnpm start`; el servidor escucha en la variable `PORT` (por defecto 3000) y sirve `public/` junto con la API JSON. El `Dockerfile` de la raiz construye la imagen de produccion y la declaracion de despliegue apunta a ese Dockerfile y al endpoint sin autenticacion `GET /api/health`.
- Persistencia: opcional mediante MySQL; si `DATABASE_URL` no esta definida o el esquema no esta preparado, los registros de sesion residen en memoria y se reinician con el proceso.
- Latencia y throughput: no disponibles; la difusion SSE emite una instantanea por tick de muestreo, pero no se documentan cifras de latencia ni de capacidad.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de aprendizaje automatico y la informacion proporcionada no incluye proyectos comparables de telemetria deportiva.

## Limitaciones y advertencias

- Todos los datos son sinteticos: las lecturas, eventos y perfiles de atletas los genera el propio servidor y no proceden de hardware FinPulse fisico.
- No es un dispositivo medico ni sustituye la supervision de un adulto, segun la propia declaracion del autor.
- Los perfiles son inventados y se muestran como nombre mas inicial, al estilo de las plataformas de deporte juvenil para menores; no deben introducirse nombres reales de ninos, datos de contacto, datos de salud ni ubicaciones precisas.
- El arranque no crea tablas ni inserta registros: si se usa persistencia, el esquema debe prepararse antes de forma explicita y sobre una base de datos dedicada y aislada, nunca compartida ni de produccion.
- El modo en memoria pierde las sesiones al reiniciar el proceso.
- Antes de un despliegue real faltan sensores FinPulse validados en agua, pista y tapiz, umbrales calibrados por edad y revisados por personal de medicina deportiva, consentimiento de tutores, retencion de datos y revision de salvaguarda, y un flujo de respuesta a emergencias disenado junto al club.
- La publicacion no declara licencia, por lo que no se puede asumir ningun permiso de uso comercial o redistribucion.
- No se documentan idiomas soportados ni localizacion de la interfaz.
- No se han publicado benchmarks ni metricas de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mahmoud-mahdy/pulse-guard
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
