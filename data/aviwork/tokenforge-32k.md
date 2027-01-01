# aviwork/tokenforge-32k

## Resumen

`aviwork/tokenforge-32k` no es un modelo de lenguaje, sino un tokenizador byte-level BPE de 32.768 tokens desarrollado por el usuario aviwork y publicado en Hugging Face dentro de la libreria `transformers`. Esta disenado para texto en ingles, hindi, bengali, tamil, telugu, marathi y Hinglish (hindi escrito en alfabeto latino), e incorpora un pre-tokenizador consciente de las escrituras indicas: los signos diacriticos vocales (matras) y los zero-width joiners permanecen unidos a su letra base, y los digitos se agrupan de tres en tres, ademas de aplicar normalizacion Unicode NFC.

El objetivo del proyecto es reducir la fragmentacion de tokens en lenguas indicas, donde los tokenizadores generalistas de uso comun (como los de GPT-4 o GPT-4o) producen entre 4 y 8 veces mas tokens para una misma frase que el ingles. El tokenizador se ha construido desde cero con la herramienta `tokenforge` del mismo autor, y la exportacion garantiza identicos IDs que el paquete original, verificado en cada particion de validacion.

Su relevancia practica es acotada pero clara: para cualquier pipeline de entrenamiento o inferencia en idiomas indicos con transformers, cambiar el tokenizador por uno mas eficiente reduce la longitud efectiva de las secuencias, el coste de atencion y el consumo de contexto. Al ser un tokenizador y no un modelo, no tiene benchmarks de razonamiento ni capacidades generativas propias; su metrica clave es la tasa de compresion medida en FLORES-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tamano de vocabulario: 32.768 tokens) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi y Hinglish |
| Licencia | MIT |
| Formato de pesos | No aplica; artefacto de tokenizador para `transformers` (ficheros del tokenizador) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con un vocabulario de 32.768 entradas. Su rasgo tecnico diferencial es el pre-tokenizador adaptado a escrituras indicas: agrupa cada letra con sus signos vocales y zero-width joiners, y segmenta los digitos en grupos de tres. Tambien aplica normalizacion NFC antes de la tokenizacion, lo que reduce variantes canonicamente equivalentes en alfabetos indicos y evita duplicar tokens por formas de composicion distintas.

Los datos de entrenamiento son Wikipedia bajo licencia CC BY-SA 4.0 y FineWeb-2 en el subconjunto `hin_Latn` (hindi romanizado, Hinglish) bajo ODC-BY 1.0; la atribucion completa esta en `data/corpus/SOURCES.md` del repositorio. No se ha realizado RLHF ni ajuste por preferencias porque el artefacto no es un modelo generativo. El paquete `tokenforge` del que se exporta es la fuente de verdad, y esta exportacion se verifico contra el para que ambos produzcan los mismos IDs en todas las particiones de validacion.

## Capacidades

- Tokenizacion y detokenizacion de texto en ingles, hindi, bengali, tamil, telugu, marathi y Hinglish.
- Pre-tokenizacion consciente de matras y zero-width joiners, con preservacion de la integridad de las unidades ortograficas indicas.
- Normalizacion Unicode NFC integrada.
- Agrupacion de digitos de tres en tres, lo que reduce la fragmentacion de numeros.
- Tokens especiales definidos: `<|endoftext|>` (BOS/EOS), `<|pad|>`, `<|im_start|>` e `<|im_end|>`.
- Plantilla de chat en formato ChatML.
- Compatible con `AutoTokenizer` de `transformers`.
- No da soporte a gujarati, kannada, malayalam, punyabi, odia ni urdu; esos idiomas caen a tokenizacion por bytes.
- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta tool calling ni soporta agentes.

## Casos de uso

- Entrenamiento de modelos de lenguaje para idiomas indicos: usar este tokenizador reduce la longitud media de las secuencias respecto a tokenizadores generalistas (1,33x–1,65x frente a 1,57x–1,98x de GPT-4o en FLORES-200), lo que abarata el coste de atencion y permita cubrir mas texto dentro de una misma ventana de contexto.
- Modelos de codigo abierto multilingues para el mercado indio: al integrarlo en un pipeline de preentrenamiento junto con un modelo como Llama o Mistral, se mejora la eficiencia en hindi, bengali, tamil, telugu y marathi sin reentrenar el tokenizador desde cero.
- Sistemas de chat en Hinglish: el tokenizador maneja `hin_Latn` junto con ingles y usa una plantilla ChatML con los tokens `<|im_start|>` / `<|im_end|>`, adecuada para construir una interfaz conversacional con contexto mixto.
- Procesamiento de documentos oficiales y prensa en lenguas indicas: la normalizacion NFC evita discrepancias entre formas de composicion canonica de las matras, lo que es util para indexacion, busqueda y deduplicacion de corpus.
- Analisis de texto y clasificacion en produccion: al reducir los tokens por frase, se puede usar un modelo pequeno con ventanas de contexto mas cortas manteniendo una cobertura equivalente de documento.
- Investigacion en segmentacion y morfologia indicas: el pre-tokenizador expone la agrupacion letra–matra y permite estudiar errores de segmentacion al comparar con tokenizadores generalistas.
- Evaluacion comparativa de tokenizadores: el repositorio incluye resultados en FLORES-200 devtest (1.012 frases), lo que permite reproducir el calculo de ratios de tokens para justificar la eleccion de tokenizador en un proyecto.

## Benchmarks y rendimiento

Unica metrica publicada: ratio de tokens frente al ingles en FLORES-200 devtest (1.012 frases; menor es mejor).

| Idioma | tokenforge 32k | GPT-4o (o200k) | GPT-4 (cl100k) |
|---|---:|---:|---:|
| Hindi | 1,35x | 1,57x | 4,77x |
| Bengali | 1,37x | 1,70x | 5,83x |
| Tamil | 1,42x | 1,98x | 7,64x |
| Telugu | 1,65x | 1,93x | 8,29x |
| Marathi | 1,33x | 1,82x | 5,05x |

La model card indica ademas que la evaluacion completa, incluidas las lenguas en las que pierde, esta en el repositorio.

## Requisitos de hardware

- No requiere GPU: es un tokenizador de CPU y su coste computacional es despreciable frente a un modelo neuronal.
- No consume VRAM; funciona en memoria RAM con un fichero de vocabulario de decenas de miles de entradas (32.768 tokens).
- Cabe en cualquier maquina, incluidos portatiles y entornos de contenedor de pocos cientos de MB.
- Despliegue directo con `transformers.AutoTokenizer` y compatible con `endpoints_compatible` (Hugging Face Inference Endpoints) segun los tags del repositorio.
- No aplica cuantizacion, vLLM, llama.cpp, Ollama ni TGI para el tokenizador en si; se puede usar como tokenizador asociado a modelos desplegados en esos motores si se configura manualmente.
- Latencia y throughput no estan publicados.

## Comparativa con modelos similares

No hay benchmark comparativo con otros tokenizadores de 32.768 tokens especificos para indicos en la informacion disponible; la unica comparacion publicada es la tabla de FLORES-200 frente a los tokenizadores de GPT-4o (o200k) y GPT-4 (cl100k) mostrada en la seccion de benchmarks.

## Limitaciones y advertencias

- No cubre seis lenguas oficiales de India (gujarati, kannada, malayalam, punyabi, odia y urdu): para esos idiomas el texto se segmenta en bytes y el ratio de tokens empeora drasticamente.
- El corpus de entrenamiento es limitado en dominio: Wikipedia y FineWeb-2 `hin_Latn`; el rendimiento en generos tecnicos, juridicos o coloquiales no esta evaluado en la informacion disponible.
- El rendimiento en idioma Telugu es peor que el de GPT-4o (1,65x frente a 1,93x de GPT-4o, pero con menor margen que otros idiomas).
- Los ratios se midieron sobre FLORES-200 devtest; dominios fuera de ese conjunto no estan reportados.
- Es un artefacto con 0 descargas y 0 likes en el momento de la consulta, sin uso en produccion documentado.
- Aunque la licencia MIT permite uso comercial, los datos de entrenamiento tienen atribucion y condiciones (CC BY-SA 4.0 para Wikipedia y ODC-BY 1.0 para FineWeb-2) que conviene revisar en `data/corpus/SOURCES.md` antes de redistribuir derivados.
- El tokenizador no incluye cabecera de modelo, pesos ni configuracion de arquitectura: cualquier intento de cargarlo con `AutoModel` fallara; debe usarse con `AutoTokenizer`.

## Enlaces

- Hugging Face: https://huggingface.co/aviwork/tokenforge-32k
- Repositorio `tokenforge`: https://github.com/Aviral02git/tokenforge
