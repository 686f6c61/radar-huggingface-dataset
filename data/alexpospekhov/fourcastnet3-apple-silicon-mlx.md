# alexpospekhov/FourCastNet3-Apple-Silicon-MLX

## Resumen

FourCastNet3-Apple-Silicon-MLX es una conversión a MLX del procesador latente de 10 bloques del modelo meteorológico nvidia/fourcastnet3, realizada por el usuario alexpospekhov. Se trata de un modelo de predicción meteorológica global basado en operadores neuronales esféricos (spherical neural operators) que opera sobre una rejilla atmosférica global de 360x720 con 641 canales latentes y 36 canales auxiliares. Su propósito es permitir la inferencia de FourCastNet 3 en hardware Apple Silicon sin depender de PyTorch.

La relevancia de esta conversión radica en que resuelve dos problemas prácticos: la carga de pesos complejos de armónicos esféricos sin `torch.load` o pickle, y un cuelgue indefinido de `torch.fft.rfft` de longitud 720 en MPS. El modelo contiene 710,87 millones de parámetros reales en BF16 (1,42 GB) y ejecuta un paso latente de 10 bloques en 3,26 s de mediana en una GPU M3 Max, 60,9 veces más rápido que 198,9 s en CPU FP32.

Es importante señalar que este repositorio distribuye únicamente los pesos del procesador latente de 10 bloques y un script de ejecución; la normalización ERA5 y los codificadores/decodificadores físicos permanecen en el proyecto upstream NVIDIA Earth-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spherical neural operator (spherical harmonic transform + Morlet DISCO blocks) |
| Parametros totales | 710,87 M (procesador latente de 10 bloques) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de rejilla atmosférica global 360x720, 641 canales latentes + 36 auxiliares) |
| Tipos de cuantizacion | BF16 (1,42 GB), FP32 (2,84 GB); FP16 no viable (NaN en bloque 9) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no es de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos complejos separados en tensores reales e imaginarios) |

## Arquitectura y entrenamiento

El modelo es un operador neuronal esférico para predicción meteorológica global. La conversión a MLX mantiene la arquitectura del procesador latente de 10 bloques de nvidia/fourcastnet3: 8 bloques locales Morlet DISCO (contraídos offline en una única convolución Metal 3x3) y 2 bloques globales de transformada de armónicos esféricos implementados con `mx.fft.rfft` nativo y proyecciones por cuadratura de Gauss-Legendre en memoria unificada. Los pesos complejos de armónicos esféricos se exportaron como tensores float reales e imaginarios explícitos para evitar `torch.load` y la deserialización con pickle.

La contracción offline de los 8 bloques DISCO elimina una expansión intermedia de activaciones FP32 de 6,32 GB por bloque, manteniendo una SNR de 116,10 dB por bloque individual. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esta conversión no incluye datos de entrenamiento propios: hereda los pesos originales de NVIDIA. La innovación técnica destacable es la resolución del cuelgue de `torch.fft.rfft` de longitud 720 en MPS mediante FFT nativa de MLX.

## Capacidades

- Predicción meteorológica global autorregresiva a 0,25 grados de resolución sobre rejilla 360x720.
- Ejecución de pasos latentes de 10 bloques con 641 canales latentes y 36 canales auxiliares.
- Inferencia on-device en Apple Silicon mediante MLX, sin PyTorch.
- Soporte de precisión BF16 y FP32; FP16 no es viable por desbordamiento en el bloque 9.
- Capacidad de validación autorregresiva de 48 horas (8 pasos de 6 h) con correlación de Pearson global frente a NOAA GFS.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes ni capacidades multilingües.
- No incluye codificadores/decodificadores físicos ni normalización ERA5 (permanecen en NVIDIA Earth-2).

## Casos de uso

- Predicción meteorológica local en estaciones de trabajo Apple Silicon: el modelo permite ejecutar un paso latente de 10 bloques en 3,26 s en una M3 Max, lo que hace viable la experimentación con pronósticos globales sin GPU NVIDIA ni acceso a la nube.
- Validación de pronósticos a 48 horas: con 8 pasos de 6 h y correlaciones de 0,9961 en Z500, 0,9892 en T2m y 0,9512 en MSLP frente a NOAA GFS, es adecuado para evaluar la calidad de la predicción en un entorno de desarrollo.
- Investigación en operadores neuronales esféricos: la separación de pesos complejos en tensores reales e imaginarios y la contracción de bloques DISCO facilitan el estudio y la modificación de la arquitectura en MLX.
- Prototipado de pipelines de Earth-2 en macOS: al evitar PyTorch y el cuelgue de `rfft` en MPS, el modelo sirve como base para integrar el procesador latente en herramientas de análisis meteorológico locales.
- Seguimiento de fenómenos extremos: el modelo rastrea el huracán Milton hasta su llegada a Florida con un error de 103 km, lo que lo hace útil para experimentos de seguimiento de ciclones en investigación.
- Benchmarking de hardware Apple: los datos medidos (3,26 s BF16, 8,08 s FP32, 11,24 GB y 15,89 GB de memoria Metal pico) permiten usar el modelo como carga de referencia para evaluar el rendimiento de GPU Apple Silicon.
- Desarrollo de kernels Metal personalizados: el repositorio incluye un kernel CSR DISCO evaluado por tiras para Metal, útil como caso de estudio de optimización de operadores esféricos.

## Benchmarks y rendimiento

| Variante | Tamano (GB) | Paso en reposo (s) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| MLX BF16 | 1,42 | 3,26 | 0,999788 | 33,49 |
| MLX FP32 | 2,84 | 8,08 (N=1) | 1,000000 | 102,60 |
| MLX FP16 | 1,42 | N/A (NaN) | NaN | NaN |

Datos adicionales medidos en M3 Max 40-core con 48 GB de memoria unificada, macOS 27.3 RC y MLX 0.32.5:

- MLX BF16: tres ejecuciones cronometradas de 3,25 s, 3,26 s y 3,28 s tras un warmup de 3,59 s; 60,9 veces más rápido que 198,9 s en CPU FP32; 11,24 GB de memoria Metal pico.
- Desglose del paso mediano de 3.263,8 ms: 518,5 ms en los 2 bloques SHT globales y 2.745,1 ms en los 8 bloques DISCO plegados.
- MLX FP32: warmup N=1 de 8,08 s, 24,6 veces más rápido que CPU, 15,89 GB de memoria Metal pico.
- Validación autorregresiva de 48 h (8 pasos de 6 h, 2024-10-08 00Z a 2024-10-10 00Z): 13,50 s en el paso 1, 24,75 s/paso de media, menos de 6 GB de memoria pico; coseno Step-1 BF16 vs FP32 de 0,999957 sobre 74,75 M valores; correlación de Pearson global de 0,9961 (Z500), 0,9892 (T2m) y 0,9512 (MSLP) frente a NOAA GFS; seguimiento del huracán Milton hasta Florida con error de 103 km.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,24 GB pico en BF16 y 15,89 GB pico en FP32 para el paso latente de 10 bloques en M3 Max.
- GPU recomendadas: Apple M3 Max 40-core con 48 GB de memoria unificada (configuración medida). No se han publicado mediciones para otras GPU Apple ni para GPU NVIDIA en esta conversión.
- Cabe en GPU consumer: sí, en Apple Silicon con memoria unificada suficiente (al menos 16 GB para BF16 según el pico de 11,24 GB); no se dispone de datos para RTX 4090 u otras GPU consumer NVIDIA en esta conversión MLX.
- Opciones de despliegue: MLX (librería nativa), con script `run_fourcastnet3_mlx.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 3,26 s por paso latente de 10 bloques en BF16 (mediana), 8,08 s en FP32; 24,75 s/paso de media en validación autorregresiva de 48 h con kernel Metal CSR DISCO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/rejilla | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FourCastNet3-Apple-Silicon-MLX | 710,87 M (procesador latente) | Rejilla 360x720, 641 canales latentes | 3,26 s/paso BF16 en M3 Max; 0,9961 Z500 vs GFS | Apache 2.0 | Hugging Face (MLX, safetensors) |
| nvidia/fourcastnet3 (base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face (upstream NVIDIA Earth-2) |
| Otros modelos meteorologicos ML | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos meteorologicos comparables en la informacion proporcionada. La comparación directa más relevante es con el modelo base nvidia/fourcastnet3, del que esta conversión hereda los pesos del procesador latente de 10 bloques.

## Limitaciones y advertencias

- FP16 desborda a NaN en el bloque 9 porque las activaciones intermedias alcanzan 503.255 en FP32 (505.856 en BF16), 7,7 veces por encima del techo FP16 de 65.504. Usar BF16 (1,42 GB) o FP32 (2,84 GB).
- `torch.fft.rfft` de longitud 720 cuelga indefinidamente en PyTorch MPS en macOS 27.3 RC; la FFT nativa de MLX resuelve el cuelgue, pero la conversión depende de MLX.
- Solo se distribuyen los pesos del procesador latente de 10 bloques y el script de ejecución; la normalización ERA5 y los codificadores/decodificadores físicos permanecen en NVIDIA Earth-2, por lo que el modelo no es autónomo de extremo a extremo.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo.
- Los benchmarks se midieron en una única configuración (M3 Max 40-core, 48 GB, macOS 27.3 RC, MLX 0.32.5); el rendimiento en otros chips Apple no está documentado.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero la precisión del pronóstico depende de la validación frente a observaciones reales y de la correcta integración con los componentes upstream.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base nvidia/fourcastnet3 y de los componentes Earth-2 no incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/FourCastNet3-Apple-Silicon-MLX
- Modelo base: https://huggingface.co/nvidia/fourcastnet3
- Paper: https://huggingface.co/papers/2507.12144
- Repositorio GitHub: https://github.com/alexpospekhov/earth2-apple-silicon
- Colección NVIDIA Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- DOI: 10.57967/hf/12391
