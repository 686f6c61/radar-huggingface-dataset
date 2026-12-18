# kurcontko/indor-tokenizer-256k-v2.9

## Resumen

Indor Tokenizer 256K V2.9 es un tokenizador de tipo Unigram con un vocabulario de 262 144 entradas, publicado por el usuario kurcontko bajo licencia Apache 2.0. No es un modelo de lenguaje completo, sino el componente de tokenizacion que se usa junto a un modelo de lenguaje: convierte texto en identificadores y viceversa. Su interes principal es que esta disenado especificamente para codigo, JSON y function calling, con reglas de segmentacion de numeros y tokens especiales propios del ecosistema Indora.

La version 2.9 es un hibrido del tokenizador Indora V2.8 256K y del tokenizador CILLM-Splot Multi 256K de ciborro. Del vocabulario final, el 49,9 % (130 720 entradas) es comun a ambos, el 40,2 % (105 443) proviene solo de CILLM, el 9,1 % (23 933) solo de Indora V2.8 y un 0,8 % (2 048) son fragmentos nuevos de esquemas de herramientas extraidos del dataset Toucan-1.5M. En total, el 90,1 % del vocabulario (236 163 entradas) coincide con CILLM en contenido de token, aunque los IDs y pesos pueden diferir.

Es relevante ahora porque los tokenizadores orientados a JSON y tool calling reducen el numero de tokens necesarios para representar llamadas a funciones y estructuras de datos, lo que afecta directamente al coste y a la latencia en pipelines de agentes. Ademas, el cambio de 107 491 IDs respecto a la version 2.8 obliga a re-codificar los datos antes de entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica; vocabulario de 262 144 entradas) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo al que se acople) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | pl, en, de, es, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer de Hugging Face (libreria transformers); tamano del repo 0.0 GB |

## Arquitectura y entrenamiento

El tokenizador emplea segmentacion Unigram, un modelo probabilistico de vocabulario que asigna probabilidades a cada subunidad y elige la segmentacion mas probable para una cadena de texto. Mantiene las reglas de division de numeros y los tokens especiales de Indora V2.8. El vocabulario se construye por fusion de dos fuentes: Indora V2.8 256K y CILLM-Splot Multi 256K, mas 2 048 fragmentos nuevos de esquemas de herramientas procedentes del dataset Toucan-1.5M.

No se dispone de informacion sobre el corpus de entrenamiento del tokenizador (numero de tokens, composicion del dataset ni proceso de ajuste). La model card indica que la comparacion con CILLM se hace sobre el contenido de los tokens, no sobre sus IDs ni pesos, y que respecto a V2.8 se modifican 107 491 IDs, por lo que recomienda re-codificar los datos antes de entrenar y consultar el archivo `id_map.json`. Tambien advierte de usar `uint32` o un tipo mas ancho para almacenar los IDs.

## Capacidades

- Tokenizacion y detokenizacion de texto en polaco, ingles, aleman, espanol y frances.
- Segmentacion optimizada para codigo y JSON, con reglas especificas de division de numeros.
- Soporte de function calling y esquemas de herramientas, con 2 048 fragmentos nuevos de esquemas procedentes de Toucan-1.5M.
- Tokens especiales propios del ecosistema Indora.
- Round-trip verificado en la model card: `encode` seguido de `decode` con `skip_special_tokens=False` reproduce exactamente la cadena de entrada.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas; solo transforma texto en IDs y viceversa.

## Casos de uso

- Tokenizacion de prompts y respuestas en pipelines de agentes: el tokenizador representa llamadas a funciones y objetos JSON con menos tokens que un tokenizador generalista, lo que reduce coste y latencia en conversaciones multi-turno con tool calling.
- Preprocesado de datasets de codigo y JSON para entrenamiento: al estar orientado a codigo y estructuras de datos, permite construir corpus de entrenamiento con una segmentacion mas eficiente de literales, claves y numeros.
- Serializacion de esquemas de herramientas en sistemas de function calling: los 2 048 fragmentos nuevos de esquemas de Toucan-1.5M estan pensados para representar definiciones de herramientas de forma compacta.
- Tokenizacion multilingue en entornos europeos: cubre polaco, ingles, aleman, espanol y frances, adecuado para aplicaciones con usuarios en esos cinco idiomas.
- Integracion en modelos Indora: es el tokenizador de referencia para el ecosistema Indora V2.8/V2.9, por lo que se usa al cargar o entrenar modelos de esa familia.
- Validacion de round-trip en pruebas de integracion: el ejemplo de la model card con `Łódź` y `FX-000123` sirve como test de regresion para verificar que la tokenizacion y detokenizacion son exactas antes de desplegar un pipeline.
- Migracion desde V2.8: con el archivo `id_map.json` se pueden remapear datasets y checkpoints existentes al nuevo espacio de IDs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador, las metricas habituales de modelos de lenguaje (MMLU, HumanEval, GSM8K) no aplican; no se proporcionan datos de compresion, fertilidad por idioma ni comparativas de longitud de secuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador Unigram de 262 144 entradas ocupa del orden de unos pocos MB en memoria y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU: el tamano del repositorio es de 0.0 GB.
- Opciones de despliegue: libreria `transformers` de Hugging Face con `AutoTokenizer.from_pretrained` y `trust_remote_code=False`; tambien es compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indor Tokenizer 256K V2.9 | 262 144 | Unigram | pl, en, de, es, fr | Apache 2.0 | Hugging Face (kurcontko) |
| Indora V2.8 256K | 256 000 (aprox., segun nombre) | Unigram | no disponible | no disponible | Hugging Face |
| CILLM-Splot Multi 256K | 256 000 (aprox., segun nombre) | no disponible | no disponible | no disponible | Hugging Face (ciborro) |

No se dispone de datos de rendimiento ni de fertilidad comparada entre estos tokenizadores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razonamiento ni codigo; solo tokeniza y detokeniza.
- Cambio de 107 491 IDs respecto a V2.8 256K: cualquier dataset o checkpoint codificado con la version anterior debe re-codificarse antes de entrenar o inferir; se recomienda consultar `id_map.json`.
- Los IDs deben almacenarse en `uint32` o un tipo mas ancho; usar tipos menores provoca desbordamiento.
- La coincidencia del 90,1 % con CILLM es de contenido de token, no de IDs ni pesos; no se pueden intercambiar IDs entre tokenizadores sin remapeo.
- Cobertura linguistica limitada a cinco idiomas (pl, en, de, es, fr); el rendimiento en otros idiomas no esta documentado.
- No se han publicado datos sobre sesgos, comportamiento con texto fuera de dominio ni calidad de segmentacion en idiomas no listados.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-256k-v2.9
- Tokenizador CILLM-Splot Multi 256K (fuente): https://huggingface.co/ciborro/CILLM-Splot-Multi-256K/tree/81acd16be66b0c029c566a34d78123ca4e622444
- Dataset Toucan-1.5M (fuente de fragmentos de esquemas): https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M/tree/0df3cf37f2abefb380370cfb02eabea2a35ae782
- Archivos referenciados en la model card: `id_map.json`, `build.json`, `NOTICE`, `LICENSE` (en el repositorio de Hugging Face)
