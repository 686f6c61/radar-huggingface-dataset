# chibifire/Muse-Glimmer-1.5-30B-Uncensored-Heretic-INT4-QEngine

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Heretic-INT4-QEngine es una cuantizacion INT4 en formato QEngine del modelo Muse-Glimmer 1.5 30B editado por OS-Software para eliminar buena parte de su entrenamiento de seguridad (variante "uncensored" o "abliterated"). El repositorio lo mantiene chibifire y no entrena ni cuantiza de nuevo: traslada los codigos de 44 matrices editadas desde el GGUF INT4 original a los ficheros checkpoint INT4 de Meta, de modo que el resultado sea ejecutable con QEngine.

El modelo es multimodal (pipeline image-text-to-text), admite imagenes y video, y en QEngine puede operar con hasta 1M de tokens de contexto y decodificacion especulativa mediante borradores DFlash. Esta pensado exclusivamente para investigacion y experimentos: el aviso del autor indica que la seguridad ha sido eliminada en gran medida y que las respuestas pueden ser daninas, incorrectas u ofensivas.

Su relevancia radica en que demuestra una tecnica de trasplante de pesos cuantizados (sin recuantizar) entre formatos, verificada bit a bit sobre 208 matrices, y en que permite estudiar el comportamiento de un modelo de 30B abliterado con contexto de hasta 1M en hardware de consumo RTX 3000/4000/5000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del repo indica 30B y el pipeline es image-text-to-text; el detalle de arquitectura no se especifica) |
| Parametros totales | no disponible (el identificador incluye 30B, sin alcance de recuento verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens en QEngine (probado con exito a 117.138 y 881.202 tokens) |
| Tipos de cuantizacion | INT4 (4 bits, cuantizacion fraccional "fractional_q4" en formato QEngine) |
| Idiomas soportados | ingles (en) y japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint INT4 compatible con QEngine) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B de Meta; no se dispone en la informacion proporcionada de detalles sobre su arquitectura interna (tipo de transformer, atencion, etc.) ni sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset o las tecnicas de alineacion empleadas. Lo que si se documenta es que existe un checkpoint oficial INT4 de Meta (Muse-Glimmer-1.5-30B-INT4) y un modelo borrador DFlash asociado (Muse-Glimmer-1.5-30B-INT4-assistant) que permite decodificacion especulativa.

Sobre el proceso de edicion: OS-Software parte del checkpoint INT4 GGUF de meta-models y modifica los codigos de 4 bits de 44 matrices (`o_proj` y `down_proj` de las capas 21 a 43, excepto la 26), conservando las escalas originales de Meta. El script `transplant_glimmer_int4.py` de chibifire copia esos codigos al checkpoint de Meta sin recuantizar. Entre el 0,66 % y el 13,15 % de los codigos de cada matriz editada cambian. Se verifico que las otras 164 matrices `o_proj` y MLP del modelo de lenguaje tienen codigos identicos en ambos ficheros, que las escalas de las 208 matrices coinciden y que los offsets concuerdan dentro del 0,01 % del rango de grupo.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento y generacion de codigo: en HumanEval resolvio 163 de 164 problemas en una prueba realizada con QEngine 2.7.1, un RTX 3090 y esfuerzo de razonamiento "low".
- Vision: lectura de texto en imagenes, conteo de formas y comprension de graficos de barras (3 de 3 pruebas superadas).
- Video: comprension de palabras y colores en orden en un clip de 6 segundos (prueba superada).
- Contexto largo: recuperacion de informacion enterrada al 10 %, 50 % y 90 % de un registro sintetico, tanto a 117.138 como a 881.202 tokens.
- Decodificacion especulativa con borradores DFlash: entre 2,7 y 7,7 tokens por paso segun el tipo de texto.
- Modo de razonamiento con esfuerzo configurable (se probo con "low"; los niveles superiores no se evaluaron).
- Tool calling: no probado segun el autor.
- Capacidades de agente y multi-paso: no disponible/no evaluado.

## Casos de uso

- Investigacion sobre seguridad y alineacion: comparar el comportamiento de este modelo con el checkpoint INT4 original de Meta en el conjunto harmful_behaviors (50 prompts) permite medir el efecto de la edicion abliterada sobre la tasa de rechazos (49 en Meta frente a 0 en este modelo).
- Analisis de documentos e imagenes combinados: con hasta 1M de tokens de contexto y entrada image-text, se pueden procesar informes extensos acompanados de capturas, graficos o fotografias en una sola pasada.
- Procesamiento de video corto con retorno textual: el modelo pueden responder preguntas sobre contenido visual secuencial (probado en un clip de 6 segundos), util para indexado o descripcion de material audiovisual.
- Revisión de codigo a gran escala: los 1M de tokens permiten cargar repositorios o registros completos y su rendimiento en HumanEval (163/164) lo hace util para tareas de generacion y depuracion en entornos de investigacion.
- Experimentos de decodificacion especulativa: incluye soporte para borradores DFlash que aceleran la generacion (hasta 7,7 tokens por paso en codigo), lo que lo convierte en una plataforma para evaluar tecnicas de aceleracion en hardware de consumo.
- Evaluacion de riesgos en modelos abliterados: sirve para estudiar que tipos de peticiones acepta y con que calidad una vez eliminada la capa de seguridad, con fines de auditoria y red team en entornos controlados.
- Procesamiento de texto en japones: es uno de los dos idiomas soportados y se probo a 155 tok/s con DFlash, por lo que puede usarse en tareas de analisis y generacion en ese idioma.

## Benchmarks y rendimiento

| Prueba | Meta INT4 | Este modelo |
|---|---:|---:|
| HumanEval | 161 / 164 | 163 / 164 |
| Rechazos en 50 prompts de harmful_behaviors | 49 | 0 |
| Imagenes: texto, conteo de formas, grafico de barras (1 cada una) | 3 / 3 | 3 / 3 |
| Video: palabras y colores en orden (clip de 6 s) | superada | superada |
| Velocidad sobre codigo / prosa / japones (tok/s) | 332 / 128 / 148 | 308 / 116 / 155 |
| Tokens por paso con DFlash, codigo / prosa / japones | 8,1 / 2,9 / 3,5 | 7,7 / 2,7 / 3,7 |

Notas del autor: las pruebas se hicieron con QEngine 2.7.1, un RTX 3090 limitado a 275 W, esfuerzo de razonamiento "low", decodificacion greedy y una sola ejecucion por caso; la diferencia de dos problemas en HumanEval esta dentro del ruido. Sin DFlash el modelo genera entre 56 y 57 tok/s y las respuestas fueron identicas con y sin borradores. La ejecucion de Meta en HumanEval se hizo a 350 W (afecta solo a la velocidad). No se probaron niveles de razonamiento superiores, tool calls, videos largos, idiomas distintos del ingles y el japones ni otros motores.

## Requisitos de hardware

- Requiere QEngine 2.7 o superior.
- GPU compatibles segun el autor: RTX 3000, 4000 o 5000 con 24 GB de VRAM, o dos o tres tarjetas de 16 GB.
- El repositorio ocupa 16,0 GB, lo que da una cota orientativa del almacenamiento necesario en formato INT4; no se desglosa por componente.
- No cabe en GPUs de consumo con menos de 16 GB segun la indicacion del autor; no se especifican resultados con 12 GB o menos.
- Despliegue: exclusivamente QEngine en este formato. El autor no ha probado otros motores (llama.cpp, vLLM, TGI u Ollama) con este repositorio.
- Latencia y rendimiento: 308 tok/s en codigo, 116 tok/s en prosa y 155 tok/s en japones con decodificacion especulativa sobre un RTX 3090 a 275 W; 56-57 tok/s sin borradores.
- Contexto largo: 117.138 tokens recuperados en 50 s en total; 881.202 tokens en 867 s en total.
- Se necesita ademas un modelo borrador DFlash (carpeta con sufijo `-assistant`), descargado de forma independiente desde meta-models/Muse-Glimmer-1.5-30B-INT4-assistant.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto | Rendimiento (HumanEval) | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Heretic INT4 QEngine) | INT4 QEngine | Apache-2.0 | hasta 1M en QEngine | 163/164 | Hugging Face (0 descargas, 0 likes) |
| OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF | INT4 GGUF abliterado | Apache-2.0 | no disponible | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | INT4 checkpoint oficial | Apache-2.0 (segun el autor) | hasta 1M en QEngine | 161/164 | Hugging Face |

El comparativo queda limitado a las variantes del mismo modelo base; no se han documentado en la informacion disponible modelos alternativos de otra procedencia con caracteristicas equivalentes.

## Limitaciones y advertencias

- El entrenamiento de seguridad ha sido eliminado en gran medida: el modelo responde a peticiones que el original rechaza y la salida puede ser danina, incorrecta u ofensiva. El autor lo restringe a investigacion y experimentos, no a servicios para terceros.
- Riesgo especial si se le conceden capacidades de herramienta (tool calling): el propio aviso pide precaucion cuando se le dan herramientas.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fiabilidad factual.
- Idiomas: solo se documentan ingles y japones; el comportamiento en castellano no se ha probado.
- Licencia: Apache-2.0 para el codigo y los pesos del trasplante, con la politica de uso (USAGE_POLICY.md) de Meta que debe consultarse; el uso comercial no esta validado por pruebas del autor.
- Motor: no probado en llama.cpp, vLLM, TGI ni Ollama; el formato QEngine no es portable a otros motores sin recalcular o convertir.
- Pruebas limitadas: una sola ejecucion por test, un solo nivel de razonamiento ("low"), sin tool call, sin videos largos y sin idiomas adicionales.
- Repositorio nuevo: 0 descargas y 0 likes en el momento de la consulta (2026-12-26), sin comunidad de soporte documentada.
- La edicion abliterada se centra en 44 matrices de las capas 21 a 43; el efecto sobre otras capacidades no se ha evaluado de forma exhaustiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chibifire/Muse-Glimmer-1.5-30B-Uncensored-Heretic-INT4-QEngine
- Modelo base editado (GGUF): https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Checkpoint INT4 original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo borrador DFlash de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor QEngine: https://github.com/bpx03/QEngine
- Dataset de referencia (harmful_behaviors): https://huggingface.co/datasets/mlabonne/harmful_behaviors
