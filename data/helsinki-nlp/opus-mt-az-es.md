# Helsinki-NLP/opus-mt-az-es

## Resumen

`Helsinki-NLP/opus-mt-az-es` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion de la Universidad de Helsinki (Helsinki-NLP), que traduce de azerbaiyano (az) a espanol (es). Pertenece a la familia de modelos de traduccion del Tatoeba-Challenge, publicados en 2020 y portados a la libreria `transformers` en 2022.

El modelo resuelve el problema de la traduccion automatica bidireccional limitada para un par de idiomas de bajos recursos: el azerbaiyano es una lengua turquica hablada principalmente en Azerbaiyan, y su disponibilidad de datos paralelos con el espanol es muy reducida. OPUS-MT ofrece una alternativa abierta y ligera frente a los grandes sistemas comerciales de traduccion.

Es relevante por su licencia permisiva (Apache-2.0), su tamano reducido (repo de 0,6 GB) y su compatibilidad directa con `transformers`, lo que permite desplegarlo en hardware modesto. La arquitectura es un transformer encoder-decoder con preprocesado SentencePiece (spm4k) y normalizacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-align) |
| Parametros totales | no disponible (pesos originales: no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible (pesos PyTorch/TensorFlow originales) |
| Idiomas soportados | azerbaiyano (az, aze_Latn) como origen; espanol (es, spa) como destino |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (safetensors/bin via `transformers`) y TensorFlow (`tf`); repo ~0,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `transformer-align`, es decir, un transformer encoder-decoder con atencion alineada, entrenado para el par azerbaiyano-espanol. El preprocesado incluye normalizacion de texto y tokenizacion con SentencePiece con vocabularios de 4k (`spm4k,spm4k`), tanto para origen como para destino. El modelo es monolingue en ambos lados (`src_multilingual: False`, `tgt_multilingual: False`), lo que simplifica el entrenamiento pero limita su cobertura a este par concreto.

Los datos de entrenamiento provienen del proyecto OPUS y del Tatoeba-Challenge. El modelo fue entrenado el 16 de junio de 2020 y portado a `transformers` el 21 de agosto de 2020. No se documenta en la model card el numero total de tokens ni si hubo etapas de refinamiento como RLHF o DPO (en traduccion, lo habitual es entrenamiento supervisado sobre corpus paralelos). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio pipeline OPUS-MT.

## Capacidades

- Traduccion de texto de azerbaiyano a espanol a nivel de frase o documento particionado en frases.
- Generacion de texto traducido con `text2text-generation`.
- Compatibilidad con el pipeline `translation` de `transformers`.
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Normalizacion de texto de entrada y delimitacion por SentencePiece.
- No soporta tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido.
- No incluye etiquetas think ni modo de pensamiento.
- Soporte multilingue limitado: solo par az -> es (no bidireccional en un mismo modelo; existe el par inverso es-az como modelo separado).

## Casos de uso

- **Traduccion de contenido informativo azerbaiyano**: articulos, notas de prensa y comunicados en azerbaiyano pueden traducirse al espanol para cobertura editorial o monitorizacion de medios. El modelo es ligero y adecuado para lotes de documentos cortos.
- **Localizacion de interfaces y microcopy**: cadenas cortas de UI, mensajes de error y etiquetas de aplicaciones pueden procesarse mediante el pipeline `translation` con coste de inferencia muy bajo.
- **Investigacion en traduccion automatica para lenguas de bajos recursos**: el modelo sirve como linea base reproducible (con BLEU y chr-F publicados) para comparar con sistemas mas grandes o con enfoques NMT posteriores sobre el par az-es.
- **Subtitulado o transcripcion traducida**: al traducir frases individuales, puede integrarse en un pipeline de transcripcion de audio en azerbaiyano combinado con un ASR, generando subtitulos en espanol.
- **Preseleccion y enriquecimiento de corpus Tatoeba**: los archivos de traduccion de test set publicados por OPUS-MT permiten validar consistencia en proyectos de corpus paralelos; el modelo sirve para generar candidatos en pipelines de minado de datos.
- **Moderacion de contenido en entornos multilingues**: deteccion de texto en azerbaiyano traducido al espanol para aplicar clasificadores de seguridad solo entrenados en espanol.
- **Soporte al cliente bilingue az-es**: traduccion de tickets o correos electrónicos breves a espanol para que agentes que no dominan el azerbaiyano puedan gestionarlos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test Tatoeba:

| Testset | BLEU | chr-F | Brevity penalty | Ref len |
|---|---|---|---|---|
| Tatoeba-test.aze.spa | 11.8 | 0.346 | 1.0 | 1144.0 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores son relativamente bajos, coherentes con el escaso paralelismo disponible para este par de idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del repositorio es ~0,6 GB, lo que sugiere un modelo de decenas de millones de parametros (no disponible el número exacto). Cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; se han usado ampliamente en CPU y en hardware modesto (T4, GTX 16xx, RTX 3060 o superior sobran).
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (`pipeline("translation")`), endpoints inferencia de Hugging Face; no se documenta GGUF ni soporte nativo en llama.cpp/Ollama, aunque el modelo PyTorch puede convertirse externamente.
- Latencia y throughput estimados: no disponibles de forma publicada; por el tamano del modelo, la inferencia es de milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Direccion | Arquitectura | Contexto | BLEU (Tatoeba az-es) | Licencia |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-az-es | az -> es | Transformer encoder-decoder | no disponible | 11.8 | Apache-2.0 |
| Helsinki-NLP/opus-mt-es-az | es -> az | Transformer encoder-decoder | no disponible | no disponible en esta ficha | Apache-2.0 |
| NLLB-200 (Meta) | multilingue | Transformer encoder-decoder | 512 tokens (aprox.) | no disponible en esta ficha | CC-BY-NC-4.0 (restriccion comercial) |
| M2M-100 (Meta) | multilingue | Transformer encoder-decoder | 1024 tokens (aprox.) | no disponible en esta ficha | MIT (pesos) |

Comparativamente, OPUS-MT ofrece ventajas claras en licencia (Apache-2.0, sin restricciones de uso comercial) y huella de recursos, a cambio de BLEU mas bajo y cobertura limitada a un par de idiomas. Los modelos multilingues como NLLB-200 cubren muchos mas idiomas y suelen obtener mejor calidad en pares de bajos recursos, pero tienen mayor requisito de hardware y, en el caso de NLLB, una licencia no comercial.

## Limitaciones y advertencias

- La calidad medida (BLEU 11.8, chr-F 0.346) es baja, lo que implica errores frecuentes en frases largas, terminologia tecnica y matices.
- Riesgo de alucinacion y de omision de contenido en textos ambiguos o ruidosos; la normalizacion puede alterar nombres propios y entidades.
- El modelo solo traduce azerbaiyano escrito en alfabeto latino (`aze_Latn`); no cubre variantes en cirilico ni otras formas de escritura.
- Contexto limitado al de la arquitectura transformer encoder-decoder original; el documento no especifica un numero exacto de tokens. Fragmentar el texto es practica recomendada.
- No es un modelo universal: no sirve para traducir desde o hacia otros idiomas, ni para tareas de generacion libre, razonamiento o codigo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del corpus subyacente si el proyecto tiene requisitos de atribucion.
- Los resultados de test son de 2020 y sobre un test set pequeno (ref_len 1144); la variabilidad estadistica es alta y las cifras no deben extrapolarse a dominios especializados.
- No se han publicado datos de sesgo; al entrenarse sobre OPUS/Tatoeba, hereda sesgos y distribucion de dominios de esos corpus (contemporaneos, mayoritariamente traducidos por humanos en contextos variados).

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-az-es
- README OPUS del par: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/aze-spa/README.md
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Pesos originales (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/aze-spa/opus-2020-06-16.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-spa/opus-2020-06-16.test.txt
- Scores: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-spa/opus-2020-06-16.eval.txt
- Publicacion OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
