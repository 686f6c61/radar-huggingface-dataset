# cstr/pokka-mini-GGUF

## Resumen

Pokka Mini GGUF es la conversion a formato GGUF del modelo de sintesis de voz Pokka Mini (`bgub/pokka`), realizada por el usuario `cstr` para su uso con el runtime nativo en C++/ggml de CrispASR (`--backend pokka-tts`). El modelo genera audio de voz a 24 kHz a partir de texto, sin necesidad de Python en tiempo de inferencia. La relevancia de esta distribucion radica en que empaqueta en un unico fichero autosuficiente el backbone, la cabeza de flujo, el vocoder, las 30 voces predefinidas, el tokenizador BPE y el frontend de texto en ingles (normalizador, lexicos IPA en-US / en-GB y etiquetador POS de heteronimos), lo que simplifica el despliegue en entornos sin dependencias de Python.

Segun la model card, Pokka Mini es un transformer Prefix-LM de 91 millones de parametros que predice latentes continuos Mimi de 32 dimensiones a 12,5 Hz mediante una cabeza de flujo LSD de un solo paso, decodificados a audio de 24 kHz por el vocoder Pokka Vocos (ConvNeXt + iSTFT). Los metadatos del Hub indican 166.736.132 parametros de pesos completos y un tamano de repositorio de 1,4 GB, mientras que la model card cita 91M para el backbone; la discrepancia entre ambas cifras no se aclara en la informacion disponible.

La conversion ofrece tres cuantizaciones (Q8_0, F16 y Q4_K) con validacion detallada frente al modelo original en PyTorch, incluyendo paridad de etapas, roundtrip TTS a ASR y clonacion de voz a partir de los primeros 5 segundos de una grabacion. El soporte multilingue abarca 15 idiomas con voces predefinidas, y el japones requiere diccionarios auxiliares descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prefix-LM transformer con cabeza de flujo LSD de un paso y vocoder Pokka Vocos (ConvNeXt + iSTFT) |
| Parametros totales | 166.736.132 (metadatos del Hub); la model card indica 91M para el backbone |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (recomendada, 222 MiB), F16 (286 MiB), Q4_K (183 MiB) |
| Idiomas soportados | en, de, fr, es, pt, it, cs, ru, uk, ar, fa, hi, zh, ko y ja (con diccionarios auxiliares para japones); voces predefinidas para 15 idiomas |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | GGUF (backbone, flow head, vocoder, voces y tokenizador en un fichero autosuficiente) |
| Modelo base | bgub/pokka (revision `b446ce46`) |
| Frecuencia de latentes | 32 dimensiones Mimi a 12,5 Hz |
| Frecuencia de audio de salida | 24 kHz |
| Voces predefinidas | 30 presets integrados |
| Clonacion de voz | si, mediante encoder Mimi sobre los primeros 5 s de grabacion (requiere consentimiento) |

## Arquitectura y entrenamiento

Pokka Mini es un transformer Prefix-LM que opera sobre latentes continuos Mimi de 32 dimensiones a 12,5 Hz, generados mediante una cabeza de flujo LSD de un solo paso. El audio se reconstruye a 24 kHz con el vocoder Pokka Vocos, que combina bloques ConvNeXt con una iSTFT. La conversion GGUF conserva el backbone, la cabeza de flujo, el vocoder, las 30 voces predefinidas, el tokenizador BPE y el frontend de texto en ingles dentro de cada fichero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO. La model card si detalla el diseno de la cuantizacion: en Q8_0 las matmuls del backbone, la cabeza de flujo y Vocos se cuantizan a 8 bits, mientras que los embeddings, las proyecciones de frontera de latentes, la cabeza EOS y las voces se mantienen en precision completa. En Q4_K se aplican las mismas exclusiones de alta precision y Vocos se fija como minimo en Q8_0.

La validacion de paridad frente al modelo en PyTorch con ruido por frame registrado muestra que F32 y F16 pasan 52 de 52 etapas, con ids de token exactos, audio con coseno 1,000000 y error absoluto maximo de 1,6e-5. Q8_0 mantiene el backbone con coseno mayor o igual a 0,999 y el audio final con coseno 0,991. En Q4_K la deriva del backbone es ruido de cuantizacion uniforme, con coseno medio de 0,997 en la capa 0 que baja a 0,985 de media y 0,91 de minimo en la capa 11. El roundtrip TTS a ASR con parakeet-tdt-0.6b-v2 transcribe correctamente las cuatro frases de prueba en F16, Q8_0 y Q4_K. El encoder Mimi de clonacion coincide en 55 de 55 etapas con `MimiModel.encode_to_latent`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto con audio de salida a 24 kHz.
- Frontend de texto en ingles con normalizador, lexicos IPA para en-US y en-GB, y etiquetador POS para heteronimos (por ejemplo, la distincion entre formas verbales y nominales).
- 30 voces predefinidas integradas en el fichero GGUF.
- Clonacion de voz a partir de los primeros 5 segundos de una grabacion, mediante el encoder Mimi (requiere consentimiento y la flag `--i-have-rights`).
- Soporte multilingue con deteccion automatica de idioma (`-l auto`) o seleccion explicita (`-l de`, `-l pt-BR`, `-l ar-EG`, etc.), que fija los tokens de idioma y la voz por defecto correspondiente.
- Frontend multilingue con normalizadores, lexico IPA frances, acentuacion rusa, jamo coreano y lecturas de mandarin y cantonés, con ids de token identicos a `pokka._native` 1.0.5.
- Soporte de japones mediante lecturas y acentos de tono de Open JTalk y la pasada de homografos de Sudachi, portados a C++, con diccionarios auxiliares de `cstr/pokka-ja-dict` (Open JTalk, ~103 MB; Sudachi, ~193 MB) que la CLI descarga solo para texto en japones.
- Inferencia sin Python en tiempo de ejecucion mediante el runtime C++/ggml de CrispASR (`--backend pokka-tts`).

## Casos de uso

- Narracion de contenido en ingles britanico o estadounidense: con `-l en-GB` o `-l en-US` el modelo selecciona el lexico IPA y la voz adecuados, util para audiolibros, locuciones de video o avisos con pronunciacion consistente.
- Generacion de voz para aplicaciones de accesibilidad: el runtime C++ sin Python y los ficheros de 183 a 286 MiB permiten integrar la sintesis en aplicaciones de escritorio o dispositivos con recursos limitados.
- Clonacion de voz para doblaje o personalizacion: a partir de 5 segundos de grabacion con derechos acreditados, el encoder Mimi genera la voz clonada y el roundtrip de validacion con Q4_K indica fidelidad suficiente para pruebas de produccion.
- Asistentes de voz multilingues: con 15 idiomas con voz predefinida y deteccion automatica con `-l auto`, el modelo puede atender a usuarios que alternan entre idiomas en un mismo servicio.
- Produccion de audio en japones: con los diccionarios `cstr/pokka-ja-dict` descargados, el modelo iguala los ids de token del motor upstream con tasa de error de caracter 0,000 en la comprobacion con whisper-large-v3-turbo.
- Evaluacion de calidad mediante roundtrip TTS a ASR: la cadena Pokka Mini mas parakeet-tdt-0.6b-v2 sirve como verificacion automatizada de pronunciacion en pipelines de pruebas de sintesis.
- Despliegue en CPU: en un Intel Xeon a 2,20 GHz con 4 hilos, Q8_0 y Q4_K generan unos 10 ms por frame de 80 ms (RTF ~0,21), lo que permite servir sintesis en tiempo real sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, al tratarse de un modelo de sintesis de voz. La model card si proporciona datos de validacion:

| Prueba | Resultado |
|---|---|
| Paridad de etapas F32 y F16 frente a PyTorch | 52/52 etapas; audio con coseno 1,000000; error absoluto maximo <= 1,6e-5 |
| Backbone Q8_0 | coseno >= 0,999; audio final con coseno 0,991 |
| Q4_K, capa 0 / capa 11 | coseno medio 0,997 / 0,985 (minimo 0,91) |
| Roundtrip TTS a ASR (parakeet-tdt-0.6b-v2) | 4 frases por fichero transcritas correctamente en F16, Q8_0 y Q4_K |
| Clonacion de voz (encoder Mimi) | 55/55 etapas; latentes con coseno >= 0,999996; SEANet con error maximo 1,4e-7 |
| Japones (CER con whisper-large-v3-turbo, 2 frases x 5 semillas) | 0,000 en Q8_0, F16 y motor upstream |
| Multilingue (CER con whisper-large-v3-turbo, 1 frase por idioma) | Igual al motor upstream en 13 de 14 idiomas; hindi y bengali con el mismo nivel de error en barrido de 5 semillas |
| Velocidad (Xeon 2,20 GHz, 4 hilos) | ~10 ms por frame de 80 ms en Q8_0 y Q4_K (RTF ~0,21); 12,7 ms en F16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros ocupan 183 MiB (Q4_K), 222 MiB (Q8_0) y 286 MiB (F16), por lo que el modelo cabe holgadamente en GPU de consumo y en CPU.
- GPU recomendadas: no hay recomendaciones publicadas; dado el tamano, cualquier GPU con al menos 1 GB de memoria libre es suficiente.
- Cabe en GPU de consumo: si, en todas las GPU actuales, incluidas las integradas con memoria compartida, segun el tamano de los ficheros.
- Opciones de despliegue: runtime nativo C++/ggml de CrispASR (`crispasr --backend pokka-tts`), sin dependencias de Python; el repositorio incluye script de conversion (`models/convert-pokka-to-gguf.py`) y cuantizacion (`crispasr-quantize`).
- Latencia y throughput: en CPU Intel Xeon a 2,20 GHz con 4 hilos, generacion mas vocoder, aproximadamente 10 ms por frame de 80 ms en Q8_0 y Q4_K (RTF ~0,21) y 12,7 ms en F16.
- Memoria adicional para japones: diccionarios Open JTalk (~103 MB) y Sudachi (~193 MB) descargables via `--auto-download` o referenciables con `CRISPASR_POKKA_JA_DICT` y `CRISPASR_POKKA_JA_SUDACHI`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pokka Mini GGUF (cstr/pokka-mini-GGUF) | 166.736.132 segun Hub; 91M de backbone segun model card | no disponible | Apache-2.0 | GGUF (Q8_0, F16, Q4_K) | TTS multilingue con clonacion de voz y runtime C++ sin Python |
| Pokka (cstr/pokka-GGUF) | 421M | no disponible | Apache-2.0 | GGUF | Version mayor del mismo modelo, segun la model card |
| bgub/pokka (modelo base) | no disponible | no disponible | Apache-2.0 | PyTorch | Requiere Python en inferencia |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, ni de otros modelos TTS GGUF comparables.

## Limitaciones y advertencias

- La discrepancia entre los 91M de parametros del backbone citados en la model card y los 166.736.132 parametros de los metadatos del Hub no se explica en la informacion disponible; conviene verificar la cifra real antes de dimensionar recursos.
- Los presets de voz proceden de grabaciones CC0-1.0 y CC-BY-4.0; las atribuciones obligatorias estan en `VOICES_ATTRIBUTION.md` y deben respetarse al redistribuir el modelo o su audio.
- Los recursos del frontend de texto (lexicos y modelo POS) tienen licencias propias recogidas en `FRONTEND_LICENSES.md`.
- La clonacion de voz exige consentimiento de la persona grabada y la flag `--i-have-rights`; su uso sin derechos vulnera las condiciones de uso responsable.
- El frontend de texto en idiomas distintos del ingles esta portado del upstream pero la comprobacion multilingue solo cubrio una frase por idioma con whisper-large-v3-turbo; la cobertura real de casos limite en cada idioma no esta documentada.
- El japones requiere descargar diccionarios auxiliares de aproximadamente 296 MB en total; sin ellos, el japones no funciona.
- El roundtrip de validacion indica que el nombre "Chen" se transcribe como "Shin" tanto en esta conversion como en el audio de referencia upstream, lo que sugiere limitaciones de pronunciacion heredadas del modelo base.
- Q4_K reduce la fidelidad del backbone (coseno minimo de 0,91 en la capa 11); para aplicaciones sensibles a la calidad se recomienda Q8_0 o F16.
- No se ha publicado informacion sobre sesgos linguisticos, cobertura de acentos o riesgo de alucinacion en sintesis; en TTS el riesgo se manifiesta como prosodia o pronunciacion incorrectas mas que como contenido inventado.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de sesgos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/pokka-mini-GGUF
- Modelo base: https://huggingface.co/bgub/pokka
- Version mayor (421M): https://huggingface.co/cstr/pokka-GGUF
- Diccionarios para japones: https://huggingface.co/cstr/pokka-ja-dict
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
