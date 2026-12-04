# Fluqxo/fluqxo-tok-128k

## Resumen

FluqxoTok-128k es un tokenizador Byte-Level BPE de vocabulario universal desarrollado por FLUQXO LTDA para la familia de modelos de investigación abierta AKIE. No se trata de un modelo de lenguaje, sino del componente de tokenización que acompaña a dicha familia: un vocabulario de 131.072 identificadores (130.816 tokens léxicos BPE más 256 ranuras especiales y de control) diseñado para cubrir prosa multilingüe, código, JSON, matemáticas y literales de tokens especiales sin pérdida de información.

Su relevancia radica en tres características concretas: un fallback byte-level que garantiza cero tokens desconocidos (UNK), una fidelidad de round-trip exacta del 100% verificada en pruebas de CPU, y una mejora declarada del +25,42% en caracteres por token frente al tokenizador AKIE-64k de la misma familia. Es decir, reduce el coste computacional por unidad de texto al empaquetar más caracteres en cada token.

El tokenizador incluye además un mapa explícito de 29 ranuras de control con nombre (roles de chat, bloques de razonamiento, llamadas a herramientas, FIM, placeholders multimodales y separadores de repositorio/documento) y 227 ranuras reservadas para extensiones futuras. Está liberado bajo licencia Apache-2.0 y soporta portugués, inglés, español y francés, además de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (`tokenizers` / `PreTrainedTokenizerFast`) |
| Parametros totales | no disponible (no es un modelo de lenguaje; no tiene pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto; el nombre "128k" se refiere al tamaño de vocabulario, no al contexto) |
| Tipos de cuantizacion | no aplica (artefacto de tokenización, no hay pesos que cuantizar) |
| Idiomas soportados | Portugués, inglés, español, francés (y código/JSON como dominio adicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `ebad6780d3a19cea9d88d4b687fe1ccc09ce81b6b2a40d505cc98f3b96f9cc58`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Byte-Level BPE, implementado sobre la librería `tokenizers` y expuesto como `PreTrainedTokenizerFast`. El vocabulario se compone de 130.816 tokens léxicos BPE más 256 ranuras especiales y de control, hasta un total de 131.072 IDs. Al operar a nivel de byte, cualquier secuencia de entrada tiene representación garantizada, lo que elimina los tokens UNK (0 verificados sobre portugués, inglés, español, francés, código y JSON).

La model card no detalla el corpus de entrenamiento (número de tokens, composición del dataset ni proporciones por idioma o dominio), por lo que esos datos no están disponibles. La innovación técnica destacable es el diseño del mapa de tokens especiales: 29 ranuras con nombre que cubren boundaries de secuencia (`bos`, `eos`, `pad`, `eot`), roles de conversación (`system`, `user`, `assistant`), razonamiento estructurado (etiquetas think), invocación de herramientas (`tool_call`, `tool_result`, `tool_schema`), FIM para autocompletado de código (`fim_prefix`, `fim_middle`, `fim_suffix`), placeholders de visión (`image`, `image_start`, `image_end`) y audio, y separadores de estructura documental (`repo_name`, `file_sep`, `doc_sep`, `cite_start`, `cite_end`). Las 227 ranuras restantes (130845–131071) quedan reservadas para extensiones de investigación abierta.

## Capacidades

- Tokenización lossless de texto multilingüe en portugués, inglés, español y francés con fallback byte-level y cero tokens UNK.
- Round-trip exacto del 100% verificado en prosa multilingüe, código, JSON, matemáticas y literales de tokens especiales.
- Compresión declarada de +25,42% en caracteres por token respecto a AKIE-64k, lo que reduce el número de tokens necesarios para representar el mismo texto.
- Soporte nativo de marcadores de rol de chat (`system`, `user`, `assistant`) para pipelines conversacionales multi-turno.
- Soporte de bloques de razonamiento estructurado mediante etiquetas think dedicadas.
- Soporte de tool calling y function calling mediante tokens de invocación, resultado y esquema de herramienta.
- Soporte de Fill-in-the-Middle (FIM) para autocompletado de código en editores y pipelines.
- Placeholders multimodales para imagen y audio (definidos a nivel de tokenizador; la capacidad real depende del modelo que lo use).
- Separadores estructurales para repositorios, ficheros, documentos y citas, orientados a tareas de retrieval y comprensión de código a nivel de repositorio.
- No incluye generación de texto, razonamiento autónomo ni capacidades de agente por sí mismo: es un componente de preprocesado.

## Casos de uso

- Preprocesado de corpus multilingües: usar el tokenizador para convertir texto en portugués, inglés, español y francés en secuencias de IDs con garantía de round-trip exacto, lo que permite reconstruir el texto original sin pérdida en tareas de auditoría o depuración de datasets.
- Entrenamiento de modelos de lenguaje desde cero: al ser un vocabulario de 131.072 IDs con compresión un 25,42% superior a AKIE-64k, reduce el número de tokens por documento y, con ello, el coste de entrenamiento por época sobre el mismo corpus.
- Autocompletado de código en editores: los tokens FIM (`fim_prefix`, `fim_middle`, `fim_suffix`) permiten construir prompts de infilling directamente, integrándose en servidores de lenguaje o extensiones de IDE.
- Pipelines de agentes con herramientas: los tokens `tool_call`, `tool_result` y `tool_schema` permiten serializar invocaciones y resultados de funciones dentro de la misma secuencia, facilitando el parseo determinista en el orquestador.
- Procesamiento de repositorios completos: los separadores `repo_name`, `file_sep` y `doc_sep` estructuran el contexto de múltiples ficheros en una sola secuencia, útil en tareas de búsqueda de código y generación de parches.
- Sistemas conversacionales multi-turno: los marcadores de rol y `eot` delimitan turnos de forma explícita, lo que simplifica la construcción de plantillas de chat y el truncado por turno.
- Indexación y búsqueda documental con citas: los tokens `cite_start` y `cite_end` permiten marcar fragmentos citados dentro de documentos largos para tareas de atribución.
- Integración multimodal: los placeholders de imagen y audio permiten reservar posiciones en la secuencia para embeddings de otras modalidades, siempre que el modelo consumidor los interprete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de validación del tokenizador:

| Metrica | Resultado |
|---|---|
| Tamano de vocabulario | 131.072 IDs (256/256 tokens especiales verificados) |
| Tokens UNK | 0 sobre portugues, ingles, espanol, frances, codigo y JSON |
| Round-trip exacto | 100% en suite de pruebas de CPU |
| Compresion vs. AKIE-64k | +25,42% caracteres/token |

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y su huella en memoria es del orden de unos pocos megabytes (el `tokenizer.json` con 131.072 entradas es un fichero pequeño).
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: sí, en CPU, Raspberry Pi o contenedores de baja memoria.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained`), `tokenizers` (`Tokenizer.from_pretrained`), y servidores de tokenización como los que emplean vLLM o TGI para cargar el tokenizador asociado a un modelo.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; al ser BPE byte-level sobre CPU, la latencia por documento es típicamente de microsegundos a milisegundos según longitud, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Algoritmo | Idiomas declarados | Tokens especiales con nombre | Licencia |
|---|---|---|---|---|---|
| FluqxoTok-128k (Fluqxo) | 131.072 | Byte-Level BPE | pt, en, es, fr + código | 29 + 227 reservados | Apache-2.0 |
| AKIE-64k (misma familia) | ~65.536 (inferido del nombre) | Byte-Level BPE | no disponible | no disponible | no disponible |
| Tokenizadores de uso comun en LLM abiertos (p. ej. familias Llama o Mistral) | 32k–128k | BPE / SentencePiece | variable | variable | variable |

La comparación con AKIE-64k se limita al dato aportado por el autor (+25,42% caracteres/token); no se dispone de sus especificaciones completas. Para el resto de tokenizadores del mercado no se ofrecen cifras comparativas verificadas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse como sustituto de un LLM. Es únicamente un componente de tokenización.
- El nombre "128k" hace referencia al tamaño del vocabulario (131.072 IDs), no a una ventana de contexto de 128.000 tokens; no debe interpretarse como longitud de contexto.
- La model card no documenta el corpus de entrenamiento ni las proporciones por idioma, por lo que no es posible evaluar sesgos de representación entre portugués, inglés, español y francés.
- Solo se declaran cuatro idiomas; el rendimiento en otros idiomas no está verificado, aunque el fallback byte-level garantiza ausencia de UNK a costa de una tokenización menos eficiente.
- La compresión del +25,42% frente a AKIE-64k es una afirmación del autor sin metodología pública detallada; conviene validarla sobre el corpus propio antes de adoptarla.
- El tokenizador reserva tokens para visión y audio, pero su utilidad real depende de que el modelo consumidor interprete esos placeholders; usarlos sin el modelo adecuado puede producir secuencias mal formadas.
- No hay descargas ni likes registrados (0/0) y el repositorio se creó y actualizó el mismo día (2026-12-01), lo que indica ausencia de validación por parte de la comunidad.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no obstante, al ser un artefacto de tokenización, las restricciones de uso del modelo que lo acompañe pueden ser distintas.

## Enlaces

- Hugging Face: https://huggingface.co/Fluqxo/fluqxo-tok-128k
- Repositorio del autor (FLUQXO LTDA): https://github.com/fluqxo/fluqxo-moe-tpu
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
