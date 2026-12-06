# agbalu/Amrouche-1.3B

## Resumen

Amrouche-1.3B es un modelo de traduccion automatica neuronal especializado en kabyle (taqbaylit, `kab_Latn`), una lengua bereber del norte de Argelia con recursos digitales muy limitados. Lo desarrolla el autor agbalu y parte de `facebook/nllb-200-distilled-1.3B`, sobre el que se ha realizado un ajuste fino supervisado con 544.729 pares de frases paralelas de autoria humana procedentes del corpus AƔBALU, excluyendo los datos web-mined de NLLB. El modelo cubre las cuatro direcciones entre kabyle, ingles y frances.

La relevancia del modelo reside en que mejora de forma sustancial al NLLB-200 base en todas las direcciones, con especial incidencia en la generacion hacia kabyle: +4,81 chrF++ y +40,3 % de BLEU relativo en ingles a kabyle, y +4,22 chrF++ y +32,5 % en frances a kabyle. Ademas, elimina la brecha ortografica que presenta el modelo base, generando de forma nativa los caracteres latinos canonicos del kabyle sin deriva fonetica.

Tecnicamente es un transformer encoder-decoder de tipo M2M100 con 1.161.745.408 parametros totales y una matriz de embeddings recortada de los 256.206 tokens originales de NLLB a los 52.209 tokens activos en el dominio de entrenamiento, lo que reduce el tamano y el consumo de memoria. La model card advierte de que la serie Amrouche-2 sustituye a esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100, via NLLB-200 distilled) |
| Parametros totales | 1.161.745.408 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; existe una version int8 de la generacion posterior, no de este modelo) |
| Idiomas soportados | kab (kab_Latn), en (eng_Latn), fr (fra_Latn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia M2M100, heredado de `facebook/nllb-200-distilled-1.3B`. Se carga con `M2M100ForConditionalGeneration` o `AutoModelForSeq2SeqLM` de `transformers` y no requiere `trust_remote_code`. La innovacion estructural principal es el recorte del vocabulario: la tabla de embeddings se reduce de 256.206 a 52.209 tokens activos en el dominio de entrenamiento, lo que reduce el tamano del modelo y el coste de memoria. Como consecuencia, los identificadores de token deben remapearse en inferencia mediante el fichero `keep.json` que acompana a los pesos.

El ajuste fino se realizo sobre 544.729 pares de frases paralelas de autoria humana del corpus AƔBALU, sin incluir datos web-mined de NLLB. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. Si se documenta un normalizador ortografico versionado de AƔBALU, usado en la evaluacion para corregir la corrupcion de homoglifos presente en el 16,2 % de la referencia `kab_Latn` de FLORES+.

## Capacidades

- Traduccion bidireccional directa entre kabyle e ingles, y entre kabyle y frances.
- Traduccion mediante pivote: para lenguas fuera de ingles y frances, se traduce al ingles con NLLB-200 estandar y despues al kabyle con Amrouche-1.3B.
- Generacion nativa de ortografia kabyle canonica: produce los caracteres `ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ` sin deriva fonetica ni sustituciones por homoglifos.
- Traduccion por lotes con padding mediante la API estandar de `transformers`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito: es un modelo puramente de traduccion.
- Capacidades multilingues limitadas a los tres idiomas declarados; no cubre arabe estandar moderno (esa direccion llega con la serie Amrouche-2).

## Casos de uso

- Traduccion de documentacion oficial y material administrativo del frances al kabyle: el modelo obtiene 34,43 chrF++ y 8,39 BLEU en `fra → kab`, lo que lo hace adecuado para borradores que un revisor humano valide antes de su publicacion.
- Localizacion de interfaces y contenido web al kabyle: con 36,34 chrF++ en `eng → kab`, permite generar cadenas de interfaz y textos de ayuda con una calidad muy superior al NLLB base, reduciendo el esfuerzo de postedicion.
- Subtitulado y traduccion de contenido audiovisual: la traduccion por lotes con `padding=True` permite procesar segmentos de subtitulos en bloque, y la salida ortograficamente consistente evita errores de caracteres en los ficheros de subtitulos.
- Preservacion y difusion del patrimonio linguistico: traduccion de textos literarios, cuentos tradicionales y material educativo del kabyle al frances o al ingles (46,25 y 45,10 chrF++ respectivamente) para publicaciones bilingues.
- Traduccion pivote para comunidades de la diaspora: un usuario que escriba en una lengua sin par directo con el kabyle puede pasar por ingles con NLLB-200 y despues usar Amrouche-1.3B para el tramo final, segun la estrategia de pivoting documentada por el autor.
- Investigacion en lenguas de bajos recursos: el modelo sirve como punto de partida y referencia de evaluacion para experimentos de ajuste fino en bereber, con un corpus de 544.729 pares y una metodologia de evaluacion reproducible sobre FLORES+ devtest.
- Generacion de corpus paralelos sinteticos: traduccion masiva de texto en ingles o frances a kabyle para ampliar datasets de entrenamiento de modelos posteriores, con la salvedad de que la salida debe filtrarse por calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES+ devtest con referencia `kab_Latn` corregida ortograficamente. Las metricas del model-index figuran como no verificadas.

| Direccion | chrF++ (NLLB base → Amrouche) | BLEU (NLLB base → Amrouche) | Ganancia relativa de BLEU |
|---|---|---|---|
| eng → kab | 31,53 → 36,34 (+4,81) | 7,74 → 10,86 | +40,3 % |
| fra → kab | 30,21 → 34,43 (+4,22) | 6,33 → 8,39 | +32,5 % |
| kab → eng | 44,60 → 46,25 (+1,65) | 23,06 → 25,29 | +9,7 % |
| kab → fra | 42,00 → 45,10 (+3,10) | 19,46 → 22,10 | +13,6 % |

Datos adicionales aportados en la model card:

| Condicion | NLLB-1.3B base | Amrouche-1.3B |
|---|---|---|
| Brecha ortografica eng → kab (chrF++) | +0,17 | 0,00 |
| Brecha ortografica fra → kab (chrF++) | +0,19 | 0,00 |
| BLEU eng → kab frente a baseline publicado de NLLB (6,2) | 6,02 en `nllb-200-distilled-600M` bajo el mismo harness | 10,86 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 2,3-2,5 GB solo para pesos, mas overhead de activaciones y tokenizador; un presupuesto practico de 4-6 GB de VRAM es suficiente para lotes pequenos.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 sin problemas; tambien en GPUs de 8 GB con lotes moderados.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S; tambien funciona correctamente en T4 y L4 para servicio de baja concurrencia.
- Despliegue: `transformers` con PyTorch es la via documentada; el modelo es compatible con `AutoModelForSeq2SeqLM` y `M2M100ForConditionalGeneration`. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI en la informacion disponible; el remapeo de vocabulario mediante `keep.json` complica el uso en servidores que no ejecuten codigo de preprocesado personalizado.
- Inferencia en CPU: viable por el tamano del modelo, aunque no se publican cifras de latencia ni throughput. La model card de la generacion posterior Amrouche-2-CT2-int8 reporta 155-206 ms y aceleraciones de 4,9x-7,1x en CTranslate2 int8, pero esos datos corresponden a otros modelos, no a Amrouche-1.3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | chrF++ eng → kab (FLORES+) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amrouche-1.3B | 1,16 B | no disponible | kab, en, fr | 36,34 | Apache 2.0 | Hugging Face |
| facebook/nllb-200-distilled-1.3B | 1,3 B | no disponible | 200 lenguas, incl. kab | 31,53 | CC-BY-NC 4.0 | Hugging Face |
| facebook/nllb-200-distilled-600M | 600 M | no disponible | 200 lenguas, incl. kab | no disponible (6,02 BLEU en eng → kab bajo el mismo harness) | CC-BY-NC 4.0 | Hugging Face |
| Amrouche-2-1.3B (sucesor) | 1,37 B | no disponible | kab, en, fr, arb | 38,22 chrF++ macro en seis direcciones | no disponible en la informacion | Hugging Face |

La diferencia clave frente a NLLB-200 es la licencia: Amrouche-1.3B es Apache 2.0, lo que permite uso comercial, mientras que las variantes NLLB-200 se distribuyen bajo CC-BY-NC 4.0. El sucesor Amrouche-2-1.3B mejora la calidad (38,22 chrF++ macro), conserva el vocabulario completo de 256.206 tokens, anade arabe estandar moderno y elimina el remapeo con `keep.json`.

## Limitaciones y advertencias

- Modelo sustituido: la model card indica explicitamente que la serie Amrouche-2 reemplaza a Amrouche-1.3B; para nuevos desarrollos conviene evaluar el sucesor.
- Fuera de alcance la traduccion directa de kabyle a lenguas distintas del ingles y el frances; el autor recomienda pivotar via `kab → eng`.
- No certificado para traducciones de seguridad critica, clinicas o legalmente vinculantes sin revision humana cualificada.
- El recorte de vocabulario a 52.209 tokens provoca sustituciones por `<unk>` en tokens fuera del dominio de entrenamiento; es necesario aplicar el remapeo con `keep.json` y gestionar el token de desconocido.
- Riesgo de alucinacion y de omision de contenido en textos de entrada muy alejados del dominio del corpus AƔBALU (frases paralelas de autoria humana); no se documenta comportamiento en documentos largos ni en generacion libre.
- La longitud de contexto no esta documentada; no debe asumirse la ventana completa de NLLB-200 sin verificacion empirica.
- No se han publicado analisis de sesgos; al ser un modelo de traduccion, puede reproducir sesgos presentes en el corpus de entrenamiento.
- Las metricas del model-index figuran como no verificadas (`verified: false`); los resultados proceden del propio autor.
- El rendimiento en kabyle depende de la variedad y la ortografia: la evaluacion usa una referencia corregida ortograficamente, y el modelo esta optimizado para la ortografia latina canonica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Amrouche-1.3B
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-1.3B
- Sucesor Amrouche-2-1.3B: https://huggingface.co/agbalu/Amrouche-2-1.3B
- Sucesor Amrouche-2-600M: https://huggingface.co/agbalu/Amrouche-2-600M
- Version int8 Amrouche-2-1.3B-CT2-int8: https://huggingface.co/agbalu/Amrouche-2-1.3B-CT2-int8
- Version int8 Amrouche-2-600M-CT2-int8: https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8
