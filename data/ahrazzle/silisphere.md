# ahrazzle/SiliSphere

## Resumen

SiliSphere (identificador `ahrazzle/SiliSphere`) es un modelo de lenguaje a nivel de byte de tamano muy reducido, desarrollado por ahrazzle bajo la linea HoloSphere de Moissanite Labs / Foundation-0. Con 15.142.912 parametros efectivos (D=512, H=16, L=6, d_ff=800), su proposito no es la produccion ni el dialogo, sino servir como banco de pruebas reproducible para investigacion en geometria de vocabulario sobre hiperesfera, cuantizacion en retículos y codigos correctores de errores sobre GPU NVIDIA Ampere (`sm_86`).

La idea central es sustituir la tabla de embeddings densa por un conjunto de 260 vectores unitarios ortogonales generados analiticamente (256 tokens de byte mas 4 tokens especiales), de modo que la cabeza de salida se sirve mediante factores `Monarch-3` en memoria compartida en lugar de una proyeccion `512x256` en HBM. Sobre esa base se anaden `A_16` (retículo 16-dimensional), rotacion `Block-H4` de Hadamard, correccion SECDED `Hamming(72, 64)` con rollback fail-closed y un watchdog de integridad `IRIS` basado en `Murmur3-fmix32`.

Es relevante ahora como referencia tecnica abierta (Apache 2.0) para quienes experimentan con cuantizacion de bajo bit coste y verificacion de integridad en inferencia, no como alternativa a modelos conversacionales. La propia model card advierte de que la mejora frente a HoloSphere-V4 15M es pequena (0,0062 bits por byte) y de que dos puertas preregistradas de la release no se cumplieron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de byte con vocabulario en hiperesfera (`SU(2) ≅ S^3`), cabeza `Monarch-3` en memoria compartida y adaptadores Cayley-Woodbury de rango 4 |
| Parametros totales | 15.142.912 efectivos (D=512, H=16, L=6, d_ff=800); metadatos del Hub: 1.556.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `A_16` (retículo `2 Z^16 + C_[16,11,4]`) sobre 54 capas lineales; 936.960 bloques; rotacion `Block-H4` Hadamard previa al redondeo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, 9.020.624 B / 8,60 MiB) y `.slhs` (9.942.656 B / 9,48 MiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 6 capas con dimension de modelo 512, 16 cabezas y dimension de feed-forward 800, entrenado desde cero para prediccion del siguiente byte. Su rasgo diferencial es la geometria del vocabulario: los 260 tokens (256 bytes mas BOS=256, EOS, PAD y UNK=259) se representan como vectores unitarios ortogonales generados analiticamente mediante `H_2 x (H_256 x bent4)`, con `max_offdiag_dot=0` y sin alias entre tokens especiales. Esto elimina la tabla de embeddings aprendida (`0 B` en HBM) y reduce la proyeccion de salida a factores FP16 `Monarch-3` (`16x32 -> 16x16 -> 16x16`) de 33.280 B transmitidos a 22.528 B de memoria compartida.

El entrenamiento se complementa con tres mecanismos de robustez numerica: cuantizacion `A_16` con rotacion `Block-H4` (elegida frente a `Sloane Had.16.3` sobre un split de calibracion separado, no sobre los datos de evaluacion), codificacion `Hamming(72, 64)` SECDED sobre cada palabra de 64 bits de peso con rollback fail-closed ante doble bit flip, y un watchdog `IRIS` que recalcula un hash `Murmur3-fmix32` (`sum, xor`) del arena de pesos en dispositivo y lo compara con el digest esperado. Los adaptadores Cayley-Woodbury aplican correcciones de rango 4 al estado recurrente desde una matriz `8x8` de 256 B. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en ingles, con calidad limitada a secuencias cortas por el tamano del modelo.
- Prediccion de siguiente byte con vocabulario ortogonal en hiperesfera y cabeza `Monarch-3` en memoria compartida.
- Cuantizacion de pesos en retículo `A_16` con rotacion Hadamard `Block-H4` y verificacion de sindromes (0 errores de sindrome reportados sobre 936.960 bloques).
- Correccion de errores SECDED `Hamming(72, 64)` con recuperacion fail-closed y watchdog de integridad `IRIS` en dispositivo.
- Ejecucion en GPU NVIDIA `sm_86` (Ampere) y ruta de referencia en CPU incluida.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Reproduccion de experimentos de cuantizacion en retículos: el modelo permite validar de extremo a extremo la tuberia `A_16` + `Block-H4` sobre 54 capas lineales y 936.960 bloques, con verificacion de sindromes, en una unica GPU consumer.
- Investigacion en geometria de vocabulario: sirve para estudiar si un vocabulario de vectores ortogonales generados analiticamente iguala o supera a una tabla de embeddings densa en modelos de ~15M de parametros.
- Pruebas de tolerancia a fallos en inferencia: los mecanismos SECDED e `IRIS` permiten inyectar bit flips y medir la tasa de deteccion, el rollback y el coste de verificacion en condiciones controladas.
- Validacion de kernels CUDA y verificadores: el repositorio incluye kernels CUDA, referencia en PyTorch y verificadores CPU/SASS, por lo que el modelo actua como caso de prueba para validar implementaciones de bajo nivel.
- Benchmarking de rendimiento en `sm_86`: con 3.678,63 tok/s a B=1 y 14.418,36 tok/s a B=16 medidos en una RTX 3080 Laptop de 8 GiB, es util para medir escalado por lotes y overhead de adaptadores.
- Docencia y formacion en sistemas: su tamano (8,60 MiB en `safetensors`) y su ruta CPU permiten ejecutarlo en portatiles para explicar cuantizacion, codigos correctores y verificacion de integridad de pesos.

## Benchmarks y rendimiento

| Metrica | HoloSphere-V5 (este modelo) | HoloSphere-V4 15M |
|---|---|---|
| Bits por byte (BPB) | 2,7350 | 2,7412 |
| Perplejidad (PPL) | 6,658 | 6,686 |
| Diferencia | -0,0062 BPB | linea base |
| Throughput B=1 | 3.678,63 tok/s | no disponible |
| Throughput B=16 | 14.418,36 tok/s | no disponible |
| Escalado batch-16 | 3,919x (objetivo >= 4,0x, no cumplido) | no disponible |
| Overhead adaptador Woodbury | 3,245% (objetivo <= 3,0%, no cumplido) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; los pesos ocupan 8,60 MiB en `safetensors` y 9,48 MiB en `.slhs`, por lo que el modelo cabe holgadamente en cualquier GPU con varios GiB libres.
- GPU recomendadas: NVIDIA Ampere `sm_86` (los numeros publicados se midieron en una RTX 3080 Laptop con 8 GiB). No se documentan otras arquitecturas GPU.
- Cabe en GPU consumer: si, en RTX 3080 y previsiblemente en el resto de la familia Ampere; existe ademas una ruta de referencia en CPU incluida en el repositorio.
- Opciones de despliegue: PyTorch + safetensors con los kernels CUDA del repositorio `Moissanite-Labs/holosphere`; ruta CPU de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3.678,63 tok/s a B=1 y 14.418,36 tok/s a B=16 en RTX 3080 Laptop; el escalado a B=16 fue de 3,919x, por debajo del objetivo de 4,0x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliSphere / HoloSphere-V5 15M | 15,14M efectivos | no disponible | 2,7350 BPB / 6,658 PPL (split propio) | Apache 2.0 | Hugging Face |
| HoloSphere-V4 15M | 15M (linea base) | no disponible | 2,7412 BPB / 6,686 PPL (mismo split) | no disponible | Hugging Face (coleccion del autor) |
| Holosphere-v5-A16-BlockH4-SECDED-mlabs | 15,14M efectivos | no disponible | mismas cifras de la release V5 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no es apto para produccion ni para conversacion: a este tamano genera secuencias de bytes cortas y de calidad limitada.
- La mejora sobre HoloSphere-V4 15M es marginal: 0,0062 bits por byte.
- Dos puertas preregistradas de la release no se cumplieron: el escalado a batch 16 alcanzo 3,919x frente al objetivo >= 4,0x, y el overhead del adaptador Woodbury fue del 3,245% frente al objetivo <= 3,0%.
- Soporte unicamente en ingles; no hay datos sobre sesgos, tasa de alucinacion ni comportamiento fuera de dominio.
- Dependencia de hardware especifica: los numeros publicados y los kernels estan orientados a `sm_86`; no se documenta soporte para otras arquitecturas GPU.
- La licencia Apache 2.0 permite uso comercial, pero la propia naturaleza experimental del modelo desaconseja su despliegue en entornos productivos.
- Existe una discrepancia entre los parametros declarados en la model card (15.142.912 efectivos) y los metadatos del Hub (1.556.992), que conviene verificar antes de cualquier analisis de tamano.
- No se documentan datos de entrenamiento (tokens, composicion, alineacion), lo que impide auditar su procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliSphere
- Repositorio GitHub: https://github.com/Moissanite-Labs/holosphere
- Licencia (GitHub): https://github.com/Moissanite-Labs/holosphere/blob/main/LICENSE
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Variante relacionada: https://huggingface.co/ahrazzle/Holosphere-v5-A16-BlockH4-SECDED-mlabs
- Licencia (Hugging Face): https://huggingface.co/ahrazzle/Holosphere-v5-A16-BlockH4-SECDED-mlabs/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
