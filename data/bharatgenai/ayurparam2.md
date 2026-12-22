# bharatgenai/AyurParam2

## Resumen

AyurParam2 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por BharatGen para el dominio de la medicina ayurvedica. Con 17.413.269.376 parametros totales en pesos, esta disenado para generacion de texto conversacional especializada en Ayurveda, un nicho medico con terminologia propia en sanscrito e hindi que los modelos generalistas suelen cubrir de forma superficial. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio de Hugging Face esta restringido y requiere aceptar condiciones.

La relevancia de AyurParam2 radica en su especializacion vertical: combina una arquitectura MoE (etiqueta `param2moe`) con soporte para ingles, hindi y sanscrito, los tres idiomas en los que se transmite la literatura ayurvedica clasica. Su publicacion viene acompanada de un articulo en arXiv (2511.02374), lo que indica que existe documentacion tecnica formal sobre su entrenamiento y evaluacion. Al estar orientado a un dominio medico, su uso requiere validacion profesional y no debe confundirse con un sistema de diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), etiqueta `param2moe`, implementacion con codigo personalizado (`custom_code`) |
| Parametros totales | 17.413.269.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), hindi (hi), sanscrito (sa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

AyurParam2 emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `param2moe`, con pesos en formato safetensors y carga mediante la libreria `transformers` con codigo personalizado (`custom_code`), lo que implica que la implementacion de la capa MoE no es la estandar del framework y requiere confiar en el codigo remoto del repositorio. El numero total de parametros asciende a 17.413.269.376, aunque no se ha publicado en la informacion disponible cuantos de ellos se activan por token ni la configuracion de expertos y enrutadores.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La presencia de un articulo en arXiv (2511.02374) sugiere que estos detalles tecnicos podrian estar documentados en el paper, pero no se incluyen en la ficha del repositorio de Hugging Face proporcionada. El entrenamiento esta orientado al dominio ayurvedico y a los idiomas ingles, hindi y sanscrito.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y sanscrito.
- Especializacion en contenido de medicina ayurvedica: terminologia, conceptos y literatura clasica en sanscrito.
- Razonamiento y respuesta multi-turno en contexto de conversacion (etiqueta `conversational`).
- Generacion de texto general en los tres idiomas soportados.
- Capacidades de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta educativa sobre Ayurveda: el modelo puede responder preguntas sobre conceptos, textos clasicos y terminologia sanscrita, aprovechando su entrenamiento especifico en el dominio y su soporte de sanscrito para citar fuentes originales.
- Traduccion y explicacion de textos ayurvedicos: puede asistir en la interpretacion de pasajes en sanscrito hacia hindi o ingles, un caso frecuente en investigacion y docencia de medicina tradicional.
- Asistente conversacional para profesionales de la salud integrativa: gestiona dialogos multi-turno con vocabulario tecnico ayurvedico, util como apoyo documental en consultas no criticas.
- Generacion de material divulgativo: redaccion de articulos, fichas y guiones sobre plantas medicinales, doshas o tratamientos ayurvedicos en hindi e ingles.
- Sistemas de recuperacion aumentada (RAG) sobre corpus ayurvedicos: el modelo puede actuar como generador final en pipelines que recuperan fragmentos de tratados clasicos y necesitan una respuesta coherente en el idioma del usuario.
- Investigacion linguistica sobre sanscrito: generacion y parafraseo de texto en sanscrito para estudios de linguistica computacional o preservacion digital de textos.
- Chatbot de atencion al paciente en hindi: primera linea de informacion general sobre Ayurveda, siempre con derivacion a profesionales y sin funcion de diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 17.413.269.376 parametros, en precision FP16/BF16 se requieren aproximadamente 35 GB solo para pesos; con cuantizacion de 8 bits, unos 17-18 GB; con cuantizacion de 4 bits, unos 9-10 GB. Estos calculos son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 40GB/80GB o H100 para inferencia en precision completa o BF16; una RTX 4090 (24 GB) puede ejecutar el modelo con cuantizacion de 8 bits o 4 bits, siempre que se disponga de una implementacion compatible con la arquitectura MoE personalizada.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (por ejemplo RTX 3090/4090) usando cuantizacion de 8 o 4 bits, sujeto a que el codigo personalizado del modelo sea compatible con el runtime elegido.
- Opciones de despliegue: la informacion disponible solo confirma carga via `transformers` con `custom_code`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI. Dado que la arquitectura MoE es personalizada, el soporte en estos motores no esta garantizado y requeriria verificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar AyurParam2 con modelos de la misma categoria (LLM especializados en dominios medicos o en idiomas indios), ya que no se dispone de benchmarks ni de parametros activos. Los siguientes modelos son alternativas plausibles por categoria, pero la comparacion de rendimiento no esta disponible:

| Modelo | Categoria | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyurParam2 | MoE especializado en Ayurveda, en/hi/sa | 17.413.269.376 | no disponible | Apache 2.0 | Gated en Hugging Face |
| Modelos medicos generalistas (p. ej. Meditron, BioMistral) | LLM medico en ingles | no disponible en esta ficha | no disponible | variable | publicos |
| Modelos multilingues indios (p. ej. familia Indic) | LLM en idiomas de India | no disponible en esta ficha | no disponible | variable | publicos |

## Limitaciones y advertencias

- Dominio medico: las respuestas sobre Ayurveda no constituyen consejo medico ni diagnostico; cualquier uso en salud requiere supervision profesional y validacion regulatoria segun la jurisdiccion.
- Riesgo de alucinacion: como todo LLM, puede generar referencias, plantas medicinales o dosis inexistentes o incorrectas; la especializacion en un dominio sensible agrava el impacto de los errores.
- Sesgos conocidos: no se han documentado sesgos en la informacion disponible, pero el entrenamiento en un dominio cultural y linguistico concreto (tradicion ayurvedica india) puede limitar la cobertura de perspectivas externas.
- Cobertura linguistica restringida a ingles, hindi y sanscrito; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto maximo no publicado: se desconoce la longitud de ventana, lo que dificulta planificar casos de uso con documentos largos.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede anadir friccion en despliegues automatizados.
- Codigo personalizado (`custom_code`): la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y anade un riesgo de seguridad que debe evaluarse.
- Compatibilidad de despliegue no confirmada con motores de inferencia optimizados (vLLM, llama.cpp, TGI), lo que puede limitar el rendimiento en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no exime de las responsabilidades legales derivadas del uso en ambito sanitario.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/AyurParam2
- Articulo arXiv: https://arxiv.org/abs/2511.02374
