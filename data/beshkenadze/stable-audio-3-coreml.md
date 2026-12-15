# beshkenadze/stable-audio-3-coreml

## Resumen

Stable Audio 3 Core ML es una conversión de formato del modelo de generación de audio a partir de texto Stable Audio 3 (en sus variantes Medium y Small-Music) de Stability AI, realizada por el usuario beshkenadze para ejecutarse en Apple Silicon mediante Core ML. No se ha realizado entrenamiento ni ajuste fino: se trata exclusivamente de una conversión de runtime que transforma los checkpoints MLX originales en 74 componentes compilados de Core ML, manteniendo las licencias originales.

El paquete combina los bloques transformer y decoder de Stable Audio 3 con el condicionamiento textual derivado de Google DeepMind T5Gemma (modelo `t5gemma-b-b-ul2`), redistribuido a través del release optimizado de Stability AI. La conversión divide el cómputo en bloques secuenciales: Medium aprovecha CPU y Apple Neural Engine de forma conjunta, mientras que Small-Music se ejecuta íntegramente en CPU. El repositorio ocupa 8,0 GB e incluye tokenizador, tablas de muestreo y manifiestos de integridad con checksums SHA-256.

Su relevancia radica en habilitar la inferencia local de un modelo de texto-a-audio de alta calidad en hardware Apple (macOS 15 o superior), sin depender de GPU dedicadas ni de servicios en la nube, aunque requiere un runner Core ML compatible con ejecución por bloques que no se distribuye como pipeline autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Stable Audio 3) con encoder de texto T5Gemma; conversión a Core ML en 74 componentes compilados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 en CPU; FP16 con escalado GEMM (x256) en los 12 bloques decoder SAME-L de Medium en v2; proyecciones densas elegibles para ANE en Medium |
| Idiomas soportados | no disponible (condicionamiento textual vía T5Gemma) |
| Licencia | Stable Audio Community License + Gemma Terms of Use (`stable-audio-community-and-gemma`) |
| Formato de pesos | Core ML compilado (`coreml/v1` y `coreml/v2`), manifiestos JSON con SHA-256 |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Audio 3 de Stability AI, un sistema de generación de audio texto-a-audio con arquitectura transformer híbrida. El condicionamiento textual proviene de T5Gemma (`google/t5gemma-b-b-ul2`), redistribuido en el release optimizado de Stability AI. Esta ficha describe una conversión de formato, no un modelo entrenado desde cero: no hubo entrenamiento, ajuste fino ni mejora de calidad de audio.

La conversión a Core ML divide el cómputo en bloques secuenciales: 12 bloques de texto compartidos, 24 bloques transformer Medium y 12 bloques decoder Medium, 20 bloques transformer Small-Music y 6 bloques decoder Small-Music, más arrays CPU, tokenizador y tablas de muestreo. En Medium, las proyecciones densas se mantienen elegibles para la Apple Neural Engine mientras el resto de la aritmética corre en FP32 sobre CPU; Small-Music usa solo CPU. La versión `coreml/v2` revisa únicamente los 12 bloques decoder SAME-L de Medium, escalando los pesos GEMM por 256 y almacenándolos en FP16 con desescalado inverso en FP32, sin reentrenamiento. La validación con 12 pistas Medium de 120 segundos y 8 pasos reportó una SNR mínima de 58,176 dB y una convergencia espectral STFT máxima de 0,088424 % frente al decoder v1, con umbrales declarados de 55 dB y 0,2 % respectivamente; la peor SNR en ventanas de 10 segundos fue de 55,857 dB.

## Capacidades

- Generación de audio a partir de texto (text-to-audio) en estéreo a 44,1 kHz, con pistas de hasta 120 segundos en la validación reportada.
- Condicionamiento textual mediante T5Gemma, con prompts descriptivos de estado de ánimo y energía (se citan seis moods de MoodCatalog y prompts calm/energetic en la validación).
- Ejecución local en Apple Silicon con reparto de cómputo entre CPU y Apple Neural Engine (Medium) o solo CPU (Small-Music).
- Dos variantes incluidas: Medium (mayor capacidad) y Small-Music (orientada a música, más ligera).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe explícito en la información disponible.

## Casos de uso

- Generación de música de fondo para vídeo y podcasts: el modelo produce pistas estéreo de 44,1 kHz a partir de prompts de mood y energía, adecuado para creadores que trabajan en macOS y necesitan generar bandas sonoras sin depender de servicios en la nube.
- Prototipado de diseño sonoro en apps nativas de macOS: al estar convertido a Core ML, puede integrarse en aplicaciones Swift que ejecuten inferencia local en Apple Silicon con la ANE para la variante Medium.
- Efectos y ambientes para videojuegos indie: la variante Small-Music, que corre solo en CPU, permite generar loops y ambientes en equipos sin GPU dedicada durante el desarrollo.
- Investigación en generación de audio: el repositorio incluye tokenizador, tablas de muestreo y manifiestos con checksums, lo que facilita reproducir experimentos y comparar decoders v1 frente a v2 con métricas de SNR y convergencia espectral.
- Evaluación de conversiones Core ML: sirve como caso de estudio de partición de cómputo entre CPU y ANE y de cuantización FP16 con escalado GEMM en decoders de audio.
- Generación offline en entornos con requisitos de privacidad: al no requerir conexión ni servicios externos, encaja en flujos donde los prompts no deben salir del equipo del usuario.
- Benchmarking de hardware Apple: la validación reportada sobre M1 Max de 32 GiB y macOS 27.2 permite usar el paquete como prueba de rendimiento de inferencia por bloques en chips de la serie M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única validación reportada es interna de la conversión:

| Metrica | Valor v2 frente a v1 | Umbral declarado |
|---|---|---|
| SNR mínima pista completa | 58,176 dB | >= 55 dB |
| Convergencia espectral STFT máxima | 0,088424 % | <= 0,2 % |
| Peor SNR en ventana de 10 s (stride 1 s) | 55,857 dB | no disponible |
| Diferencia de loudness | <= 0,1 LU (criterio) | <= 0,1 LU |
| Diferencia de sample peak | <= 0,005 (criterio) | <= 0,005 |
| Incremento de fracción over-unity | <= 0,00001 (criterio) | <= 0,00001 |

Las 12 pistas emparejadas de 120 segundos y 8 pasos superaron todos los umbrales. Un control de duty 0,25 coincidió byte a byte con duty 1 en ambos decoders. Las pruebas se ejecutaron en Apple M1 Max, 32 GiB, macOS 27.2; no se obtuvo comparación de wall-time en host limpio ni cualificación en macOS 15 u otro hardware.

## Requisitos de hardware

- Repositorio de 8,0 GB; el espacio en disco necesario para los 74 componentes compilados más tokenizador y tablas de muestreo es del orden de esa cifra.
- VRAM/unified memory estimada: no disponible de forma explícita; la validación se realizó en un Apple M1 Max con 32 GiB de memoria unificada.
- Hardware recomendado: Apple Silicon (Apple M1 Max validado); macOS 15 o superior según la model card, aunque la validación v2 se hizo en macOS 27.2 y no se ha cualificado en macOS 15.
- No cabe en GPU consumer convencionales (NVIDIA/AMD): el formato es Core ML y está pensado para Apple Silicon.
- Opciones de despliegue: Core ML con un runner compatible que soporte ejecución por bloques y formato de manifiesto runtime 2; para Medium en v2 se requiere selección de `CPU_AND_NE` en el decoder. No se distribuye pipeline autónomo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se obtuvo comparación de wall-time en host limpio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Audio 3 Core ML (esta ficha) | no disponible | no disponible | Core ML (74 componentes) | Stable Audio Community + Gemma Terms | Hugging Face, requiere runner Core ML |
| stabilityai/stable-audio-3-optimized | no disponible | no disponible | MLX | Stable Audio Community | Hugging Face (origen de la conversión) |
| stabilityai/stable-audio-3-medium | no disponible | no disponible | no disponible | Stable Audio Community | Hugging Face |
| stabilityai/stable-audio-3-small-music | no disponible | no disponible | no disponible | Stable Audio Community | Hugging Face |

No se dispone de datos de parámetros ni de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un pipeline autónomo: requiere un runner Core ML compatible con ejecución por bloques; los runners solo v1 deben seguir usando v1 y no pueden cargar v2.
- La licencia no es Apache ni MIT: Stable Audio Community License exige registro con Stability AI para uso o distribución comercial, y por encima del límite de ingresos anuales agregado se necesita una licencia separada. Las restricciones de uso de Gemma (sección 3.2, incluida la Prohibited Use Policy) son condiciones exigibles.
- Riesgo de alucinación y calidad de audio: no se reclama mejora de calidad; la conversión no altera el modelo subyacente y la validación se limita a 12 pistas en un único hardware.
- Cualificación limitada: v2 solo se validó en Apple M1 Max con 32 GiB y macOS 27.2; no se ha cualificado en macOS 15, otro hardware ni caché en frío de usuario final.
- El decoder Medium v1 es CPU_ONLY; usar v2 requiere soporte de manifiesto runtime 2 y selección `CPU_AND_NE`.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- El paquete no incluye garantía de rendimiento ni de calidad a nivel de hardware; los resultados describen solo la configuración probada.
- Cualquier modificación binaria adicional exige un nuevo directorio versionado; las rutas `coreml/v1` existentes no cambian.

## Enlaces

- Hugging Face: https://huggingface.co/beshkenadze/stable-audio-3-coreml
- Aviso de licencia: https://huggingface.co/beshkenadze/stable-audio-3-coreml/blob/main/NOTICE.txt
- Modelo base optimizado: https://huggingface.co/stabilityai/stable-audio-3-optimized/tree/da6edc54ddba10bfd79a077102ded687f80e882b
- Model card Medium: https://huggingface.co/stabilityai/stable-audio-3-medium/blob/d4d3579395a8ac0df4ab13b5b1d7138ce7290f81/README.md
- Model card Small-Music: https://huggingface.co/stabilityai/stable-audio-3-small-music/blob/8bdfb53c6b0fbc62113cd571fd37373efe15fa14/README.md
- T5Gemma: https://huggingface.co/google/t5gemma-b-b-ul2
