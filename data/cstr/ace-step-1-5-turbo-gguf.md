# cstr/ace-step-1.5-turbo-GGUF

## Resumen

ACE-Step 1.5 Turbo es un modelo de generacion de musica y audio desarrollado por el proyecto ACE-Step y empaquetado en formato GGUF por el usuario `cstr` para su uso con el runtime CrispASR. El paquete convierte la revision fijada `19671f406d603126926c1b7e2adc169acbcade22` del modelo original `ACE-Step/Ace-Step1.5` en tres ficheros GGUF separados: un VAE 1D estereo, un DiT de 24 capas con su codificador de condiciones y un codificador de texto Qwen3-Embedding-0.6B.

Con 2.393.872.518 parametros totales y un repositorio de 6,3 GB, el modelo esta pensado para sintetizar audio a 48 kHz (factor 1920x) a partir de condiciones de texto. Su relevancia actual reside en que permite ejecutar el pipeline completo de generacion musical en CPU y Metal mediante GGUF, sin depender de PyTorch, manteniendo una paridad numerica casi exacta frente a los pesos FP32 originales (coseno de similitud >= 0,99999 en todos los componentes). La licencia MIT de los pesos VAE y DiT facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE 1D estereo (AutoencoderOobleck) + DiT de 24 capas con codificador de condiciones + codificador de texto Qwen3-Embedding-0.6B de 28 capas |
| Parametros totales | 2.393.872.518 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (unico formato publicado en el repo) |
| Idiomas soportados | No disponibles (el condicionamiento con texto depende del codificador Qwen3-Embedding-0.6B) |
| Licencia | MIT (VAE y DiT); Apache-2.0 (codificador de texto Qwen3-Embedding-0.6B) |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de salida | 48 kHz, factor de compresion 1920x |
| Runtime objetivo | CrispASR |
| Tamano del repositorio | 6,3 GB |

## Arquitectura y entrenamiento

El paquete descompone el modelo en tres componentes independientes. El VAE (`acestep-v15-vae-f16.gguf`, 338 MB) es un AutoencoderOobleck 1D estereo que opera a 48 kHz con un factor de 1920x, encargado de convertir la representacion latente en forma de onda. El bloque principal (`acestep-v15-dit-f16.gguf`, 4,79 GB) es un Diffusion Transformer de 24 capas en variante Turbo que incluye el codificador de condiciones (`encoder.*`). El codificador de texto (`acestep-v15-text-f16.gguf`, 1,20 GB) es un Qwen3-Embedding-0.6B de 28 capas, con 310 tensores en pesos F16 y normalizaciones en F32.

La precision numerica de la conversion se documenta frente a PyTorch FP32: coseno de similitud de 0,99999956 en CPU y 0,99999935 en Metal para el VAE, y 0,99999139 en Metal para el DiT. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de musica y audio estereo a 48 kHz condicionada por texto.
- Codificacion de instrucciones en lenguaje natural mediante Qwen3-Embedding-0.6B.
- Generacion de audio latente con un Diffusion Transformer en variante Turbo (muestreo reducido).
- Ejecucion en CPU y Metal a traves de GGUF, con paridad numerica casi exacta frente a los pesos FP32.
- Modo `encoder.*` integrado dentro del fichero del DiT para el condicionamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- **Generacion musical local en escritorio**: el modelo puede ejecutarse en CPU o Metal para producir pistas estereo a 48 kHz sin GPU dedicada, integrable en aplicaciones de creacion musical de escritorio.
- **Prototipado rapido de bandas sonoras**: con 2,39 mil millones de parametros y un DiT Turbo de 24 capas, permite iterar condiciones de texto y obtener audio en segundos para validar ideas antes de pasar a un generador de mayor calidad.
- **Produccion musical asistida en aplicaciones offline**: el paquete GGUF se distribuye en un repositorio de 6,3 GB, adecuado para empaquetarlo en herramientas de escritorio o plugins locales sin acceso a la nube.
- **Investigacion en modelos de difusion de audio**: los tres ficheros GGUF separados (VAE, DiT con codificador, codificador de texto) permiten sustituir o analizar cada componente por separado en experimentos academicos.
- **Pipelines de generacion por lotes**: la ejecucion sin PyTorch mediante CrispASR reduce la sobrecarga de dependencias y habilita servidores de sintesis de audio en entornos con recursos limitados.
- **Generacion de audio para videojuegos**: la salida estereo a 48 kHz con factor de 1920x encaja en motores de juego que necesitan clips generativos en tiempo de carga.
- **Evaluacion de cuantizacion**: el repositorio publica unicamente F16, por lo que sirve como punto de partida para medir degradacion al cuantizar a 8 o 4 bits con herramientas GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta paridad numerica frente a los pesos PyTorch FP32:

| Componente | Precision | Coseno vs FP32 | Hardware |
|---|---|---|---|
| VAE `acestep-v15-vae-f16.gguf` | F16 | 0,99999956 | CPU |
| VAE `acestep-v15-vae-f16.gguf` | F16 | 0,99999935 | Metal |
| DiT `acestep-v15-dit-f16.gguf` | F16 | 0,99999139 | Metal |
| Text encoder `acestep-v15-text-f16.gguf` | F16 | 310 tensores, no reportado | No disponible |

## Requisitos de hardware

- VRAM estimada en F16: en torno a 6,3 GB para cargar los tres componentes completos; en torno a 4,8 GB para el DiT y su codificador, 1,2 GB para el codificador de texto y 0,34 GB para el VAE.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores; en el caso de ejecutar en Metal, los Apple Silicon con al menos 8 GB de memoria unificada.
- Cabe en GPU de consumo: si, en cualquier grafica con 8 GB o mas de VRAM en F16; no se han publicado cuantizaciones a 8 o 4 bits que reduzcan aun mas el requisito.
- Opciones de despliegue: CrispASR (runtime principal para el que se ha creado la conversion); se desconoce el soporte en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento que permitan una comparativa cuantitativa con otros modelos de generacion de musica. Se compara unicamente en aspectos estructurales y de disponibilidad con el modelo base del que deriva:

| Modelo | Parametros totales | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| cstr/ace-step-1.5-turbo-GGUF | 2.393.872.518 | No disponible | GGUF (F16) | MIT (VAE y DiT), Apache-2.0 (text encoder) | CrispASR |
| ACE-Step/Ace-Step1.5 (base original) | No disponible | No disponible | Pesos originales PyTorch | No disponible | PyTorch |

No se dispone de informacion sobre alternativas comparables (otros modelos de generacion musical con pesos GGUF) en la busqueda proporcionada.

## Limitaciones y advertencias

- No se documenta la longitud de contexto ni el idioma del condicionamiento de texto; la entrada se procesa mediante Qwen3-Embedding-0.6B pero no se especifican idiomas soportados.
- El repositorio solo publica F16: no hay cuantizaciones 8-bit, 4-bit ni Q4_K_M, por lo que un despliegue en GPU de menos de 8 GB de VRAM no esta soportado de forma oficial.
- Solo se asegura compatibilidad de ejecucion con CrispASR; el autor no menciona soporte para llama.cpp, Ollama ni vLLM.
- Riesgo de produccion de audio con artefactos o alucinaciones sonoras similares al modelo base, dado que no se han publicado evaluaciones subjetivas ni benchmark perceptual.
- La licencia MIT cubre los pesos VAE y DiT, pero el codificador de texto Qwen3-Embedding-0.6B se distribuye bajo Apache-2.0; cualquier uso comercial debe cumplir ambas licencias.
- La conversion fija la revision `19671f406d603126926c1b7e2adc169acbcade22` del modelo original; futuras actualizaciones de la base no se reflejaran automaticamente.
- El tamano de la salida estereo a 48 kHz con factor 1920x implica alto consumo de memoria y disco por pista generada.
- No se han publicado datos de latencia, throughput ni rendimiento comparado en GPU, lo que dificulta dimensionar un despliegue en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/ace-step-1.5-turbo-GGUF
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
