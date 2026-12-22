# martinaasa/kodukeel-pocket-estonian

## Resumen

Kodukeel Pocket Estonian + Sidon es un paquete de inferencia en navegador para sintesis de voz (text-to-speech) en estonio, orientado al aprendizaje del idioma. Lo publica el usuario martinaasa en Hugging Face y deriva del modelo base `cbentes/pocket-tts-estonian`, que a su vez se apoya en Kyutai Pocket TTS y en datos de habla estonia de TalTech. No es un modelo nuevo: es una conversion a ONNX y un pipeline de reproduccion, sin reentrenamiento de los pesos originales.

El paquete incluye dos grafos ONNX (modelo autorregresivo y decodificador) con almacenamiento de precision mixta, un vocabulario SentencePiece BPE estonio y 31 presets de voz. La etapa Sidon (limpiador y vocoder de 48 kHz) se mantiene separada para que los dispositivos que ya la tengan puedan reutilizarla. El peso total descomprimido ronda los 314 MB (271 MB comprimido con los 31 presets y ambos componentes Sidon).

Su relevancia radica en que permite sintesis de voz estonia de calidad razonable ejecutandose integramente en CPU o WebAssembly dentro del navegador, con huellas SHA-256 verificables y descarga compacta, lo que facilita su uso en aplicaciones educativas sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autorregresivo en dos etapas: modelo generador de frames (ONNX) + decodificador (ONNX), seguido de etapa Sidon (limpiador + vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de sintesis por frames, no de contexto textual) |
| Tipos de cuantizacion | Precision mixta: 24 matrices de atencion y feed-forward en int8 con una escala por cada 64 pesos; resto de pesos grandes en fp16; inferencia en fp32 |
| Idiomas soportados | Estonio (et) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (grafos sin empaquetar + versiones comprimidas con gzip y gzip de bytes pares/impares) |
| Frecuencia de salida | 24 kHz mono en el decodificador; 22,05 kHz intermedio hacia Sidon; 48 kHz mono final |
| Voces incluidas | 31 presets de voz |
| Tamano del repo | 0,4 GB |
| Libreria | pocket-tts |

## Arquitectura y entrenamiento

El modelo sigue un esquema autorregresivo por frames: en el primer paso se alimenta una condicion de hablante de forma `[1, frames, 1024]`, los IDs de token `[1, length] int64`, un vector `bos.bin` de forma `[1, 1, 32]` float32 y una cache vacia `[6, 2, 1, 0, 16, 64]`. Se muestrean 32 valores gaussianos con varianza 0,3 por frame y se realimenta la salida como `prev` junto con la cache actualizada, con secuencias de voz y texto vacias. El umbral de EOS es -4 a partir de los seis primeros pasos, reservando de 3 a 5 frames finales para el cierre. Los frames concatenados `[1, length, 32]` pasan al decodificador, que produce audio mono a 24 kHz.

La tokenizacion usa SentencePiece BPE estonio: normalizacion NFKC, insercion del limite de palabra inicial y seleccion del ID de vocabulario mas bajo para cada merge disponible. La cuantizacion es de precision mixta: las 24 matrices de atencion y feed-forward se almacenan en int8 con una escala por cada 64 pesos, mientras que el resto de pesos grandes conservan fp16; la inferencia se ejecuta en fp32. Kodukeel segmenta por puntuacion, ajusta contornos y aplica fundidos en las uniones antes de reescalar a 22,05 kHz para la etapa Sidon, que devuelve audio a 48 kHz.

No hubo reentrenamiento: los pesos provienen de `cbentes/pocket-tts-estonian` (revision `e8d2fd9cc01ae6e4e505269adcc1d9bdaecbea0f`), basado en Kyutai Pocket TTS y datos de habla estonia de TalTech. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz en estonio a partir de texto, con 31 presets de voz incluidos.
- Generacion autorregresiva por frames con muestreo gaussiano (varianza 0,3) y control de fin de secuencia mediante umbral EOS.
- Ejecucion en CPU o WebAssembly en el navegador, sin necesidad de GPU.
- Descarga compacta con verificacion de integridad mediante SHA-256 por componente.
- Etapa Sidon separada para limpieza y vocoder de salida a 48 kHz, reutilizable si el dispositivo ya la tiene.
- Segmentacion por puntuacion, ajuste de contornos y fundido de uniones en el worker de Pocket.
- No dispone de codificador de voz ni de grabaciones de hablante sin procesar en el paquete; las condiciones de hablante guardadas pueden reproducir voces identificables.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de texto a voz.

## Casos de uso

- Aplicaciones educativas de estonio en navegador: el modelo sintetiza frases y ejercicios de pronunciacion ejecutandose en WebAssembly, sin servidor, lo que permite distribuirlo como recurso estatico verificable por hash.
- Lectura en voz alta de textos con 31 voces distintas: los presets permiten asignar voces diferentes a personajes o roles en materiales didacticos, con la salvedad de que las edades y cualidades percibidas varian.
- Ejercicios de cantidades y numeros: el paquete advierte de que los homografos pueden requerir contexto gramatical, por lo que se recomienda usar ejemplos nativos etiquetados y revisar a oido nombres nuevos, numeros largos y abreviaturas.
- Integracion en un pipeline de audio de mayor calidad: la salida a 24 kHz se reescala a 22,05 kHz y pasa por el limpiador y vocoder Sidon para obtener 48 kHz mono, util en produccion de contenido.
- Descarga incremental en dispositivos con recursos limitados: la version comprimida (271 MB con los 31 presets y ambos componentes Sidon) y el descompresor `compact/unpack.mjs` permiten transferir el modelo en entornos con ancho de banda reducido.
- Reutilizacion de Sidon en dispositivos que ya lo tienen: al mantenerse como etapa separada, se evita duplicar el componente en instalaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU o WebAssembly; no requiere GPU.
- Huella en disco: aproximadamente 314 MB descomprimido (grafos ONNX, vocabulario y presets) y unos 271 MB en la descarga comprimida con los 31 presets y ambos componentes Sidon; el repositorio ocupa 0,4 GB.
- Memoria: no disponible de forma explicita; el decodificador opera con frames de 32 dimensiones y la cache inicial tiene forma `[6, 2, 1, 0, 16, 64]`, lo que sugiere un consumo moderado, pero no se publican cifras.
- Opciones de despliegue: runtime de aplicacion propio que cargue los dos grafos ONNX en CPU o WebAssembly; el paquete no forma un checkpoint unico de Transformers. La etapa Sidon y el runtime WebAssembly se distribuyen por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kodukeel Pocket Estonian + Sidon | no disponible | no aplica (TTS) | sin benchmarks publicados | CC BY-SA 4.0 | ONNX en navegador (CPU/WASM) |
| cbentes/pocket-tts-estonian (base) | no disponible | no aplica (TTS) | sin benchmarks publicados | no disponible en la informacion | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7B | no disponible | no disponible | no disponible en la informacion | Hugging Face (usado para generar prompts sinteticos) |
| Sidon v0.1 | no disponible | no aplica (vocoder/limpiador) | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento comparativo entre ellos. Kodukeel se distingue por ser una conversion ONNX ejecutable en navegador con verificacion de hashes, mientras que el modelo base y Qwen3-TTS se distribuyen como pesos para otros entornos.

## Limitaciones y advertencias

- Los homografos estonios pueden requerir contexto gramatical; se recomienda revisar a oido nombres nuevos, numeros largos, abreviaturas y homografos sin marcar.
- Las condiciones de hablante guardadas pueden reproducir voces identificables; deben usarse con permisos adecuados. La aprobacion de Kodukeel no implica respaldo ni permiso para suplantar a un hablante.
- El paquete no contiene audio de aprendices ni pesos de VoXtream.
- Las voces sinteticas adicionales se disenaron con Qwen3-TTS VoiceDesign; las edades y cualidades percibidas varian y las asignaciones de rol reflejan una eleccion de produccion.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir adaptaciones bajo la misma licencia; conviene revisar las condiciones de los componentes de terceros (Sidon, build de navegador Kodukeel) que se rigen por sus propios terminos.
- Requiere un runtime de aplicacion: los componentes no forman un checkpoint unico de Transformers y no incluyen codificador de voz.
- No se han publicado benchmarks ni cifras de latencia o throughput, por lo que el rendimiento en produccion debe medirse en el dispositivo objetivo.
- El modelo solo soporta estonio; no hay capacidades multilingues declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martinaasa/kodukeel-pocket-estonian
- Modelo base: https://huggingface.co/cbentes/pocket-tts-estonian
- Sidon: https://huggingface.co/sarulab-speech/sidon-v0.1
- Build de navegador Kodukeel Sidon: https://huggingface.co/martinaasa/kodukeel-sidon-webgpu
- Dataset de prompts de voz: https://huggingface.co/datasets/herimor/voxtream3-prompts
- Qwen3-TTS VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
