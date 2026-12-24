# marcosremar2/opus-mt-ucast-onnx

## Resumen
`marcosremar2/opus-mt-ucast-onnx` es un paquete de diez modelos de traduccion automatica neuronal OPUS-MT (familia Marian) desarrollados originalmente por el grupo Helsinki-NLP de la Universidad de Helsinki y exportados a ONNX Runtime en cuantizacion int8 por el autor `marcosremar2` para su aplicacion de escritorio ucast.me. El problema que resuelve es la traduccion en cascada local (reconocimiento de voz a texto seguido de traduccion) sin depender de servicios en la nube, ejecutandose en CPU. Los modelos cubren pares de traduccion entre las familias de lenguas romance, germanicas, eslavas, semiticas, indicas y turquicas a partir de los checkpoints `opus-mt-tc-bible-big` de la Tatoeba Translation Challenge.

El repositorio ocupa 4,8 GB e incluye diez subcarpetas (una por modelo), cada una con encoder y decoder ONNX cuantizados dinamicamente a QInt8, vocabularios SentencePiece, `vocab.json` y ficheros de configuracion. Cada carpeta dispone ademas de una version con pesos separados en `split/` (`.onnx.data`) para reducir el consumo de memoria privada mediante mapeo en memoria. No se ha reentrenado nada: los pesos solo se han convertido y cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QInt8 (cuantizacion dinamica con `onnxruntime.quantization.quantize_dynamic`); `en-sla` con `reduce_range=True` (7 bit) |
| Idiomas soportados | en, fr, pt, es, it, de, nl, ru, uk, pl, ar, hi, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`, variante con `.onnx.data` en `split/`) |

## Arquitectura y entrenamiento
Los modelos base pertenecen a la familia `Helsinki-NLP/opus-mt-tc-bible-big-*`, construidos sobre la arquitectura Marian (transformer encoder-decoder con atencion completa) y entrenados en el marco de la Tatoeba Translation Challenge con datos de OPUS, incluyendo el corpus biblico paralelo. El paquete incluye diez checkpoints especializados por familia linguistica: `en-itc`, `roa-en`, `itc-multi`, `gem-multi`, `en-gem`, `en-sla`, `mul-multi`, `en-sem`, `en-inc` y `en-trk`.

La conversion se hizo con `optimum` 1.23.3 (`text2text-generation-with-past`), cuantizando encoder, decoder y decoder-with-past por separado y fusionando los dos decoders con `optimum.onnx.merge_decoders(strict=False)`. El token de idioma destino (por ejemplo `>>fra<<`, `>>spa<<`, `>>hin<<`) controla el par en los modelos multilingues. Las traducciones que cruzan familias no cubiertas directamente se resuelven en cascada a traves del ingles (por ejemplo, de aleman a arabe mediante `en-sem`). El modelo `en-sla` usa `reduce_range=True` porque en QInt8 plano su decoder-with-past repetia palabras en bucle.

## Capacidades
- Traduccion automatica texto-a-texto en 13 idiomas agrupados en diez pares o conjuntos direccionales.
- Cubre romance (fr, pt, es, it), germanicas (de, nl, en), eslavas (ru, uk, pl), semiticas (ar), indicas (hi) y turquicas (tr).
- Soporta traduccion en cascada a traves del ingles cuando no existe par directo.
- Seleccion de idioma destino mediante token de prefijo (`>>fra<<`, `>>por<<`, `>>spa<<`, `>>ita<<`, `>>deu<<`, `>>eng<<`, `>>nld<<`, `>>rus<<`, `>>ukr<<`, `>>ara<<`, `>>hin<<`, `>>tur<<`).
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Variante `split/` con pesos mapeados en memoria para reducir el uso de memoria privada.
- Break de bytes para caracteres sin pieza SentencePiece propia.
- No soporta generacion de texto abierto, tool calling, agentes ni vision: es exclusivamente traduccion.

## Casos de uso
- Traduccion de transcripciones de voz en local: la aplicacion ucast.me transcribe audio con reconocimiento de voz y traduce el resultado con estos modelos en CPU, sin enviar contenido a la nube.
- Subtitulado en tiempo cuasi real de reuniones o video: los modelos en int8 son lo bastante ligeros para ejecutarse en CPU junto a un ASR y producir subtitulos en varios idiomas europeos y no europeos.
- Traduccion de documentacion tecnica entre lenguas europeas: el ensemble cubre pares directos entre es, fr, pt, it, de, en y nl, ademas de cascadas via ingles.
- Atencion al cliente multilingue en aplicaciones de escritorio que deban funcionar sin conexion, usando los pares directos romance y germano.
- Procesamiento por lotes de textos biblicos o corpus paralelos para investigacion linguistica, dado que los modelos base se entrenaron con datos de OPUS y la Biblia.
- Traduccion de contenido en ruso, ucraniano y polaco hacia ingles y lenguas romance con `mul-multi`, `en-sla` y `roa-en`.
- Aplicaciones de lectura o mensajeria que traduzcan entradas de arabe, hindi o turco al ingles (`en-sem`, `en-inc`, `en-trk`).

## Benchmarks y rendimiento
El autor reporta valores de chrF en el conjunto de test de FLEURS para los cuatro modelos anadidos el 2026-10-23:

| Direccion | chrF (FLEURS test) |
|---|---|
| en→ar | 59,2 |
| en→hi | 55,2 |
| en→tr | 60,4 |
| uk→fr | 56,2 |

No se han publicado resultados de benchmarks para el resto de direcciones en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible; los modelos estan pensados para ejecucion en CPU con ONNX Runtime.
- Memoria privada reportada para `roa-en`: 469 MB reducido a 267 MB usando la variante `split/` con pesos mapeados en memoria (Linux, 2 hilos, ONNX Runtime 1.22).
- GPU recomendadas: no disponibles; el paquete es de despliegue en CPU, aunque ONNX Runtime puede ejecutar en GPU si el entorno lo permite.
- Cabe en GPU de consumo: no disponible como dato medido; por tamano de los checkpoints Marian de OPUS-MT cabe en GPU de consumo, pero no hay medidas.
- Opciones de despliegue: ONNX Runtime (incluido en la aplicacion ucast.me). vLLM, llama.cpp, Ollama y TGI no aplican directamente al formato ONNX de Marian.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la informacion disponible. Como referencias de la misma familia pueden considerarse los propios checkpoints originales `Helsinki-NLP/opus-mt-tc-bible-big-*` (mismo licencia Apache-2.0, pesos en safetensors/transformers en lugar de ONNX int8, sin cuantizar) y los modelos Marian OPUS-MT por pares (`Helsinki-NLP/opus-mt-*`), pero no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias
- Rendimiento medido parcialmente: solo hay chrF FLEURS para cuatro direcciones.
- `en-sla` requiere `reduce_range=True` (7 bit): en QInt8 plano el decoder producia repeticiones de palabras.
- Traducciones que cruzan familias pasan por ingles, lo que puede acumular errores.
- Los datos de limpieza de memoria correspondent a una unica medicion en Linux con 2 hilos y ONNX Runtime 1.22; no medido en Windows, macOS ni telefonos.
- El repositorio tiene 0 descargas y 0 likes: es un paquete recien creado y sin validacion externa.
- Los modelos solo traducen: no deben emplearse para generacion libre, razonamiento ni tareas que requieran tool calling.
- Aunque la licencia es Apache-2.0 (compatible con uso comercial), se exige atribucion a Helsinki-NLP y a la Tatoeba Translation Challenge como origen de los modelos base.

## Enlaces
- Repositorio: https://huggingface.co/marcosremar2/opus-mt-ucast-onnx
- Modelos base (una entrada por cada checkpoint):
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-itc
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-roa-en
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-itc-deu_eng_fra_por_spa
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-gem-deu_eng_fra_por_spa
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-gem
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-sla
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-deu_eng_fra_por_spa
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-sem
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-inc
  - https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-trk
- Motor de la aplicacion: https://github.com/marcosremar/ucast-engine
