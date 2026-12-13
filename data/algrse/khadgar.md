# algrse/khadgar

## Resumen

Khadgar es un widget de escritorio para Windows, desarrollado por el usuario algrse, que actúa como asistente para el juego World of Warcraft: Forever y para tareas ligeras de mantenimiento del PC. No se trata de un modelo de lenguaje entrenado por el autor, sino de una aplicación que actúa como cliente de APIs de terceros (GPT de OpenAI y Gemini de Google), empaquetada junto con un addon para el juego llamado KhadgarCompanion. El repositorio de Hugging Face aloja el instalador, el código del widget y el addon, no pesos de un modelo.

La relevancia del proyecto es limitada en el ámbito de la investigación en IA: no publica arquitectura, datos de entrenamiento ni benchmarks propios, y su funcionamiento depende por completo de modelos propietarios accedidos mediante claves de API o sesiones de Codex. La ficha que sigue documenta lo que el repositorio declara, marcando como no disponible todo aquello que no se especifica.

El addon KhadgarCompanion se limita a leer datos a través de la API oficial del juego y los guarda al hacer `/reload` o al salir, sin automatizar acciones ni modificar el cliente del juego. La licencia indicada es "other", sin que se detallen sus términos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje propio; es un cliente de APIs GPT y Gemini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo de terceros invocado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados) |
| Formato de pesos | no disponible (el repositorio contiene instalador, widget en PowerShell WPF, servicio en Node.js y addon de WoW) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red neuronal ni sobre entrenamiento, porque el proyecto no incluye un modelo propio. La aplicación se compone de un widget de escritorio implementado en PowerShell con WPF y de un servicio local en Node.js. La inferencia se delega en servicios externos: por defecto GPT, mediante clave de API, importación de sesión de Codex o inicio de sesión con ChatGPT, y de forma opcional Gemini, mediante una clave gratuita de Google AI Studio.

El instalador copia la aplicación en `%LOCALAPPDATA%\Khadgar`, descarga Node.js portable desde nodejs.org verificando su SHA256 e instala el paquete npm `@openai/codex` si no está presente. También localiza la carpeta de World of Warcraft: Forever e instala el addon. El sistema de actualizaciones consulta el repositorio al arrancar y cada cuatro horas, descarga la nueva versión, verifica el SHA256 de cada archivo, guarda copia de seguridad y se reinicia. Las claves se almacenan cifradas para el usuario de Windows. No se documentan técnicas como RLHF, DPO ni decodificación especulativa, al no existir modelo propio.

## Capacidades

- Chat con IA dentro del widget, apoyado en GPT o Gemini según la configuración elegida.
- Asistencia para subir de nivel, misiones, equipo y mercado en World of Warcraft: Forever.
- Lectura de datos del juego mediante el addon KhadgarCompanion usando la API oficial, con guardado al hacer `/reload` o al salir.
- Mantenimiento ligero del PC, según la descripción del proyecto.
- Actualización automática con verificación de integridad por SHA256.
- Almacenamiento cifrado de claves de API para el usuario de Windows.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible.

## Casos de uso

- Consulta de dudas sobre misiones y progresión: el widget permite preguntar por pasos de una misión o rutas de subida de nivel, apoyándose en el modelo GPT o Gemini configurado y en los datos que el addon haya guardado del juego.
- Análisis de equipo y mercado: el addon registra datos del personaje y del mercado al hacer `/reload`, y el chat puede usarlos como contexto para recomendar mejoras de equipo o decisiones de compra y venta.
- Asistente de escritorio para tareas cotidianas del PC: el widget centraliza consultas rápidas sin salir del escritorio, con el mantenimiento ligero que el proyecto declara.
- Despliegue personal en un solo equipo Windows: el instalador copia la aplicación sin privilegios de administrador en `%LOCALAPPDATA%`, lo que facilita probarla en un PC doméstico.
- Uso con proveedor alternativo: quien prefiera no usar GPT puede configurar una clave gratuita de Gemini como reserva, útil para reducir costes o como plan de contingencia.
- Actualización controlada en entornos con requisitos de integridad: la verificación SHA256 de cada archivo y la copia de seguridad previa permiten auditar los cambios de versión; se puede desactivar creando `no-autoupdate.txt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en local; la inferencia se ejecuta en los servidores de OpenAI o Google.
- GPU recomendadas: no disponible; no se requiere GPU dedicada para el widget.
- Compatibilidad con GPU de consumo: irrelevante para el funcionamiento del widget, que solo necesita Windows y conectividad de red.
- Despliegue: instalador propio (`Instalar-Khadgar.cmd`), Node.js portable y el paquete npm `@openai/codex`; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; dependen del proveedor externo y de la conexión del usuario.

## Comparativa con modelos similares

No disponible. Khadgar no es un modelo de lenguaje comparable con otros modelos open source; es una aplicación cliente de APIs propietarias. Como referencia de la categoría de asistentes de escritorio con integración de juego, no se dispone de datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA propio: la calidad y el comportamiento dependen de GPT o Gemini, con sus propias políticas, límites de uso y costes.
- La licencia "other" no detalla condiciones de uso comercial; conviene contactar con el autor antes de cualquier explotación más allá del uso personal.
- El proyecto es personal y declara no tener relación con Blizzard Entertainment; World of Warcraft es una marca de Blizzard.
- El addon solo lee datos con la API oficial y no automatiza el juego, pero el uso de asistentes externos junto con addons puede estar sujeto a las normas del juego; verificar su cumplimiento.
- El instalador descarga Node.js portable y un paquete npm desde Internet; aunque verifica SHA256, implica confiar en el repositorio y en los orígenes de descarga.
- Las claves de API se guardan cifradas para el usuario de Windows, pero el modelo de amenaza no se documenta en detalle.
- No hay información sobre sesgos, alucinación, idiomas soportados ni limitaciones de contexto propias, al no existir modelo entrenado por el autor.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin evidencia de uso o validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/algrse/khadgar
- Instalador directo: https://huggingface.co/algrse/khadgar/resolve/main/Instalar-Khadgar.cmd?download=true
- Clave de Gemini (Google AI Studio): https://aistudio.google.com/apikey
- Node.js: https://nodejs.org
- Paquete npm de Codex: https://www.npmjs.com/package/@openai/codex
