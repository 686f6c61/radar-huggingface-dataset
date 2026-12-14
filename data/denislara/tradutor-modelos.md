# denislara/tradutor-modelos

## Resumen

`denislara/tradutor-modelos` es un repositorio de artefactos de traduccion automatica neuronal (NMT) en formato CTranslate2 int8, empaquetados para su uso offline en la aplicacion movil Tradutor (Android e iOS) de Atconsys. No es un modelo entrenado desde cero, sino una redistribucion derivada de cuatro modelos OPUS-MT de la Universidad de Helsinki, convertidos a CTranslate2 con cuantizacion int8 y sin reentrenamiento de pesos. El repositorio cubre cuatro pares/direcciones: portugues a ingles, ingles a portugues de Brasil, portugues a multiples idiomas y multiples idiomas a ingles.

La relevancia practica es acotada pero clara: sirve como fuente de descarga fijada a un commit concreto con verificacion SHA-256, para que una app movil pueda traducir sin conexion. El tamano total del repositorio es de 1,0 GB y los modelos originales pertenecen a la familia `opus-mt-tc-bible-big`, entrenada con datos de OPUS y con prefijos de idioma destino en la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT, Marian), convertido a CTranslate2 |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | pt, en; y en los submodelos MUL: deu, fra, por, spa, tur, ara, cmn_Hans, tha, rus, ukr, ron |
| Licencia | CC-BY 4.0 (opus-PT-EN y opus-EN-PT); Apache 2.0 (opus-PT-MUL y opus-MUL-EN) |
| Formato de pesos | CTranslate2 int8, con ficheros `source.spm` y `target.spm` de SentencePiece |

## Arquitectura y entrenamiento

Los modelos subyacentes son OPUS-MT, una familia de sistemas de traduccion neuronal basados en la arquitectura Transformer encoder-decoder de Marian, publicados por el Language Technology Research Group de la Universidad de Helsinki. Los modelos `opus-mt-tc-bible-big` se entrenaron con corpus de OPUS, incluyendo datos biblicos multilingues, y emplean prefijos de idioma destino (por ejemplo `>>eng<<`, `>>pob<<`, `>>spa<<`) para indicar la lengua de salida en tareas multilingues.

En este repositorio no hay entrenamiento adicional: la model card indica explicitamente que los pesos no fueron reentrenados ni alterados mas alla de la cuantizacion. La conversion se realizo con `ct2-transformers-converter --model <original> --quantization int8 --copy_files source.spm target.spm` usando CTranslate2 4.8.3. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Traduccion automatica de texto entre portugues e ingles (PT a EN y EN a PT-BR).
- Traduccion multilingue: portugues a varios idiomas destino (spa, fra, tur, ara, cmn_Hans, tha, deu, rus, ukr, ron) y varios idiomas a ingles.
- Uso offline: disenado para ejecutarse en dispositivo sin conexion a internet, con descarga fijada a commit y verificacion SHA-256.
- Segmentacion con SentencePiece integrada (`source.spm`, `target.spm`).
- Inferencia optimizada con CTranslate2 en CPU, con pesos cuantizados a int8.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion offline en aplicaciones moviles: la app Tradutor descarga los modelos en la primera ejecucion y traduce portugues-ingles sin conexion; el formato CTranslate2 int8 reduce el peso y permite ejecucion en CPU de telefono.
- Atencion al usuario en zonas sin cobertura: un asistente de traduccion para viajeros que necesiten traducir mensajes en portugues e ingles sin red, usando `opus-PT-EN` y `opus-EN-PT` con prefijos de idioma.
- Traduccion de contenido generado por usuarios en apps de mensajeria: procesar mensajes en portugues y traducirlos a ingles antes de enviarlos, con latencia baja al estar cuantizado a int8.
- Traduccion multilingue de formularios o avisos: usar `opus-PT-MUL` para volcar texto en portugues a espanol, frances, aleman, arabe o ruso con un unico modelo y prefijos ISO 639-3.
- Normalizacion de datos multilingues en pipelines locales: `opus-MUL-EN` permite convertir textos en varios idiomas a ingles en entornos sin acceso a APIs de traduccion.
- Prototipado de traduccion embebida: integrar CTranslate2 en aplicaciones de escritorio o moviles que requieran privacidad, evitando enviar texto a servicios en la nube.
- Evaluacion comparativa de OPUS-MT cuantizado: usar los artefactos como referencia para medir la perdida de calidad int8 frente a los modelos originales en float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser CTranslate2 int8 y modelos de traduccion de tamano medio, el consumo es reducido y orientado a CPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible como dato explicito; el diseno del repositorio esta orientado a ejecucion en dispositivos moviles (Android e iOS), lo que sugiere ejecucion en CPU.
- Opciones de despliegue: CTranslate2 4.8.3 (formato nativo del repositorio); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `denislara/tradutor-modelos` | no disponible | no disponible | pt, en y multilingue (MUL) | CC-BY 4.0 / Apache 2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-tc-bible-big-itc-deu_eng_fra_por_spa` | no disponible | no disponible | multilingue | CC-BY 4.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-tc-big-en-pt` | no disponible | no disponible | en, pt | CC-BY 4.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-mul` | no disponible | no disponible | multilingue | Apache 2.0 | Hugging Face |

Los modelos comparables son los propios OPUS-MT originales de Helsinki-NLP, de los que este repositorio es una conversion cuantizada. No se dispone de datos de parametros, contexto ni benchmarks para establecer una comparativa numerica.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es una conversion y cuantizacion de OPUS-MT; cualquier sesgo o limitacion de los modelos originales se hereda.
- La cuantizacion int8 puede introducir perdida de calidad respecto a los pesos originales en float32; no se documenta evaluacion de esa perdida.
- La longitud de contexto no esta documentada; los modelos OPUS-MT suelen estar limitados a frases o parrafos cortos, pero no se confirma en la informacion disponible.
- El uso requiere aplicar prefijos de idioma destino (`>>eng<<`, `>>pob<<`, codigos ISO 639-3 en los modelos MUL); omitirlos puede degradar la traduccion.
- Licencias distintas segun submodelo: CC-BY 4.0 exige atribucion; Apache 2.0 es mas permisiva. Es necesario respetar la licencia de cada carpeta.
- Riesgo de alucinacion en traduccion de textos largos o fuera de dominio, comun en modelos NMT de este tipo; no se documenta.
- El repositorio esta pensado para la app Tradutor; no se garantiza soporte para otros entornos ni se documenta API de inferencia.
- No dispone de capacidades de generacion abierta, razonamiento, codigo ni tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/denislara/tradutor-modelos
- Modelo original PT a EN: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-itc-deu_eng_fra_por_spa
- Modelo original EN a PT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Modelo original PT a MUL: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-mul
- Modelo original MUL a EN: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-deu_eng_fra_por_spa
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia OPUS-MT (Tiedemann & Thottingal, 2020): no disponible como URL en la informacion proporcionada
- Referencia OPUS-MT (Tiedemann et al., 2023): no disponible como URL en la informacion proporcionada
