# FinweeBR/controle-popular

## Resumen

`FinweeBR/controle-popular` no es un modelo de lenguaje, sino un repositorio publicado en Hugging Face que contiene el código y los artefactos de un portal de transparencia pública brasileña. El autor, FinweeBR, lo describe como un "portal independiente de transparencia pública" que agrega datos oficiales dispersos y los publica en una única pantalla, por ciudad y por tema, en portugués llano. El repositorio ocupa 4,9 GB y no declara pipeline, licencia ni idiomas en sus metadatos de Hugging Face, aunque la model card sí indica que el código se distribuye bajo AGPL-3.0-or-later.

El proyecto cubre frentes como contratos y licitaciones municipales, composición y presupuesto de las 27 asambleas legislativas estatales, proposiciones del Congreso, tribunales e inspecciones del CNJ, datos de la Función Social de la Tierra, minería y cavas, la reparación de Brumadinho (Paraopeba) y organismos internacionales como la ONU, la UNESCO, la OMS, la SEC o el TSX. Expone además una API pública documentada con especificación OpenAPI.

La relevancia de esta ficha es acotada: no hay información sobre arquitectura de red neuronal, parámetros, contexto ni entrenamiento. Cualquier evaluación como modelo de IA debe concluir que no se trata de uno. Se documenta el contenido real del repositorio para evitar confusiones en catálogos automáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe una arquitectura de modelo; es un portal web y su código) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; la documentación está en portugués (con versión en inglés del README) |
| Licencia | AGPL-3.0-or-later según la model card; el campo de licencia de Hugging Face figura como no disponible |
| Formato de pesos | no disponible (el repositorio contiene código y datos, no pesos de modelo) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO. El repositorio corresponde a una aplicación web de transparencia pública con rutas por municipio y por eje temático, documentación interna en `docs/` y una API con contrato versionado (`/api/v1/` estable, con ruptura en `/api/v2/`).

La "arquitectura" documentada es la del producto: frentes de datos (ciudades, asambleas, congreso, judiciario, tierra y cavas, Paraopeba, ambiental/ONSA, internacional y laboratorio), una capa de API pública con especificación OpenAPI y una política editorial explícita de trazabilidad: cada cifra lleva su fuente y cada estimación muestra su tasa de error; cuando la fuente no existe, la interfaz lo declara como laguna informativa.

## Capacidades

- Publicación agregada de contratos, licitaciones, diarios oficiales, repasses y finanzas por municipio.
- Consulta de composición, presupuesto y proposiciones de las 27 unidades federativas de Brasil.
- Seguimiento de proposiciones federales por tema, comisión y bancada.
- Datos judiciales: tribunales, inspecciones del CNJ y procesos ambientales.
- Visualización geoespacial: CAR, tierras indígenas, quilombolas y cavas mineras en globo 3D.
- Seguimiento de la reparación de Brumadinho con clipping y línea temporal.
- Datos ambientales de Mariana, Vale, presas, licencias, TACs y solicitudes de acceso a la información (LAI).
- Datos internacionales de ONU, UNESCO, OMS, SEC y TSX.
- API pública con documentación interactiva en `/api` y especificación OpenAPI en `/api/openapi.yaml`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes por parte de un modelo de IA.

## Casos de uso

- Periodismo de datos local: un redactor puede consultar `/[municipio]` para obtener contratos, licitaciones y finanzas de una ciudad concreta y citar la fuente original de cada cifra, gracias a la política de trazabilidad del portal.
- Auditoría ciudadana de gasto municipal: activistas y veedurías usan la ruta de ciudades para cruzar repasses con diarios oficiales sin recorrer manualmente decenas de portales dispersos.
- Cobertura legislativa estatal: medios regionales consultan `/assembleias` para composición, orçamento y proposiciones de las 27 UFs, reduciendo el coste de seguimiento parlamentario.
- Monitorización ambiental y de derechos territoriales: investigadores usan `/funcaosocialterra` y `/mineracao/cavas` para localizar tierras indígenas, quilombolas y cavas en el globo 3D y contrastarlas con licencias y TACs.
- Seguimiento de la reparación de Brumadinho: abogados, ONG y afectados consultan `/paraopeba` para reconstruir la línea temporal y el clipping de la reparación.
- Integración en pipelines de datos: desarrolladores consumen `/api/v1/` con el contrato estable para alimentar cuadros de mando o modelos de análisis sin depender de scraping frágil.
- Docencia y laboratorio cívico: uso de `/laboratorio` como cuaderno cívico offline y catálogo de bases para formar periodistas o estudiantes en verificación de fuentes públicas.
- Análisis de cumplimiento internacional: consulta de `/internacional`, `/eua` y `/canada` para datos de ONU, UNESCO, OMS, SEC y TSX en investigaciones transfronterizas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones de modelos de IA ni métricas de rendimiento de inferencia.

## Requisitos de hardware

- No aplica VRAM de inferencia: no hay pesos de modelo en el repositorio.
- El despliegue es de una aplicación web y su API; los requisitos dependen del stack del proyecto, no documentado en la información disponible.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo.
- Opciones de despliegue: el README remite a `docs/03-desenvolvimento/SETUP-LOCAL.md` para ejecución local y a `docs/05-operacao/OPERACAO.md` para publicación y operación; no se detallan herramientas concretas (vLLM, llama.cpp, Ollama, TGI) porque no son aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinweeBR/controle-popular | Portal de transparencia y API | no disponible (no es un modelo) | no disponible | AGPL-3.0-or-later según model card | Hugging Face y controlepopular.com.br |
| Modelos de lenguaje open source (p. ej. familias Llama, Qwen, Mistral) | Modelo de IA generativa | miles de millones | miles de tokens | licencias permisivas o comunitarias | Hugging Face |
| Portales gubernamentales de datos abiertos (p. ej. portales de transparencia nacionales) | Infraestructura de datos | no aplica | no aplica | variable según administración | web institucional |

La comparación directa con modelos de IA no es significativa porque el artefacto no es un modelo. Frente a portales oficiales, la propuesta diferencial declarada es la agregación multi-fuente con trazabilidad explícita y API estable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe registrarse ni evaluarse como tal en catálogos de IA; los campos de pipeline, idiomas y licencia de Hugging Face están vacíos o son inconsistentes con la model card.
- La licencia AGPL-3.0-or-later figura en la model card pero no en los metadatos de Hugging Face; conviene verificar el archivo `LICENSE` antes de reutilizar el código en producción.
- La AGPL impone obligaciones de publicación del código modificado a quienes ofrezcan el servicio en red; es una restricción relevante para uso comercial cerrado.
- Dependencia de fuentes públicas externas: la exactitud y actualidad de los datos depende de los portales de origen; el propio proyecto declara que las lagunas se muestran como información, lo que exige interpretación por parte del usuario.
- Cobertura geográfica centrada en Brasil, con secciones internacionales limitadas a organismos y mercados concretos.
- Idioma principal portugués; la documentación técnica tiene versión en inglés, pero no se declaran otros idiomas de interfaz.
- Riesgo de desactualización de la documentación interna (`docs/`) respecto al código desplegado; no hay información sobre tests o CI en la información disponible.
- Sin datos de benchmarks, usuarios ni mantenimiento a largo plazo; 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/FinweeBR/controle-popular
- Portal en producción: https://controlepopular.com.br
- Fallback: https://controlepopular.finweejur.workers.dev
- Documentación de la API: https://controlepopular.com.br/api
- Especificación OpenAPI: `/api/openapi.yaml` (relativa al portal)
- Documentación del producto: `docs/01-produto/PRODUTO.md`
- Estado del proyecto: `docs/02-estado/ESTADO.md` y `docs/02-estado/RADAR-HOTSPOTS.md`
- Configuración local: `docs/03-desenvolvimento/SETUP-LOCAL.md`
- Operación: `docs/05-operacao/OPERACAO.md`
- Fuentes: `docs/06-fontes/FONTES.md`
- Reglas del repositorio: `AGENTS.md`
- Índice de documentación: `docs/README.md`
- Licencia: `LICENSE` (AGPL-3.0-or-later)
- README en inglés: `README.en.md`
