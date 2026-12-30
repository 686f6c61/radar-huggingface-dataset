# dgjy/Nemotron-Cascade-8B-ZeroDRAM

## Resumen

Nemotron-Cascade-8B-ZeroDRAM es una version reempaquetada y comprimida del modelo nvidia/Nemotron-Cascade-8B, publicada por el usuario dgjy (autor de ZeroDRAM). Se trata de un modelo de lenguaje de 8.000 millones de parametros con capacidad de razonamiento y modo chat, pensado para ejecutarse en un ordenador sin tarjeta grafica con un limite de memoria de unos 5 GB. El fichero completo ocupa 4,3 GB frente a los 16,4 GB de los pesos originales.

El modelo resuelve el problema de ejecutar un LLM de 8B con calidad razonable en hardware consumer o en equipos sin GPU, mediante una recompresion con el compresor propio de ZeroDRAM (redondeo y reajuste de pesos) y un formato de archivo especifico (`.zdram`). Es relevante ahora por su enfoque agresivo de baja memoria (etiqueta "low-memory") y por su mecanismo de pensamiento opcional: responde al instante salvo que se solicite con `--think`.

Conviene tener presente que no son los pesos originales de NVIDIA y que el archivo solo funciona con ZeroDRAM 2.1 o superior, no con llama.cpp, Transformers ni otros programas. El equipo indica una perdida de calidad mayor que las cuantizaciones habituales: divergencia de 0,169 y 69,7 % en MMLU frente al 70,8 % del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 8B; tipo de transformer no especificado en la informacion) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion ZeroDRAM (redondeo y reajuste de pesos, formato `.zdram`); no se detalla el esquema numerico |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.zdram` (formato propio de ZeroDRAM; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se indica si es un transformer denso, MoE o hibrido, ni se documenta la composicion del dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que si se conoce es el proceso de post-procesado: los pesos originales de nvidia/Nemotron-Cascade-8B (16,4 GB) fueron "redondeados y reajustados de nuevo" por el compresor de ZeroDRAM, generando un unico archivo de 4,3 GB. La model card aclara explicitamente que no son los pesos originales y que el archivo no es compatible con llama.cpp ni Transformers.

La innovacion principal es el formato y el runtime asociado: el modelo se ejecuta con el software ZeroDRAM, que admite un limite de memoria configurable (`--memory` en MB) y ajusta la velocidad segun ese limite sin cambiar la respuesta. Un token requiere la totalidad de los pesos del modelo, por lo que con menos de unos 5 GB la velocidad cae a la velocidad de lectura del disco. El modelo puede generar razonamiento antes de responder o responder de forma directa (modo `--think`).

## Capacidades

- Generacion de texto en ingles con modo chat y modo razonamiento opcional (`--think`).
- Resolucion de tareas de matematicas, codigo y ciencia (segun la descripcion del autor).
- Razonamiento en modo "pensar antes de responder" o respuesta inmediata.
- Servidor compatible con la interfaz de OpenAI mediante `serve nemotron-cascade-8b`.
- Ejecucion en CPU sin GPU y en Linux, macOS y Windows mediante la aplicacion ZeroDRAM.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- **Asistente local sin GPU**: un desarrollador puede ejecutar el modelo en un portatil o estacion sin tarjeta grafica con un limite de memoria de 5 GB mediante `zerodram chat nemotron-cascade-8b --memory 5000`, obteniendo un chat de 8B de calidad cercana al original.
- **Prototipado de servidores compatibles con OpenAI**: el comando `serve` expone una interfaz tipo OpenAI, lo que permite conectar herramientas y scripts existentes sin que dependan del backend real.
- **Analisis matematico y cientifico de uso personal**: el autor destaca capacidades en matematicas, codigo y ciencia; el modo `--think` aporta cadenas de razonamiento para problemas que requieren pasos intermedios.
- **Asistencia de programacion en entornos con poca memoria**: el modelo cabe en 4,3 GB de disco y ~5 GB de RAM, lo que lo hace viable en maquinas virtuales o contenedores con pocos recursos para explicar o generar codigo.
- **Experimentos de investigacion sobre compresion de pesos**: comparar el comportamiento del modelo recogido (divergencia 0,169) frente al original permite evaluar la perdida de calidad de la recompresion ZeroDRAM en tareas reales.
- **Educacion y uso offline**: para entornos sin acceso a API externa o con requisitos de privacidad, ejecutar el modelo localmente en CPU evita enviar datos a terceros y no requiere conectividad.

## Benchmarks y rendimiento

| Modelo | Tamano | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| Original (nvidia/Nemotron-Cascade-8B) | 16,4 GB | 0 | 70,8 % |
| Nemotron-Cascade-8B-ZeroDRAM (este) | 4,3 GB | 0,169 | 69,7 % |

Datos de velocidad reportados por el autor:
- 8 hilos de un Intel Xeon a 2,2 GHz: 7,8 tokens por segundo.
- NVIDIA A100 75 con `--gpu` (valor de throughput no disponible en la informacion; la frase está truncada en la búsqueda).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo está diseñado para ejecutarse en CPU; requiere en torno a 5 GB de memoria total para velocidad normal).
- Recompresion y lectura: el archivo pesa 4,3 GB; con un límite de memoria inferior a unos 5 GB la velocidad cae aproximadamente a la velocidad de lectura del disco.
- GPU recomendadas: se menciona una NVIDIA A100 75 con `--gpu` en la información de velocidad; no se detallan otras GPU concretas ni requisitos de VRAM.
- Cabe en consumidor: sí, con el runtime ZeroDRAM en CPU con unos 5 GB de RAM; no se especifican tarjetas consumer concretas.
- Opciones de despliegue: ZeroDRAM 2.1 o superior (chat, serve, aplicaciones gráficas para macOS, Windows y Linux). No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput estimados: 7,8 tokens/s en Xeon de 8 hilos a 2,2 GHz; throughput con A100 parcialmente documentado (dato incompleto).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Nemotron-Cascade-8B (original) | 8B | 16,4 GB | Pesos originales (uso con Transformers / runtimes estándar) | NVIDIA Open Model License | MMLU 70,8 %; requiere mucha más memoria |
| Nemotron-Cascade-8B-ZeroDRAM | 8B | 4,3 GB | `.zdram` (solo ZeroDRAM) | NVIDIA Open Model License | MMLU 69,7 %; divergencia 0,169; ejecución en CPU con ~5 GB |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | ~30B (A3B, MoE) | no disponible | `.zdram` | no disponible en la información | El autor lo recomienda si hay poca memoria, porque un token solo necesita parte de los pesos |

No hay más comparativas en la informacion disponible; llama.cpp y cuantizaciones GGUF se mencionan como referencia en la documentacion de ZeroDRAM, pero sin cifras detalladas en esta ficha.

## Limitaciones y advertencias

- **No son los pesos originales**: el modelo fue recompresado con pérdida; las respuestas difieren de las del modelo de NVIDIA (divergencia 0,169 sobre textos de evaluación).
- **Compatibilidad limitada**: el archivo `.zdram` solo funciona con ZeroDRAM 2.1 o superior; no es utilizable con llama.cpp, Ollama, Transformers, vLLM ni otros runtimes.
- **Idioma**: solo se declara soporte de ingles; el uso multilingüe no está garantizado.
- **Recursos**: cada token necesita todos los pesos; con menos de unos 5 GB de memoria la generación se ralentiza hasta la velocidad de disco.
- **Licencia**: NVIDIA Open Model License, licencia "other"; conviene revisar el texto completo antes de uso comercial. El uso está sujeto a las condiciones de NVIDIA, y este reempaquetado "no está hecho ni revisado por NVIDIA".
- **Sesgos y alucinación**: no hay documentación específica sobre sesgos en la información disponible; como todo LLM puede alucinar y su calidad depende de la recompresión aplicada.
- **Contexto e integridad del repositorio**: no se informa del tamaño de contexto; el archivo debe verificarse con el SHA-256 proporcionado (`bfaa733a052b7d1c0dc0dda1e8e8eaca5093fb9a849f369a478c37e29374548b`).

## Enlaces

- Hugging Face: https://huggingface.co/dgjy/Nemotron-Cascade-8B-ZeroDRAM
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Repositorio de ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor ZeroDRAM (large): https://github.com/zerodram/zerodram/tree/main/large
- Documentación de resultados: https://github.com/zerodram/zerodram/blob/main/docs/results.md#large-models
- Aplicación macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Aplicación Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM (referencia en ZeroDRAM): https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
