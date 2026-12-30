# iamonyx/kit-licence-apparition

## Resumen

`kit-licence-apparition` es un repositorio de Hugging Face publicado por el usuario `iamonyx` que, a pesar de su apariencia de ficha de modelo, no contiene ningun modelo de IA: aloja un documento legal en frances (`KIT-LICENCE-APPARITION-JEU-V1.md`) que define el marco comercial para licenciar "apariciones" de un personaje ficticio llamado Onyx en videojuegos de terceros. Onyx se describe como un personaje modelado en Blender y animado en Unreal Engine 5 en un atelier de Montreal.

El kit establece el perimetro de lo que puede cubrir una licencia de aparicion (un juego concreto, una duracion, un territorio y unos soportes definidos), una lista cerrada de exclusiones (el archivo maestro del personaje, las referencias canonicas, el derecho de modificar la apariencia y el derecho de sublicenciar), condiciones tipo, nueve componentes a tarifar y un proceso de cinco etapas con aprobaciones por escrito.

Su relevancia es nula para desarrolladores o investigadores que busquen un modelo para inferencia: no hay pesos, ni arquitectura, ni pipeline declarado, ni descargas ni likes en la fecha de actualizacion (25 de diciembre de 2026). Se documenta aqui para dejar constancia de que el identificador corresponde a un artefacto documental y no a un sistema de aprendizaje automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; el repositorio contiene documentacion legal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Frances (segun la metadata; aplica al documento, no a capacidades linguisticas de inferencia) |
| Licencia | other (documento informativo; ver `LICENCE.md` en el repositorio) |
| Formato de pesos | no disponible (sin archivos de pesos: ni safetensors, ni GGUF, ni similares) |

## Arquitectura y entrenamiento

No existe arquitectura ni proceso de entrenamiento asociado. El contenido del repositorio es un documento de licenciamiento redactado fuera de un marco de publicacion de pesos: `KIT-LICENCE-APPARITION-JEU-V1.md`. La model card describe un perimetro contractual, condiciones basadas en aprobacion previa, conformidad con una charte graphique y control de calidad mediante una "porte de fidelite" del atelier, ademas de nueve componentes a tarifar y un proceso de cinco etapas.

La model card deja explicito que el kit no concede por si mismo ninguna licencia de aparicion y que el personaje y el documento siguen siendo propiedad del atelier. No se mencionan conjuntos de datos, tokens de entrenamiento, tecnicas de alineamiento (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- No ofrece capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No hay soporte declarado de tool calling ni de function calling.
- No hay soporte de agentes ni de razonamiento multi-paso.
- No hay capacidades multilingues de inferencia; el unico idioma presente en la metadata es el frances, correspondiente al documento.
- Unica funcionalidad integrada: el kit documental, que cubre delimitacion de perimetro, condiciones tipo, componentes de tarificacion y proceso de aprobacion en cinco etapas.

## Casos de uso

- Consulta legal preliminar en un estudio de videojuegos: leer `KIT-LICENCE-APPARITION-JEU-V1.md` para conocer de antemano que usos de la aparicion de Onyx son posibles y cuales estan excluidos, antes de contactar con el atelier.
- Planificacion de integracion de un personaje licenciado en un proyecto Unreal Engine 5: el kit documenta el horizonte de la cadena del atelier (socle 3D motor-neutro y Unreal Engine 5 en prioridad) y el proceso de entrega de un paquete de aparicion derivado.
- Presupuesto de licencias: el documento lista nueve componentes a tarifar con estructura fija, lo que permite construir una plantilla de coste interna sin precios preestablecidos.
- Gestion de cumplimiento y revision de marca: la lista cerrada de exclusiones (archivo maestro, referencias canonicas, modificacion de apariencia, sublicencia) sirve como checklist de cumplimiento para el equipo legal del licenciatario.
- Flujo de aprobaciones internas: el proceso en cinco etapas con aprobaciones por escrito encaja en la gestion de cambios de un pipeline de produccion de assets.
- Investigacion de repositorios en Hugging Face: este registro sirve como caso de estudio de contaminacion de la taxonomia del hub, util para quien disene filtros o inventarios automaticos que descarten repositorios sin artefactos de modelo.
- No es adecuado para ninguna tarea de inferencia en produccion: no hay pesos, no hay servidor de inferencia y no hay licencia de uso de software concedida por el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene artefactos evaluables, por lo que no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no existen pesos que cargar.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica, al no haber modelo.
- Opciones de despliegue: no aplica; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Unica dependencia real: cualquier cliente capaz de leer Markdown desde un repositorio de Hugging Face (navegador, `git clone` o la API del hub).

## Comparativa con modelos similares

| Repositorio | Contenido | Parametros | Contexto | Licencia | Adecuado para inferencia |
|---|---|---|---|---|---|
| iamonyx/kit-licence-apparition | Documento legal (kit de licenciamiento de apariciones) | no disponible | no disponible | other | no |
| Modelo de tipo LLM equivalente | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables porque el identificador corresponde a un documento contractual, no a un modelo. Cualquier comparacion con LLM de la misma categoria careceria de sentido: no hay eje de parametros, contexto ni rendimiento que contrastar.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, codigo de inferencia ni configuracion de arquitectura, pese a aparecer en la metadata del hub con etiquetas propias de modelos.
- Riesgo de confusion en catalogos y buscadores: el pipeline no esta disponible, hay 0 descargas y 6 likes ausentes (0 likes), y el unico idioma declarado es el frances; las herramientas de inventario que filtren por categoria pueden clasificarlo erroneamente.
- Restricciones de licencia: la licencia es `other` y la model card indica que el kit y el personaje siguen siendo propiedad del atelier y que el repositorio no concede ninguna licencia de aparicion. Cualquier uso comercial requiere contacto por el correo publico del atelier.
- Catalogacion linguistica: la metadata declara frances como unico idioma, pero no hay corpus ni evaluacion linguistica asociada al repositorio.
- Ausencia de soporte tecnico y de versionado de modelo: el repositorio se actualizo por ultima vez el 25 de diciembre de 2026 y no documenta cambios ni historial de versiones.
- La model card menciona otros repositorios del atelier (`charte-graphique`, `porte-fidelite`, `gabarits-porte-3d`, `documentation-atelier`) sin enlaces verificables en la informacion disponible.
- No hay manifestaciones sobre sesgos ni alucinacion porque no hay sistema generativo implicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/kit-licence-apparition
- Documento del kit (ruta relativa citada en la model card): `KIT-LICENCE-APPARITION-JEU-V1.md` dentro del repositorio
- Archivo de licencia (ruta relativa citada en la model card): `LICENCE.md` dentro del repositorio
- Repositorios del atelier citados sin URL: `charte-graphique`, `porte-fidelite`, `gabarits-porte-3d`, `documentation-atelier`
- No se han encontrado papers, blogs, demos ni repositorios de codigo adicionales en la informacion disponible.
