# facebook/ODAC25

## Resumen

ODAC25 es un modelo publicado por Meta (bajo la organizacion `facebook` en Hugging Face) cuyo identificador de repositorio es `facebook/ODAC25`. El repositorio tiene un tamano de 2,0 GB, lo que sugiere un modelo de escala pequena o mediana, aunque no se dispone de informacion publica sobre el numero exacto de parametros ni sobre la arquitectura concreta. El modelo esta asociado al articulo arXiv 2508.03162 y su acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de poder descargarlo.

La informacion disponible en la busqueda web no aporta detalles tecnicos sobre el modelo: los resultados obtenidos corresponden a paginas genericas de inicio de sesion de Facebook y no a documentacion del modelo. Por tanto, la mayor parte de las especificaciones tecnicas, capacidades y resultados de benchmarks deben marcarse como no disponibles. Esta ficha se limita a reflejar de forma rigurosa los pocos datos verificables (autor, licencia, tamano del repositorio, referencia arXiv y estado de acceso) y a senalar explicitamente las lagunas de informacion.

La relevancia de ODAC25 no puede evaluarse con rigor sin acceso a la model card completa ni al paper asociado. Se recomienda a desarrolladores e investigadores consultar directamente el repositorio en Hugging Face y el articulo arXiv 2508.03162 para obtener la informacion tecnica que aqui no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, ver repositorio) |
| Formato de pesos | no disponible (tamano del repo: 2,0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura de ODAC25 en la informacion proporcionada. No se conocen detalles sobre si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un modelo basado en state space models. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

El unico dato tecnico verificable es la referencia al articulo arXiv 2508.03162, que presumiblemente contiene la descripcion metodologica del modelo. Se recomienda consultar dicho paper para obtener informacion sobre arquitectura, datos de entrenamiento e innovaciones tecnicas.

## Capacidades

- No se dispone de informacion publica sobre las capacidades del modelo en la informacion proporcionada.
- No confirmado: soporte de generacion de texto, razonamiento, codigo o matematicas.
- No confirmado: soporte de tool calling o function calling.
- No confirmado: soporte de agentes o razonamiento multi-paso.
- No confirmado: capacidades multilingues.
- No confirmado: modos especiales como thinking mode, vision o audio.

## Casos de uso

No es posible detallar casos de uso concretos y realistas sin informacion sobre las capacidades, el contexto y el rendimiento del modelo. La unica orientacion posible es generica:

- Investigacion academica: el modelo esta vinculado al paper arXiv 2508.03162, por lo que su uso natural es la reproduccion de experimentos y la comparacion con lineas de investigacion relacionadas.
- Evaluacion comparativa: dado su caracter gated y su asociacion a Meta, puede emplearse en estudios que comparen modelos de distintos laboratorios bajo condiciones controladas.
- Analisis de licencia: util para equipos que evaluen el uso de modelos con licencia personalizada (`other`) en entornos corporativos.
- Integracion en pipelines de investigacion: si el paper describe tareas concretas, el modelo podria integrarse en flujos experimentales reproducibles.
- Estudio de accesibilidad: su naturaleza gated lo convierte en un caso de estudio sobre gobernanza y acceso a modelos.
- Docencia: como ejemplo de modelo con acceso restringido y licencia no estandar para discutir practicas de publicacion en IA open source.

Para casos de uso productivos concretos, es imprescindible consultar la model card completa en Hugging Face y el paper asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (2,0 GB) sugiere que el modelo podria caber en GPUs de consumo, pero no se puede confirmar sin conocer el numero de parametros y el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre ODAC25 (parametros, contexto, rendimiento) para establecer una comparativa rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia `other`: se trata de una licencia personalizada; es imprescindible revisar los terminos exactos antes de cualquier uso comercial o redistribucion.
- Falta de informacion publica: no se dispone de model card detallada, idiomas soportados, contexto ni benchmarks en la informacion proporcionada.
- Riesgo de alucinacion: no evaluable sin datos de rendimiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Para produccion: no se recomienda su uso en entornos productivos sin una evaluacion previa basada en el paper y la model card oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/facebook/ODAC25
- Paper arXiv: https://arxiv.org/abs/2508.03162
