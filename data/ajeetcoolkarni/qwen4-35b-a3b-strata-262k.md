# ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K

## Resumen

Qwen4-35B-A3B-Strata-262K es una release de inferencia derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ajeetcoolkarni. No se trata de un checkpoint entrenado desde cero ni de un conjunto GGUF estandar: es un empaquetado GGUF personalizado con bancos de expertos residuales y dos motores de inferencia binarios (strata-lo14 y strata-hi20b) compilados especificamente para esta release. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 32.212.254.720 parametros totales en pesos y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha radica en que ilustra un patron creciente de releases comunitarias que no son modelos nuevos sino recetas de cuantizacion y despliegue optimizadas para hardware concreto. La release ofrece dos perfiles (LOW y HIGH) con distintos niveles de cuantizacion del trunk y del banco residual, pensados para ejecutarse en GPUs NVIDIA de compute capability 8.0 o superior (Ampere, RTX 30/40/50) con CUDA 13 y Linux x86_64. El repositorio ocupa 53,3 GB y requiere entre 36 y 38 GiB libres en disco segun el perfil.

Es importante senalar que la model card describe un runtime propietario con un endpoint de chat loopback autenticado por bearer token, no un despliegue estandar via llama.cpp, vLLM u Ollama. La licencia es "other" y no se detallan los idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 32.212.254.720 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (con 92.000 posiciones reservadas para finalizacion: 80.000 de razonamiento y 12.000 de respuesta) |
| Tipos de cuantizacion | Perfil LOW: trunk contiguo V3 + banco residual IQ2_XXS, KV q4_0. Perfil HIGH: expertos GSQ, trunk Q8_0 + banco residual Q2_K, KV q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (empaquetado personalizado con banco residual y shard PLE alojado externamente) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 32.212.254.720 parametros totales en pesos. Esta release no entrena pesos nuevos: redistribuye el checkpoint base en un formato GGUF propio denominado Strata, con un trunk contiguo y un banco de expertos residual separado que debe cargarse junto al motor correspondiente. El perfil LOW usa cuantizacion IQ2_XXS para el banco residual y KV cache q4_0; el perfil HIGH usa expertos GSQ con trunk Q8_0, banco residual Q2_K y KV cache q8_0.

La innovacion tecnica destacable es el empaquetado multi-arch fatbin de los dos motores binarios (strata-lo14 y strata-hi20b), que embebe 97 cubins y 24 modulos PTX por binario para cubrir sm_80 (Ampere/A100), sm_86 (RTX 30), sm_89 (RTX 40) y sm_120 (RTX 50, mas PTX compute_120 forward-compatible). El runtime EP03 sirve una sola peticion a la vez (n=1) con razonamiento retenido de alto esfuerzo, como endpoint de chat completion no streaming, solo en loopback y autenticado por bearer token. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de alto esfuerzo, con hasta 80.000 posiciones reservadas para razonamiento dentro de la ventana de 262.144 tokens.
- Modo de razonamiento retenido con etiquetas think, segun la descripcion del runtime EP03.
- Razonamiento multi-paso y cadenas de pensamiento largas, favorecidas por la reserva de 80.000 posiciones de razonamiento.
- Capacidades multilingues: no disponibles en los metadatos del Hub.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Endpoint de chat completion local, no streaming, con autenticacion bearer y restriccion a loopback.

## Casos de uso

- Razonamiento de contexto largo en local: la ventana de 262.144 tokens permite procesar documentos extensos, bases de codigo completas o transcripciones largas en una sola pasada, con la reserva de 92.000 posiciones de finalizacion garantizando espacio para cadenas de razonamiento extensas.
- Analisis de codigo en repositorios grandes: con 262.144 tokens de contexto se pueden cargar varios modulos o un monorepo pequeno y pedir refactorizaciones o auditorias de seguridad sin trocear el contexto.
- Asistente de investigacion con razonamiento profundo: el perfil HIGH con trunk Q8_0 y KV q8_0 prioriza fidelidad numerica para tareas de matematicas o analisis tecnico donde la cuantizacion agresiva degrada resultados.
- Despliegue en estacion de trabajo con RTX 40/50: los motores fatbin cubren sm_89 y sm_120, permitiendo ejecutar el modelo en una GPU consumer de gama alta con 36-38 GiB de disco y memoria del sistema en la banda simulada de 15-18 GiB Z2.
- Prototipado de agentes con razonamiento multi-paso: el runtime EP03 con razonamiento retenido de alto esfuerzo y n=1 es adecuado para entornos de un solo usuario donde la latencia no es critica y se prioriza la profundidad de razonamiento.
- Evaluacion comparativa de cuantizaciones: los perfiles LOW y HIGH sobre el mismo modelo base permiten medir el impacto de IQ2_XXS frente a Q8_0/Q2_K en tareas de razonamiento, util para decidir el compromiso calidad-memoria en produccion.
- Inferencia aislada en red local: el endpoint loopback con bearer token y sin streaming encaja en entornos de confidencialidad donde no se permite salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica bandas de memoria del sistema simuladas de 15 GiB Z2 (perfil LOW) y 18 GiB Z2 (perfil HIGH), lo que sugiere que parte de los expertos residuales se descargan a memoria del host.
- GPU recomendadas: NVIDIA con compute capability 8.0 o superior. Los binarios fatbin incluyen imagenes para Ampere/A100 (sm_80), RTX 30 (sm_86), RTX 40 (sm_89) y RTX 50 (sm_120, mas PTX compute_120).
- Cabe en GPU consumer: si, en RTX 30/40/50 de gama alta; la model card cita pruebas en una RTX 5070 Ti.
- Opciones de despliegue: runtime propietario EP03 con motores strata-lo14 y strata-hi20b, lanzador ep03.py que descarga binarios precompilados, crea un venv privado e instala tres wheels con hash bloqueado. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: Linux x86_64 con glibc >= 2.38 y GLIBCXX_3.4.32 (probado en Ubuntu 24.04), CPython 3.10-3.13 con venv, driver NVIDIA compatible (probado en 595.112.07) y librerias CUDA 13 (libcudart.so.13, libcublas.so.13).
- Disco: al menos 36 GiB libres para LOW y 38 GiB para HIGH en el sistema de ficheros del directorio home.
- Latencia y throughput: no disponibles; el runtime sirve n=1 sin streaming, por lo que no esta optimizado para throughput concurrente.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-262K | 32.212.254.720 | 262.144 | other | GGUF personalizado + runtime propietario | Hub de Hugging Face, 114 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de terceros de forma cuantitativa.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los terminos; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- No es un GGUF estandar ni un drop-in: requiere el motor Strata correspondiente, el banco residual y el shard PLE alojado externamente, y debe usarse todo junto.
- El runtime EP03 sirve una sola peticion a la vez (n=1), sin streaming y solo en loopback; no es apto para produccion con concurrencia.
- La model card advierte explicitamente que la validacion realizada no cubre una ejecucion completa de descarga en frio de los GGUF hasta inferencia, ni una prueba de generacion a ventana completa, ni constituye una afirmacion general de compatibilidad Linux/NVIDIA.
- La reserva de 92.000 posiciones de finalizacion forma parte del contexto, no se suma a el; con razonamiento de alto esfuerzo, el espacio efectivo para la respuesta puede reducirse.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- El repositorio ocupa 53,3 GB y requiere 36-38 GiB libres adicionales; el pre-flight de hardware falla con codigo 4 en hosts sin GPU compatible antes de descargar nada.
- Dependencia fuerte de versiones: glibc >= 2.38, CUDA 13 y driver NVIDIA concreto (probado en 595.112.07); versiones distintas pueden no funcionar.
- La release tiene 114 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision inmutable de la release: https://huggingface.co/ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K/tree/3fa9737352522f3268ef4ecf3c17e90b7ce1f2a6
- Lanzador ep03.py: https://huggingface.co/ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K/resolve/main/ep03.py
- Instrucciones del runtime: runtime/README.md dentro del repositorio del modelo
