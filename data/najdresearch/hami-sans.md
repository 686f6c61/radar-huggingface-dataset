# najdresearch/hami-sans

## Resumen

Hami Sans no es un modelo de lenguaje: es una fuente tipografica WOFF2 de compatibilidad distribuida junto al SDK Hami para Node.js, mantenido por Najd Research. Deriva de Noto Sans Arabic (con copyright de Noto Project Authors, 2022) y anade modificaciones de shaping para el proyecto Hami. Su proposito es enmascarar visualmente datos personales identificables (PII) en el navegador mediante una fuente que sustituye glifos, una tecnica habitual en interfaces de previsualizacion privada.

La fuente cubre arabe e ingles y se publica bajo licencia SIL Open Font License 1.1. El identificador del repositorio es `najdresearch/hami-sans`, etiquetado con `pii`, `opentype`, `font`, `ar`, `en`, `license:ofl-1.1` y `region:us`. La version referenciada en la model card es v1.0-1231, ligada al tag del SDK `Hami for Node.js` en GitHub. El tamano del repo en Hugging Face aparece como 0.0 GB.

Aunque reside en Hugging Face, su naturaleza no es la de un checkpoint de red neuronal ni un modelo generativo. La model card advierte explicitamente de que el texto subyacente sigue siendo legible en el codigo fuente de la pagina y en el portapapeles, y desaconseja tratar el enmascaramiento visual como una forma de sanitizar datos enviados a terceros. El detector asociado es un componente separado denominado Hami Model.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | SIL Open Font License 1.1 (ofl-1.1) |
| Formato de pesos | WOFF2 (HamiSans.woff2); proyecto etiquetado como opentype |

## Arquitectura y entrenamiento

No aplica el concepto habitual de arquitectura de modelo. Se trata de una fuente tipografica WOFF2 derivada de Noto Sans Arabic, con modificaciones de shaping realizadas por Najd Research para el flujo de trabajo de Hami. La model card indica que las caracteristicas de shaping dependen del navegador, de las fuentes de respaldo, de los limites de elementos y de las direcciones de escritura mixtas, y que estas circunstancias afectan a las sustituciones de glifos. El SDK usa un archivo `cover.json` para interpretar la cobertura de glifos y recomienda verificar la integridad del archivo con `SHA256SUMS`. En la hoja de estilos se sugiere la propiedad `font-feature-settings: "calt" 1` para activar las ligaduras contextuales que ejecutan la sustitucion.

No se documenta proceso de entrenamiento, datos, RLHF, DPO ni mecanismos de decodificacion, porque no hay componente neural en este repositorio. El nombre de familia incrustado en el archivo es Najd PII, y la regla `@font-face` define un alias CSS para invocarla. La edicion de shaping corresponde a Najd Research y la font base mantiene la autoria de Noto Project Authors (2022).

## Capacidades

- Enmascaramiento visual de PII en interfaces web mediante sustitucion de glifos con la fuente WOFF2.
- Cobertura tipografica en arabe e ingles en un unico archivo con identificador de familia Najd PII.
- Activacion de ligaduras contextuales mediante `calt` para ejecutar las sustituciones descritas en la model card.
- Integracion directa por CSS con `@font-face` en servidores Node.js mediante el SDK Hami.
- Separacion entre la fuente y el detector (Hami Model), que se documenta como componente independiente.
- No es un modelo generativo: no hay tool calling, razonamiento, agentes, vision ni audio.

## Casos de uso

- Interfaces de previsualizacion privada: emplear Hami Sans como alias CSS en paneles donde se muestran identificadores sensibles a operarios autorizados. El enmascaramiento solo protege la lectura visual; el texto sigue disponible en fuente y portapapeles.
- Prototipos de privacidad desde el diseno: incluir la fuente junto a datos ficticios en maquetas para validar la experiencia de enmascaramiento antes de conectar el SDK.
- Documentacion y demos del SDK Hami: mostrar el flujo completo de instalacion y activacion de la fuente en entornos Node.js.
- Integracion en flujos de soporte con clientes araboparlantes: la cobertura de Noto Sans Arabic proporciona glifos correctos para arabe e ingles en pantallas de seguimiento donde se muestran datos parcialmente ocultos.
- Validacion de cobertura de glifos: usar `cover.json` y `SHA256SUMS` para verificar que los caracteres esperados estan cubiertos y que el archivo no se ha alterado.
- Entornos de pruebas de seguridad: comparar la legibilidad en el codigo fuente y portapapeles para demostrar que el enmascaramiento hipotetico no debe sustituir a una sanitizacion real.
- Formacion de equipos: explicar por que una fuente no puede impedir la fuga de datos hacia terceros y reforzar la separacion entre presentacion y datos subyacentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no presenta metricas de calidad, rendimiento ni cobertura numerica, y las descargas y likes figuran en 0 en la fecha de creacion.

## Requisitos de hardware

- No hay requisitos de GPU: es una fuente web WOFF2 que se descarga en el navegador cliente.
- Tamano del repositorio: 0.0 GB informado en Hugging Face, por lo que el archivo es manejable en cualquier cliente.
- Cualquier navegador con soporte de WOFF2 y `@font-face` puede renderizarla; el comportamiento de shaping depende de la implementacion del navegador.
- Opciones de despliegue: servidor web o CDN estatico con `@font-face`; el SDK Hami en Node.js actua como empaquetado y verificador, no como motor de inferencia.
- Latencia y throughput no aplican en el sentido de inferencia; el coste se limita a la carga del archivo y al rendering del texto.

## Comparativa con modelos similares

| Fuente | Codigo-2 | Fundicion 1 | Resultado |
|---|---|---|---|
| Hami Sans | Ar | Noto Sans Arabic (Noto Project Authors, 2022) | Ar, En |
| Noto Sans Arabic | Ar | Google / Noto Project Authors | Ar |
| Noto Sans (latin) | Lat | Google / Noto Project Authors | Lat, En multiples |
| Fuentes del SDK Hami | Ar | Najd Research (modificaciones de shaping) | Ar, En |

Las tres alternativas comparten licencia OFL 1.1 en su distribucion habitual. Noto Sans Arabic no incluye modificaciones de shaping para enmascaramiento de PII en el manejo de glifos que describe Hami Sans. No hay benchmarks publicados de ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- El texto subyacente permanece legible en el codigo fuente de la pagina y en el portapapeles; el enmascaramiento es unicamente visual.
- La model card advierte de no usar este enmascaramiento visual para sanitizar datos enviados a terceros.
- El shaping depende del navegador, de las fuentes de respaldo, de los limites de elementos y de las direcciones de escritura mixtas; pueden producirse sustituciones inesperadas.
- Recomendacion explicita de usar datos ficticios primero antes de aplicar a datos reales.
- Cobertura limitada a arabe e ingles; otros alfabetos pueden depender de fuentes de respaldo.
- Repositorio nuevo y sin traccion: 0 descargas y 0 likes registrados, lo que reduce la evidencia externa sobre su comportamiento.
- El detector asociado (Hami Model) es un componente separado que hay que desplegar y mantener aparte.
- La integridad del archivo debe verificarse con `SHA256SUMS`; la model card menciona `cover.json` como fuente de cobertura.
- La licencia OFL 1.1 regula el uso de la fuente, pero no cubre datos personales ni garantiza cumplimiento normativo por si sola.
- El nombre de familia incrustado (Najd PII) difiere del alias CSS (Hami Sans); omitir el alias puede derivar en cargas inesperadas.

## Enlaces

- Hugging Face: https://huggingface.co/najdresearch/hami-sans
- SDK Hami for Node.js: https://github.com/najdresearch/hami/tree/v1.0-1231
- Noto Sans Arabic (origen): https://fonts.google.com/noto/specimen/Noto+Sans+Arabic
- Licencia SIL Open Font License 1.1: https://openfontlicense.org
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
