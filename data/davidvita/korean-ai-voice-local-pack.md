# DavidVita/Korean-AI-Voice-Local-Pack

## Resumen

Korean AI Voice - Soft Story Audio Local Voice Pack es un paquete de ficheros de voz para el plugin de Unreal Engine del mismo nombre, publicado por Soft Story Studio y distribuido a traves de Fab. No es un modelo de lenguaje ni un sistema de texto a voz autonomo: es un conjunto de seis voces coreanas preentrenadas, empaquetadas en ficheros cifrados (`student.ssvp`, 675 MB cada uno) junto con un decodificador de audio Vocos (`vocos.safetensors`, 54 MB) en formato safetensors. El plugin descarga estos ficheros automaticamente desde el repositorio cuando el usuario pulsa "Download Voice" en su ventana.

El pack resuelve un problema muy concreto: dotar de voces sinteticas en coreano a proyectos de Unreal Engine sin depender de servicios en la nube ni de APIs externas. Cada voz es fija y determinista: el modelo no acepta audio de referencia, por lo que no hay clonacion de voz. Las seis voces cubren un rango de genero y edad (tres femeninas, tres masculinas, con bandas de edad declaradas para dos de ellas).

La relevancia de este repositorio es limitada fuera del ecosistema del plugin: los ficheros `.ssvp` estan sellados y solo los abre el plugin, que ademas verifica tamano y SHA-256 antes de usarlos. El repositorio no incluye el modelo maestro (teacher model) de Soft Story Audio ni su motor de inferencia, de modo que no es posible ejecutar las voces de forma independiente. El tamano total del repo es de 4,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de voz sellado, formato propietario `.ssvp`; decodificador Vocos para la salida de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (texto a voz, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Fab Standard License (licencia `other`, enlace a EULA de Fab); el repositorio no concede ninguna otra licencia |
| Formato de pesos | `.ssvp` cifrado (675.154.384 bytes por voz) y `vocos.safetensors` (54.348.240 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo de voz: la model card no describe la red, el numero de parametros ni el proceso de entrenamiento. Lo unico documentado es que cada voz se entrega como un fichero `.ssvp` sellado y cifrado de 675 MB, acompanado de un decodificador Vocos en safetensors de 54 MB. El plugin comprueba el tamano y el valor SHA-256 de cada fichero antes de cargarlo, lo que actua como mecanismo de integridad.

El repositorio no incluye el modelo maestro de Soft Story Audio ni su motor de inferencia, por lo que no es posible replicar el entrenamiento ni inspeccionar los pesos. La model card indica que las voces estan generadas por IA y que son fijas, sin entrada de audio de referencia, lo que descarta cualquier capacidad de clonacion. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Sintesis de voz en coreano con seis voces predefinidas: nabom (femenina), mir (femenina), haeyum (femenina, decada de 1950), maeum (masculina, decada de 1960), uram (masculina) y badasol (masculina).
- Generacion de audio a partir de texto dentro del plugin de Unreal Engine, con descarga automatica de la voz desde el repositorio.
- Integracion con el editor de Unreal Engine mediante ventana propia, funciones Python y un conjunto de herramientas MCP (segun la documentacion del plugin en `docs/README.md`).
- Verificacion de integridad de los ficheros (tamano y SHA-256) antes de la carga.
- No soporta clonacion de voz ni audio de referencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; no es un modelo de lenguaje.
- No se documentan capacidades multilingues mas alla del coreano.

## Casos de uso

- Localizacion de videojuegos en Unreal Engine: el plugin permite generar dialogos hablados en coreano directamente en el editor, sin salir del motor ni contratar actores de voz para prototipos.
- Prototipado rapido de narrativa: equipos de diseno pueden asignar una de las seis voces a personajes no jugadores y escuchar lineas de dialogo durante la iteracion, con la ventaja de que todo el proceso es local y no depende de latencia de red.
- Produccion de audio para mods y proyectos independientes: al distribuirse bajo la Fab Standard License, los adquirientes del plugin pueden usar las voces en sus productos conforme al EULA de Fab.
- Automatizacion de pipelines de doblaje interno: las funciones Python del plugin permiten invocar la sintesis desde scripts, lo que facilita generar lotes de lineas de dialogo para revision.
- Integracion con herramientas de agentes via MCP: el conjunto de herramientas MCP documentado permite que asistentes externos controlen la generacion de voz dentro del editor.
- Demos y material promocional: las seis voces con bandas de edad y genero declaradas permiten cubrir distintos perfiles de personaje en una misma sesion de grabacion sintetica.
- Accesibilidad y avisos hablados en aplicaciones interactivas construidas sobre Unreal Engine, con la salvedad del etiquetado obligatorio de voz generada por IA en Corea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta dentro del plugin de Unreal Engine y no se documentan requisitos de memoria grafica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente mediante el plugin de Unreal Engine (ventana del editor, funciones Python y herramientas MCP). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: cada voz ocupa 675.154.384 bytes mas 54.348.240 bytes de Vocos; el repositorio completo ocupa 4,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue | Parametros |
|---|---|---|---|---|---|
| Korean AI Voice - Soft Story Audio Local Voice Pack | Pack de voces TTS para plugin de Unreal Engine | Coreano | Fab Standard License | Solo plugin de Unreal Engine | no disponible |
| Piper TTS | TTS local open source | Multiples | MIT | Binario local, integrable en motores | no disponible en la informacion |
| Coqui TTS (XTTS) | TTS con clonacion de voz | Multiples | MPL 2.0 (segun version) | Python, local | no disponible en la informacion |

La comparativa es estructural: el pack de Soft Story es un producto cerrado y especifico de un plugin, mientras que Piper y Coqui son frameworks abiertos y ejecutables de forma autonoma. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Los ficheros `.ssvp` estan cifrados y solo los abre el plugin; no funcionan de forma independiente y el repositorio no incluye el motor ni el modelo maestro.
- Cada voz es fija: no hay clonacion ni ajuste por audio de referencia.
- Solo se soporta coreano; no hay capacidades multilingues documentadas.
- La licencia es la Fab Standard License y el repositorio no concede ningun otro derecho; el uso comercial queda restringido a quienes hayan adquirido el plugin en Fab.
- La legislacion coreana (AI Basic Act) exige etiquetar como generado por IA cualquier audio de voz publicado; es una obligacion legal para productos distribuidos en Corea.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en dominios especificos; al ser un modelo de voz, el riesgo principal es la calidad y naturalidad de la sintesis, no verificable sin el plugin.
- No se dispone de informacion sobre latencia, throughput ni requisitos de hardware, lo que impide evaluar su idoneidad para produccion en tiempo real.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DavidVita/Korean-AI-Voice-Local-Pack
- Documentacion del plugin: https://huggingface.co/DavidVita/Korean-AI-Voice-Local-Pack/blob/main/docs/README.md
- EULA de Fab (Fab Standard License): https://www.fab.com/eula
- Soft Story Audio: https://softstoryaudio.com/
- Avisos de terceros: `License/MODEL_ATTRIBUTION.md`, `License/LICENSE_NOTICE_EN.md`, `License/Apache-2.0.txt`, `License/Vocos_LICENSE.txt` (dentro del repositorio)
