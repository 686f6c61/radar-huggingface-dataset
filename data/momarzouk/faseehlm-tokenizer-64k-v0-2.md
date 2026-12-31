# MoMarzouk/FaseehLM-Tokenizer-64K-V0.2

## Resumen

FaseehLM-Tokenizer-64K-V0.2 es un tokenizador BPE a nivel de byte, entrenado desde cero, con un vocabulario de 65.536 entradas y almacenamiento nativo en `uint16`. Lo publica Mohamed Elsayed Ahmed Ahmed Marzouk (Faseeh AI Research Lab) bajo el identificador `MoMarzouk/FaseehLM-Tokenizer-64K-V0.2` en Hugging Face. No es un modelo de lenguaje completo, sino la pieza de tokenizacion que acompana al modelo FaseehLM-600M V0.2, orientado a arabe e ingles.

El componente del repositorio resuelve la tokenizacion lossless de arabe con diacriticos, arabe moderno, poesia, matematicas relacionadas con herencia (mawarith), ingles y codigo, con un reparto del vocabulario de 63,42 % de tokens para arabe y 32,72 % para latin/codigo. Incluye 64 tokens especiales nativos (IDs 0-63) para chat, razonamiento, tool calling, busqueda y citas, y codigo FIM (fill-in-the-middle). El corpus de entrenamiento se define como 70 % arabe y 30 % no arabe (codigo, ingles STEM/educativo y FineMath), con el caracter tatweel eliminado de forma determinista en todo el corpus de V0.2.

Resulta relevante ahora porque la model card explicita una auditoria de fertilidad por dominio, reporta integridad de ida y vuelta (`Lossless Round-Trip: True`) y verifica los IDs de tokens especiales utilizados por el modelo de chat, algo poco frecuente en repositorios de tokenizadores. La licencia CC BY-NC-SA 4.0 restringe su uso a ambito no comercial, academico, de investigacion y personal, sin despliegue en SaaS/API ni entrenamiento de modelos comerciales sin permiso escrito del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-level BPE (encoder/decoder, entrenado desde cero) |
| Parametros totales | No aplica (tokenizador; vocabulario de 65.536 entradas) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica; el vocabulario se almacena nativamente en `uint16`) |
| Idiomas soportados | Arabe (`ar`) e ingles (`en`) |
| Licencia | CC BY-NC-SA 4.0 (solo no comercial) |
| Formato de pesos | No disponible (repositorio de tokenizador; no se indican ficheros de pesos ni formato GGUF/safetensors) |

Datos adicionales declarados: tamano de vocabulario 65.536; tokens de arabe 41.562 (63,42 %); tokens de latin/codigo 21.442 (32,72 %); tokens de tatweel 0; 64 tokens especiales nativos (IDs 0-63), entre ellos `<|tool_call|>` = 13, `<|end_turn|>` = 7 y `<|cite|>` = 19; `Lossless Round-Trip: True`.

## Arquitectura y entrenamiento

Se trata de un tokenizador Byte-level BPE clasico de tipo encoder/decoder, con un vocabulario fijo de 65.536 entradas, que calza exactamente en el rango representable por `uint16`. Es una eleccion tecnica que evita el sobrecoste de `uint32` en las tablas de embeddings y en las salidas de la capa `lm_head`, algo coherente con un modelo objetivo de escala 600M como FaseehLM-600M V0.2. El vocabulario se reserva con 64 tokens especiales alineados en los IDs 0-63, pensados para marcar turnos de chat, bloques de razonamiento, llamadas a herramientas, citas de busqueda y delimitadores FIM de codigo.

El entrenamiento se describe sobre un corpus limpio compuesto por un 70 % de arabe y un 30 % no arabe (codigo, ingles STEM/educativo y FineMath). En preprocesado se reporta la eliminacion determinista del tatweel en todo el corpus de V0.2, lo que explica la fila de tatweel tokens en 0. La model card publica una auditoria de fertilidad con la que se puede juzgar la eficiencia del tokenizador por dominio:

| Dominio | Tokens / palabra | Bytes / token | Lossless |
|---|---:|---:|:---:|
| Arabe clasico con diacriticos | 2,045 | 8,067 | True |
| Arabe moderno | 1,4 | 8,26 | True |
| Poesia arabe | 2,381 | 6,94 | True |
| Matematicas arabe (mawarith) | 2,25 | 4,347 | True |
| Ingles y codigo | 3,462 | 2,967 | True |

No se indican en la informacion disponible detalles sobre la libreria de entrenamiento (SentencePiece, tokenizers de Hugging Face, tiktoken equivalente), el merge schedule, el numero de merges, el tamano exacto del corpus en tokens ni la existencia de subconjuntos de validacion.

## Capacidades

- Segmentacion y destokenizacion lossless de texto arabe (incluido arabe clasico con diacriticos y poesia) e ingles.
- Segmentacion razonablemente compacta de codigo e ingles tecnico/cientifico (3,462 tokens por palabra con 2,967 bytes por token).
- Soporte nativo de tokens especiales para chat con rol y turno (`<|end_turn|>` = 7).
- Soporte nativo de tool calling (`<|tool_call|>` = 13).
- Soporte nativo de citas y referencias de busqueda (`<|cite|>` = 19).
- Soporte de Code FIM (fill-in-the-middle) mediante tokens especiales.
- Tokens especiales para bloques de razonamiento (la model card menciona etiquetas think como parte del conjunto de 64 tokens especiales).
- Vocabulario representable en `uint16`, lo que simplifica el almacenamiento de IDs y reduce el ancho de las emisiones del `lm_head`.
- Sin capacidades de vision, audio, generacion de texto, razonamiento ni multilingue mas alla de `ar` y `en`, al tratarse de un tokenizador y no de un modelo generativo.

## Casos de uso

- Entrenamiento de modelos de lenguaje arabe desde cero: el vocabulario de 65.536 entradas con 63,42 % de tokens dedicados a arabe reduce la longitud de las secuencias en corpus arabes, lo que baja el coste de atencion y de memoria de activaciones respecto a tokenizadores dominados por latin.
- Tokenizacion de arabe clasico con diacriticos en proyectos de patrimonio cultural y digitalizacion de textos: con 2,045 tokens por palabra y 8,067 bytes por token, se obtiene una relacion de compresion mejor que la de ingles en este tokenizador.
- Procesamiento de poesia arabe y metricas prosodicas: la fertilidad de 2,381 tokens por palabra y 6,94 bytes por token permite preservar la estructura de los versos con menos fragmentacion que tokenizadores genericos entrenados fuera del dominio.
- Rellenado de codigo (FIM) en editores y asistentes de programacion: los tokens especiales FIM permiten construir prompts de tipo prefix/suffix-middle sin ambiguedades con el texto del usuario.
- Construccion de agentes con llamadas a herramientas en entornos arabes: el token `<|tool_call|>` (ID 13) permite delimitar llamadas de forma determinista sin colisiones con texto libre.
- Sistemas de respuesta con citas (RAG) en arabe e ingles: el token `<|cite|>` (ID 19) ofrece un anclaje explicito para insertar referencias con la misma convencion que el modelo preentrenado.
- Auditoria de eficiencia de tokenizacion en pipelines de datos arabes: la tabla de fertilidad por dominio permite decidir el reparto de presupuesto de entrenamiento entre arabe moderno, clasico, poesia y codigo.
- Alineacion de vocabulario para modelos de 600M con `uint16`: el rango 0-65.535 evita desbordes en tablas de embeddings y simplifica kernels personalizados de `lm_head` y de calculo de perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la auditoria de fertilidad y bytes por token que se reproduce en la seccion de arquitectura y entrenamiento, junto con las banderas `Lossless Round-Trip: True` para los cinco dominios auditados.

## Requisitos de hardware

- Inferencia de un tokenizador: no requiere GPU; la tokenizacion y destokenizacion se ejecutan en CPU con coste negligible frente a la inferencia de un modelo de lenguaje.
- Memoria: el vocabulario completo de 65.536 entradas se mantiene en memoria en el orden de decenas a cientos de kilobytes segun la estructura de merges; no representable exactamente con los datos disponibles.
- GPU recomendadas: no aplica al tokenizador en si; para el modelo asociado FaseehLM-600M V0.2 se desconoce la configuracion recomendada (no disponible).
- Cabe en GPU de consumo: si, en el sentido de que el tokenizador no consume VRAM; para el modelo de 600M, 9,7 GB de VRAM en `float16` y 4,9 GB en `int8` serian estimaciones aritmeticas a partir de los 600M de parametros, no datos publicados por el autor.
- Opciones de despliegue: tokenizadores BPE compatibles con librerias tipo `tokenizers` de Hugging Face, `transformers` (esta ultima solo si se anaden los ficheros de configuracion, no listados en la informacion disponible); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que esos motores operan sobre modelos, no sobre tokenizadores aislados.
- Latencia y throughput: no disponible; no hay mediciones publicadas de tokens por segundo en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Cobertura principal | Licencia | Disponibilidad |
|---|---:|---|---|---|
| FaseehLM-Tokenizer-64K-V0.2 | 65.536 | Arabe (63,42 %) e ingles/codigo (32,72 %) | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas, 0 likes a la fecha de la ficha |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de comparativas con otros tokenizadores arabes de tamano similar; los tres modelos alternativos habituales en este espacio no se han incluido porque no aparecen datos verificables en la fuente consultada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, la monetizacion, el despliegue como SaaS/API y el entrenamiento de modelos comerciales sin permiso escrito previo de Mohamed Elsayed Ahmed Ahmed Marzouk (Faseeh AI Research Lab).
- El requisito de compartir bajo la misma licencia (SA) obliga a que las obras derivadas se publiquen con CC BY-NC-SA 4.0, lo que afecta a productos intermedios que incrusten el tokenizador.
- Cobertura linguistica limitada a `ar` y `en`; no hay evidencia de calidad para otras lenguas o para transliteraciones mixtas.
- La fertilidad en ingles y codigo (3,462 tokens por palabra) es alta: el tokenizador penaliza la longitud de secuencias en textos no arabes en comparacion con tokenizadores centrados en codigo.
- La eliminacion determinista del tatweel durante el preprocesado puede alterar textos donde el alargamiento (kashida) tenga valor ortografico o estilistico, y la tokenizacion no es reversible respecto al texto original con tatweel.
- Se declara `Lossless Round-Trip: True` solo para los cinco dominios auditados; no hay auditoria publicada para otros dominios, como tablas, cifras de identificadores o mezclas de codigo y arabe.
- El tokenizador no genera texto ni aporta capacidades de razonamiento: usarlo con expectativas de un modelo de lenguaje es una confusion de categoria.
- No se documentan sesgos, riesgos de alucinacion, contaminacion de datos ni pruebas de seguridad; al no haber modelo generativo implicado, esos riesgos se trasladan al modelo que se entrene con este vocabulario.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-25, por lo que no existe validacion comunitaria independiente de los resultados declarados.
- No se listan los ficheros del repositorio en la informacion disponible: la existencia de `LICENSE` se menciona en la model card, pero no consta el formato de los artefactos (por ejemplo `tokenizer.json`, `vocab.json` o `merges.txt`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MoMarzouk/FaseehLM-Tokenizer-64K-V0.2
- Licencia en el repositorio: https://huggingface.co/MoMarzouk/FaseehLM-Tokenizer-64K-V0.2/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- No se dispone de enlaces adicionales (paper, blog, demo o repositorio de codigo) en la informacion proporcionada.
