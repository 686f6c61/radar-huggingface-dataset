# Kryzern/ember-engine

## Resumen

Ember Engine es un servidor de inferencia CUDA para Windows, autocontenido y sin dependencias externas, publicado por el desarrollador Kryzern bajo el identificador `Kryzern/ember-engine`. No se trata de un modelo de lenguaje en sentido estricto, sino de un motor de ejecución empaquetado junto con los pesos del decodificador especulativo `dflash2-Inkling-2-Mini-IQ4_NL.gguf`, que da servicio al modelo `Ember-2-Mini` (arquitectura denominada `Inkling-2-Mini`). El repositorio ocupa 0,4 GB y declara 494.983.424 parámetros en safetensors, correspondientes al drafter y a los artefactos auxiliares, no al modelo principal.

El problema que resuelve es concreto: ejecutar un modelo con contexto estático de 128K y visión nativa en una GPU de 16 GB bajo Windows, sin toolkit CUDA ni DLLs adicionales, exponiendo una API compatible con OpenAI en `http://127.0.0.1:19124/v1`. Incorpora decodificación especulativa `IQ4_NL` DFlash2 con `--draft-k 7`, prefill exacto independiente del ancho de chunk y un mecanismo de visión que mantiene los pesos del proyector multimodal (330 MiB en `Q8_0`) en RAM de host fijada, prestando el arena de scratch de prefill durante la codificación.

Su relevancia actual es de ingeniería de despliegue: según las cifras del autor, sobre una RTX 5070 Ti logra 197 tok/s en decodificación de código estructurado frente a 68 tok/s de `llama.cpp` (b12681), 113 tok/s en generación creativa, y visión nativa en 0,31 s frente a 3,57 s. Los pesos del modelo principal son opcionales y también funcionan en `llama.cpp`; Ember se posiciona como una ruta más rápida en tarjetas NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA para modelo transformer `Inkling-2-Mini` con decodificador especulativo DFlash2 |
| Parametros totales | 494.983.424 (safetensors del repo; el modelo principal no declara cifra) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) estático, sin spill de VRAM en 16 GB |
| Tipos de cuantizacion | `IQ4_NL` (modelo y drafter), `Q8_0` (proyector multimodal `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | GGUF (`Ember-2-Mini.gguf`, `dflash2-Inkling-2-Mini-IQ4_NL.gguf`, `mmproj-Inkling-2-Mini-Q8_0.gguf`) y safetensors en el repo del motor |

## Arquitectura y entrenamiento

La información disponible describe el sistema de inferencia, no el entrenamiento del modelo base. El motor ejecuta un transformer denominado `Inkling-2-Mini` cuantizado en `IQ4_NL` (14,0 GB de GGUF) con un decodificador especulativo DFlash2 del mismo formato y `--draft-k 7`, es decir, hasta siete tokens candidatos por paso de verificación. El prefill es exacto: la salida no depende del ancho de chunk, configurable a 512 hasta 64K de contexto y a 256 en 128K. El binario incluye cubins nativos para `sm_120a` (Blackwell), `sm_89` (Ada) y `sm_86` (Ampere), con atención de largo contexto más lenta en Ampere por emulación software de FP8.

La innovación destacable es la gestión de memoria: los pesos de visión (330 MiB) residen en RAM de host fijada y toman prestado el arena de scratch de prefill durante la codificación, de modo que la visión añade 0 MiB de VRAM permanente y 0 tok/s de coste durante la generación. El drafter (210 MiB) puede moverse a RAM de host con `EMBER_DRAFT_HOST=1` para liberar VRAM en configuraciones ajustadas. Existe un flag `--thinking-budget N` que cierra el bloque de razonamiento tras N tokens y fuerza la respuesta. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y código estructurado, con rendimiento medido superior en decodificación de Python y tests.
- Generación creativa, incluida la producción de escenas Three.js.
- Visión nativa: codificación de imágenes (ejemplo documentado de 800×450) con latencia de 0,31 s y sin VRAM permanente adicional.
- Razonamiento con bloque de pensamiento controlable mediante `--thinking-budget`.
- Servidor compatible con la API de OpenAI, lo que habilita tool calling y function calling en la medida en que el modelo base y el cliente lo soporten.
- Integración con clientes OpenAI habituales: Pi, Open WebUI, Continue o `curl`.
- Contexto largo de 128K estático para conversaciones multi-turno y documentos extensos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local: el motor sostiene 197 tok/s en decodificación de Python con tests sobre una RTX 5070 Ti, lo que permite integrarlo en un flujo de edición con Continue apuntando a `http://127.0.0.1:19124/v1` sin salir de la máquina.
- Análisis de documentos largos: con 128K de contexto estático y sin spill de VRAM en 16 GB, se pueden procesar contratos, informes o bases de código completas en una sola pasada.
- Procesamiento de capturas e imágenes de interfaz: la visión nativa a 0,31 s por imagen de 800×450 sirve para tareas de descripción, extracción de texto o verificación visual en pipelines por lotes.
- Generación de escenas 3D y contenido creativo: los 113 tok/s en decodificación creativa (Three.js) permiten iterar escenas en un editor sin esperas perceptibles.
- Backend de agentes locales: la API compatible con OpenAI y el contexto de 128K facilitan cadenas multi-paso con tool calling sobre servicios locales, manteniendo los datos en el equipo.
- Despliegue en estaciones de trabajo Windows con una sola GPU: al no requerir toolkit CUDA ni DLLs externas, el binario `ember-serve.exe` se distribuye y arranca con `ember.bat` en entornos corporativos con Windows y drivers NVIDIA actualizados.
- Prototipado e investigación con razonamiento acotado: `--thinking-budget` permite limitar el coste de los bloques de pensamiento en experimentos reproducibles.

## Benchmarks y rendimiento

Datos publicados por el autor sobre una RTX 5070 Ti (16 GB, Windows), stream único, mismo GGUF de 14,0 GB:

| Métrica | Ember (`IQ4_NL` DFlash2) | `llama.cpp` (b12681) |
|---|---|---|
| Decodificación, código estructurado (Python + tests) | 197 tok/s (2,9×) | 68 tok/s |
| Decodificación, creativo 3D (Three.js) | 113 tok/s | 68 tok/s |
| Prefill en frío (3K / 12K / 50K tokens) | 2.100 / 1.980 / 1.480 tok/s | no disponible |
| Contexto en 16 GB Windows | 128K estático, 0 spill de VRAM | offload parcial |
| Visión nativa (`Q8_0` `mmproj`, 800×450) | 0,31 s, 0 MiB VRAM permanente | 3,57 s (BF16 en CPU) |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden rendimiento del motor, no capacidad del modelo.

## Requisitos de hardware

- VRAM: 16 GB o más. El GGUF del modelo principal pesa 14,0 GB; el drafter añade 210 MiB y el proyector de visión 330 MiB que pueden residir en RAM de host.
- GPU verificadas: RTX 50 (Blackwell, `sm_120a`) ajustada y probada; RTX 40 (Ada, `sm_89`) y RTX 30 (Ampere, `sm_86`) con cubins nativos compilados y verificados estáticamente, pero sin probar en hardware según el autor. En Ampere la atención de largo contexto es más lenta por FP8 en software.
- Driver NVIDIA con soporte de CUDA 13. No se requiere toolkit CUDA ni DLLs externas.
- Cabe en GPU de consumo de 16 GB (RTX 5070 Ti documentada); no hay datos para tarjetas de 8 o 12 GB.
- Despliegue: `ember-serve.exe` con `ember.bat` en Windows, servidor OpenAI-compatible en el puerto 19124. Alternativa: los pesos `Ember-2-Mini.gguf` funcionan en `llama.cpp`.
- Ajustes de memoria: `--prefill-width 512` hasta 64K de contexto y `256` a 128K; `EMBER_DRAFT_HOST=1` mueve el drafter a RAM de host.
- Throughput y latencia: ver tabla de benchmarks. No hay datos de concurrencia multi-stream.

## Comparativa con modelos similares

| Criterio | Ember Engine (`Inkling-2-Mini`) | `llama.cpp` con el mismo GGUF | Motores CUDA propietarios (vLLM, TGI) |
|---|---|---|---|
| Tipo | Servidor de inferencia CUDA para Windows | Runtime GGUF multiplataforma | Servidores de inferencia para GPU |
| Contexto en 16 GB | 128K estático, 0 spill | offload parcial | no disponible |
| Decodificación medida | 197 tok/s (código), 113 tok/s (creativo) | 68 tok/s | no disponible |
| Visión | 0,31 s, 0 MiB VRAM permanente | 3,57 s en CPU (BF16) | no disponible |
| Plataforma | Windows, NVIDIA `sm_86`/`sm_89`/`sm_120a` | Windows, Linux, macOS | Linux principalmente |
| Licencia | other | según el modelo | según el proyecto |

La comparación con modelos de lenguaje de tamaño similar no está disponible: la información proporcionada no incluye datos de calidad ni de arquitectura del modelo base que permitan emparejarlo con alternativas concretas.

## Limitaciones y advertencias

- El repositorio es un motor de inferencia, no un modelo: los pesos principales se descargan de `Kryzern/Ember-2-Mini-GGUF` y el drafter es obligatorio para prompts largos según `KNOWN_ISSUES.md`.
- Solo Windows y solo NVIDIA; no hay soporte documentado para Linux, macOS ni GPU AMD o Intel.
- Las GPUs Ada y Ampere tienen cubins compilados pero no probados en hardware; el rendimiento real en esas generaciones es incierto y en Ampere el contexto largo es más lento.
- Licencia `other` sin términos detallados en la información disponible: es imprescindible revisar las condiciones antes de un uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- No hay benchmarks de calidad del modelo (razonamiento, matemáticas, código) ni evaluación de sesgos o tasa de alucinación.
- El rendimiento declarado procede del propio autor y de una única configuración de hardware; no hay verificación independiente.
- El contexto de 128K exige `--prefill-width 256` y 16 GB de VRAM; configuraciones menores pueden requerir reducir el contexto.
- El flag `--thinking-budget` trunca el razonamiento, lo que puede degradar la calidad de la respuesta en tareas complejas.
- Fecha de creación del repositorio: 2026-12-02; con 173 descargas y 0 likes, la base de usuarios es muy reducida y el soporte comunitario es limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kryzern/ember-engine
- Pesos del modelo principal: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Código fuente y releases: https://github.com/Kryzern/ember-engine
- Notas de problemas conocidos: `KNOWN_ISSUES.md` en el repositorio de GitHub
