# iamonyx/documentation-atelier

## Resumen

El repositorio `iamonyx/documentation-atelier` no contiene un modelo de inteligencia artificial entrenado, sino la biblioteca tecnica publica del "atelier Onyx", un proyecto de personaje virtual (peluche digital) fabricado en Montreal. El autor, iamonyx, publica aqui guias, normas y bases de conocimiento en frances que documentan la cadena de produccion 100 % local del personaje: desde el diseno por capas y el rig Live2D hasta la generacion de video, la voz y la publicacion diaria.

El contenido se organiza en documentos tecnicos versionados: normas audiovisuales (por ejemplo, -14 LUFS / -1 dBTP, H.264, 1080 x 1920), fichas de control pre-publicacion, especificaciones de capas, planes para una via 3D con Blender y Unreal 5, y bases de conocimiento sobre animacion, humor, expresiones y produccion audiovisual. No hay pesos, arquitectura de red neuronal ni datos de entrenamiento asociados al repositorio.

Su relevancia es como referencia documental para equipos que construyan pipelines de produccion de contenido con IA local, no como recurso para evaluar un modelo. Los documentos publicados son copias sanitizadas de un repositorio de trabajo interno, sin identificadores personales ni detalles de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio contiene documentacion tecnica, no un modelo de IA |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (fr) |
| Licencia | other (documentacion publicada para lectura y referencia; los textos siguen siendo propiedad del atelier) |
| Formato de pesos | No aplica: no hay pesos (sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El contenido es un conjunto de documentos Markdown en frances que describen la cadena de produccion del personaje Onyx: guia de la cadena IA local (`GUIDE-CHAINE-IA-LOCALE.md`), normas audiovisuales (`NORMES-AV-V1.md`), ficha de control pre-publicacion (`FICHE-CONTROLE-PRE-PUBLICATION-V1.md`), sistema de imagenes de archivo (`SYSTEME-IMAGES-ARCHIVES-V1.md`), procedencia de contenidos (`PROVENANCE-V1.md`), especificacion de capas (`COUCHES-SPEC.md`) y una veille de modelos rapidos en Hugging Face con fecha 2026-11-23 (`VEILLE-MODELES-RAPIDES-HF-2026-11-23.md`).

La parte de via 3D y juegos incluye un plan de etapas 0 a 6 (`PLAN-VOIE-3D-V1.md`), un guia de Blender con modelado, armadura y medidas (`GUIDE-BLENDER-V1.md`), una ficha de decision de motor con recomendacion de doble via (`FICHE-DECISION-MOTEUR-V1.md`) y un horizonte de juegos con Unreal 5 prioritario y live diario en Unity/VRM (`HORIZON-JEUX-VIDEO-V1.md`). Las bases de conocimiento del personaje cubren animacion y cine, expresiones y comunicacion no verbal, humor, escenificacion y produccion audiovisual, fichas de escenas tipo y timings faciales (parpadeos, miradas, micro-movimientos).

El metodo de mantenimiento declarado es que cada documento se versiona primero en el repositorio de trabajo del atelier y luego llega aqui como copia publica sanitizada; si un documento y la practica divergen, se corrige el documento, nunca la practica en silencio.

## Capacidades

- No es un modelo de IA: no genera texto, codigo, matematicas, vision ni audio por si mismo.
- Documentacion de referencia para construir una cadena de IA 100 % local (modelos, roles, orden de etapas, de imagen a video).
- Normas audiovisuales de publicacion: -14 LUFS / -1 dBTP, H.264, 1080 x 1920 real, etiquetado de contenido generado por IA.
- Ficha de control pre-publicacion aplicable a cada pieza antes de salir.
- Especificacion de capas del personaje para rig 2D (recorte, nomenclatura, orden).
- Procedencia de contenidos mediante firmas y manifiestos.
- Plan de via 3D con etapas definidas, guia de Blender y decision de motor (Unreal 5 prioritario, Unity/VRM para live diario).
- Bases de conocimiento sobre animacion, expresiones, humor, escenificacion y timings faciales.
- Veille de modelos rapidos en Hugging Face con candidatos medidos, retenidos y descartados.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no aplica (no es un modelo).

## Casos de uso

- Diseno de un pipeline de produccion audiovisual local: usar `GUIDE-CHAINE-IA-LOCALE.md` y `NORMES-AV-V1.md` como especificacion base para montar una cadena de generacion de video con modelos locales, fijando parametros concretos de loudness, codec y resolucion.
- Control de calidad pre-publicacion: aplicar `FICHE-CONTROLE-PRE-PUBLICATION-V1.md` como checklist obligatoria a cada pieza generada antes de publicarla, reduciendo el riesgo de publicar contenido fuera de norma.
- Rigging 2D de un personaje: seguir `COUCHES-SPEC.md` para recortar, nombrar y ordenar las capas del personaje y alimentar el rig Live2D de forma consistente.
- Trazabilidad de contenido generado: implantar `PROVENANCE-V1.md` (firmas y manifiestos) para demostrar el origen de cada pieza que sale del estudio, util en entornos con requisitos de auditoria.
- Planificacion de una via 3D: usar `PLAN-VOIE-3D-V1.md` y `GUIDE-BLENDER-V1.md` para organizar las etapas 0 a 6, desde la ficha de modelo hasta el modelo que pasa la puerta estricta, con medidas y armadura definidas.
- Decision de motor de juego: consultar `FICHE-DECISION-MOTEUR-V1.md` y `HORIZON-JEUX-VIDEO-V1.md` para elegir entre Unreal 5 (socle 3D motor-neutro) y Unity/VRM (live diario), con criterios de momento de decision.
- Documentacion de animacion y humor de un personaje: reutilizar `COMPETENCES-ANIMATION-CINEMA-V1.md`, `COMPETENCES-HUMOUR-V1.md` y `FICHE-TIMINGS-VISAGE-V1.md` como base de conocimiento para escribir guiones y animar micro-movimientos faciales coherentes.
- Seleccion de modelos rapidos: usar `VEILLE-MODELES-RAPIDES-HF-2026-11-23.md` como registro de candidatos medidos y descartados para justificar elecciones tecnicas en un proyecto de IA local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable; la unica referencia a mediciones es la veille de modelos rapidos, que no incluye cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (el repositorio no contiene pesos ni modelo).
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica (no hay servidor de inferencia; el contenido son documentos Markdown).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es documentacion tecnica, no un modelo, por lo que no existe una categoria de modelos comparables con la que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; no hay pesos, tokenizador ni configuracion de inferencia.
- Idioma unico: todo el contenido esta en frances; no hay version en castellano ni en otros idiomas.
- Licencia `other`: los textos siguen siendo propiedad del atelier y se publican solo para lectura y referencia; el uso comercial o la redistribucion derivada requiere revisar `LICENCE.md`.
- El personaje Onyx, sus archivos maestros y sus referencias canonicas no se publican en ningun repositorio, por lo que la documentacion no es suficiente para reproducir el personaje completo.
- Las copias publicas estan sanitizadas: pueden faltar detalles de infraestructura interna presentes en el repositorio de trabajo, lo que limita la reproducibilidad exacta.
- Fechas de creacion y actualizacion (2026-11-23 y 2026-11-27) y la veille con fecha 2026-11-23: verificar vigencia antes de reutilizar recomendaciones de modelos.
- Sin descargas ni likes registrados en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo generativo; el riesgo se traslada a quien interprete los documentos como especificaciones cerradas sin contrastarlos con la practica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/documentation-atelier
- Repositorios vecinos citados en la model card (sin URL directa en la informacion proporcionada): `porte-fidelite`, `file-gpu`, `gabarits-porte-3d`, `onyx-agent`, `charte-graphique`
- Documento de licencia citado en la model card: `LICENCE.md` (sin URL directa en la informacion proporcionada)
- Papers, blogs, demos y repositorios adicionales: no disponibles en la informacion proporcionada.
