# kamorle/heart-family-teasers

## Resumen

`kamorle/heart-family-teasers` no es un modelo de lenguaje, sino un repositorio de tarjetas de personaje (character cards) en formato `chara_card_v2`, distribuidas como pares de ficheros PNG y JSON. Contiene dos personajes companion: TerraHeart y Asher Heart, en sus ediciones gratuitas de presentacion ("teaser"). El autor, kamorle, las disena para ejecutarse sobre un modelo propio del usuario, en local o mediante API, de modo que la tarjeta aporta la personalidad y la aplicacion cliente aporta la inferencia.

El repositorio no incluye pesos, tokenizador, configuracion de arquitectura ni codigo de inferencia: su tamano total es de 0,0 GB y no declara pipeline, licencia ni idiomas en los metadatos de Hugging Face. Su relevancia es acotada al ecosistema de roleplay y compania conversacional (SillyTavern y cualquier cliente compatible con `chara_card_v2`), no al desarrollo de modelos ni a la evaluacion tecnica de capacidades de IA.

Las versiones completas (ediciones Basic y Unpacked de ambos personajes, growth packs, guia de inicio y changelog) se distribuyen de pago por 5 dolares en Ko-fi, con paginas de las versiones gratuitas tambien publicadas en Chub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; tarjeta de personaje en formato chara_card_v2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que el usuario conecte en su aplicacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos; la model card indica que las ediciones teaser pueden compartirse tal cual y sin modificar, y que las tarjetas completas son de uso personal |
| Formato de pesos | no aplica; ficheros PNG y JSON (`terraheart-lite.png`, `terraheart-lite.json`, `asher-lite.png`, `asher-lite.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado al repositorio. Cada personaje se define mediante una tarjeta estructurada en JSON, con campos de aspecto, naturaleza, voz y una primera conversacion, que se importa en clientes compatibles con `chara_card_v2` (por ejemplo, SillyTavern, desde el panel de personajes con la opcion Import Character). El PNG y el JSON de cada personaje contienen la misma tarjeta en dos formatos, por lo que solo debe importarse uno.

El diseno declarado de las versiones completas introduce dos paginas estructuradas inicialmente en blanco, "What they have lived" y "What they have decided", junto con un growth pack que describe como se rellenan con el registro real de la interaccion del usuario. La model card no aporta detalles sobre el esquema exacto de esos campos en las ediciones teaser, ni sobre el modelo de lenguaje recomendado para darles voz.

## Capacidades

- Definicion de personalidad de dos personajes companion: TerraHeart (calida, bromista, sin juicios) y Asher Heart (su contraparte masculina, con el mismo diseno).
- Incluye aspecto, naturaleza, voz y una primera conversacion en las ediciones gratuitas.
- Compatibilidad con clientes que implementen `chara_card_v2`, con instrucciones especificas para SillyTavern.
- Ejecucion sobre un modelo local o remoto elegido por el usuario; la tarjeta no realiza llamadas de red ("nothing phones home").
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling, agentes ni multilingues propias: todas dependen del modelo que se conecte en la aplicacion.
- No se mencionan etiquetas think ni modos de razonamiento en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: importar `terraheart-lite.png` o `asher-lite.png` como personaje y conectar un modelo local o una API para mantener conversaciones de compania con la personalidad predefinida.
- Prototipado de aplicaciones de compania conversacional: usar las tarjetas como fixtures de prueba para validar el parseo de `chara_card_v2` y el renderizado de campos de personaje en un cliente propio.
- Evaluacion de modelos en tareas de personaje: comparar como distintos modelos locales dan voz a la misma tarjeta y valorar coherencia de tono, adherencia al personaje y longitud de respuesta.
- Despliegue completamente local y privado: al no haber llamadas de red en la tarjeta, encaja en entornos donde la conversacion no debe salir de la maquina, combinada con un servidor de inferencia local.
- Base para tarjetas derivadas: la licencia de las ediciones teaser permite redistribuirlas sin modificar, lo que sirve para empaquetar demos o entornos de prueba con personajes ya listos.
- Documentacion de referencia para autores de personajes: las paginas de crecimiento descritas para las versiones completas sirven como idea de diseno para registrar de forma estructurada la historia de una interaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable; el rendimiento dependera integramente del modelo de lenguaje que el usuario conecte en su aplicacion.

## Requisitos de hardware

- VRAM para inferencia: no disponible para la tarjeta; los ficheros PNG y JSON ocupan practicamente nada y el repositorio declara 0,0 GB.
- GPU recomendadas: no disponibles. El requisito real lo marca el modelo de lenguaje que se conecte en el cliente.
- GPU de consumo: la tarjeta cabe en cualquier equipo, incluidos moviles y equipos sin GPU; la inferencia asociada depende del modelo elegido.
- Opciones de despliegue: SillyTavern (importacion de personaje desde PNG) y cualquier aplicacion compatible con `chara_card_v2`; para la parte de modelo, no se indica ningun servidor concreto en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | heart-family-teasers | Tarjetas de personaje genericas (chara_card_v2) | Modelos de lenguaje para roleplay |
|---|---|---|---|
| Tipo de artefacto | Tarjeta de personaje (PNG/JSON) | Tarjeta de personaje (PNG/JSON) | Pesos de modelo |
| Parametros | no aplica | no aplica | variable |
| Contexto | depende del modelo conectado | depende del modelo conectado | definido por el modelo |
| Rendimiento | no disponible | no disponible | medible con benchmarks |
| Licencia | redistribucion sin modificar en teaser; completas de uso personal | variable segun autor | variable |
| Disponibilidad | gratuita en Hugging Face y Chub; completas por 5 USD en Ko-fi | variable | variable |

No se dispone de datos de modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto por si mismo y requiere un modelo conectado en la aplicacion cliente.
- Los metadatos de Hugging Face no declaran licencia; la unica indicacion es la de la model card (teaser compartible sin modificar, completas de uso personal), lo que conviene verificar antes de un uso comercial.
- Las ediciones gratuitas son teasers: no incluyen las paginas de crecimiento ni los growth packs de las versiones completas.
- No se especifican idiomas soportados; el contenido de la model card esta en ingles.
- El esquema interno de las tarjetas no se detalla en la informacion disponible, por lo que no puede auditarse su estructura sin descargar los ficheros.
- Riesgo de alucinacion, sesgos y adherencia al personaje dependen exclusivamente del modelo subyacente.
- Las busquedas web realizadas no devolvieron informacion tecnica adicional sobre el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kamorle/heart-family-teasers
- TerraHeart en Chub: https://chub.ai/characters/kamorle/terraheart-fd5260515343
- Asher Heart en Chub: https://chub.ai/characters/kamorle/asher-heart-ba084b971f40
- Tarjetas completas en Ko-fi: https://ko-fi.com/s/c2d2931172
