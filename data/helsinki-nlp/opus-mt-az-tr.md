# Helsinki-NLP/opus-mt-az-tr

## Resumen

`Helsinki-NLP/opus-mt-az-tr` es un modelo de traduccion automatica neuronal unidireccional del azerbaiyano (escritura latina, `aze_Latn`) al turco (`tur`), desarrollado por el grupo de investigacion Helsinki-NLP en el marco del proyecto OPUS-MT. Pertenece a la familia de modelos entrenados para el Tatoeba Challenge, que busca cubrir pares de idiomas con pocos recursos mediante tecnicas de entrenamiento bilinguie alineado.

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder con tokenizacion SentencePiece, con preprocesado de normalizacion de texto. Su objetivo es resolver la traduccion de un par de lenguas turanicas muy cercanas (azerí y turco comparten gramatica aglutinante y gran parte del lexico), donde los sistemas genericos suelen tener cobertura desigual.

Es relevante porque ofrece una solucion ligera, de licencia permisiva (Apache 2.0) y lista para usar en `transformers`, con un tamano de repositorio de unos 0,6 GB, lo que permite desplegarlo en hardware modesto. El checkpoint se entreno en 2020 y su unica metrica publicada es BLEU 24,4 y chrF 0,529 sobre el conjunto de prueba Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, tipo `transformer-align`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | azerbaiyano (az, `aze_Latn`) como origen; turco (tr, `tur`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch/TensorFlow para `transformers`; pesos originales en ZIP (`opus-2020-06-16.zip`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian (denominado `transformer-align` en la model card), entrenado especificamente para el par azerbaiyano-turco dentro del Tatoeba Challenge. El preprocesado consistente en normalizacion de texto y tokenizacion SentencePiece con vocabularios `spm4k` (4.000 unidades subword) tanto en origen como en destino. El modelo es monotilingue en ambos extremos (`src_multilingual: False`, `tgt_multilingual: False`), es decir, esta especializado exclusivamente en esta direccion de traduccion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de ajuste fino con RLHF o DPO. La fecha de entrenamiento registrada es el 16 de junio de 2020 y la model card indica que los pesos originales proceden del repositorio Tatoeba-MT del grupo OPUS. El punto de control portado a `transformers` corresponde a los commits de Helsinki-NLP y transformers indicados en la model card.

## Capacidades

- Traduccion automatica de texto de azerbaiyano a turco, en modalidad `text2text-generation`.
- Trabaja con oraciones independientes; soporta traduccion por lotes a traves de la API de `transformers`.
- Uso de tokenizacion SentencePiece con modelo `spm4k` en origen y destino.
- No dispone de capacidades de vision, audio, razonamiento agentico, tool calling ni generacion de codigo.
- No es un modelo multilingue general: solo cubre el par `az -> tr`.

## Casos de uso

- Localizacion de contenido web azerbaiyano al turco: digitalizacion y traduccion de paginas, articulos o fichas de producto desde azerbaiyano a turco para mercados de habla turca, aprovechando la cercania entre ambas lenguas.
- Traduccion de documentos administrativos o legales azerbaiyanos: util como primera capa de traduccion en flujos de despacho donde el turco actua como lengua puente para revisores humanos.
- Subtitulado y doblaje: traduccion de guiones o subtitulos en azerbaiyano al turco en pipelines de postproduccion, con revision posterior por un traductor nativo.
- Atencion al cliente en centros de contacto regionales: traduccion automatica de consultas en azerbaiyano hacia turco para que un agente turcofono pueda atenderlas, dado el bajo coste computacional del modelo.
- Preservacion y difusion documental: traduccion masiva de catalogos, archivos y prensa historica digitalizada en azerbaiyano para publicos turcohablantes.
- Pipeline de investigacion en NLP: como modelo base para experimentos de comparacion entre familias Marian y otros sistemas en el par aze-tur, o como baseline en evaluacion de traduccion de pares de bajos recursos.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son:

| Conjunto de prueba | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.aze.tur | 24,4 | 0,529 |

Otros datos recogidos en la model card: `brevity_penalty` de 0,956 y `ref_len` de 5.380,0. No se han publicado resultados de benchmarks adicionales (como FLORES-200 o WMT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB, por lo que el modelo cabe comodamente en GPUs con 2-4 GB de VRAM en precision completa (fp32) y en menos de 2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) y GPUs de servidor (A10, A100, H100) por encima de las necesidades reales del modelo.
- Cabe en GPU consumer y tambien en CPU para cargas por lotes modestas; en CPU, la latencia puede ser de decenas de milisegundos por frase, aunque no se han publicado medidas oficiales.
- Opciones de despliegue: `transformers` (PyTorch o TensorFlow), inferencia via `pipeline("translation")`; tambien puede exportarse a ONNX o ejecutarse con servidores de inferencia tipo TGI, aunque su compatibilidad con `llama.cpp` u Ollama no aplica al no ser un modelo GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Direccion | Parametros | Contexto | Renderimiento | Licencia |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-az-tr | az -> tr | no disponible | no disponible | BLEU 24,4 en Tatoeba (chrF 0,529) | Apache 2.0 |
| Helsinki-NLP/opus-mt-tr-az (si existe) | tr -> az | no disponible | no disponible | no disponible | Apache 2.0 (presunta) |
| NLLB (Meta) | multilingue, incluye az y tr | no disponible aqui | 512 tokens (segun version) | no disponible | CC-BY-NC (segun version) |
| M2M-100 (Meta) | multilingue | 418M / 1,2B (aprox.) | no disponible | no disponible | MIT (segun version) |

No se dispone en la informacion proporcionada de modelos comparables directos con metrics publicados para el par aze-tur mas alla del propio checkpoint. Los datos de la tabla referidos a NLLB y M2M-100 son descripciones generales de categoria, por lo que se indican como no disponibles cuando no se ha podido verificar en esta busqueda.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de azerbaiyano a turco; no sirve para la direccion inversa.
- Limitado a un unico par de idiomas y a la variante latina del azerbaiyano (`aze_Latn`); no cubre azerbaiyano en escritura cirilica ni variantes dialectales.
- No se conocen datos sobre sesgos; alena ser un modelo entrenado sobre corpus Tatoeba y OPUS, con posible predominio de texto escrito, oraciones cortas y dominios generales.
- Riesgo de alucinacion en traduccion no documentado, pero al ser un modelo pequeno entrenado solo en oraciones, es especialmente sensible a entradas muy largas o fuera de dominio.
- No se ha publicado informacion sobre longitud maxima de secuencia; conviene dividir textos largos en frases.
- La licencia Apache 2.0 permite uso comercial, pero el autor pide citar el articulo de OPUS-MT.
- Fecha de entrenamiento de 2020: no ha sido actualizado, por lo que puede quedar rezagado frente a modelos multilingues mas recientes.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-az-tr
- README del modelo en Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/aze-tur/README.md
- Repositorio de pesos originales (ZIP): https://object.pouta.csc.fi/Tatoeba-MT-models/aze-tur/opus-2020-06-16.zip
- Traducciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-tur/opus-2020-06-16.test.txt
- Puntuaciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-tur/opus-2020-06-16.eval.txt
- Articulo de OPUS-MT (DOI): https://doi.org/10.1007/s10579-023-09704-w
