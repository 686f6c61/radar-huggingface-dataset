# AugmentationAI/augur

## Resumen

Augur es un runtime de inferencia local escrito en Rust desarrollado por AugmentationAI, orientado a ejecutar modelos de mezcla de expertos (MoE) en CPU sin necesidad de GPU ni servicios en la nube. El repositorio de Hugging Face `AugmentationAI/augur` actúa como espejo de binarios, código fuente y pesos empaquetados de distintas versiones, no como un único modelo base con pipeline de inferencia alojado. Incluye componentes como un Worker que mantiene la sesión y emite respuestas en streaming, un Router que selecciona el motor configurado, un MoE local de 26B parámetros que mapea pesos desde disco y decodifica con kernels de CPU, y un SDK de "embodiment" para la interfaz de dispositivo introducida en la versión 0.5.0.

La relevancia del proyecto radica en su apuesta por la inferencia on-device en CPU con cuantización y mapeo de pesos desde disco, lo que permite ejecutar modelos de gran tamaño en equipos sin acelerador dedicado. En mediciones públicas del proyecto, el MoE de 26B alcanza entre 0,75 y 1,06 tokens por segundo en un host de 61 GiB con AVX-512 y VNNI. El repositorio ocupa 69,6 GB y requiere aportar pesos de modelo con licencia separada.

El proyecto se distribuye bajo una licencia EULA propia para los binarios del runtime, mientras que el código fuente en GitHub se publica bajo Apache-2.0. No existe un modelo base único ni una pipeline de inferencia alojada para todo el repositorio, por lo que la evaluación debe hacerse componente a componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) local; runtime de inferencia en Rust con Worker, Router y SDK de dispositivo |
| Parametros totales | 26B (para el componente MoE local citado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan pesos empaquetados y mapeo desde disco, sin detalle de formatos) |
| Idiomas soportados | Ingles (segun etiqueta `language: en`); resto no disponible |
| Licencia | `augur-public-runtime-eula` para binarios del runtime; codigo fuente en GitHub bajo Apache-2.0; pesos de modelos con licencia separada |
| Formato de pesos | no disponible (menciona "packed model files" y mapeo de pesos desde disco) |

## Arquitectura y entrenamiento

Augur no es un modelo de lenguaje entrenado por AugmentationAI, sino un motor de inferencia que ejecuta modelos MoE de terceros o propios con licencia separada. La arquitectura del runtime se compone de un Worker que mantiene la sesión abierta y emite respuestas en streaming, un Router que elige el motor configurado y un componente MoE local de 26B parámetros que mapea los pesos desde disco y utiliza kernels de CPU para la decodificación. La versión 0.5.0 incorpora un SDK de "embodiment" que expone una interfaz de dispositivo.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si el modelo MoE emplea RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de decodificación como decodificación especulativa o atención lineal. Los benchmarks públicos disponibles son mediciones de rendimiento del runtime en CPU (0,75 a 1,06 tokens por segundo para el MoE de 26B en un host de 61 GiB con AVX-512 y VNNI), no resultados de calidad de modelo.

## Capacidades

- Generación de texto en streaming mediante el componente Worker.
- Ejecución local de modelos de mezcla de expertos en CPU con mapeo de pesos desde disco.
- Selección de motor configurado mediante un Router.
- Interfaces de línea de comandos (tags `command-line`).
- SDK de "embodiment" para integración con dispositivos (v0.5.0).
- Soporte de inferencia on-device sin GPU dedicada.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: únicamente inglés según la etiqueta `language: en`; resto no disponible.

## Casos de uso

- Inferencia local en equipos sin GPU: el runtime permite ejecutar un MoE de 26B parámetros mapeando pesos desde disco y decodificando en CPU, adecuado para entornos de investigación o desarrollo donde no hay acelerador dedicado.
- Despliegue en dispositivos edge o embebidos: el SDK de "embodiment" de la versión 0.5.0 expone una interfaz de dispositivo pensada para integrar el runtime en hardware específico.
- Prototipado de agentes con streaming: el Worker mantiene la sesión abierta y emite respuestas en streaming, lo que facilita construir aplicaciones interactivas sin necesidad de infraestructura en la nube.
- Evaluación de modelos MoE en entornos aislados: al no depender de una pipeline alojada, resulta útil para pruebas de modelos con requisitos de confidencialidad o sin acceso a red.
- Integración en pipelines de línea de comandos: las etiquetas `command-line` indican uso desde terminal para tareas de generación de texto automatizadas o scripts.
- Selección dinámica de motores: el Router permite enrutar solicitudes entre distintos motores configurados, útil en entornos con varios modelos o versiones coexistiendo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El proyecto sí aporta mediciones de rendimiento del runtime en CPU:

| Metrica | Valor |
|---|---|
| Throughput MoE 26B (host 61 GiB, AVX-512 VNNI, Linux) | 0,75 a 1,06 tokens/segundo |
| Hardware de referencia | 1 host de 61 GiB con AVX-512 y VNNI |

No se dispone de resultados de MMLU, HumanEval, GSM8K ni comparativas de calidad con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: no aplica directamente, el runtime está orientado a CPU; no se especifican requisitos de VRAM para decodificación en GPU.
- Host de referencia en mediciones públicas: 61 GiB de RAM con soporte AVX-512 y VNNI.
- GPU recomendadas: no disponibles; el proyecto se posiciona como inferencia en CPU.
- Cabe en GPU de consumo: no aplica según la información disponible.
- Opciones de despliegue: runtime propio en Rust con Worker, Router y CLI; el proyecto no menciona integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,75 a 1,06 tokens por segundo para el MoE de 26B en el host de referencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con runtimes o modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Licencia `augur-public-runtime-eula` para los binarios del runtime; el uso comercial está sujeto a los términos de dicha EULA, que deben revisarse antes de desplegar.
- Los pesos de los modelos que se cargan en el runtime tienen licencia separada y deben verificarse individualmente.
- No existe un modelo base único en el repositorio ni una pipeline de inferencia alojada, por lo que no se pueden esperar resultados reproducibles sin aportar pesos.
- El throughput en CPU es bajo (0,75 a 1,06 tokens/s para el MoE de 26B), lo que limita su uso en aplicaciones interactivas de baja latencia.
- Requiere 61 GiB de RAM en el host de referencia y soporte de AVX-512 y VNNI para las mediciones publicadas; el rendimiento variará en otros equipos.
- Idioma soportado: inglés únicamente según la etiqueta del repositorio; el resto no disponible.
- No hay información sobre sesgos, alucinaciones ni calidad del modelo MoE.
- No hay documentación disponible sobre longitud de contexto, cuantizaciones soportadas ni formato de pesos.
- El repositorio pesa 69,6 GB e incluye builds antiguas y archivos empaquetados, por lo que la selección del motor compatible es responsabilidad del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AugmentationAI/augur
- Release Augur v0.5.0: https://github.com/augmentation-ai/Augur/releases/tag/v0.5.0
- Repositorio GitHub: https://github.com/augmentation-ai/Augur
- Instrucciones de primera ejecución: https://github.com/augmentation-ai/Augur#first-run
- Mediciones CPU: https://github.com/augmentation-ai/Augur#real-weight-cpu-benchmarks-61-gib-avx-512-vnni-linux-host
- Licencia del código fuente: https://github.com/augmentation-ai/Augur/blob/main/LICENSE
