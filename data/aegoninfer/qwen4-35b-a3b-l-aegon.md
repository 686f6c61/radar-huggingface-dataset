# AegonInfer/Qwen4-35B-A3B-L-aegon

## Resumen

Qwen4-35B-A3B-L-aegon es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B de Qwen, empaquetado por AegonInfer en el formato propietario `.aegon` v1 para su uso con el motor de inferencia on-device Aegon, orientado a dispositivos Android con aceleración por NPU Hexagon y GPU Adreno vía Vulkan. Se trata de un archivo único de 18,47 GB (17,20 GiB) que corresponde al nivel de cuantización FITQ 2.0 denominado Tier L del modelo base BF16.

El modelo subyacente es un decoder MoE disperso de 40 capas con 256 expertos y top-8 de enrutamiento, con 35B de parámetros totales y 3B activos por token. La distribución Tier L prioriza fidelidad de pesos frente a huella de memoria, y el motor Aegon transmite los expertos desde almacenamiento flash para reducir la RAM residente durante la inferencia.

Es relevante porque demuestra un flujo de trabajo de cuantización y empaquetado específico para telefonía móvil con NPU, no basado en GGUF ni llama.cpp, con métricas publicadas de prefill, decode y RAM pico en un Galaxy S24 Ultra. El formato `.aegon` y la librería `aegon` implican dependencia del motor de AegonInfer para cargar el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder MoE disperso de 40 capas, 256 expertos, top-8 de enrutamiento (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | 4.096 tokens en los benchmarks publicados; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | FITQ 2.0, tier L (formato propietario `.aegon`); tier M disponible como variante hermano de 17,3 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy único de 18,47 GB); pesos upstream BF16 safetensors como origen del empaquetado |

## Arquitectura y entrenamiento

El archivo empaqueta los pesos oficiales BF16 safetensors del modelo Qwen4-35B-A3B. La arquitectura del base es un transformer decoder con mezcla de expertos dispersa de 40 capas, 256 expertos y activación top-8, lo que da 35B de parámetros totales y 3B activos por token. El empaquetado FITQ 2.0 aplica cuantización de pesos y reordena el almacenamiento para acceso sin copias desde flash, con el objetivo declarado de transmitir los expertos bajo demanda en Android.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, fases de RLHF o DPO, ni innovaciones de decodificación del modelo base en la información disponible. AegonInfer actúa únicamente como empaquetador del modelo upstream; no se documenta reentrenamiento ni ajuste adicional.

## Capacidades

- Generación de texto en el pipeline `text-generation`.
- Razonamiento y cómputo de tipo transformer MoE; el modelo base está etiquetado con la familia Qwen4, pero no se detallan capacidades específicas de código, matemáticas o visión en la información disponible.
- Inferencia on-device en Android con backend NPU Hexagon (v75) y GPU Adreno vía Vulkan, además de CPU.
- Streaming de expertos desde almacenamiento flash mediante el motor Aegon.
- Enrutamiento top-8 sobre 256 expertos, lo que permite activar solo 3B parámetros por token.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible.

## Casos de uso

- Asistentes locales en teléfono sin conexión: el archivo `.aegon` está diseñado para ejecutarse en Android sobre NPU Hexagon, con 5,51 GiB de RAM pico en un Galaxy S24 Ultra, lo que permite inferencia generativa completamente local sin depender de la nube.
- Generación de texto en dispositivos de gama alta con 12 GB de RAM: los benchmarks publicados en esa configuración con 4.096 tokens de contexto muestran 15,0 tok/s de decode en NPU, suficiente para respuestas interactivas.
- Automatización de tareas de texto en apps móviles: el pipeline `text-generation` permite integrar resúmenes, clasificación o redacción mediante el SDK de Aegon.
- Escenarios con requisitos de privacidad: al no requerir salida a red ni servicio externo, se adapta a procesamiento de datos sensibles en el propio dispositivo.
- Investigación sobre cuantización móvil: sirve como referencia reproducible para medir FITQ 2.0 frente a BF16 y frente a otros niveles (tier M) en hardware concreto.
- Comparación de backends NPU frente a GPU en un mismo paquete: los datos de Hexagon vs. Adreno Vulkan (15,0 vs. 5,8 tok/s de decode) permiten evaluar el coste de usar GPU Vulkan en lugar de NPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en Samsung Galaxy S24 Ultra con 12 GB de RAM y contexto de 4.096 tokens:

| Motor | Prefill (tok/s) | Decode (tok/s) | RAM pico (GiB) |
|---|---|---|---|
| Aegon NPU (Hexagon v75) | 12,8 | 15,0 | 5,51 |
| Aegon GPU (Adreno 750 Vulkan) | 6,4 | 5,8 | 6,79 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Archivo de 18,47 GB (17,20 GiB) almacenado en el dispositivo; se recomienda al menos 20 GB de almacenamiento libre para el fichero y espacio adicional para el runtime.
- RAM pico medida: 5,51 GiB en NPU Hexagon v75 y 6,79 GiB en GPU Adreno 750 Vulkan, con streaming de expertos desde flash.
- Perfil de referencia: Samsung Galaxy S24 Ultra con 12 GB de RAM y 4.096 tokens de contexto.
- Aceleradores soportados: Qualcomm Hexagon NPU, Adreno Vulkan y CPU.
- Opciones de despliegue: motor Aegon (librería `aegon`, SDK en aegoninfer.dev); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato `.aegon` propietario.
- Throughput estimado: 12,8 tok/s de prefill y 15,0 tok/s de decode en NPU; 6,4 y 5,8 tok/s respectivamente en GPU Vulkan.
- La variante tier M de 17,3 GB existe como alternativa para menor huella, aunque su rendimiento no está publicado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AegonInfer/Qwen4-35B-A3B-L-aegon | 35B totales / 3B activos | 4.096 en benchmarks | `.aegon` v1 (FITQ 2.0 tier L) | Apache 2.0 | Hugging Face, motor Aegon |
| AegonInfer/Qwen4-35B-A3B-M-aegon | 35B totales / 3B activos | no disponible | `.aegon` v1 (FITQ 2.0 tier M, 17,3 GB) | Apache 2.0 | Hugging Face, motor Aegon |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparados entre los tres ni con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Dependencia total del motor Aegon: el formato `.aegon` v1 no se carga en herramientas estándar de inferencia (llama.cpp, vLLM, TGI), lo que limita su portabilidad.
- Sesgos del modelo base y riesgo de alucinación: no documentados en la información disponible, pero aplicables al ser una cuantización del upstream sin ajuste publicado.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe concreta.
- Contexto verificado solo hasta 4.096 tokens en los benchmarks; el máximo real del base no está disponible.
- La cuantización FITQ 2.0 es propietaria y no se publican detalles del esquema ni degradación de calidad frente a BF16.
- La licencia Apache 2.0 procede del modelo base; habría que revisar los términos del motor Aegon (no incluidos en esta información) para el uso comercial del runtime.
- Métricas obtenidas en un único dispositivo; no hay datos de latencia en otras líneas de smartphones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-L-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante tier M: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-M-aegon
- Motor y SDK Aegon: https://aegoninfer.dev
- Repositorio GitHub: https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
