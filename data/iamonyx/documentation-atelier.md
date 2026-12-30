# iamonyx/documentation-atelier

## Resumen
`iamonyx/documentation-atelier` no es un modelo de lenguajes en el sentido habitual, sino un repositorio de documentación técnica en francés publicado por el autor `iamonyx` en Hugging Face. Según su model card, se trata de la biblioteca técnica pública del taller Onyx, un proyecto de personaje de videojuego modelado en Blender y animado en Unreal Engine 5.9 en Montreal. Los documentos cubren la cadena de herramientas, la trazabilidad de contenidos, la guía de modelado en Blender y el horizonte de videojuegos.

El repositorio se presenta como material escrito para ser releído y reutilizado, no como pesos entrenados ni como un artefacto inferible. El code de las herramientas asociadas reside en repositorios vecinos (`porte-fidelite`, `file-gpu`, `gabarits-porte-3d`, `onyx-agent`, `charte-graphique`), mientras que aquí se documenta el porqué y el cómo. Los documentos son copias públicas saneadas de versiones mantenidas en el repositorio de trabajo del taller.

Su relevancia es limitada fuera del contexto del proyecto: no hay pipeline declarado, ni arquitectura, ni tokenizador, ni pesos. Para desarrolladores e investigadores, el interés se reduce a la consulta del material documental publicado bajo licencia `other` y restringida a lectura y referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés (`fr`) |
| Licencia | other |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
No se ha publicado información sobre arquitectura, datos de entrenamiento, composición del dataset ni técnicas de optimización como RLHF o DPO. El repositorio no contiene pesos ni artefactos de inferencia; se trata de un conjunto de documentos en Markdown con normativa interna del taller: `ETAT-DE-LA-STACK.md`, `PROVENANCE-V1.md`, `PLAN-VOIE-3D-V1.md`, `GUIDE-BLENDER-V1.md` y `HORIZON-JEUX-VIDEO-V1.md`.

La organización del contenido separa la cadena de producción y sus normas de la vía de modelado 3D y videojuegos. Según la model card, cada documento se versiona primero en el repositorio de trabajo y luego se publica una copia saneada sin identificadores personales ni detalles de infraestructura interna.

## Capacidades
- Publicación de documentación técnica en francés sobre la cadena de herramientas del taller.
- Descripción de la procedencia de contenidos mediante firmas y manifiestos.
- Planificación de la vía 3D en etapas numeradas (0 a 6) hasta el paso de un control estricto.
- Guía de modelado en Blender: modelado, armadura y medidas aplicadas a este proyecto.
- Referencias al personaje Onyx en Unreal Engine 5.9 y a las licencias de aparición.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso
- Consulta de la guía de Blender del taller: un modelador puede revisar las secciones de armadura y medidas antes de retomar el personaje Onyx, aunque el material está acotado a este proyecto concreto.
- Verificación de procedencia de activos: el documento de proveniencia describe firmas y manifiestos para comprobar qué sale del taller, útil en auditorías internas de contenido.
- Planificación de hitos 3D: el plan de la vía 3D define etapas de 0 a 6 y sirve como lista de control para equipos que replican el flujo.
- Onboarding en la cadena de herramientas: el documento de estado de la stack describe máquina, herramientas y cadenas en servicio, lo que puede orientar a alguien que se incorpore al proyecto.
- Referencia de licencias para aparición en videojuegos: el documento de horizonte de videojuegos detalla las condiciones de uso del personaje en Unreal Engine 5.9.
- Documentación de decisiones técnicas: al registrar el porqué de cada elección, el repositorio puede usarse como registro de decisiones para revisar cambios posteriores del taller.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- No aplica: el repositorio no contiene pesos ni artefactos de inferencia.
- No requiere VRAM ni GPU para su consulta; basta con un editor de texto o un navegador.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama o TGI porque no existe un modelo ejecutable.
- Latencia y throughput: no disponibles por la misma razón.

## Comparativa con modelos similares
No disponible: no hay modelos comparables en la información proporcionada, ya que se trata de un repositorio documental y no de un modelo de lenguaje.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, código ni respuestas a partir de prompts.
- Contenido exclusivamente en francés; no hay versiones en otros idiomas.
- La licencia `other` restringe el uso: los textos son propiedad del taller y solo se publican para lectura y referencia.
- El personaje Onyx, sus archivos maestros y sus referencias canónicas no están publicados en ningún repositorio, según `LICENCE.md`.
- No hay métricas de rendimiento ni evaluación reproducible que permita comparar el proyecto con alternativas.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación externa.
- El material está fuertemente acotado a un proyecto concreto; su reutilización fuera del taller exigiría revisar los términos de `LICENCE.md`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/iamonyx/documentation-atelier
- Repositorios vecinos mencionados en la model card (sin URL directa proporcionada): `porte-fidelite`, `file-gpu`, `gabarits-porte-3d`, `onyx-agent`, `charte-graphique`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
