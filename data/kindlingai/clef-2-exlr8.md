# kindlingai/clef-2-exlr8

## Resumen

Clef-2 EXLR8 es una conversión cuantizada del modelo Cloudflare/clef-2, publicada por kindlingai bajo el identificador `kindlingai/clef-2-exlr8`. No es un modelo generativo de chat: es un "decision model" que puntúa las opciones de un conjunto de preguntas tipadas sobre un estado suministrado (texto o JSON) y devuelve probabilidades de decisión. Se integra mediante la receta `clef-2` de Tessera, que expone el endpoint `POST /v1/systemone`.

El paquete aplica cuantización EXLR8 a los expertos enrutados del backbone (ancho configurable K2, K2.5, K3, K4 o K4.5), mientras que los expertos compartidos se mantienen en K4 y el backbone denso y la tabla de embeddings permanecen en BF16. El repositorio ocupa 114 GB e incluye manifiestos, shards, cabecera conjunta, tokenizador y archivos Python de soporte heredados de la revisión upstream.

Su relevancia radica en ofrecer una alternativa cuantizada y de menor huella de almacenamiento para desplegar un modelo de decisión estructurado con licencia Apache 2.0, aunque la documentación disponible es muy limitada y no se publican idiomas, benchmarks ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); backbone denso en BF16, expertos enrutados cuantizados EXLR8 y expertos compartidos en K4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 con anchos K2, K2.5, K3, K4 y K4.5 para expertos enrutados; expertos compartidos en K4; backbone denso y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards EXLR8 con manifiestos JSON (`manifests/exlr8-manifest-k4.json` y variantes K2, K2.5, K3, K4.5); no compatible con el cargador estándar de Transformers |
| Modelo base | Cloudflare/clef-2 (relación: cuantizado) |
| Tamano del repositorio | 114,0 GB |
| Fecha de creación | 2026-12-14 |
| Fecha de actualización | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) según las etiquetas del repositorio (`qwen4_moe`, `qwen4`), derivado de Cloudflare/clef-2. La conversión a EXLR8 cuantiza únicamente los pesos de los expertos enrutados, permitiendo seleccionar el ancho mediante manifiestos: K2, K2.5, K3, K4 o K4.5. Los expertos compartidos permanecen en K4 en todos los manifiestos, y el backbone denso junto con la tabla de embeddings se conservan en BF16.

El modelo no genera respuestas de chat; su función es puntuar las opciones de preguntas tipadas sobre un estado dado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del esquema de cuantización EXLR8 y la cabecera conjunta (joint head) heredada del modelo base.

## Capacidades

- Puntuación de decisiones: evalúa las opciones de un conjunto de preguntas tipadas sobre un estado suministrado en texto o JSON.
- Entrada estructurada: acepta estado en texto plano o JSON.
- Integración mediante API: se sirve a través del endpoint `POST /v1/systemone` de Tessera con la receta `clef-2`.
- Selección de ancho de cuantización: permite elegir entre K2, K2.5, K3, K4 y K4.5 para los expertos enrutados según los requisitos de almacenamiento y precisión.
- No soporta generación de chat ni respuestas conversacionales.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Aunque el repositorio upstream incluye archivos de visión, el endpoint de Tessera está orientado a inferencia de texto y no implica soporte de imagen o vídeo.

## Casos de uso

- Enrutamiento de decisiones en pipelines de automatización: el modelo puntúa opciones candidatas sobre un estado JSON (por ejemplo, seleccionar la acción siguiente en un flujo de trabajo) y devuelve probabilidades que un sistema externo convierte en decisión mediante un umbral configurable.
- Clasificación estructurada de tickets o solicitudes: dado un estado textual y un conjunto de preguntas tipadas, el modelo asigna puntuaciones a las categorías candidatas, útil para triaje previo a un sistema de atención al cliente.
- Evaluación de opciones en sistemas de recomendación: con un estado que describe el contexto del usuario y preguntas sobre alternativas, el modelo puntúa cada opción para ordenar recomendaciones.
- Control de calidad y validación de formularios: el modelo puede puntuar opciones de respuesta sobre un estado estructurado para detectar inconsistencias o seleccionar la corrección más probable.
- Selección de configuración en entornos de infraestructura: dado un estado JSON con métricas o parámetros, el modelo puntúa configuraciones candidatas para elegir la más adecuada según umbrales definidos por el operador.
- Investigación sobre cuantización de modelos de decisión: los distintos manifiestos (K2 a K4.5) permiten comparar cómo el ancho de cuantización de los expertos afecta a las probabilidades de decisión, evaluando con preguntas propias antes de fijar umbrales.
- Despliegue con restricciones de almacenamiento: al reducir el tamaño de los expertos enrutados, el paquete facilita servir el modelo de decisión en entornos donde el modelo base completo no cabe, manteniendo el backbone en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 114 GB, pero la documentación no desglosa el tamaño por manifiesto ni la memoria necesaria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: Tessera con la receta `clef-2` y el endpoint `POST /v1/systemone`. El cargador estándar de Transformers no carga estos shards EXLR8.
- Latencia y throughput estimados: no disponible.
- Nota de descarga: si se descarga un subconjunto de shards, deben conservarse los shards K4 aunque se seleccione otro ancho, junto con los índices de capa, `dense/`, `ple/`, la cabecera conjunta y los archivos del tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/clef-2-exlr8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Cloudflare/clef-2 (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (revisión upstream enlazada) |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos de decisión con puntuación de opciones sobre estado estructurado).

## Limitaciones y advertencias

- No es un modelo de chat: no genera respuestas conversacionales, solo puntúa opciones.
- La cuantización EXLR8 de los expertos enrutados puede alterar las probabilidades de decisión; el autor recomienda evaluar preguntas propias antes de confiar en un umbral.
- Los anchos K2 a K4.5 describen los pesos de los expertos enrutados, no el tamaño medio de todos los parámetros; anchos menores reducen el almacenamiento pero pueden degradar la precisión.
- El cargador estándar de Transformers no carga estos shards; es necesario usar Tessera o adaptar la carga.
- Aunque el upstream incluya archivos de visión, el endpoint `POST /v1/systemone` está orientado a texto y no implica soporte de imagen o vídeo.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La información disponible es escasa: no hay pipeline, benchmarks, contexto ni parámetros declarados.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/clef-2-exlr8
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revisión upstream enlazada: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
