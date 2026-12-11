# IVAdev/ace-step-1.5-gguf

## Resumen

ACE-Step 1.5 es un modelo de generacion de musica a partir de texto desarrollado por ACE-Music (ACEStep). La version aqui descrita es una redistribucion en formato GGUF realizada por IVAdev, pensada para motores basados en GGML, en particular acestep.cpp. No se trata de un modelo unico, sino de un conjunto de componentes cuantizados que, combinados, forman un pipeline completo de sintesis musical: un transformador de difusion (DiT), un codificador de texto, un autoencoder de audio (VAE) y un modelo de lenguaje planificador opcional.

El componente principal es un transformador de difusion de aproximadamente 2B parametros (variante Turbo) o su version XL Turbo, que actua como generador de audio. El codificador de texto es Qwen3-Embedding-0.6B, y el planificador es un modelo de lenguaje de 1,7B derivado de Qwen3-1.7B que ademas puede escribir letras. El VAE opera en BF16 sin cuantizar. El conjunto suma unos 2.394.832.518 parametros en total y ocupa 13,9 GB en el repositorio.

La relevancia de esta publicacion es practica: permite ejecutar la generacion de musica de ACE-Step 1.5 en motores GGML, lo que facilita el despliegue en hardware mas modesto y en entornos de inferencia locales. La licencia es dual (MIT para los componentes ACE-Step y Apache-2.0 para el codificador de texto), lo que permite uso comercial con las condiciones de cada licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de difusion (DiT) para audio, con codificador de texto Qwen3-Embedding y VAE de audio; planificador LM opcional |
| Parametros totales | 2.394.832.518 (suma de componentes en el repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q4_K_M (4 bits k-quant mixto), BF16 (VAE sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | dual: MIT (componentes ACE-Step) y Apache-2.0 (codificador de texto Qwen3-Embedding) |
| Formato de pesos | GGUF / GGML |
| Tamano del repositorio | 13,9 GB |
| Modelo base | ACE-Music/Ace-Step1.5, ACE-Music/acestep-v15-xl-turbo |
| Pipeline | text-to-audio (text-to-music) |

Desglose de ficheros:

| Ruta | Componente | Cuantizacion | Tamano |
|---|---|---|---|
| `dit.turbo-2b.q8/acestep-v15-turbo-Q8_0.gguf` | DiT Turbo (~2B) | Q8_0 | 2,55 GB |
| `dit.xl-turbo.q4/acestep-v15-xl-turbo-Q4_K_M.gguf` | DiT XL Turbo | Q4_K_M | 2,99 GB |
| `dit.xl-turbo.q8/acestep-v15-xl-turbo-Q8_0.gguf` | DiT XL Turbo | Q8_0 | 5,31 GB |
| `text.qwen3-emb-0.6b.q8/Qwen3-Embedding-0.6B-Q8_0.gguf` | Codificador de texto | Q8_0 | 784 MB |
| `vae.ace-1.5.bf16/vae-BF16.gguf` | VAE de audio | BF16 | 337 MB |
| `lm.planner-1.7b.q8/acestep-5Hz-lm-1.7B-Q8_0.gguf` | Planificador LM 1,7B | Q8_0 | 1,98 GB |

## Arquitectura y entrenamiento

ACE-Step 1.5 combina un transformador de difusion para la generacion de audio con un codificador de texto basado en Qwen3-Embedding-0.6B y un autoencoder de audio (VAE) en BF16. El planificador es un modelo de lenguaje de 1,7B, derivado de Qwen3-1.7B y ajustado por ACE-Step, que opera a 5 Hz y puede ademas generar letras. La generacion sigue un esquema de difusion sobre representaciones latentes de audio producidas por el VAE, condicionadas por las incrustaciones del codificador de texto.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card de esta redistribucion remite a las model cards de origen para esos datos. La innovacion principal de esta publicacion es la conversion a GGUF con el conversor y cuantizador propios de acestep.cpp, en un commit fijado, con verificacion de tamano y SHA-256 de cada fichero de entrada. Se ofrecen variantes Turbo (2B) y XL Turbo, en Q8_0 y Q4_K_M, para adaptar el coste de memoria.

## Capacidades

- Generacion de musica a partir de descripciones textuales (text-to-music).
- Generacion de audio condicionada por texto mediante difusion latente.
- Planificacion opcional de la generacion mediante un modelo de lenguaje de 1,7B.
- Escritura de letras mediante el planificador LM.
- Codificacion de texto multilingue a traves de Qwen3-Embedding-0.6B.
- Ejecucion en motores GGML, en particular acestep.cpp.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Generacion de bandas sonoras para videojuegos indie: el DiT Turbo en Q8_0 (2,55 GB) permite generar fragmentos musicales a partir de prompts descriptivos en un equipo de gama media, integrándose en el pipeline de assets del juego.
- Prototipado musical en estudios pequenos: usar la variante XL Turbo en Q4_K_M (2,99 GB) para explorar ideas rapidamente antes de producir con herramientas DAW, gracias a su menor huella de memoria.
- Creacion de musica de fondo para podcasts y videos: el pipeline completo con el codificador de texto y el VAE genera audio a partir de descripciones, y el planificador opcional puede ayudar a estructurar la pieza.
- Generacion de letras y musica conjuntamente: el planificador LM de 1,7B puede escribir letras que luego se usan como condicionamiento para el DiT, cubriendo el flujo completo en una sola herramienta.
- Despliegue local en estaciones de trabajo sin GPU de datacenter: al estar en formato GGUF y usar motores GGML, el modelo puede ejecutarse en CPU o en GPU consumer, reduciendo la dependencia de infraestructura cloud.
- Experimentacion en investigacion de generacion musical: la disponibilidad de variantes cuantizadas y de un VAE en BF16 permite estudiar el efecto de la cuantizacion en la calidad del audio generado.
- Integracion en herramientas de creacion de contenido: el codificador de texto multilingue de Qwen3 permite aceptar prompts en varios idiomas, util para plataformas con usuarios internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pipeline minimo (DiT Turbo Q8_0 + codificador de texto Q8_0 + VAE BF16) suma aproximadamente 3,67 GB de pesos; con el planificador LM Q8_0 asciende a unos 5,65 GB. La variante XL Turbo en Q4_K_M con el resto de componentes ronda los 4,11 GB; en Q8_0, unos 6,43 GB. Estas cifras son el tamano de los pesos, no el pico de memoria en ejecucion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, el pipeline cabe en GPU consumer con 8 GB o mas de VRAM; no se dispone de datos de rendimiento para recomendar modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, segun el tamano de los pesos; las variantes Q4_K_M y Q8_0 del DiT permiten ajustar el consumo.
- Opciones de despliegue: acestep.cpp (motor previsto, en el commit `973517be024ff8b6bbd50e0adc9e308ab2ed71b3`); otros motores basados en GGML no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparacion se limita a las variantes internas del propio repositorio:

| Variante | Parametros del DiT | Cuantizacion | Tamano | Uso previsto |
|---|---|---|---|---|
| DiT Turbo | ~2B | Q8_0 | 2,55 GB | Menor huella, calidad alta |
| DiT XL Turbo | no disponible | Q4_K_M | 2,99 GB | Mayor modelo con cuantizacion agresiva |
| DiT XL Turbo | no disponible | Q8_0 | 5,31 GB | Mayor modelo con cuantizacion alta |

## Limitaciones y advertencias

- Es una redistribucion de pesos de terceros en otro formato; no se han reentrenado los modelos y los valores de los tensores cuantizados no coinciden con los originales.
- La licencia es dual: MIT para los componentes ACE-Step y Apache-2.0 para el codificador de texto Qwen3-Embedding. El uso comercial debe respetar ambas licencias; el codificador fue modificado (convertido a GGUF y cuantizado a Q8_0) respecto al original.
- El planificador LM deriva de Qwen3-1.7B (Apache-2.0) y su tokenizer embebido es el de Qwen3; conviene revisar las condiciones de atribucion.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- No se documentan limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- La calidad del audio generado puede degradarse con cuantizaciones agresivas (Q4_K_M) frente a Q8_0 o BF16; no hay mediciones publicadas.
- La reproducibilidad depende de fijar el commit y la ruta de descarga; los ficheros no se reemplazan en el mismo path.
- El motor previsto es acestep.cpp en un commit concreto; otros motores GGML pueden no cargar los ficheros correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IVAdev/ace-step-1.5-gguf
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Modelo base XL Turbo: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo
- Repositorio de codigo ACE-Step 1.5: https://github.com/ACE-Music/ACE-Step-1.5
- Motor acestep.cpp: https://github.com/ServeurpersoCom/acestep.cpp
- Commit de acestep.cpp usado: https://github.com/ServeurpersoCom/acestep.cpp/tree/973517be024ff8b6bbd50e0adc9e308ab2ed71b3
- Fork de ggml usado: https://github.com/ServeurpersoCom/ggml/tree/ef4555b7aede4467a5de803b103615e0a5f30dd8
- GGML: https://github.com/ggml-org/ggml
- Codificador de texto Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo base del planificador Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
