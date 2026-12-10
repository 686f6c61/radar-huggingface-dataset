# mradermacher/Kitchoon-31B-GGUF

## Resumen

Kitchoon-31B-GGUF es la version cuantizada en formato GGUF del modelo Kitchoon-31B, desarrollado originalmente por SubMaroon y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 30.700 millones de parametros orientado especificamente a roleplay (RP) y roleplay erotico (ERP), con etiquetas que indican tecnicas de entrenamiento como "antislop" y "ftpo". El modelo base esta construido sobre la arquitectura Gemma 4, segun la etiqueta "gemma4" de la model card.

Su relevancia practica reside en que ofrece una version ejecutable localmente mediante llama.cpp y derivados, con un abanico amplio de cuantizaciones que van desde Q2_K (12 GB) hasta Q8_0 (32,7 GB). Esto permite desplegar un modelo de 31B en hardware de consumo de gama alta, algo imposible con los pesos en precision completa. El repositorio acumula 2.209 descargas, lo que sugiere una comunidad activa de usuarios de roleplay que buscan alternativas locales a los servicios en la nube.

La informacion disponible es limitada: no se publican datos sobre licencia, idiomas oficiales, contexto ni benchmarks. La model card del cuantizador se centra en los detalles de las cuantizaciones y remite al modelo base para cualquier informacion adicional sobre capacidades o entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Gemma 4, segun etiqueta) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | Ingles (etiqueta "en"; no se detallan mas) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Kitchoon-31B se presenta como un transformer de aproximadamente 30.700 millones de parametros, con la etiqueta "gemma4" que sugiere que deriva de la familia Gemma 4 de Google. La model card del cuantizador no detalla la arquitectura interna (numero de capas, dimensiones, mecanismos de atencion), por lo que no se puede confirmar si incorpora innovaciones como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, las etiquetas "antislop" y "ftpo" indican tecnicas de ajuste fino orientadas a reducir la generacion de texto generico o repetitivo ("slop") y posiblemente un proceso de preferencia (FT/DPO). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF. La orientacion a roleplay y ERP sugiere un ajuste fino sobre datos conversacionales de ficcion y roleplay, pero esto no se confirma en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y narrativa interactiva.
- Roleplay erotico (ERP) segun las etiquetas del modelo.
- Reduccion de "slop" o texto generico mediante la tecnica "antislop".
- Ajuste fino con tecnicas de preferencia ("ftpo") para mejorar la calidad de las respuestas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles; no hay datos de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Roleplay conversacional local: el modelo esta disenado para mantener personajes y narrativas multi-turno; su tamano de 31B y las cuantizaciones Q4 permiten ejecutarlo en una GPU de consumo con 24 GB, ofreciendo privacidad total al no depender de APIs externas.
- Escritura creativa asistida: util para generar dialogos, tramas y descripciones en ficcion interactiva, gracias a su ajuste especifico en roleplay y a la mitigacion de texto generico ("antislop").
- Prototipado de videojuegos narrativos: se puede integrar en motores de juego o plataformas de ficcion interactiva mediante llama.cpp o servidores compatibles con la API de OpenAI (la etiqueta "endpoints_compatible" lo sugiere).
- Investigacion sobre modelos de roleplay: sirve como caso de estudio para evaluar tecnicas de ajuste fino (FTPO, antislop) en modelos de 31B ejecutables localmente.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo local en GGUF, permite procesar conversaciones sensibles sin enviar datos a terceros, adecuado para prototipos de asistentes de ficcion.
- Experimentacion con cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite comparar calidad y rendimiento entre Q2_K y Q8_0 en el mismo hardware para elegir el equilibrio optimo.
- Fine-tuning posterior sobre personajes concretos: al disponer de pesos GGUF y un modelo base en safetensors, se puede partir de este para ajustes adicionales (aunque el fine-tuning sobre GGUF no es directo; requeriria el modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~12 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- GPU recomendadas:
  - RTX 3090 / RTX 4090 (24 GB): Q4_K_M o Q5_K_M con contexto moderado; Q6_K al limite.
  - RTX 4080 / 4070 Ti Super (16 GB): Q3_K_M o Q3_K_L con contexto reducido.
  - A100 40 GB / H100: Q8_0 con contexto amplio y buen throughput.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones Q3-Q5. Para Q8_0 se necesita una GPU de 32 GB o superior, o bien repartir entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (etiqueta "endpoints_compatible"), y variantes i1/imatrix para cuantizacion ponderada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitchoon-31B-GGUF | 30,7B | no disponible | no disponible | GGUF | Roleplay/ERP, basado en Gemma 4 |
| Modelos Gemma 4 (base) | ~31B (segun familia) | no disponible | no disponible | safetensors | Modelo generalista del que deriva |
| Otros RP de ~30B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos concretos |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar ajustado para roleplay y ERP, puede producir contenido adulto o sensible si no se filtra.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: solo se declara ingles; el contexto maximo no esta documentado, lo que impide planificar conversaciones largas con garantias.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial. Se recomienda contactar con el autor del modelo base antes de usarlo en produccion.
- Caveats para produccion: la model card del cuantizador no documenta el comportamiento del modelo; las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad. El contenido ERP puede requerir moderacion adicional segun el caso de uso.
- El modelo base es SubMaroon/Kitchoon-31B; cualquier limitacion de ese modelo se hereda en esta version cuantizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kitchoon-31B-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-31B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Kitchoon-31B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kitchoon-31B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
