# hanabi-labs/moku-formatter

## Resumen

Moku formatter es un modelo de clasificación de tokens (token classification) desarrollado por Hanabi Labs para limpiar y estructurar texto procedente de dictado y transcripción de voz. No genera texto: etiqueta cada palabra de una transcripción ya existente con una de cuatro categorías (mantener, eliminar, nuevo párrafo, nuevo elemento de lista), de modo que por construcción no puede añadir ni alterar lo que se dijo. Es el componente que la aplicación Moku, una app de barra de menús para macOS, utiliza para convertir transcripciones en bruto en notas legibles.

Técnicamente es un fine-tune de `FacebookAI/xlm-roberta-base` (arquitectura transformer encoder-only, licencia MIT) exportado a Core ML con pesos de 8 bits y un tamaño de 266 MB. Trabaja con ventanas de 96, 192 o 512 tokens y está pensado para ejecutarse en CPU a través de Core ML, con un consumo de memoria en torno a 30 MB y latencias de 7 a 40 ms por texto en un Apple M4 Pro.

Su relevancia es acotada pero clara: cubre una tarea de post-procesado del habla (eliminación de muletillas, falsos arranques y segmentación en párrafos y listas) que habitualmente se resuelve con modelos generativos más grandes y propensos a reescribir el contenido. Al limitarse a etiquetar, ofrece una garantía de fidelidad al texto original que resulta atractiva en dictado y actas de reunión. Soporta inglés, español y habla mezclada entre ambos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa base), fine-tune para token classification |
| Parametros totales | no disponible (modelo base XLM-RoBERTa base, ~278 M; el autor no declara el recuento del fine-tune) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de 96, 192 o 512 tokens (N debe ser uno de esos valores) |
| Tipos de cuantizacion | Pesos de 8 bits en el artefacto Core ML publicado |
| Idiomas soportados | Ingles, espanol y habla mezclada ingles-espanol |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`formatter.mlmodelc`), 266 MB; tokenizer en `tokenizer.json` |
| Etiquetas de salida | `keep` (0), `drop` (1), `para` (2), `item` (3) |
| Entradas | `input_ids` y `attention_mask` (int32, forma 1 x N) |
| Entorno de ejecucion | Core ML en CPU (`computeUnits = .cpuOnly`) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder-only multilingue, y se fine-tunea como clasificador por token: cada token recibe una etiqueta y la etiqueta de una palabra se toma del primer token de esa palabra. El tokenizador es el de XLM-RoBERTa sin modificaciones y el texto se tokeniza palabra a palabra (`is_split_into_words`), delimitado por `<s>` y `</s>` y rellenado con `<pad>`. La salida es un vector `labels` de enteros con la etiqueta de cada token de la ventana.

El entrenamiento se realizo durante 8 pasadas sobre 1.071 muestras escritas (dictados y turnos de reunion en ingles, espanol y mixto) mas cuatro variantes ruidosas de cada una, generadas insertando muletillas y tartamudeos de forma aleatoria. Las muestras fueron redactadas por un modelo de lenguaje siguiendo una guia de etiquetado, no grabadas de personas reales. Los scripts de entrenamiento, la guia y las muestras estan en el repositorio de Moku bajo `scripts/formatter/`. No se documenta el uso de RLHF ni DPO, algo coherente con una tarea de etiquetado supervisado.

## Capacidades

- Clasificacion por token de transcripciones de voz con cuatro etiquetas: mantener, eliminar, inicio de parrafo e inicio de elemento de lista.
- Eliminacion de muletillas, tics verbales y falsos arranques sin reescribir el contenido.
- Segmentacion de texto dictado en parrafos y listas.
- Procesamiento de dictado y de turnos de reunion (notas).
- Soporte de ingles, espanol y habla mezclada entre ambos en una misma transcripcion.
- Garantia estructural de fidelidad: al no generar texto, no puede introducir palabras nuevas.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Limpieza de dictado en aplicaciones de escritorio macOS: integrado en la app Moku, el modelo recibe la transcripcion palabra a palabra y devuelve que palabras eliminar (muletillas, falsos arranques) antes de insertar el texto en el campo de escritura. Su latencia de 7 a 40 ms por texto en CPU lo hace viable en tiempo de interaccion.
- Generacion de notas de reunion: a partir de la transcripcion de una reunion, el modelo marca inicios de parrafo y de elemento de lista, produciendo actas estructuradas sin alterar las intervenciones originales.
- Post-procesado en pipelines de speech-to-text propios: puede colocarse como etapa final tras un motor ASR (Whisper, etc.) para normalizar la salida antes de almacenarla o mostrarla, aprovechando que solo etiqueta y no reescribe.
- Dictado bilingue en entornos hispanohablantes: al soportar habla mezclada ingles-espanol, cubre a usuarios que alternan idiomas en una misma frase, un escenario frecuente en contextos tecnicos.
- Aplicaciones con requisitos estrictos de fidelidad documental: en entornos donde no se permite que un modelo generativo altere una declaracion (por ejemplo, registro de testimonios o notas legales), el enfoque de etiquetado ofrece una garantia formal de que el texto no se modifica.
- Procesamiento local y privado en Mac: al ejecutarse en CPU con Core ML y unos 30 MB de memoria, permite limpiar transcripciones en el dispositivo sin enviar audio ni texto a servicios externos.

## Benchmarks y rendimiento

El autor publica dos pruebas, ambas sobre textos escritos y no sobre voz grabada:

| Prueba | PyTorch | Modelo Core ML |
|---|---|---|
| 119 muestras escritas reservadas (todas las palabras con etiqueta correcta) | 79,8 % | 79,8 % |
| 17 dictados etiquetados a mano (textos totalmente correctos) | 16 de 17 | 16 de 17 |

F1 por etiqueta en las muestras reservadas: `keep` 0,997; `drop` 0,975; `para` 0,937; `item` 0,971.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo esperable dado que la tarea no es de generacion.

## Requisitos de hardware

- Inferencia en CPU mediante Core ML: unos 30 MB de memoria y 7 a 40 ms por texto en un Apple M4 Pro.
- En GPU el consumo sube a 500 MB o mas; el Neural Engine no puede compilar el modelo, por lo que la configuracion recomendada es `computeUnits = .cpuOnly`.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no se documentan requisitos para GPU dedicadas de NVIDIA ni para otros aceleradores.
- Opciones de despliegue: Core ML (unico formato publicado). No se distribuyen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia fuera de Core ML: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moku formatter | no disponible (base ~278 M) | Ventanas de 96/192/512 tokens | Etiquetado por token, sin generacion | MIT | Core ML en Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Encoder multilingue generico | MIT | Safetensors/PyTorch en Hugging Face |
| Modelos generativos de limpieza de texto (p. ej. LLM pequenos instruidos) | Variable | Variable | Generacion con riesgo de reescritura | Variable | Multiples formatos |

La comparacion con alternativas generativas es cualitativa: no se dispone de resultados de benchmarks comunes en la informacion proporcionada. Frente a XLM-RoBERTa base, la diferencia es la especializacion en la tarea de formateo de dictado y la exportacion a Core ML.

## Limitaciones y advertencias

- Los tests son pequenos y estan escritos, no grabados: el propio autor advierte que el rendimiento en dictado real sera inferior.
- El entrenamiento se hizo con muestras redactadas por un modelo de lenguaje, no con voz humana real, lo que puede introducir un sesgo de dominio respecto a transcripciones reales de ASR.
- El modelo solo etiqueta; no corrige errores de reconocimiento de voz, puntuacion ni gramatica mas alla de eliminar palabras.
- La ventana esta limitada a 96, 192 o 512 tokens; textos mas largos requieren troceado.
- Solo cubre ingles y espanol; otros idiomas no estan soportados.
- Riesgo de alucinacion estructuralmente bajo (no genera texto), pero puede clasificar mal palabras y eliminar contenido que deberia conservarse o crear saltos de parrafo incorrectos.
- No se documentan sesgos especificos ni evaluaciones de equidad.
- Licencia MIT, que permite uso comercial sin restricciones adicionales; debe conservarse el aviso de licencia de XLM-RoBERTa incluido en el repositorio.
- Dependencia de Core ML: el despliegue fuera del ecosistema Apple requiere reexportar el modelo, y no se publican pesos en formatos alternativos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanabi-labs/moku-formatter
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
