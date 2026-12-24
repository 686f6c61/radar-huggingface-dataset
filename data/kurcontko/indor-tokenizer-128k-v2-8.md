# kurcontko/indor-tokenizer-128k-v2.8

## Resumen

Indor Tokenizer 128K V2.8 es un tokenizador de tipo Unigram publicado por el usuario kurcontko en Hugging Face, disenado especificamente para polaco e ingles, con soporte dedicado para codigo, JSON y llamadas a herramientas (tool calling). El repositorio contiene unicamente el tokenizador y un enkoder opcional compilable en C, no un modelo de lenguaje completo.

El paquete resulta relevante para desarrolladores que entrenan o despliegan modelos orientados a agentes en entornos polacos: el vocabulario de 131072 entradas y la inclusion explicita de estructuras JSON y de tool calling buscan reducir el numero de tokens necesarios para representar payloads estructurados, algo critico en pipelines de function calling. La licencia Apache 2.0 facilita su integracion en productos comerciales.

El tokenizador se distribuye en formato compatible con la libreria `transformers` y expone IDs de token especiales conocidos (EOS=0, BOS=1, PAD=2). No se publican datos sobre el corpus de entrenamiento ni sobre el modelo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato Hugging Face Tokenizers); enkoder opcional compilado a `indor.so` |
| Tamano del vocabulario | 131072 tokens |
| IDs especiales | EOS=0, BOS=1, PAD=2 |
| SHA-256 de `tokenizer.json` | `917e4cd12c20584023d2d32fb47be481f1cb3d79f39da2bf59dbd3433655e58f` |
| Libreria | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Se trata de un tokenizador Unigram (familia SentencePiece), no de un modelo neuronal. El vocabulario tiene 131072 entradas y esta optimizado para polaco e ingles, con cobertura especifica de codigo fuente, JSON y estructuras de llamada a herramientas. El repositorio incluye un enkoder opcional en C (`indor_fast.py`) que se compila a `indor.so` y requiere el paquete Python `tokenizers` y un compilador de C; su metodo `IndorEncoder.encode_ordinary(text)` trata los tokens especiales como texto literal.

La model card no documenta el corpus de entrenamiento, el numero de tokens utilizados para construir el vocabulario ni detalles del algoritmo de poda o regularizacion del Unigram. Tampoco se indica si el tokenizador se entreno de forma conjunta con algun modelo de lenguaje concreto.

Un detalle tecnico relevante: para texto crudo se recomienda `split_special_tokens=True` en `encode`, de modo que cadenas como `<|pad|>` se traten como contenido y no como tokens de control. Los IDs deben almacenarse en `uint32` o un tipo entero mayor.

## Capacidades

- Tokenizacion y detokenizacion de texto en polaco e ingles con vocabulario de 131072 entradas.
- Cobertura especifica de codigo fuente y de JSON, pensada para reducir la fragmentacion de payloads estructurados.
- Soporte de estructuras de tool calling (por ejemplo, objetos JSON con campos `name`, `arguments`, `city`, `id`).
- Gestion de tokens especiales de control (BOS, EOS, PAD) con IDs fijos y verificables.
- Enkoder opcional en C para acelerar la tokenizacion en produccion.
- No ofrece generacion de texto, razonamiento, vision, audio ni capacidades de agente por si mismo: es un componente auxiliar.

## Casos de uso

- Integracion en modelos de agentes para entornos polacos: al tokenizar llamadas a herramientas como `{"name":"pogoda","arguments":{"city":"Łódź","id":"FX-000123"}}` con un vocabulario que cubre JSON y codigo, se reduce el numero de tokens por llamada y se mejora la latencia y el coste de inferencia en pipelines de function calling.
- Entrenamiento de modelos de lenguaje para polaco e ingles: el tokenizador puede usarse como base para preentrenar o ajustar modelos que necesiten buen rendimiento en ambos idiomas sin penalizar el ingles.
- Generacion y analisis de codigo en produccion: al incluir tokens de codigo en el vocabulario, los modelos que lo usen representan identificadores y sintaxis con menos fragmentos, lo que ayuda en tareas de autocompletado y revision de codigo.
- Procesamiento de documentos estructurados (JSON, logs, configuraciones): la tokenizacion de JSON con menor fragmentacion es util en pipelines de extraccion de datos, validacion de esquemas y transformacion de registros.
- Sistemas de atencion al cliente en polaco: como componente de tokenizacion de un LLM desplegado para conversaciones multi-turno, siempre que el modelo asociado tenga la ventana de contexto adecuada (no disponible en esta ficha).
- Evaluacion y comparacion de tokenizadores: el SHA-256 publicado y los IDs especiales fijos permiten verificar reproducibilidad y comparar la eficiencia de compresion frente a otros tokenizadores en corpus polacos y de codigo.
- Despliegue en entornos con restricciones de rendimiento: el enkoder opcional en C permite tokenizar en produccion sin depender exclusivamente de la implementacion Python de `tokenizers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por palabra o por caracter), comparativas con otros tokenizadores ni datos de latencia del enkoder opcional.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador no requiere GPU para funcionar.
- CPU: suficiente para tokenizar; el enkoder opcional en C reduce el coste frente a la implementacion Python.
- GPU recomendadas: no aplica al tokenizador. La GPU dependera del modelo de lenguaje que lo utilice.
- Cabe en cualquier equipo, incluidos portatiles y entornos sin GPU.
- Opciones de despliegue: libreria `transformers` (`AutoTokenizer.from_pretrained`), paquete `tokenizers`, o el enkoder compilado `indor.so` mediante `IndorEncoder`.
- Latencia y throughput: no disponibles. El enkoder en C esta pensado para mejorar el rendimiento, pero no se publican cifras.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Indor Tokenizer 128K V2.8 | 131072 | pl, en | Apache 2.0 | Unigram; cobertura explicita de JSON y tool calling |
| Tokenizador de Llama 3 | 128256 | multilingue | Llama 3 Community License | BPE; no especifico para polaco |
| Tokenizador de Mistral | 32000 | multilingue | Apache 2.0 | BPE; vocabulario mas pequeno |
| Tokenizador de Qwen2 | 151936 | multilingue | Apache 2.0 | BPE; amplia cobertura multilingue |

La comparativa se basa en caracteristicas publicas conocidas de esos tokenizadores; no se dispone de datos de rendimiento comparativo del tokenizador Indor frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas por si mismo.
- Solo cubre polaco e ingles de forma explicita; su rendimiento en otros idiomas no esta documentado.
- No se publican datos sobre el corpus de entrenamiento, por lo que no se puede evaluar sesgo linguistico ni cobertura de dominios.
- La compatibilidad de IDs con otros vocabularios no esta garantizada: la model card advierte de que hay que re-codificar documentos y verificar la correspondencia con las matrices de embeddings y la cabeza de salida al cambiar de tokenizador.
- El acceso al repositorio requiere autenticacion (`hf auth login` con `token=True`), lo que puede complicar su uso en entornos automatizados.
- La compilacion del enkoder opcional requiere compilador de C y el paquete `tokenizers`; no se documentan binarios precompilados.
- El SHA-256 publicado permite verificar integridad, pero no hay firmas ni atestaciones adicionales.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.8
- Licencia Apache 2.0: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.8/blob/main/LICENSE
