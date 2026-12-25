# desert-ant-labs/gist

## Resumen

Gist es un clasificador de temas y etiquetas para publicaciones y articulos, desarrollado por desert-ant-labs y publicado en Hugging Face bajo su propia licencia source-available. Resuelve un problema muy concreto: asignar a un texto corto (titulo, descripcion o post) entre 2 y 3 temas de una taxonomia fija de 36 categorias, de forma multilingue (101 idiomas) y totalmente en dispositivo.

Su rasgo diferencial es que no es un transformer: se trata de un clasificador compacto de dos flujos (embedding estatico en int8 mas n-gramas con hashing) con una cabeza de clasificacion de 36 salidas. El modelo multilingue pesa 75 MB en int8 y la variante en ingles 12 MB, con coste por llamada nulo y soporte nativo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

Es relevante ahora porque la mayoria de las alternativas de clasificacion multilingue requieren un transformer de cientos de MB o llamadas a API, mientras que Gist ofrece etiquetado multi-etiqueta en local, con una taxonomia ya mapeada a IAB y Apple Categories y funciones de agregacion a nivel de canal (`channelTopics`) para inferir los temas dominantes de un feed completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de dos flujos: embedding estatico int8 + n-gramas con hashing, sin transformer en inferencia |
| Parametros totales | no disponible (dimension de caracteristicas: 8448; salida: 36 topicos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (disenado para textos cortos: titulos, posts y descripciones) |
| Tipos de cuantizacion | int8 (embedding y cabeza de clasificacion); formato propietario Ant Kernels (.antk) |
| Idiomas soportados | 101 |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `.i8` + `.json` (embedding), `.antk` (Ant Kernels), `.bin` (tokenizador Unigram byte-level) |

Datos adicionales: tamano del repositorio 0,2 GB; peso del modelo multilingue 75 MB; variante inglesa 12 MB; taxonomia de 36 topicos con slug, nombre, descripcion y mapeo a IAB y Apple Categories; repo actualizado el 2026-12-23; version de pesos v2.3.0.

## Arquitectura y entrenamiento

Gist es un clasificador multi-etiqueta de dos flujos que combina un extractor de caracteristicas semantico (embedding estatico cuantizado a int8, 64 MB en la variante multilingue) con caracteristicas de n-gramas hasheadas, alimentando una cabeza lineal de 36 salidas que produce una probabilidad por topico. La dimension del vector de caracteristicas es 8448 y la salida es `topic_probs [1, 36]`. No hay atencion ni capas transformer en el grafo de inferencia, lo que explica su tamano y su viabilidad en dispositivos moviles.

El pipeline incluye un tokenizador Unigram multilingue de 4 MB y un fichero de configuracion con los slugs, dimensiones de caracteristicas y umbral ajustado. El modelo esta calibrado para etiquetar cada item con 2 o 3 topicos por defecto (`topK = 3`, con umbral ajustado), y expone las puntuaciones completas de los 36 topicos para permitir agregaciones posteriores mediante `channelTopics`, una funcion pura que no ejecuta el modelo y que admite decaimiento por recencia si se proporcionan `halfLifeDays` y `nowMillis`.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre si hubo ajuste con RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa, al no tratarse de un modelo generativo. Los kernels de ejecucion son propietarios ("Ant Kernels") y en navegador se ejecutan sobre WebAssembly.

## Capacidades

- Clasificacion de texto multi-etiqueta sobre una taxonomia fija de 36 topicos, con puntuacion por topico.
- Etiquetado de titulos, posts, descripciones y textos cortos en general.
- Salida configurable: `classify` devuelve los k topicos mas probables por encima del umbral (por defecto k=3), y `scores` devuelve las 36 probabilidades completas.
- Agregacion a nivel de coleccion: `channelTopics` calcula los temas dominantes de un canal o feed a partir de las etiquetas de sus publicaciones, con cuota (`share`) y numero de posts, y decaimiento por recencia opcional.
- Cobertura multilingue de 101 idiomas, con variante reducida en ingles para texto en alfabeto latino.
- Mapeo de la taxonomia a dos estandares del sector (IAB y Apple Categories) para integrar la salida en sistemas existentes.
- Ejecucion 100 % en dispositivo con coste por llamada cero, en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- No es un modelo generativo: no hay generacion de texto, razonamiento, codigo, matematicas, vision ni audio, ni soporte de tool calling o agentes.

## Casos de uso

- Moderacion y organizacion de foros o comunidades: clasificar cada hilo nuevo en los 2 o 3 topicos mas probables para enrutarlo a la categoria correcta sin coste de API, algo viable gracias al modelo de 75 MB ejecutado en el servidor o incluso en el cliente.
- Recomendacion de contenido en feeds: usar `channelTopics` sobre el historial de publicaciones de un usuario o canal para derivar sus temas dominantes (por ejemplo, `technology` con cuota 0,41) y alimentar el ranking de recomendaciones.
- Etiquetado de articulos en editores de contenido: en una app de notas o un CMS movil, etiquetar automaticamente titulos y descripciones con topico y categoria IAB, sin salida a red, gracias al soporte nativo en iOS y Android.
- Construccion de perfiles tematicos de cuentas: agregar las etiquetas de los ultimos N posts de una cuenta para caracterizar su tematica principal, combinando `channelTopics` con decaimiento por recencia para que pesen mas los posts recientes.
- Filtrado y segmentacion de newsletters o boletines: clasificar asuntos y descripciones de correo en la taxonomia y mapear a categorias IAB para enrutar o agrupar campanas sin exponer el contenido a terceros.
- Analitica de contenido en el borde: procesar lotes de titulos en Node o en navegador (WebAssembly) para obtener topicos por item y agregados por fuente, con coste marginal nulo y sin subir datos a un servicio externo.
- Aplicaciones de accesibilidad o de lectura en dispositivo: asignar temas a entradas de un lector RSS o feed personal para agrupar por intereses, funcionando offline en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta ejemplos cualitativos de salida (por ejemplo, "How to film a two-person podcast with two iPhones" -> technology, creator-economy; "Como invertir en fondos indexados" -> finance; "Tips for adopting a rescue dog" -> pets-animals; "投资指数基金入门" -> finance), sin metricas de exactitud, F1, latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo es CPU-first y funciona sin GPU. Huella de memoria aproximada de 75 MB en la variante multilingue y 12 MB en la inglesa (mas 4 MB de tokenizador).
- GPU recomendadas: no disponible; no es un requisito del modelo, que esta disenado para inferencia en CPU y en dispositivo.
- Cabe en cualquier dispositivo consumer: moviles iOS y Android, Apple TV, Apple Vision, Raspberry Pi/equipos Linux y Windows, y navegador via WebAssembly.
- Opciones de despliegue: SDK Swift (paquete `desert-ant-core`, desde 7.1.1), Kotlin (`ai.desertant:bom:7.1.1` + `ai.desertant:gist`), JavaScript (`@desert-ant-labs/gist` para navegador y `/native` para Node, con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64). En Apple se construye la cabeza Core ML y se generan `gist_embedding.i8` y `gist_embedding.json` a partir de `ant/gist.antk`. No se mencionan integraciones con vLLM, TensorRT-LLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma explicita; la unica indicacion es que el coste por llamada es cero y que la inferencia se realiza integramente en dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gist (desert-ant-labs) | Clasificador de dos flujos, no transformer | 75 MB (int8, multilingue) / 12 MB (ingles) | 101 | 36 topicos multi-etiqueta | Source-available propietaria | HF + SDKs iOS, Android, JS |
| Transformers de clasificacion multilingue (p. ej. familias BERT/XLM a escala de cientos de millones) | Transformer encoder | Cientos de MB en fp32, decenas en int8 | Tipicamente 100+ | Etiquetas definidas por el usuario | Variable (MIT, Apache, etc.) | HF, ONNX, TFLite |
| Clasificadores de temas con LLM via API | Modelo generativo remoto | No local | Incontables | Cualquiera, segun prompt | Segun proveedor | Solo nube, coste por token |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. Cualitativamente, Gist prioriza huella pequena, ejecucion en dispositivo y una taxonomia fija y estandarizada, a costa de no poder redefinir categorias ni generar etiquetas abiertas como haria un LLM.

## Limitaciones y advertencias

- Licencia source-available: no es una licencia open source; hay que revisar los terminos en https://license.desertant.com/ antes de usar el modelo en produccion o en productos comerciales.
- Taxonomia cerrada de 36 topicos: no admite categori­as personalizadas fuera de la lista fija; los temas fuera de la taxonomia se mapearan a la categoria mas cercana o no se detectaran.
- Orientado a texto corto (titulos, posts, descripciones): la model card advierte que rinde mejor en ese regimen; no hay longitud de contexto publicada y no es un modelo generativo.
- Riesgo de alucinacion: no aplica como en un generativo, pero si existe riesgo de etiquetado erroneo por confusion entre topicos, especialmente en textos muy breves o con jerga; el umbral ajustado en `gist_config.json` es el mecanismo de control disponible.
- Sesgos: no se ha publicado informacion sobre sesgos por idioma, dominio o demografia; un modelo de 101 idiomas con embedding estatico puede tener calidad desigual segun la familia linguistica.
- Dependencia de kernels propietarios ("Ant Kernels") y formatos propios (`.antk`, `.i8`): puede dificultar la portabilidad fuera de los SDK oficiales.
- Limitacion de ejecucion en navegador: la build de navegador corre sobre WebAssembly y, para Node, hay binarios precompilados solo para linux-x64, linux-arm64 y darwin-arm64.
- Documentacion generada automaticamente desde el repositorio de codigo: la model card indica que los cambios en HF se sobreescriben, por lo que conviene consultar la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/gist
- Pesos de la version v2.3.0: https://huggingface.co/desert-ant-labs/gist/tree/v2.3.0
- Demo: https://desertant.com/models/gist/
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Paquete npm: `@desert-ant-labs/gist`
- Paquete Kotlin: `ai.desertant:gist` (BOM `ai.desertant:bom:7.1.1`)
