# maolandaw/RVC-v2

## Resumen

RVC-v2 es un repositorio de checkpoints generadores preentrenados del sistema Retrieval-based Voice Conversion (RVC) version 2, convertidos del formato original de PyTorch al formato BurnPack (`.bpk`) para su uso con el runtime de Rust/Burn `maolan-vocal`. El modelo subyacente fue desarrollado originalmente por lj1995 y el proyecto RVC-Project; esta publicacion concreta la mantiene el usuario maolandaw y no introduce entrenamiento nuevo, sino una conversion de formato que preserva los valores de los tensores.

El repositorio contiene los seis checkpoints generadores upstream de RVC v2, en tres frecuencias de muestreo (32 kHz, 40 kHz y 48 kHz) y en dos variantes: sin condicionamiento F0 y con condicionamiento F0. Estos generadores son bases para entrenamiento y fine-tuning de voces, no voces de hablante concretas: por si solos no ofrecen una conversion reconocible de una voz a otra, sino que deben ajustarse con datos de hablante debidamente licenciados.

La relevancia de esta publicacion es fundamentalmente de infraestructura: permite ejecutar inferencia y fine-tuning de RVC v2 fuera del ecosistema PyTorch, dentro del ecosistema Rust mediante Burn, lo que facilita el despliegue en entornos donde se prefiere un runtime nativo compilado. La arquitectura subyacente es VITS (variational inference with adversarial learning for end-to-end text-to-speech), adaptada para conversion de voz audio-a-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (generador de RVC v2), con y sin condicionamiento F0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-a-audio, no textual) |
| Tipos de cuantizacion | pesos en F32 en BurnPack; los originales PyTorch en F16 se expanden a F32 durante la conversion |
| Idiomas soportados | no disponible (depende de los datos de fine-tuning del hablante) |
| Licencia | MIT (con aviso adicional de uso en investigacion y responsabilidad del usuario en el LICENSE original) |
| Formato de pesos | BurnPack (`.bpk`) con manifiesto JSON adjunto; origen en PyTorch |

Detalle de los seis checkpoints incluidos:

| BurnPack | Frecuencia de muestreo de salida | Condicionado por F0 | Tensores |
|---|---:|---:|---:|
| `G32k.bpk` | 32 kHz | No | 549 |
| `G40k.bpk` | 40 kHz | No | 549 |
| `G48k.bpk` | 48 kHz | No | 549 |
| `f0G32k.bpk` | 32 kHz | Si | 560 |
| `f0G40k.bpk` | 40 kHz | Si | 560 |
| `f0G48k.bpk` | 48 kHz | Si | 560 |

## Arquitectura y entrenamiento

Los checkpoints corresponden a la arquitectura RVC v2, basada en VITS, un modelo generativo end-to-end que combina un encoder, un prior normalizante y un decodificador adversario para sintesis de audio. La variante con condicionamiento F0 incorpora la frecuencia fundamental como entrada adicional, lo que permite preservar el contorno melodico de la voz de origen durante la conversion. Los modelos de 32 kHz y 48 kHz usan las configuraciones v2 del proyecto RVC; los de 40 kHz emplean la configuracion compartida `configs/v1/40k.json`, ya que upstream no dispone de `configs/v2/40k.json`.

No se proporciona informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO: estos son modelos de conversion de voz, no de lenguaje, y el repositorio no documenta los datos de entrenamiento originales. La conversion realizada no entrena ni ajusta los modelos: solo transforma los pesos de PyTorch (F16) a BurnPack (F32), preservando los valores de los tensores. No se incluyen discriminadores, optimizadores, datos de entrenamiento ni ficheros `.index` de retrieval. Se incluyen los scripts de conversion (`convert.sh`, `Cargo.toml`, `Cargo.lock`, `src/main.rs`) para reproducibilidad, con verificacion de tamano y SHA-256 de los checkpoints upstream.

## Capacidades

- Conversion de voz audio-a-audio (voice conversion) entre una fuente y una voz objetivo ajustada.
- Generacion de audio a 32, 40 o 48 kHz segun el checkpoint seleccionado.
- Condicionamiento por F0 opcional para preservar la entonacion y el contorno melodico de la fuente.
- Base para fine-tuning de voces concretas con datos de hablante licenciados.
- Ejecucion nativa en Rust mediante el runtime Burn (`maolan-vocal`).
- Inspeccion de archivos BurnPack mediante el comando `inspect-burnpack`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica directamente; dependen de los datos de hablante usados en el fine-tuning.

## Casos de uso

- Fine-tuning de voces personalizadas: se parte de uno de los seis generadores base y se ajusta con datos de un hablante concreto para obtener una voz objetivo reconocible, seleccionando la frecuencia de muestreo adecuada (32, 40 o 48 kHz).
- Doblaje y localizacion de contenido: se convierte la voz de un actor a la de otro hablante preservando la prosodia original gracias al condicionamiento F0, util en produccion audiovisual.
- Produccion musical y creativa: se transforma una pista vocal grabada a un timbre de voz distinto, manteniendo la melodia mediante la variante `f0G*`.
- Anonimizacion de voz en grabaciones: se convierte la voz original a una voz sintetica para proteger la identidad del hablante en datasets o publicaciones.
- Investigacion en procesamiento de voz: el formato BurnPack y el runtime en Rust permiten experimentar con conversion de voz en entornos sin dependencia de PyTorch, facilitando la reproducibilidad.
- Despliegue en produccion con runtime nativo: integracion en servicios escritos en Rust que requieran inferencia de conversion de voz sin cargar el stack de Python.
- Prototipado de asistentes de voz: se ajusta una voz base y se integra en un pipeline de sintesis o conversion para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,9 GB y los pesos se almacenan en F32, por lo que el checkpoint individual es de menor tamano, pero no se documenta el consumo en ejecucion.
- GPU recomendadas: no disponible. El runtime es Rust/Burn y puede ejecutarse en CPU o GPU segun el backend configurado en Burn, pero el repositorio no especifica backends ni requisitos.
- Compatibilidad con GPU de consumo: no disponible; al no documentarse el consumo de VRAM, no se puede confirmar.
- Opciones de despliegue: runtime `maolan-vocal` (Rust/Burn). La inferencia nativa de RVC requiere ademas `maolan/HuBERT-burn`, y las voces condicionadas por F0 requieren `maolan/RMVPE-burn`. El runtime actual toma rutas locales y no descarga automaticamente estos repositorios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Frecuencias | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| RVC-v2 (esta publicacion) | VITS / RVC v2 | 32, 40, 48 kHz | BurnPack (`.bpk`) | MIT | Rust/Burn (`maolan-vocal`) |
| RVC v2 upstream (lj1995/VoiceConversionWebUI) | VITS / RVC v2 | 32, 40, 48 kHz | PyTorch | Licencia con aviso de uso en investigacion | Python / PyTorch |
| Otros modelos de conversion de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta documentada en la informacion proporcionada; la diferencia principal frente al upstream es el formato de pesos y el runtime, no la arquitectura ni los pesos en si.

## Limitaciones y advertencias

- Los checkpoints son bases de entrenamiento, no voces de hablante concretas: no proporcionan por si solos una conversion reconocible de hombre a mujer ni de mujer a hombre.
- Requieren fine-tuning con datos de hablante licenciados para obtener una voz objetivo util.
- La licencia inmediata declara MIT, pero el LICENSE original incluye un aviso en chino de uso en investigacion y responsabilidad del usuario; conviene revisar los terminos upstream antes de usar o redistribuir.
- La conversion no amplia ni sustituye los derechos sobre los modelos upstream.
- No se incluyen discriminadores, optimizadores, datos de entrenamiento ni ficheros `.index` de retrieval, lo que limita la reproduccion completa del pipeline de entrenamiento original.
- Riesgo de uso indebido: la conversion de voz puede emplearse para suplantacion, enganno o fraude; el autor exige permiso para entrenar o convertir voces y responsabiliza al usuario de los resultados y del cumplimiento legal.
- El runtime actual solo acepta rutas locales y no descarga automaticamente las dependencias (HuBERT-burn, RMVPE-burn), lo que anade pasos manuales de configuracion.
- No hay informacion sobre sesgos, limites de contexto ni rendimiento medido; al ser un modelo de audio, las consideraciones de sesgo dependen de los datos de hablante usados en el fine-tuning.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/maolandaw/RVC-v2
- Checkpoints upstream: https://huggingface.co/lj1995/VoiceConversionWebUI/tree/main/pretrained_v2
- Proyecto y configuraciones originales: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Licencia original (aviso): https://huggingface.co/lj1995/VoiceConversionWebUI/blob/main/%E4%BD%BF%E7%94%A8%E9%9C%80%E9%81%B5%E5%AE%88%E7%9A%84%E5%8D%8F%E8%AE%AE-LICENSE.txt
- Runtime `maolan-vocal` (crates.io): https://crates.io/crates/maolan-vocal
- Documentacion de Maolan Vocal: https://github.com/maolan/vocal
- Dependencia HuBERT-burn: https://huggingface.co/maolan/HuBERT-burn
- Dependencia RMVPE-burn: https://huggingface.co/maolan/RMVPE-burn
- Repositorio de descarga alternativo citado en la model card: https://huggingface.co/maolan/RVC-v2-burn
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
