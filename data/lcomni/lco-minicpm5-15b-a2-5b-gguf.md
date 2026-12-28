# LComni/LCO-MiniCPM5-15B-A2.5B-gguf

## Resumen

LCO-MiniCPM5-15B-A2.5B-gguf es una distribucion en formato GGUF de un modelo derivado de la familia MiniCPM5, publicada por el usuario LComni en Hugging Face. Por el nombre del repositorio se infiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 15B parametros totales y unos 2.5B parametros activos por token, orientada a inferencia conversacional. Los metadatos del Hub declaran 7.269.964.000 parametros en los pesos almacenados, cifra que no coincide con los 15B sugeridos por el nombre y probablemente refleja una conversion parcial, cuantizada o truncada.

El repositorio tiene 1505 descargas y 0 likes, fue creado el 24 de noviembre de 2026 y actualizado el 28 de diciembre de 2026, con un tamano de 13.8 GB. La ficha de modelo no aporta informacion sobre licencia, idiomas, pipeline ni datos de entrenamiento, por lo que gran parte de las especificaciones se marcan como no disponibles.

Su relevancia practica es limitada y debe evaluarse con cautela: se trata de una publicacion de terceros sin model card, sin benchmarks y sin confirmacion de que los pesos GGUF correspondan a una version oficial del modelo base. Es util unicamente como punto de partida para pruebas internas de cuantizacion y despliegue local, no como dependencia de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE segun el nombre (MiniCPM5-15B-A2.5B); detalles no disponibles |
| Parametros totales | 15B segun el nombre del repositorio; 7.269.964.000 segun metadatos del Hub |
| Parametros activos | 2.5B segun el nombre del repositorio |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; variantes concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El nombre del repositorio indica un modelo MiniCPM5 con 15B parametros totales y 2.5B activos, lo que apunta a un transformer con capas de mezcla de expertos dispersa: en cada token solo se activa una fraccion de los expertos, de modo que el coste computacional se aproxima al de un modelo denso de 2.5B mientras la capacidad almacenada corresponde a 15B. No se dispone de informacion sobre el numero de capas, dimension del modelo, numero de expertos, top-k de enrutamiento ni mecanismo de atencion.

Tampoco hay datos sobre el corpus de entrenamiento (tokens, composicion, mezcla multilingue), la fase de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas como decodificacion especulativa. Los metadatos del Hub cifran los pesos en 7.269.964.000 parametros, muy por debajo de los 15B nominales; esto puede deberse a pesos en precision reducida, a una conversion parcial o a un archivo GGUF que no contiene la totalidad de los tensores. Conviene verificar la integridad del repositorio antes de asumir que reproduce el modelo base.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Razonamiento, codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Chat conversacional local en estaciones de trabajo: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en un equipo con GPU de consumo, siempre que se valide la integridad de los pesos.
- Prototipado de asistentes de bajo coste: si se confirma la relacion 15B totales / 2.5B activos, el coste por token seria similar al de un denso de 2.5B, adecuado para pruebas de concepto con presupuesto reducido.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve para medir degradacion de calidad entre niveles de cuantizacion GGUF frente al modelo base, aunque no se documentan las variantes incluidas.
- Despliegue en entornos sin conectividad: al ser pesos locales en GGUF, puede integrarse en aplicaciones de escritorio o edge con memoria limitada.
- Servidor de inferencia compatible con API de endpoints: la etiqueta `endpoints_compatible` sugiere su uso detras de una API estilo OpenAI, previa verificacion del servidor de inferencia.
- Generacion de codigo o tareas agenticas: no recomendable sin benchmarks ni confirmacion de soporte de tool calling; solo como experimento interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 13.8 GB, lo que sugiere pesos GGUF en torno a 8 bits o una mezcla de cuantizaciones; la VRAM necesaria para inferencia completa seria del orden de 14-16 GB, mas el espacio para la cache KV.
- Con cuantizaciones de 4 bits no confirmadas, la huella podria bajar a 8-10 GB, lo que permitiria ejecucion en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- No hay datos para estimar requisitos en A100, H100 u otras GPU de centro de datos.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LCO-MiniCPM5-15B-A2.5B-gguf | 15B nominales / 2.5B activos (7.27B en metadatos) | no disponible | no disponible | GGUF en Hugging Face | Publicacion de terceros sin model card |
| Modelos oficiales MiniCPM5 | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la busqueda |
| Alternativas MoE de ~15B | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la busqueda |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay licencia declarada, lo que impide determinar si el uso comercial esta permitido.
- Discrepancia entre los 15B del nombre y los 7.27B de los metadatos del Hub; los pesos podrian estar incompletos o corresponder a otra variante.
- No hay resultados de benchmarks, por lo que no puede acreditarse la calidad del modelo ni su fidelidad respecto al modelo base.
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.
- Riesgo de alucinacion no evaluado.
- Publicacion de un tercero (LComni) con 0 likes; no hay evidencia de revision por parte del equipo de MiniCPM.
- No recomendado para produccion sin validacion previa de integridad, licencia y calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LComni/LCO-MiniCPM5-15B-A2.5B-gguf
