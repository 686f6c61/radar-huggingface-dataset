# JilapiAi/Blocklight-Story-Shorts-Kit

## Resumen

Blocklight-Story-Shorts-Kit es un repositorio de Hugging Face publicado por JilapiAi que no contiene un modelo de IA en sentido estricto, sino un hub de documentacion que recopila y explica cinco proyectos open source existentes para generar videos verticales de historias con estetica 3D de bloques, del estilo "In this town..." propio de los Shorts narrados. El repositorio declara el pipeline text-to-speech en sus metadatos, aunque su contenido real son guias de instalacion, prompts y ficheros de instrucciones para agentes de IA.

El proyecto principal recomendado es Roblox Animation Free Skill, de Enrai (enraidev), que convierte un fichero de voz en off o un simple tema en un MP4 vertical de 1080 x 1920 renderizado localmente con three.js en Chrome o Edge sin interfaz. El kit incluye alternativas como Roblox Reels Skill, Town Story Engine, Roblox Style Video Skill e In This Town, todas con licencia MIT y orientadas a agentes como Claude Code, Codex o Google Antigravity.

Su relevancia actual es practica: ofrece una via gratuita y local para producir Shorts animados sin APIs de pago ni marcas de agua, documentando que herramientas son gratuitas, que requieren planes de pago y que restricciones legales existen sobre los recursos incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio es un hub de documentacion y skills para agentes, no un modelo neuronal |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (tamano del repo: 0.0 GB; contiene Markdown, SVG y ficheros de instrucciones) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El contenido son ficheros Markdown (README, GUIDE, PROMPTS, SKILL, TROUBLESHOOTING) y un banner SVG que documentan el uso de herramientas de terceros. El pipeline declarado en los metadatos de Hugging Face es text-to-speech, pero la generacion de voz la realizan los proyectos referenciados: Kokoro en local, voces de Microsoft mediante edge-tts o ElevenLabs en el caso de Town Story Engine.

Las herramientas descritas emplean distintos motores de render: three.js ejecutado en Chrome o Edge sin interfaz, three.js con Remotion, Blender, un renderizador MP4 local o HyperFrames con Node.js. Los agentes objetivo son Google Antigravity, Claude Code, Codex, Cursor, Copilot y Gemini CLI. El repositorio no aporta datos de entrenamiento, dataset ni innovaciones tecnicas propias.

## Capacidades

- Recopilacion curada de cinco proyectos open source para generar Shorts verticales de historias con estetica 3D de bloques.
- Documentacion paso a paso de instalacion, incluida la plataforma Windows, con guia de la A a la Z.
- Prompts listos para copiar y pegar, tanto para el agente de IA como para la escritura de historias.
- Fichero SKILL.md con instrucciones que un asistente de IA puede seguir para guiar al usuario.
- Guia de resolucion de errores comunes y correcciones.
- Tabla comparativa de herramientas con autor, motor de render, agente objetivo, licencia y notas de gratuidad.
- Seccion sobre que es gratuito y que no, con limites de los planes gratuitos.
- Generacion de video vertical 1080 x 1920 en local mediante las herramientas referenciadas, con subtitulos sincronizados por palabra y efectos de sonido.
- No incluye capacidades de razonamiento, codigo, matematicas, vision ni tool calling propias: esas capacidades las aportan los agentes externos que ejecutan las skills.

## Casos de uso

- Produccion de Shorts narrados sin coste de API: el kit indica como usar Roblox Animation Free Skill con el plan gratuito de Google Antigravity para convertir un guion de voz en un MP4 vertical de 1080 x 1920 sin marcas de agua.
- Creacion de series de historias con formato fijo: In This Town ofrece una estructura cerrada de siete planos con final A o B, adecuada para publicar episodios periodicos con un formato repetible.
- Generacion de reels de 30 a 60 segundos: Roblox Reels Skill produce reels con personajes de bloques originales, voz local Kokoro, subtitulos sincronizados, musica y efectos, con un ejemplo completo llamado Hat Town construible desde la terminal.
- Renderizado sin agente de IA: Town Story Engine permite ejecutar el render con comandos Python manuales, util cuando no se dispone de un plan de pago de Claude Code.
- Variedad de formatos narrativos: Roblox Style Video Skill define doce formatos de historia de bloques, como carreras de obstaculos, pasillos de terror y comedia, para diversificar el catalogo de un canal.
- Flujo asistido por agente: con SKILL.md y PROMPTS.md, un asistente puede guiar la instalacion de Node.js 18+, Python 3.10+, FFmpeg y Chrome o Edge, y supervisar la generacion de la primera pieza.
- Prototipado rapido de conceptos: el metodo principal admite partir solo de un tema, sin fichero de voz previo, lo que sirve para validar ideas de historia antes de invertir en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU para el modelo, porque no hay modelo: el requisito es ejecutar las herramientas de render en local.
- Metodo principal (Roblox Animation Free Skill): Node.js 18 o superior, Python 3.10 o superior, FFmpeg y Google Chrome o Microsoft Edge.
- Roblox Reels Skill: Node 20 o superior, FFmpeg y Python 3.10 o superior.
- Town Story Engine: Blender, con opcion de render manual mediante Python.
- Roblox Style Video Skill: renderizador MP4 local, instalable con `npx skills add`.
- In This Town: HyperFrames con Node.js.
- El autor indica que en Linux se probo el metodo principal sin GPU tras cambiar una opcion grafica; no se detallan latencias ni throughput.
- Despliegue: ejecucion local en escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican.

## Comparativa con modelos similares

| Herramienta | Autor | Motor de render | Agente objetivo | Licencia | Notas de gratuidad |
|---|---|---|---|---|---|
| Roblox Animation Free Skill | Enrai (enraidev) | three.js en Chrome o Edge sin interfaz | Google Antigravity, tambien Claude Code y Codex | MIT | Plan gratuito de Antigravity; metodo principal |
| Roblox Reels Skill | playlikemen | three.js con Remotion | Claude Code, apps de Claude | MIT | Voz Kokoro local; Claude Code exige plan de pago |
| Town Story Engine | CocajolaOffical | Blender | Claude Code | MIT | Ejecutable a mano con Python; usa recursos de avatar de Roblox incluidos |
| Roblox Style Video Skill | yuzhang-zhong | Renderizador MP4 local | Claude Code, Codex, Cursor, Copilot, Gemini CLI | MIT | Doce formatos de historia; render local gratuito |
| In This Town | harishram5900 | HyperFrames con Node.js | Claude Code | MIT | Skill pequena con estructura fija de siete planos |

Estrellas en GitHub consultadas el 28 de diciembre de 2026: Roblox Animation Free Skill 86, Roblox Reels Skill 110, Town Story Engine 470, Roblox Style Video Skill 61, In This Town 4.

## Limitaciones y advertencias

- El repositorio no es un modelo de IA: no hay pesos, no hay inferencia y no debe evaluarse como tal. Su pipeline declarado (text-to-speech) no se corresponde con su contenido real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB; la validacion externa es practicamente inexistente.
- El autor advierte que el kit no anade un renderizador nuevo: cada herramienta pertenece a sus propios autores y las licencias y condiciones son las de esos proyectos.
- Town Story Engine incluye 33 personajes construidos con recursos de avatar de Roblox, que pertenecen a Roblox y a sus creadores; su uso comercial puede estar restringido.
- Varias herramientas estan pensadas para Claude Code, que requiere un plan de Claude de pago; el plan gratuito de Google Antigravity tiene un limite semanal de uso.
- La informacion de estrellas y fechas fue verificada por el autor el 28 de diciembre de 2026 y puede quedar desactualizada.
- No hay datos de idiomas soportados ni de calidad de las voces generadas.
- No se documentan sesgos, riesgo de alucinacion ni limites de contexto porque no hay modelo subyacente; los riesgos son los propios de los agentes de IA que ejecutan las skills.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit
- Guia de la A a la Z: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/GUIDE.md
- Prompts: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/PROMPTS.md
- SKILL.md: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/SKILL.md
- Resolucion de problemas: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/TROUBLESHOOTING.md
- Roblox Animation Free Skill: https://github.com/enraidev/roblox-animation-free-skill
- Roblox Reels Skill: https://github.com/playlikemen/roblox-reels-skill
- Town Story Engine: https://github.com/CocajolaOffical/town-story-engine
- Roblox Style Video Skill: https://github.com/yuzhang-zhong/roblox-style-video
- In This Town: https://github.com/harishram5900/in-this-town
