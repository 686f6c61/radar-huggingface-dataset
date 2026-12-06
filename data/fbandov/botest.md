# fbandov/botest

## Resumen

botest v1 (round 17) es un detector local de texto generado por máquina, publicado por el usuario fbandov en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de clasificación de tokens construido sobre el encoder multilingüe jhu-clsp/mmBERT-small (MIT), con 22 capas, dimensión oculta 384 y un vocabulario de 256.000 tokens. Su función es marcar, dentro de un documento, las frases que "suenan" generadas y emitir además un nivel agregado para el conjunto del texto.

La particularidad del modelo es que no es un clasificador de documentos, sino de tokens: cada token recibe un nivel (`clean`, `light`, `moderate`, `heavy`), la puntuación de frase se deriva de sus tokens y la del documento de sus frases. Esto permite que un informe señale los pasajes concretos en lugar de devolver un único número para toda la página, algo relevante para auditoría editorial o revisión académica.

El modelo se distribuye con pesos fp16 (281 MB) y un conjunto de ficheros auxiliares obligatorios (`config.json`, `head.json`, `tokenizer.json`, `calibration.json`) que describen la red, el vocabulario y la calibración por idioma. La inferencia se ejecuta con Candle sobre CPU, sin Python en tiempo de ejecución, y todo el procesamiento ocurre en la máquina local: ningún texto sale de ella. Juzga nueve idiomas (de, en, es, fr, it, nl, pl, pt, tr) y rechaza explícitamente cualquier otro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), base jhu-clsp/mmBERT-small, 22 capas, hidden 384 |
| Parametros totales | 140.643.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos publicados); no se documentan otras |
| Idiomas soportados | de, en, es, fr, it, nl, pl, pt, tr (juzgados y calibrados) |
| Licencia | Apache-2.0 (encoder base MIT) |
| Formato de pesos | safetensors (model.safetensors, fp16, 281 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (jhu-clsp/mmBERT-small) de 22 capas y dimensión oculta 384, con un vocabulario de 256.000 tokens, al que se le añade una cabeza de clasificación de tokens con cuatro salidas: `clean`, `light`, `moderate` y `heavy`. La agregación es jerárquica: nivel por token, puntuación por frase a partir de sus tokens y puntuación documental a partir de sus frases. La inferencia se realiza con Candle en CPU, sin dependencia de Python en producción.

El entrenamiento emplea conjuntos held-out congelados que ninguna ronda de entrenamiento puede tocar, construidos a partir de texto humano anterior a los generadores (arXiv 2021, Stack Exchange anterior a 2022, artículos enciclopédicos, prosa de essay-mill) más reescrituras generadas de esas mismas fuentes, agrupadas por familia: 16 modelos de pesos abiertos y las familias GPT, Claude y Grok. Cada grupo de fuga se asigna determinísticamente a un split mediante hash, de modo que una fuente no puede aparecer en ambos lados de una medición. La calibración `v1-r17` fija una temperatura por idioma y tres umbrales, ajustados sobre texto held-out con un presupuesto de falsos positivos; sin ese fichero el modelo solo produce logits y no se permite interpretarlos como veredicto. La ronda de entrenamiento y la receta de datos son scripts del árbol fuente (`training/hf_jobs/launch_round.sh`, `training/src/botest_training/`), con barras pre-registradas antes de cada ejecución.

## Capacidades

- Detección de texto generado por máquina a nivel de token, frase y documento.
- Clasificación en cuatro niveles (`clean`, `light`, `moderate`, `heavy`).
- Localización de pasajes sospechosos dentro de un documento, con offsets en bytes en la salida JSON.
- Multilingüe en nueve idiomas calibrados: alemán, inglés, español, francés, italiano, neerlandés, polaco, portugués y turco.
- Rechazo explícito y nominal de idiomas no calibrados (por ejemplo, japonés), leyendo la lista desde `calibration.json` en tiempo de ejecución.
- Ejecución totalmente local en CPU, sin envío de texto a servicios externos.
- Verificación de integridad de los ficheros descargados mediante sha256.
- No soporta tool calling, agentes ni modos de razonamiento extendido: es un clasificador, no un generador.

## Casos de uso

- Revisión editorial de manuscritos: el modelo señala las frases que "suenan" generadas dentro de un documento largo, permitiendo al editor revisar solo los pasajes marcados en lugar de releer todo el texto.
- Auditoría académica de trabajos: integrado en el flujo de revisión, produce un informe con offsets en bytes que permite citar exactamente el fragmento cuestionado, con la advertencia de que no constituye prueba de autoría.
- Moderación de contenido en plataformas: al ejecutarse en CPU y localmente, puede desplegarse en el servidor de la plataforma sin enviar textos de usuarios a terceros, cumpliendo requisitos de privacidad.
- Control de calidad en pipelines de generación: colocado después de un generador de texto, detecta salidas que se desvían del registro humano esperado y dispara una regeneración o revisión manual.
- Análisis forense de documentos: combinado con la salida JSON (niveles por token, frase y documento), permite construir informes reproducibles con la calibración `v1-r17` como referencia versionada.
- Filtrado de datasets: al clasificar a nivel de frase, puede usarse para marcar y excluir pasajes generados en la construcción de corpus de entrenamiento o evaluación.
- Despliegue en entornos sin GPU: su tamaño (281 MB en fp16) y su inferencia en CPU con Candle lo hacen adecuado para estaciones de trabajo o servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el fichero `EVAL.md` con la tabla por idioma y familia aún no está publicado porque la ejecución está en curso, y que el generador se niega a imprimir una tabla combinada cuyos idiomas no hayan sido medidos todos por el mismo modelo y la misma calibración. Hasta que aparezca, el autor declara no publicar ninguna cifra de precisión, ni siquiera provisional.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia está pensada para CPU con Candle. Los pesos fp16 ocupan 281 MB.
- GPU recomendadas: no se documentan; el diseño es CPU-first y no requiere acelerador.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,6 GB y los pesos 281 MB, por lo que puede ejecutarse en portátiles convencionales.
- Opciones de despliegue: la herramienta `botest` (comandos `model fetch`, `report`, `score`) sobre Candle; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito operativo: los cuatro ficheros auxiliares (`config.json`, `head.json`, `tokenizer.json`, `calibration.json`) son obligatorios; sin calibración no se emite veredicto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| botest v1 (round 17) | 140,6 M | no disponible | Detección de texto IA (token classification) | Apache-2.0 | Hugging Face (85 descargas) |
| jhu-clsp/mmBERT-small | no disponible en la información | no disponible | Encoder multilingüe base | MIT | Hugging Face |
| Alternativas de detección de texto IA | no disponible | no disponible | Detección de texto generado | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks ni de modelos comparables de la misma categoría con los que establecer una comparación cuantitativa. El modelo base mmBERT-small es el único punto de referencia documentado, y no es un detector sino un encoder general.

## Limitaciones y advertencias

- No es un verificador de plagio, ni una prueba de autoría, ni evidencia: el autor lo declara explícitamente. Una puntuación cercana a un umbral significa que el texto está cerca de un umbral, no que una persona haya hecho algo.
- Riesgo de falsos positivos: la calibración se ajusta con un presupuesto de falsos positivos por idioma, pero ese presupuesto no es cero.
- Sesgo de dominio: todos los documentos generados de los conjuntos de evaluación son respuestas de un modelo a un prompt del propio proyecto; un modelo resolviendo el encargo concreto de una persona real es un caso más difícil, según reconoce el autor.
- Cobertura lingüística limitada: solo juzga nueve idiomas; japonés, chino y ruso fueron entrenados y medidos pero se retienen porque no alcanzaron el umbral de los otros nueve. El scorer rechaza esos idiomas por nombre.
- Dependencia crítica de la calibración: sin `calibration.json` el modelo solo produce logits y no puede emitir veredictos; la versión de calibración (`v1-r17`) forma parte del contrato de resultados.
- Ausencia de métricas publicadas: no hay cifras de precisión, recall ni F1 disponibles en el momento de redactar esta ficha, lo que impide evaluar su rendimiento real frente a alternativas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el encoder base mmBERT-small es MIT y sus términos deben respetarse en la redistribución.
- Sin soporte de GPU documentado ni integraciones con frameworks de serving habituales, lo que limita su escalado a grandes volúmenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbandov/botest
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Candle (motor de inferencia): https://github.com/huggingface/candle
