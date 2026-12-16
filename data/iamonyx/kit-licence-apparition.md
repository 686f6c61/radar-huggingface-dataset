# iamonyx/kit-licence-apparition

## Resumen

`iamonyx/kit-licence-apparition` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que contiene un documento legal y comercial: un kit de licencia para autorizar "apariciones" del personaje virtual Onyx en videojuegos. Lo publica el usuario `iamonyx`, que se identifica en la model card como un atelier de Montreal propietario del personaje. El repositorio está etiquetado con el idioma francés (`fr`) y la licencia `other`.

El contenido del repositorio es el archivo `KIT-LICENCE-APPARITION-JEU-V1.md`, que define el perímetro de una licencia de aparición (un juego, una duración, un territorio, unos soportes determinados), una lista cerrada de elementos nunca incluidos (archivo maestro del personaje, referencias canónicas, derecho de modificar la apariencia, derecho de sublicenciar), condiciones tipo, nueve componentes a tarifar y un proceso en cinco etapas con puntos de aprobación escrita. El documento se publica a título informativo y no concede ninguna licencia por sí mismo.

Su relevancia es documental y jurídica dentro del ecosistema de personajes virtuales y licencias de propiedad intelectual, no técnica: no hay pesos, arquitectura ni pipeline de inferencia asociados. Cualquier evaluador que busque un modelo desplegable debe descartar este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio documental) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (`fr`) |
| Licencia | other (documento informativo; el personaje Onyx y el kit siguen siendo propiedad del atelier; no se concede licencia de aparicion por este repositorio) |
| Formato de pesos | no disponible (el repositorio contiene documentacion en Markdown, no pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni artefactos de inferencia. Su contenido es un kit contractual en Markdown (`KIT-LICENCE-APPARITION-JEU-V1.md`) más un `LICENCE.md` que aclara que el documento no otorga derechos de uso del personaje.

La model card sitúa el kit dentro de una cadena de repositorios del mismo atelier: `charte-graphique` (apariencia canónica del personaje), `porte-fidelite` y `gabarits-porte-3d` (medidas de control de fidelidad), y `documentation-atelier` (hoja de ruta para videojuegos: base 3D neutral respecto al motor, Unreal 5 como prioridad y emisión diaria en Unity/VRM). No se proporcionan datos de entrenamiento, datasets ni innovaciones técnicas porque no existe componente de aprendizaje automático.

## Capacidades

- No hay capacidades de generación de texto, razonamiento, código, matemáticas ni visión: el repositorio no incluye modelo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al francés en la documentación (`fr`).
- Capacidad documental: define el perímetro licenciable de una aparición del personaje Onyx, la lista cerrada de exclusiones, condiciones tipo, nueve componentes a tarifar en formato de rejilla "a calibrar" y un proceso de cinco etapas con aprobación escrita en cada una.

## Casos de uso

- Gestión de licencias de personajes virtuales: un estudio que quiera incluir a Onyx en un juego consulta el kit para conocer de antemano qué se puede licenciar (un juego, una duración, un territorio, soportes definidos) y qué queda fuera (archivo maestro, referencias canónicas, modificación de apariencia, sublicencia).
- Negociación comercial previa: el documento fija la estructura de tarificación en nueve componentes sin precios predefinidos, lo que permite al atelier y al estudio calibrar cada partida antes de firmar.
- Due diligence de propiedad intelectual: un equipo legal puede usar la lista cerrada de exclusiones como checklist para verificar que un acuerdo no incluye derechos sobre el archivo maestro ni sublicencias.
- Diseño de flujos de aprobación: el proceso en cinco etapas con puntos de aprobación escrita sirve como plantilla para equipos que gestionan apariciones de personajes con control de calidad por "puerta de fidelidad".
- Referencia para otros ateliers: el kit se publica como ejemplo de política comercial basada en licenciar apariciones en lugar de vender el archivo maestro del personaje.
- Integración en pipelines de documentación: el repositorio puede enlazarse desde la documentación interna del atelier (`documentation-atelier`) para que cualquier solicitud externa parta de las mismas reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni pipeline de inferencia.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no aplica.

El único requisito es un cliente capaz de leer archivos Markdown desde Hugging Face o mediante clonado del repositorio.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos de IA comparables, ya que el repositorio es documental y no un modelo. Como referencia de categoría, otros repositorios de Hugging Face con licencias `other` y contenido contractual o de política de personajes cumplen una función análoga, pero no se dispone de datos concretos para una comparativa numérica.

## Limitaciones y advertencias

- No es un modelo de IA: no debe incluirse en catálogos de modelos evaluables ni en comparativas de rendimiento.
- El documento se publica a título informativo y no concede ninguna licencia de aparición; cualquier uso comercial requiere contacto por correo con el atelier.
- La licencia `other` no equivale a una licencia open source estándar; no hay permisos implícitos de uso, modificación ni redistribución del personaje.
- El idioma de la documentación es únicamente francés (`fr`), lo que puede limitar su uso por equipos no francófonos.
- No se especifican precios: los nueve componentes aparecen "a calibrar", por lo que no hay tarifas públicas.
- No hay información sobre jurisdicción aplicable, ley de contrato ni resolución de disputas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento comunitario.
- Las fechas de creación (2026-11-23) y actualización (2026-11-27) son las registradas en Hugging Face; no se dispone de más contexto sobre el calendario del proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/kit-licence-apparition
- Documento del kit (referenciado en la model card): `KIT-LICENCE-APPARITION-JEU-V1.md` dentro del repositorio
- Licencia del repositorio (referenciada en la model card): `LICENCE.md` dentro del repositorio
- Repositorios relacionados mencionados en la model card: `charte-graphique`, `porte-fidelite`, `gabarits-porte-3d`, `documentation-atelier` (sin URL directa proporcionada)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
