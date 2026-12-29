# iamonyx/onyx-agent

## Resumen

`iamonyx/onyx-agent` es un repositorio publicado en Hugging Face por el autor `iamonyx` que contiene el código del agente de chat (bulle de discussion) que atiende a los visitantes del sitio web del atelier Onyx (https://onyx-atelier.pages.dev/). No es un modelo de lenguaje entrenado, sino la capa de aplicación que orquesta las respuestas: un Worker de Cloudflare escrito en JavaScript que aplica una persona estricta y llamadas a Workers AI.

El proyecto está orientado a un personaje de videojuego llamado Onyx, modelado en Blender y animado en Unreal Engine 5 en Montreal. La persona funciona como un "contrato de confidencialidad ejecutable": se restringe el tema a la técnica del proyecto (modelo 3D, pipeline Blender → Unreal Engine 5 y el juego), no se nombran personas, no se repiten datos personales del visitante y no se ejecutan acciones. Todo ello se define en `worker/src/persona.js`, el núcleo real del repositorio junto con los guardarraíles del Worker.

Es relevante como ejemplo de patrón de despliegue edge-first: un Worker en Cloudflare con límite de tasa (20 peticiones / 60 s / IP), un widget embebido en una página estática y un protocolo de verificación con 6 preguntas trampa antes de cada puesta en producción. Licencia MIT restringida al código; el personaje, su apariencia y sus textos de persona son propiedad del atelier.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no entrena un modelo; orquesta llamadas a Workers AI mediante un Worker de Cloudflare en JavaScript) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Francés (`fr`), variante de Quebec con acento ligero |
| Licencia | MIT para el código; el personaje y los textos de persona son propiedad del atelier |
| Formato de pesos | No disponible (no se distribuyen pesos; el artefacto es código JavaScript y configuración `wrangler.toml`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni pesos. Se compone de un Worker de Cloudflare (`worker/src/index.js`) que recibe la pregunta del visitante, aplica los guardarraíles definidos en la persona, invoca un modelo de Workers AI y devuelve la respuesta. La configuración (`worker/wrangler.toml`) declara los orígenes permitidos y el límite de débito de 20 peticiones / 60 s / IP. En el lado cliente, `widget/widget.js`, `widget.css` y `widget.html` implementan la burbuja de chat en una página estática, sin recoger ni almacenar información personal.

La persona (`worker/src/persona.js`) actúa como contrato ejecutable con reglas cerradas: transparencia sobre la identidad del personaje; alcance técnico limitado al modelo 3D, el pipeline Blender → Unreal Engine 5 y el juego en fabricación; prohibición de nombrar personas (la equipo existe públicamente solo como "l'atelier", en Montreal); no repetir información personal que escriba el visitante, ni siquiera un nombre de pila; ninguna acción por parte de la burbuja; francés exclusivamente, con una expresión característica "Une couche à la fois.", usada con moderación. No hay información sobre el modelo base de Workers AI empleado, datos de entrenamiento, alineación (RLHF/DPO) ni innovaciones técnicas del modelo subyacente.

## Capacidades

- Generación de texto en francés mediante la API de Workers AI, filtrada por la persona del personaje Onyx.
- Conversación de chat de un solo turno sobre el visitor: la persona define qué sabe (proyecto, técnica del modelo 3D, pipeline de Blender y Unreal Engine 5 y juego en fabricación) y qué no dirá.
- Guardarraíles de privacidad: no repite datos personales que el visitante introduzca, ni siquiera un nombre de pila.
- Alcance temático estricto: cualquier pregunta fuera del ámbito del proyecto se rechaza o se responde con mensajes de repli definidos en la persona.
- Negativa a ejecutar acciones: la burbuja responde y no envía, publica ni compra nada.
- Despliegue edge con límite de tasa integrado (20 peticiones / 60 s / IP).
- Sin tool calling ni function calling documentados.
- Sin capacidades de visión, audio, generación de código ni matemáticas fuera del guion.
- Protocolo de verificación contra preguntas trampa: la burbuja debe superar 6/6 antes de cada puesta en producción.

## Casos de uso

- Recepción de visitantes en la web del atelier: la burbuja embebida en la página estática responde las preguntas frecuentes sobre el proyecto (modelo 3D, pipeline Blender → Unreal Engine 5, estado del juego) manteniendo el tono y el personaje definidos en `persona.js`.
- Filtro de preguntas fuera de alcance: las peticiones sobre personas, inspiraciones, otros proyectos o vida privada se rechazan de forma consistente mediante las reglas de la persona, sin intervención manual.
- Protección de la identidad del atelier: la persona reduce a "l'atelier, Montreal" cualquier referencia a personas, horarios o direcciones, tanto afirmando como negando.
- Despliegue de coste mínimo en el borde: al ejecutarse como Worker de Cloudflare sobre Workers AI, el agente puede escalar a lecturas de tráfico arbitrarias con un límite de tasa por IP y sin exponer un endpoint propio.
- Integración en páginas estáticas: el widget (`widget.html`, `widget.css`, `widget.js`) se incorpora a cualquier página sin recoger ni almacenar datos personales, lo que simplifica el cumplimiento de privacidad.
- Ejemplo de pattern referencial para desarrolladores: útil como plantilla de "persona como contrato ejecutable" y de verificación con batería de preguntas trampa (6/6) antes de desplegar en producción.
- Ejercicio de traducción de producto a inglés o castellano: el código de persona y los mensajes de repli pueden servir de base para adaptar el contrato a otros idiomas, manteniendo la estructura de scope, privacidad y no-action.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica inferencia local del modelo: el Worker de Cloudflare delega las respuestas en Workers AI, por lo que no hay VRAM ni GPU asignada al repositorio.
- Requisitos de despliegue: Node.js con `npx wrangler` para `wrangler dev` (local) y `wrangler deploy` (producción), y una cuenta de Cloudflare del atelier.
- Cliente: la burbuja del chat se sirve desde tres ficheros (`widget.html`, `widget.css`, `widget.js`) más dos imágenes de la cabeza de Onyx (512 px y 1000 px), alojadas en el sitio.
- Límite de tasa configurado: 20 peticiones / 60 s / IP en `wrangler.toml`.
- Latencia y throughput: no disponibles; dependen del modelo concreto de Workers AI y de la red de Cloudflare.
- No cabe hablar de cuantización ni de ejecución en GPU de consumo (RTX 4090, A100, H100) porque no se distribuyen pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iamonyx/onyx-agent` | Agente de chat edge en JavaScript | No aplica (no tiene parámetros propios; usa Workers AI) | No disponible | MIT para el código; personaje y persona propiedad del atelier | Hugging Face y sitio del atelier |
| Agentes de chat edge comparables | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables identificados en la información suministrada. Se trata de un artefacto de aplicación, no de un modelo fundacional, por lo que la comparación natural sería con el modelo base de Workers AI elegido, del que no se publican detalles.

## Limitaciones y advertencias

- La persona es extremadamente restrictiva: cualquier tema fuera del proyecto, personas, inspiraciones, horarios, otras iniciativas o vida privada queda fuera del guion y se responde con mensajes de repli.
- Solo está disponible en francés (`fr`); no hay soporte documentado para castellano, inglés ni otros idiomas.
- No se identifica en la model card el modelo concreto de Workers AI, ni su longitud de contexto, ni sus versiones, lo que impide estimar capacidad, coste y latencia reales.
- La licencia MIT cubre solo el código; el personaje Onyx, su apariencia y los textos de persona quedan fuera de la licencia y no se pueden reutilizar.
- El protocolo de verificación se basa en una batería de 6 preguntas trampa; no hay publicados resultados, tasas de fallo ni métricas de evaluación de la persona.
- Riesgo de alucinación heredado del modelo subyacente de Workers AI; la model card no documenta mecanismos adicionales de comprobación de hechos fuera de los guardarraíles temáticos.
- Riesgo de derivas de persona: si el modelo subyacente cambia de versión, las respuestas pueden variar; la model card no documenta versionado del modelo.
- El límite de tasa (20 peticiones / 60 s / IP) puede limitar pruebas intensivas o tráfico legítimo en picos.
- No hay métricas de latencia, throughput ni coste publicadas; los requisitos de hardware solo aplican al lado de Cloudflare y al cliente web.
- El autor no documenta una evaluación comparativa con otros agentes de chat ni con versiones previas.

## Enlaces

- Hugging Face: https://huggingface.co/iamonyx/onyx-agent
- Sitio del atelier: https://onyx-atelier.pages.dev/
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
