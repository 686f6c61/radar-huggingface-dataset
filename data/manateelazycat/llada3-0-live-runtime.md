# manateelazycat/LLaDA3.0-Live-Runtime

## Resumen
LLaDA3.0-Live-Runtime es un repositorio de artefactos de despliegue para el modelo inclusionAI/LLaDA3.0-Live, publicado por el usuario manateelazycat. No contiene pesos de un modelo nuevos, sino archivos de runtime nativo en C++20/CUDA (`pico-llada3-live`) y artefactos de plano de control empaquetados como archivos tar.gz, orientados a ejecutar el modelo base en dispositivos NVIDIA Jetson. El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0.

El problema que resuelve es el despliegue embebido de un modelo speech-to-speech en hardware Jetson (AGX Thor y AGX Orin), proporcionando archivos de contenedor mínimos construidos `FROM scratch` con compilación nativa para las arquitecturas `sm_110a` y `sm_87`. Es relevante porque facilita la ejecución local de LLaDA3.0-Live fuera de un entorno de servidor convencional, con artefactos específicos por versión de JetPack y CUDA.

No se dispone de información sobre la arquitectura interna, el número de parámetros, la longitud de contexto ni los idiomas del modelo base en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (runtime nativo C++20/CUDA para el modelo base inclusionAI/LLaDA3.0-Live) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene archivos tar.gz de runtime y plano de control, no pesos) |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura del modelo base. Los artefactos publicados son archivos de runtime nativo C++20/CUDA denominados `pico-llada3-live`, construidos como contenedores `FROM scratch`, junto con un binario de plano de control LPK verificado. Se distribuyen cuatro objetivos: `thor/llada3-live-thor-0.1.0.tar.gz` para NVIDIA Jetson AGX Thor (`sm_110a`, L4T 38.4/39.x, CUDA 13.2); `orin-jp6/llada3-live-orin-jp6-0.1.0.tar.gz` para Jetson AGX Orin 64 GB (`sm_87`, JetPack 6 L4T 36.x, CUDA 12.6); `orin-jp7/llada3-live-orin-jp7-0.1.0.tar.gz` para Jetson AGX Orin 64 GB (`sm_87`, JetPack 7 L4T 38.x/39.x, CUDA 13.2); y `control/llada3-live-lpk-amd64-control.tar.gz` como archivo del plano de control para amd64.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) para el modelo base.

## Capacidades
- Ejecución de un modelo speech-to-speech (según la etiqueta `speech-to-speech` del repositorio) en hardware Jetson.
- Despliegue mediante contenedores nativos mínimos `FROM scratch` con compilación CUDA específica para `sm_110a` y `sm_87`.
- Gestión mediante un plano de control LPK verificado para arquitectura amd64.
- Compatibilidad declarada con JetPack 6 (L4T 36.x, CUDA 12.6) y JetPack 7 (L4T 38.x/39.x, CUDA 13.2) en Jetson AGX Orin 64 GB.
- Compatibilidad con L4T 38.4/39.x y CUDA 13.2 en Jetson AGX Thor.
- Capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso
- Despliegue en borde de un asistente de voz speech-to-speech: el runtime permite ejecutar el modelo base en Jetson AGX Orin 64 GB o AGX Thor sin depender de un servidor externo, usando el archivo tar.gz correspondiente a la versión de JetPack instalada.
- Integración en un robot o dispositivo embebido con Jetson: los contenedores `FROM scratch` reducen la superficie del sistema y permiten arrancar el runtime nativo C++20/CUDA directamente sobre L4T.
- Plano de control en un host amd64: el binario `llada3-live-lpk-amd64-control` permite orquestar o gestionar instancias del runtime desplegadas en dispositivos Jetson.
- Actualización entre versiones de JetPack: la existencia de artefactos separados para JP6 (CUDA 12.6) y JP7 (CUDA 13.2) facilita migrar el despliegue sin recompilar el runtime.
- Prototipado de aplicaciones de voz en local: al estar bajo Apache 2.0, el runtime puede incorporarse en productos comerciales o internos sin restricciones copyleft.
- Validación de despliegue en AGX Thor: el artefacto específico para `sm_110a` permite probar el modelo base en la plataforma Thor con CUDA 13.2 y L4T 38.4/39.x.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: NVIDIA Jetson AGX Thor (`sm_110a`) y NVIDIA Jetson AGX Orin 64 GB (`sm_87`), según los objetivos del repositorio.
- Cabe en consumer GPU: no disponible; los destinos declarados son módulos Jetson, no GPUs de consumo.
- Opciones de despliegue: contenedores nativos `FROM scratch` con runtime `pico-llada3-live` en C++20/CUDA; plano de control LPK en amd64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base.

## Limitaciones y advertencias
- El repositorio contiene artefactos de runtime y plano de control, no pesos del modelo; para ejecutar el modelo es necesario obtener inclusionAI/LLaDA3.0-Live por separado.
- Los artefactos están restringidos a plataformas Jetson AGX Thor y AGX Orin 64 GB con versiones concretas de L4T y CUDA; no se declara soporte para otras GPUs.
- El plano de control está compilado para amd64; no se indica soporte para arm64 en ese componente.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del modelo base más allá de las del propio repositorio.
- El repositorio registra 0 descargas y 0 likes, y no se ha publicado información de benchmarks ni de validación en producción.

## Enlaces
- Hugging Face: https://huggingface.co/manateelazycat/LLaDA3.0-Live-Runtime
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
