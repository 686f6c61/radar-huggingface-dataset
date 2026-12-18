# AntonV/NemoChonk-Nano-95B-A7B-Preview-HF-testing

## Resumen

NemoChonk-Nano-95B-A7B-Preview-HF-testing es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario AntonV en Hugging Face, con arquitectura denominada `mistral5_nemochonk` y pesos en formato safetensors con cuantización de 8 bits (fp8). El repositorio ocupa 61,8 GB y se distribuye como versión de previsualización destinada exclusivamente a pruebas, según advierte el propio autor en la model card. El nombre sugiere una variante MoE con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, aunque el autor no confirma estas cifras y la propia ficha de Hugging Face indica que el recuento de parámetros no está verificado.

El modelo está pensado para validar una integración experimental de la clase `Mistral5NemochonkForConditionalGeneration` dentro de Transformers, asociada a la pull request 52217 del repositorio de Hugging Face. La model card incluye un ejemplo de ejecución con paralelismo de tensor y de expertos (`tp_size=2`, `ep_size=2`) sobre dos GPU H100. No se publican datos de entrenamiento, licencia, idiomas soportados ni resultados de benchmarks, por lo que su relevancia actual es acotada: sirve como banco de pruebas técnico para desarrolladores que quieran evaluar la integración de un MoE de gran tamaño con cuantización fp8 en el ecosistema de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE); clase `Mistral5NemochonkForConditionalGeneration`, tag `mistral5_nemochonk` |
| Parametros totales | No verificado; el nombre del modelo indica 95B, pero Hugging Face advierte de que el recuento no está verificado |
| Parametros activos | No verificado; el nombre del modelo indica A7B (aproximadamente 7B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit, fp8 (según tags del repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repositorio: 61,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts identificado por el tag `mistral5_nemochonk`, implementado en la clase `Mistral5NemochonkForConditionalGeneration` de Transformers. La model card apunta a la pull request 52217 de `huggingface/transformers`, lo que indica que se trata de una arquitectura en fase de integración experimental en la librería. El ejemplo de código muestra soporte para paralelismo de tensor (`tp_size`) y de expertos (`ep_size`) mediante `DistributedConfig`, lo que confirma el diseño MoE y la necesidad de sharding distribuido para cargar el modelo.

No se dispone de información sobre datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE y la cuantización fp8. La model card únicamente incluye un ejemplo de generación con `do_sample=False`, `max_new_tokens=128` y plantilla de chat aplicada mediante `MistralCommonBackend`, cuya salida muestra un razonamiento interno en inglés antes de la respuesta, coherente con un modo de pensamiento o cadena de razonamiento.

## Capacidades

- Generación de texto autoregresiva con plantilla de chat (`apply_chat_template`).
- Razonamiento en modo cadena de pensamiento: el ejemplo de la model card muestra un borrador de razonamiento interno antes de la respuesta final.
- Generación determinista con `do_sample=False`, útil para pruebas reproducibles.
- Ejecución distribuida con paralelismo de tensor y de expertos (`tp_size`, `ep_size`).
- Cuantización fp8 para reducir huella de memoria en inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo.
- No se documenta una longitud de contexto concreta ni ventana extendida.

## Casos de uso

- Validación de la integración de Transformers: el modelo sirve para probar la clase `Mistral5NemochonkForConditionalGeneration` y la pull request 52217 antes de su fusión, verificando carga de pesos, plantilla de chat y generación en un entorno controlado.
- Pruebas de paralelismo distribuido en MoE: con `tp_size=2` y `ep_size=2` sobre dos H100, permite evaluar el rendimiento y la corrección del sharding de expertos en configuraciones multi-GPU.
- Benchmarking de cuantización fp8: al estar distribuido en 8 bits, es adecuado para medir pérdida de calidad y ahorro de memoria frente a pesos en precisión completa en un MoE de gran tamaño.
- Investigación sobre razonamiento interno: la salida de ejemplo muestra un borrador de razonamiento antes de responder, lo que permite estudiar el comportamiento de modelos con modo de pensamiento en tareas de explicación científica.
- Desarrollo de pipelines de inferencia con Transformers: el código de ejemplo con `DistributedConfig` y `MistralCommonBackend` sirve como plantilla para integrar modelos MoE en servicios de generación de texto.
- Evaluación comparativa de arquitecturas MoE: al ser una previsualización, puede usarse en estudios internos que comparen arquitecturas `mistral5_nemochonk` frente a otros MoE de tamaño similar, siempre que se asuma su carácter experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 61,8 GB en safetensors con cuantización fp8; se requiere memoria suficiente para cargar esos pesos distribuidos entre las GPU disponibles.
- La model card indica explícitamente un ejemplo de ejecución sobre 2 GPU H100 con `tp_size=2` y `ep_size=2`.
- No se confirma que el modelo quepa en GPU de consumo (RTX 4090, etc.); con 61,8 GB de pesos en fp8, no cabría en una única GPU de 24 GB sin sharding adicional o cuantización más agresiva.
- Opciones de despliegue documentadas: Transformers con `DistributedConfig` (paralelismo de tensor y de expertos). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones verificadas de modelos comparables de la misma categoría (MoE de aproximadamente 95B totales y 7B activos), por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo marcado explícitamente como "for testing purposes only" por el autor; no debe usarse en producción.
- El recuento de parámetros no está verificado por Hugging Face; las cifras 95B y A7B proceden únicamente del nombre del modelo.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no disponibles; la salida de ejemplo está en inglés.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta.
- Riesgo de alucinación no evaluado; no hay benchmarks ni evaluaciones de seguridad.
- Depende de una pull request experimental de Transformers (PR 52217), por lo que la API puede cambiar o romperse.
- La salida de ejemplo muestra razonamiento interno en inglés antes de la respuesta, lo que puede filtrar contenido no deseado si no se procesa adecuadamente.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonV/NemoChonk-Nano-95B-A7B-Preview-HF-testing
- Pull request de Transformers referenciada: https://github.com/huggingface/transformers/pull/52217
