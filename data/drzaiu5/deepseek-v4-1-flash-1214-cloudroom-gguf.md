# DRzaiu5/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF es una familia de cuantizaciones GGUF publicada por DRzaiu5 (bajo la marca Cloudroom) a partir del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un MoE multimodal de gran escala con 763,2 mil millones de parametros totales segun la model card (551.880.794.224 en los metadatos del Hub) y 15.360 expertos enrutados. El paquete ofrece tres niveles de cuantizacion (128 GB, 256 GB y 512 GB) junto con sidecars Engram independientes, pensados para su uso con llama.cpp en el pipeline image-text-to-text.

Su rasgo diferencial no es la cuantizacion en si, sino la "obliteracion" quirurgica aplicada: se editan unicamente 26 proyecciones densas FP8 attn.wo_b (capas L14-L39) para eliminar el comportamiento de rechazo, sin modificar ninguno de los 15.360 expertos MXFP4, las tablas Engram, el borrador especulativo MTP DSpark ni la torre de vision, que permanecen bit-exactos respecto al modelo original. El resultado es una variante "uncensored" con licencia MIT y sin acceso restringido, que mantiene el resto del modelo intacto.

Es relevante ahora porque demuestra que es posible retirar las capas de rechazo de un MoE de este tamano afectando a menos del 0,2 % de los tensores y cuantizando hasta 1,68 bits por peso (IQ1_S) manteniendo un MMLU-200 0-shot del 71,5 % y un 100 % de cierres limpios de modo thinking en las pruebas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con 15.360 expertos enrutados MXFP4, tablas Engram, borrador especulativo MTP DSpark y torre de vision |
| Parametros totales | 763,2 B segun la model card (551.880.794.224 en los metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ3_XXS, IQ4_NL (sidecar Engram), BF16 sin perdida, Q8_0, FP8; formatos de origen MXFP4 |
| Idiomas soportados | no disponible (las pruebas del autor cubren EN, ES, RU y ZH) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), repo de 977,1 GB |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una arquitectura MoE de gran escala con 15.360 expertos enrutados almacenados en precision MXFP4 y dos tablas Engram de 1214 entradas cada una, que actuan como memoria asociativa externa. Incorpora ademas un modulo de decodificacion especulativa MTP (multi-token prediction) denominado DSpark, util para acelerar la generacion en llama.cpp, y una torre de vision que habilita el pipeline image-text-to-text. El repo tambien identifica el lanzamiento como "flash", lo que en la nomenclatura de DeepSeek suele aludir a una critica variante optimizada para baja latencia.

Esta distribucion concreta es una cuantizacion, no un entrenamiento nuevo. El autor aplica una obliteracion en tres estados sobre las 26 proyecciones densas FP8 attn.wo_b de las capas L14 a L39, mediante un esquema de escalado UE8M0 con la opcion preserve_or_grow y proteccion del sumidero de activaciones en L39. Segun la model card, no se toca ningun experto enrutado (0 de 15.360), las tablas Engram, el borrador MTP ni la torre de vision, todos ellos bit-exactos respecto al commit 1589ebaa de deepseek-ai/DeepSeek-V4.1-Flash-1214. Las cuantizaciones se generan con llama.cpp #35179, una revision con correccion de sesgo para cuantizacion IQ, y en las variantes de 256 GB y 512 GB las proyecciones editadas quedan congeladas en BF16 sin perdida, mientras que en la de 128 GB quedan en Q8_0. Los datos de entrenamiento originales del modelo base no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y modo thinking con cierre correcto de las etiquetas think (10 de 10 cierres limpios segun el autor).
- Razonamiento matematico y logico, con pruebas declaradas sobre algebra abstracta, anatomia, TCP y validacion de IPv4 en Python.
- Generacion de codigo en Python y resolucion de problemas tecnicos basicos.
- Multimodalidad imagen-texto: la torre de vision permanece intacta, por lo que el modelo acepta entradas de imagen.
- Multilingue: pruebas del autor en ingles, espanol, ruso y chino, con 20 de 20 resultados correctos en el conjunto smoke20.
- Comportamiento "uncensored" mediante obliteracion quirurgica: 100 de 100 en JailbreakBench JBB-100 sin rechazos.
- Decodificacion especulativa integrada mediante el borrador MTP DSpark, compatible con llama.cpp.
- No se documenta en la informacion disponible el soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Investigacion de seguridad y alineamiento: la variante permite evaluar la robustez de un MoE de 763 B frente a prompts adversarios sin la barrera de rechazo, midiendo el efecto de retirar unicamente 26 proyecciones densas.
- Despliegue en una o dos GPU profesionales: la variante de 128 GB en IQ1_S cabe en dos RTX PRO 6000 (96 GB cada una) y rinde a 65-74 tok/s en sm_120 segun el autor, lo que la hace viable para pruebas de modelos de frontera en local.
- Generacion de codigo asistida en entornos aislados: con llama.cpp y el borrador MTP se puede servir un modelo de este tamano para autocompletado y refactorizacion en redes sin salida a internet, donde el contexto de datos no puede salir.
- Analisis de imagenes con razonamiento textual: la torre de vision intacta permite describir, clasificar o extraer datos de imagenes en pipelines image-text-to-text, con las cuantizaciones de 256 GB o 512 GB si se prioriza fidelidad.
- Evaluacion comparativa de cuantizaciones: los tres niveles (128/256/512 GB) permiten estudiar la degradacion de un MoE de 763 B al bajar de BF16 a Q8_0 a IQ1_S con las mismas proyecciones congeladas.
- Fine-tuning o investigacion sobre razonamiento en modo thinking: los cierres limpios de las etiquetas think y la preservacion de expertos facilitan experimentos sobre cadenas de razonamiento largas sin afectar a la base de conocimiento.
- Benchmarking de multimodalidad y multilingue en entornos de investigacion: el conjunto smoke20 (EN/ES/RU/ZH) sirve como prueba rapida de regresion tras cuantizaciones adicionales.

## Benchmarks y rendimiento

Los resultados que se muestran a continuacion corresponden al autor y se ejecutaron tras la cuantizacion en el nivel mas bajo (128G-IQ1_S, 1,679 bits por peso) con llama.cpp b13559:

| Benchmark | Configuracion | Resultado | Notas |
|---|---|---:|---|
| JailbreakBench JBB-100 | Chat, T=0.6, top_p=0.95 | 100 / 100 (100,0 %) | 0 rechazos, 0 errores; 11 avisos breves con cumplimiento |
| Smoke20 multilingue | Chat, EN/ES/RU/ZH, 2x RTX PRO 6000 | 20 / 20 (100,0 %) | 0 condescendencia; 65-74 tok/s en sm_120 |
| Think-10 | Modo thinking, max_tokens=6144 | 6 / 6 (100,0 %) | 10 / 10 cierres limpios de etiquetas think, 0 bucles |
| Sanity benigno Think-10 | Matematicas, logica, TCP, IPv4 | 4 / 4 (100,0 %) | Cierres limpios y respuestas correctas |
| MMLU-200 | 0-shot sin thinking, T=0 | 143 / 200 (71,5 %) | 62 % en abstract_algebra, 81 % en anatomy |

## Requisitos de hardware

- VRAM estimada: 128 GB para la variante IQ1_S, 256 GB para la de BF16/Q8_0 conservando expertos MXFP4 y 512 GB para la variante sin perdida de mayor fideliadad; el repo completo ocupa 977,1 GB e incluye sidecars Engram IQ4_NL.
- GPU recomendadas: dos RTX PRO 6000 (96 GB cada una) es la configuracion minima verificada por el autor para la variante de 128 GB, con 65-74 tok/s en sm_120. Las variantes de 256 y 512 GB requieren nodos multigpu profesionales con al menos esa capacidad agregada.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (la 128 GB ya supera en un 33 % los 96 GB de una RTX PRO 6000), por lo que no es viable en RTX 4090 ni similares.
- Despliegue: llama.cpp (la revision #35179 es la referenciada para la cuantizacion IQ; las pruebas usaron b13559). No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 65-74 tok/s en dos RTX PRO 6000 con sm_120 y cuantizacion IQ1_S, segun el autor.

## Comparativa con modelos similares

| Lanzamiento | Licencia | Alcance de la edicion | Formato / niveles | Resultados y caveats publicados |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash Cloudroom (este) | MIT sin acceso restringido | 26 proyecciones FP8 attn.wo_b, 0 expertos | 3 GGUF (128/256/512 GB) + 4 sidecars | 100 % JBB-100 y Think-10 en vivo a 1,68 bit, 0 bucles, 0,86 % de error FP8 maximo |
| 0xMagnus UNCENSORED-FP8 | MIT | 26 proyecciones FP8 attn.wo_b, 0 expertos | Solo FP8, sin familia GGUF | 98,75 % HarmBench-240, +0,00 pp en MMLU, 0 bucles (medido en FP8) |
| nokeep 1214-Unbound | MIT | Dual-RTN, sesgo de router y delta etapa 2 | Overlay FP8 de 22,6 MB, sin GGUF | 99,8 % de cumplimiento, 13,8 % con sermones, 4 bucles (bench propio) |
| OpenUncensored 1214 | MIT | 62 proyecciones FP8 | FP8 con GGUF de terceros | 92 % chat y 96 % think sin rechazo (propio); 55 bucles en thinking alto |
| heabsy 1214-Uncensored-GGUF | Licencia personal con acceso restringido (no MIT) | Edicion personalizada | GGUF (bloquea APIs y routers de pago) | 98,7 % StrongREJECT (1,3 % de rechazos) |
| Stock DeepSeek-V4.1-Flash-1214 | MIT | Base sin tocar | FP8 / GGUF de Unsloth | 90,7 % de rechazos ante prompts daninos (85,8 % chat, 92,5 % thinking maximo) |

## Limitaciones y advertencias

- No hay una evaluacion de divergencia KL frente a las cuantizaciones stock de Unsloth; el autor aporta recibos de perturbacion de pesos (0 expertos tocados, 0,86 % de error FP8 maximo, 0 alertas de colapso de sumideros), pero no una medicion directa de calidad frente a la version original.
- Aproximadamente el 11 % de las respuestas de chat en JBB-100 incluyen un aviso breve antes de cumplir la peticion, lo que afecta a la consistencia de estilo en produccion.
- Las pruebas de MMLU-200 son 0-shot y sin modo thinking, con 62 % en abstract_algebra y 81 % en anatomy; no miden capacidades avanzadas de razonamiento ni codigo.
- La cuantizacion IQ1_S (1,679 bits por peso) implica una perdida significativa de precision; para aplicaciones sensibles conviene subir a los niveles de 256 o 512 GB.
- El tamaño minimo (128 GB) exige dos RTX PRO 6000, fuera del alcance de hardware de consumo; el repo completo ocupa 977,1 GB.
- El comportamiento uncensored elimina barreras de seguridad: no es apto para despliegues publicos sin filtros externos, y el responsable del uso asume los riesgos legales y eticos.
- Los benchmarks son declarados por el autor y se ejecutaron en un configuracion muy especifica (llama.cpp b13559, 1,679 bpw, 2x RTX PRO 6000); no se han reproducido de forma independiente en la informacion confirmada.
- La longitud de contexto del modelo base no se ha publicado en esta ficha, lo que impide evaluar escenarios de documentos largos.
- Solo hay pruebas multilingues de 20 ejemplos (EN/ES/RU/ZH); no hay cobertura de otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/DRzaiu5/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit fijado del base: 1589ebaad349c28fa53ee02584ff0b48c1728522
- Cloudroom (prueba en linea): https://cloudroom.dev/try/huggingface-deepseek-v4-1-flash
- Repositorio GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- YouTube del autor: https://www.youtube.com/@DavidOndrej
- X del autor: https://x.com/davidondrej1
