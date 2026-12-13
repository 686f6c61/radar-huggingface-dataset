# alexpospekhov/FourCastNet3-Apple-Silicon-MLX

## Resumen

FourCastNet3-Apple-Silicon-MLX es una conversión del procesador latente de 10 bloques del modelo meteorológico NVIDIA FourCastNet 3 al framework MLX de Apple, realizada por el desarrollador independiente alexpospekhov. El modelo original, desarrollado por NVIDIA Earth-2, aplica un enfoque geométrico basado en operadores neuronales esféricos para la predicción probabilística del tiempo. Esta conversión concreta permite ejecutar el núcleo del modelo en hardware Apple Silicon sin dependencias de PyTorch, CUDA ni ficheros pickle, con 710,87 millones de parámetros reales sobre una rejilla atmosférica global de 360x720 (0,25 grados).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos científicos de gran escala en hardware de consumo. En una GPU M3 Max de 40 núcleos, la variante BF16 ejecuta un paso latente de 10 bloques en 3,26 segundos de mediana, lo que supone 60,9 veces más rápido que la ejecución en CPU FP32 (198,9 segundos). La validación autorregresiva completa de 48 horas alcanza una correlación de Pearson global de 0,9961 en Z500, 0,9892 en T2m y 0,9512 en MSLP frente a los datos reales de NOAA GFS, siguiendo el huracán Milton hasta su llegada a Florida con un error de 103 km.

Es importante subrayar que este repositorio no contiene el modelo completo de FourCastNet 3: incluye únicamente los pesos del procesador latente de 10 bloques, mientras que la normalización ERA5 y los codificadores/decodificadores físicos permanecen en el repositorio upstream de NVIDIA Earth-2. El modelo está publicado bajo licencia Apache 2.0 y solo soporta inglés en su documentación e interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal esferico (spherical neural operator) con procesador latente de 10 bloques; 2 bloques de transformada esferica armonica global (SHT) y 8 bloques DISCO Morlet contraidos en convoluciones Metal 3x3 |
| Parametros totales | 710,87 millones (procesador latente de 10 bloques) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de rejilla espacial, no de texto); rejilla global 360x720 con 641 canales latentes y 36 canales auxiliares |
| Tipos de cuantizacion | BF16 (1,42 GB), FP32 (2,84 GB); FP16 no es viable (desbordamiento a NaN en el bloque 9) |
| Idiomas soportados | Ingles (documentacion e interfaz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos espectrales complejos divididos en tensores reales e imaginarios); sin pickle |
| Tamano del repositorio | 4,3 GB |
| Modelo base | nvidia/fourcastnet3 |
| Libreria | MLX (Apple) |
| Hardware objetivo | Apple Silicon (GPU unificada, probado en M3 Max de 40 nucleos y 48 GB de memoria unificada) |

## Arquitectura y entrenamiento

El modelo original FourCastNet 3, descrito en el paper arXiv:2507.12144 (Bonev, Kurth, Mahesh y el equipo NVIDIA Earth-2, 2025), emplea un enfoque geometrico para la prediccion probabilistica del tiempo basado en operadores neuronales esfericos. La arquitectura combina bloques de transformada esferica armonica global con bloques DISCO (Morlet) que operan sobre una base local de 9 funciones. Esta conversion MLX mantiene los 10 bloques del procesador latente: 2 bloques SHT implementados con `mx.fft.rfft` nativo y proyecciones de cuadratura Gauss-Legendre en memoria unificada, y 8 bloques DISCO contraidos offline en una unica convolucion Metal 3x3 por bloque, lo que elimina una expansion intermedia de 6,32 GB en FP32 por bloque manteniendo una relacion senal-ruido (SNR) de 116,10 dB por bloque individual.

El proceso de portado incluyo tres cambios tecnicos principales: la exportacion de los pesos esfericos armonicos complejos del upstream como tensores reales e imaginarios explicitos para que MLX los cargue sin `torch.load` ni deserializacion pickle; la contraccion offline de los bloques DISCO; y la implementacion de las transformadas esfericas armonicas globales con FFT nativa de MLX, evitando un cuelgue indefinido de `torch.fft.rfft` de longitud 720 en PyTorch MPS sobre macOS 27.3 RC. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada; el modelo base es un modelo fisico entrenado con datos ERA5 segun la practica habitual de NVIDIA Earth-2, pero este dato no se detalla en la model card de la conversion.

## Capacidades

- Prediccion meteorologica global determinista y probabilistica a 0,25 grados de resolucion sobre rejilla 360x720.
- Ejecucion autorregresiva de pasos de 6 horas: la validacion documentada cubre 8 pasos (48 horas) desde 2024-10-08 00Z hasta 2024-10-10 00Z.
- Prediccion de variables atmosfericas como Z500 (geopotencial a 500 hPa), T2m (temperatura a 2 metros) y MSLP (presion a nivel del mar), con correlaciones de Pearson globales de 0,9961, 0,9892 y 0,9512 respectivamente frente a NOAA GFS.
- Seguimiento de fenomenos extremos: el caso documentado sigue el huracan Milton hasta su llegada a Florida con un error de 103 km.
- Inferencia en dispositivo (on-device) sin CUDA ni PyTorch, usando MLX sobre GPU Apple Silicon con memoria unificada.
- Ejecucion en precision BF16 y FP32; FP16 no es viable por desbordamiento numerico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en texto, vision, audio ni generacion de lenguaje natural: es un modelo numerico de prediccion atmosferica, no un modelo de lenguaje.

## Casos de uso

- Prediccion meteorologica operativa en estaciones de trabajo Apple: un investigador puede ejecutar ciclos autorregresivos de 48 horas en un MacBook o Mac Studio con M3 Max, obteniendo campos globales a 0,25 grados sin acceso a clústeres GPU NVIDIA. La ejecucion completa de 8 pasos consume menos de 6 GB de memoria pico.
- Validacion e investigacion academica: el modelo permite reproducir experimentos de prediccion probabilistica del tiempo en hardware de consumo, facilitando la docencia y la investigacion en grupos con recursos limitados.
- Analisis de fenomenos extremos: con la capacidad demostrada de seguir huracanes (caso Milton, error de 103 km), se puede usar para estudiar la trayectoria e intensidad de ciclones tropicales en escenarios de investigacion.
- Desarrollo y depuracion de pipelines MLX: el runner independiente y los benchmarks incluidos sirven como referencia para portar otros modelos cientificos de NVIDIA Earth-2 a Apple Silicon, con scripts de verificacion SHA256 y comparacion FP64.
- Prototipado rapido de productos meteorologicos: al ejecutarse en un portatil, permite iterar sobre visualizaciones, metricas y formatos de salida antes de desplegar en infraestructura mayor.
- Benchmarking de hardware Apple: el repositorio incluye mediciones sincronas reproducibles (3,25 s, 3,26 s, 3,28 s tras 3,59 s de warmup) utiles para evaluar el rendimiento de GPU Apple Silicon en cargas cientificas.
- Educacion en modelos fisicos y operadores esfericos: el codigo y los pesos en safetensors sin pickle facilitan el estudio de la arquitectura SHT + DISCO en un entorno Python puro sobre MLX.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de la conversion MLX en una GPU M3 Max de 40 nucleos con 48 GB de memoria unificada, macOS 27.3 RC y MLX 0.32.5, sobre un paso del procesador latente de 10 bloques en rejilla 360x720:

| Variante | Tamano (GB) | Paso en reposo (s) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| MLX BF16 | 1,42 | 3,26 | 0,999788 | 33,49 |
| MLX FP32 | 2,84 | 8,08 (N=1) | 1,000000 | 102,60 |
| MLX FP16 | 1,42 | No disponible (NaN) | NaN | NaN |

Desglose del paso BF16 (mediana de 3.263,8 ms): los 2 bloques SHT globales consumen 518,5 ms y los 8 bloques DISCO plegados 2.745,1 ms. Memoria Metal pico de 11,24 GB en BF16 y 15,89 GB en FP32. La validacion autorregresiva completa de 48 horas (8 pasos de 6 h) tarda 13,50 s en el paso 1 y una media de 24,75 s por paso, con menos de 6 GB de memoria pico, alcanzando 0,999957 de coseno BF16 frente a FP32 en el paso 1 sobre 74,75 millones de valores.

No se han publicado resultados de benchmarks comparativos con otros modelos meteorologicos (como GraphCast o Pangu-Weather) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,42 GB para pesos BF16 y 2,84 GB para FP32; memoria Metal pico medida de 11,24 GB (BF16) y 15,89 GB (FP32) durante un paso latente.
- GPU recomendadas: Apple Silicon con GPU unificada; probado en M3 Max de 40 nucleos con 48 GB. No se dispone de datos para M1, M2, M4 ni variantes Pro/Max/Ultra.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no aplica a GPU NVIDIA/AMD porque el modelo usa MLX y Metal, no CUDA.
- Opciones de despliegue: MLX con el runner incluido (`run_fourcastnet3_mlx.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 3,26 s de mediana por paso latente de 10 bloques en BF16; 8,08 s en FP32; validacion de 48 horas con media de 24,75 s por paso autorregresivo.
- Almacenamiento: repositorio de 4,3 GB; se recomienda verificar con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos meteorologicos en la informacion proporcionada. La siguiente tabla recoge solo los datos disponibles del modelo base y su conversion, sin cifras de rendimiento de terceros:

| Modelo | Parametros | Contexto/rejilla | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FourCastNet3-Apple-Silicon-MLX | 710,87 M (procesador latente) | Rejilla global 360x720, 0,25 grados | Apache 2.0 | Hugging Face, MLX | Conversion parcial: solo procesador latente |
| nvidia/fourcastnet3 | No disponible en la informacion | Rejilla global 360x720 | Apache 2.0 | Hugging Face, NVIDIA Earth-2 | Modelo base completo con normalizacion ERA5 y codificadores/decodificadores |
| GraphCast | No disponible en la informacion | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |
| Pangu-Weather | No disponible en la informacion | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio contiene solo los pesos del procesador latente de 10 bloques; la normalizacion ERA5 y los codificadores/decodificadores fisicos permanecen en el upstream de NVIDIA Earth-2, por lo que no es un modelo autonomo de extremo a extremo.
- FP16 desborda a NaN en el bloque 9: las activaciones intermedias alcanzan 503.255 en FP32 y 505.856 en BF16, 7,7 veces por encima del limite de 65.504 de FP16. Es obligatorio usar BF16 o FP32.
- PyTorch MPS se cuelga indefinidamente en `torch.fft.rfft` de longitud 720 en macOS 27.3 RC; la conversion resuelve el problema con FFT nativa de MLX, pero limita el uso de la ruta PyTorch MPS.
- Modelo especializado en prediccion meteorologica: no genera lenguaje natural, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de texto como MMLU o HumanEval.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento (ERA5); no se documentan limites de dominio especificos.
- Solo documentacion en ingles; no hay soporte multilingue declarado.
- El rendimiento medido corresponde exclusivamente a M3 Max de 40 nucleos; no hay garantias de latencia en otros chips Apple.
- Licencia Apache 2.0 permite uso comercial, pero la atribucion a NVIDIA Corporation y al autor de la conversion es obligatoria segun los terminos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/FourCastNet3-Apple-Silicon-MLX
- Modelo base NVIDIA: https://huggingface.co/nvidia/fourcastnet3
- Paper (arXiv:2507.12144): https://huggingface.co/papers/2507.12144
- Repositorio GitHub con codigo y scripts: https://github.com/alexpospekhov/earth2-apple-silicon
- Coleccion HF NVIDIA Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- DOI: 10.57967/hf/12391
