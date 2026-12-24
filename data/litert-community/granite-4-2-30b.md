# litert-community/granite-4.2-30b

## Resumen

Granite 4.2 30B en formato LiteRT-LM (int4) es una version cuantizada del modelo base `ibm-granite/granite-4.2-30b` de IBM, empaquetada por la comunidad `litert-community` para ejecutarse con LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivos. El artefacto principal es un unico archivo `.litertlm` de 16,9 GB que combina pesos cuantizados a int4 mixto, orientado a inferencia local sobre GPU de Apple Silicon y otros entornos soportados por LiteRT.

El problema que resuelve es llevar un modelo denso de 30.000 millones de parametros a un formato de ejecucion eficiente en hardware de consumo o de borde: en la prueba del autor cargo en la GPU de un Apple M5 Max con 64 GB de memoria, consumiendo 19,2 GB de RAM y generando 25,4 tokens por segundo con prompt de 1.024 tokens, respuesta de 256 y contexto de 2.048. Es relevante porque permite usar un modelo grande multilingue (12 idiomas) sin GPU de centro de datos, a costa de recortar la ventana de contexto a 4.096 tokens.

El modelo es solo de texto, emplea un modo de razonamiento previo a la respuesta (etiquetas think) que puede desactivarse, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: ibm-granite/granite-4.2-30b; empaquetado en formato LiteRT-LM) - detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (entrada + pensamiento + respuesta combinados en este artefacto) |
| Tipos de cuantizacion | int4 mixto (`mixed_int4.litertlm`) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo unico de 16,9 GB |
| Tamano del repo | 16,9 GB |
| Libreria / runtime | litert-lm >= 0.20.0 (probado con 0.21.0) |
| Pipeline | text-generation (solo texto) |

## Arquitectura y entrenamiento

El artefacto deriva del modelo base `ibm-granite/granite-4.2-30b` de IBM, un modelo de lenguaje denso de 30.000 millones de parametros. `litert-community` lo ha cuantizado a int4 mixto y lo ha empaquetado en un unico contenedor `.litertlm` compatible con LiteRT-LM, el runtime de Google AI Edge. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento en el modelo base.

La innovacion tecnica principal de este artefacto es la combinacion de cuantizacion int4 mixta con el runtime LiteRT-LM, que permite ejecutar 30B en GPU de Apple Silicon con un residente de 19,2 GB. El runtime soporta un modo de razonamiento previo a la respuesta (etiquetas think) con presupuesto de tokens configurable (`thinking_token_budget`); el autor recomienda un presupuesto de 1.024 tokens de pensamiento y avisa de que IBM sugiere 8.192 tokens o mas de salida cuando el razonamiento esta activo, algo incompatible con la ventana de 4.096 tokens de este artefacto. El autor indica tambien que el rendimiento de velocidad sigue en optimizacion.

## Capacidades

- Generacion de texto en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Razonamiento paso a paso con modo de pensamiento (etiquetas think) activado por defecto y desactivable mediante `--no-think` / `enable_thinking`.
- Resolucion de problemas aritmeticos y de logica sencillos con verificacion alternativa, segun el ejemplo de la model card (calculo de duraciones de trayectos).
- Uso de propiedades de muestreo recomendadas por IBM: `temperature=1.0` y `top_p=0.95` (el autor anade `top_k=50` en el script de ejemplo).
- Inferencia en backend GPU y backend CPU; cache de disco configurable (`:nocache` o directorio).
- Soporte de streaming por canales: el pensamiento llega por un canal `thought` separado de la respuesta.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Preguntas cortas con razonamiento local en portatil: el modelo cabe en la GPU de un Apple M5 Max con 64 GB y responde con 25,4 tokens por segundo en configuracion de 1.024 tokens de prompt y 256 de respuesta; sirve para consultas de calculo, conversiones o explicaciones breves sin salida a la red.
- Asistentes de escritorio offline: al ejecutarse con LiteRT-LM sobre GPU de Apple Silicon y no requerir servidor, permite integrar un asistente de texto en aplicaciones de escritorio con privacidad local.
- Procesamiento multilingue en borde: con 12 idiomas cubiertos, permite clasificar, resumir o responder consultas en espanol, aleman, frances, arabe, checo, etc. en entornos sin conectividad.
- Automatizacion de calculo y verificacion aritmetica: el ejemplo del propio autor (duracion de un trayecto ferroviario) muestra que el modo de pensamiento produce pasos intermedios y una comprobacion alternativa, util para tareas de calculo cotidiano.
- Generacion de texto con control de pensamiento: al poder desactivar el modo think, se puede usar para tareas de continuacion o reformulacion donde no se quiere gastar tokens de pensamiento dentro de la ventana de 4.096.
- Prototipado de modelos grandes en Mac: con un unico archivo de 16,9 GB y un script Python de ~40 lineas, sirve para validar pipelines de IA generativa antes de portar a GPUs de centro de datos.
- Evaluacion de cuantizacion int4 en modelos de 30B: permite comparar la calidad del artefacto int4 mixto frente al modelo base en tareas cortas, aunque la ventana reducida a 4.096 limita las comparaciones con prompts largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento publicado por el autor es de velocidad de inferencia: 25,4 tokens por segundo en la GPU de un Apple M5 Max (64 GB, macOS 27.3.1, Python 3.14, LiteRT-LM 0.21.0) con prompt de 1.024 tokens, respuesta de 256 tokens, contexto de 2.048 y decodificacion voraz (siempre el token mas probable). El consumo de memoria en esa prueba fue de 19,2 GB. No se probo en CPU, ni en Linux GPU, ni en Windows, ni en telefonos; no se probaron Macs con menos memoria.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 19,2 GB medidos en la prueba del autor con el archivo de 16,9 GB cargado y contexto de 2.048; con contexto de 4.096 el consumo sera algo mayor (valor exacto no disponible).
- GPU recomendadas: probado unicamente en GPU de Apple M5 Max con 64 GB de memoria. No se ha probado en A100, H100, RTX 4090, Linux GPU ni Windows.
- Cabe en consumer GPU: el autor no lo ha probado en GPUs de consumo de PC; por tamano de archivo (16,9 GB) y consumo medido (19,2 GB) no cabria en GPUs con 16 GB o menos, y si en GPUs de 24 GB o mas, aunque no hay datos de ejecucion que lo confirmen.
- Moviles: no probado; el autor descarta telefonos por el tamano de 16,9 GB.
- Opciones de despliegue: LiteRT-LM >= 0.20.0 (probado con 0.21.0), backend GPU o CPU, con `hf download litert-community/granite-4.2-30b granite-4.2-30b_mixed_int4.litertlm`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 25,4 tokens/s en M5 Max con la configuracion indicada; latencia por token no publicada.
- Para modelos mas pequenos de la misma familia, el autor remite a `litert-community/granite-4.2-8b` (5,14 a 5,16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad y notas |
|---|---|---|---|---|---|
| litert-community/granite-4.2-30b (este) | 30B denso | 4.096 | `.litertlm` int4 mixto | Apache 2.0 | LiteRT-LM >= 0.20.0; probado en Apple M5 Max; 25,4 tok/s |
| ibm-granite/granite-4.2-30b (base) | 30B denso | no disponible en la informacion | no disponible | Apache 2.0 | Modelo original de IBM sobre el que se cuantiza este artefacto |
| litert-community/granite-4.2-8b | 8B denso | no disponible | `.litertlm` | Apache 2.0 | Misma familia en LiteRT-LM; 5,14-5,16 GB, pensado para hardware con menos memoria |

## Limitaciones y advertencias

- Ventana de contexto muy reducida en este artefacto: 4.096 tokens combinados de entrada, pensamiento y respuesta. IBM recomienda 8.192 tokens o mas de salida cuando el modo de pensamiento esta activo, algo que no cabe en esta ventana, por lo que el modelo no es adecuado para prompts largos ni respuestas extensas con razonamiento.
- Solo texto: no procesa imagenes, audio ni video.
- Documentacion escasa: la model card es muy breve; no hay informacion sobre sesgos del modelo base ni sobre la calidad de la cuantizacion int4.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad; el modo de pensamiento puede producir pasos intermedios elaborados que no garantizan correccion (en el ejemplo del autor incluso anade una interpretacion alternativa AM/PM).
- Hardware no verificado: el rendimiento solo se midio en una configuracion concreta (Apple M5 Max, 64 GB, macOS 27.3.1, Python 3.14, LiteRT-LM 0.21.0); no hay datos de CPU, Linux GPU, Windows ni moviles.
- Cut de pensamiento no notificado: LiteRT-LM no indica cuando recorta el pensamiento, por lo que el script del autor recuenta tokens y el conteo puede quedarse corto unos tokens.
- Licencia Apache 2.0 con atribucion: permite uso comercial y modificacion, pero requiere conservar avisos de copyright y licencia; conviene revisar tambien la licencia y condiciones del modelo base de IBM.
- Repo con 0 descargas y 0 likes en el momento de la consulta, lo que indica un lanzamiento muy reciente y sin validacion comunitaria.
- La velocidad de inferencia sigue en optimizacion segun el autor, por lo que los datos de rendimiento pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-4.2-30b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Version 8B de la misma familia: https://huggingface.co/litert-community/granite-4.2-8b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
