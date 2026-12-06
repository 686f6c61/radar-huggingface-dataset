# kjarni-ai/opus-mt-en-es

## Resumen

`kjarni-ai/opus-mt-en-es` es un reempaquetado del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-es`, desarrollado originalmente por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de ingles a espanol y esta construido sobre la arquitectura Marian, una familia de modelos encoder-decoder tipo transformer disenada especificamente para traduccion automatica neuronal.

La aportacion de este repositorio no es un nuevo entrenamiento, sino un cambio de empaquetado: los pesos se almacenan en formato safetensors con el embedding compartido guardado una sola vez, y los dos tokenizadores SentencePiece originales se consolidan en un unico `tokenizer.json`. El objetivo es que el modelo pueda ejecutarse localmente mediante la libreria Kjarni, que ofrece bindings nativos en Python, Rust, C#, C++, Go y linea de comandos, sin necesidad de un runtime de Python ni de servicios en la nube.

Con 78.008.297 parametros y un tamano de repositorio de 0,3 GB, es un modelo compacto pensado para traduccion de proposito general en entornos con recursos limitados. Su relevancia radica en la simplicidad de despliegue: una unica biblioteca nativa, descarga de aproximadamente 300 MB en el primer uso y soporte multilingue bidireccional mediante modelos separados por direccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | kjarni (bindings nativos en Python, Rust, C#, C++, Go y CLI) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-es |
| Version minima de Kjarni | 0.8.9 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder desarrollado por el grupo de Helsinki para traduccion automatica neuronal. El modelo original fue entrenado por el equipo de OPUS-MT con datos paralelos del corpus OPUS, y los pesos de traduccion en este repositorio son identicos a los del modelo original: el autor declara explicitamente que no se ha realizado ningun reentrenamiento ni ajuste fino.

La unica innovacion tecnica de este empaquetado es de caracter practico. Por un lado, los pesos se convierten a safetensors eliminando la duplicacion del embedding compartido entre encoder y decoder, lo que reduce el tamano del artefacto. Por otro, los dos tokenizadores SentencePiece originales (uno para el codigo fuente y otro para el destino) se fusionan en un unico `tokenizer.json`. El autor reporta que, sobre 11 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de `transformers` ejecutando el modelo original, tanto con beam search propio del modelo como con decodificacion greedy.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; esos detalles corresponden a la model card original de Helsinki-NLP, que este repositorio referencia pero no reproduce.

## Capacidades

- Traduccion automatica de ingles a espanol en una unica direccion; para la direccion inversa existe el modelo `opus-mt-es-en`.
- Ejecucion local sin Python, sin servidor y sin servicios en la nube, mediante una biblioteca nativa.
- Integracion en multiples lenguajes: Python, Rust, C#, C++, Go y linea de comandos.
- Procesamiento por lotes y modo silencioso (`-q`) en la CLI, orientado a pipelines automatizados.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue limitada estrictamente al par en-es.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir READMEs, guias y articulos del ingles al espanol en pipelines de CI/CD, invocando la CLI de Kjarni sin dependencias de Python en el entorno de integracion.
- Localizacion de interfaces de usuario: cadenas cortas y mensajes de aplicacion pueden traducirse en tiempo de build o en tiempo de ejecucion mediante los bindings de Rust o Go, con un artefacto de unos 300 MB facil de distribuir.
- Traduccion en el borde (edge): al no requerir servidor ni cloud, el modelo puede embeberse en aplicaciones de escritorio o moviles que necesiten traducir contenido en local sin enviar datos a terceros.
- Procesamiento de soporte al cliente: traduccion de tickets y correos en ingles a espanol antes de encolarlos en un sistema de atencion, usando el modo por lotes de la CLI.
- Traduccion de articulos y blogs: integracion en generadores de sitios estaticos o CMS para producir versiones en espanol de contenido publicado originalmente en ingles.
- Investigacion en traduccion automatica: al ser un reempaquetado fiel del modelo original con paridad de salida verificada, sirve como referencia reproducible para comparar implementaciones de inferencia nativa frente a `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una verificacion de paridad cualitativa: sobre 11 frases de prueba, la salida coincide palabra por palabra con `transformers` ejecutando el modelo original, tanto con beam search como con decodificacion greedy. No se aportan metricas BLEU, METEOR ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 78 millones de parametros y pesos en safetensors, el modelo ocupa aproximadamente 0,3 GB en disco y una huella de memoria del orden de cientos de MB en CPU.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, con amplio margen, incluidas tarjetas de gama baja y entornos integrados.
- Opciones de despliegue: la libreria Kjarni (Python, Rust, C#, C++, Go y CLI) es la via documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo confirma paridad de salida entre CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-es | 78.008.297 | no disponible | en, es | Apache 2.0 | safetensors, libreria Kjarni nativa |
| Helsinki-NLP/opus-mt-en-es | no disponible en la informacion | no disponible | en, es | Apache 2.0 | pesos originales, transformers / SentencePiece |
| kjarni-ai/opus-mt-es-en | no disponible en la informacion | no disponible | es, en | Apache 2.0 (segun el ecosistema) | safetensors, libreria Kjarni nativa |

La comparacion principal es con el modelo original de Helsinki-NLP, del que este repositorio es un reempaquetado con pesos identicos; la diferencia practica es el formato safetensors, el tokenizador unificado y la inferencia nativa sin Python. Para la direccion inversa existe el modelo hermano `opus-mt-es-en` del mismo autor. No se dispone de datos de rendimiento comparativo con otras familias de traduccion (NLLB, M2M-100, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola direccion: solo traduce de ingles a espanol; la direccion inversa requiere un modelo separado.
- No es un modelo nuevo: los pesos son identicos a `Helsinki-NLP/opus-mt-en-es`, por lo que hereda todos los sesgos y limitaciones del modelo original, incluidos los sesgos de los datos paralelos de OPUS.
- Riesgo de alucinacion y de traducciones infieles en textos largos, dominios muy especializados o lenguaje coloquial, comun en modelos de traduccion de este tamano.
- La longitud de contexto no esta documentada en la informacion disponible; se desconoce el limite exacto de tokens por segmento.
- Dependencia de la libreria Kjarni (version 0.8.9 o superior) y de su ecosistema; no se documentan integraciones con los runners de inferencia habituales.
- El autor declara no estar afiliado ni respaldado por la Universidad de Helsinki; el credito del modelo, entrenamiento y evaluacion corresponde al grupo OPUS-MT.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la model card original para cualquier restriccion adicional sobre los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-es
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Modelo de direccion inversa: https://huggingface.co/kjarni-ai/opus-mt-es-en
- Documentacion de Kjarni: https://kjarni.ai
- Instalador de Kjarni (Linux/macOS): https://kjarni.ai/install.sh
- Instalador de Kjarni (Windows): https://kjarni.ai/install.ps1
- Repositorio de transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Cita del paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): incluida en la model card del repositorio.
