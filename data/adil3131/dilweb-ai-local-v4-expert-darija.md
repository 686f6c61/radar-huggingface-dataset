# adil3131/dilweb-ai-local-v4-expert-darija

## Resumen

DilWeb AI Local v4 — Expert Darija es un modelo de generacion de texto afinado para conversacion en dariya marroqui (en alfabeto latino), desarrollado por Adil dentro de la agencia DilWeb. Se distribuye unicamente como archivo GGUF cuantizado en Q8_0, pensado para ejecutarse de forma totalmente local y sin conexion dentro de la aplicacion DIL Studio o en cualquier runtime compatible con llama.cpp. Su proposito no es competir en razonamiento general, sino ofrecer respuestas naturales y directas en dariya para un asistente cotidiano.

El modelo parte de una base compacta de aproximadamente 1.540 millones de parametros (segun los pesos en safetensors del repositorio) y ha sido ajustado sobre 581 ejemplos curados de dariya en su version v4. El repositorio ocupa 4,9 GB, aunque el unico archivo de pesos publicado es un GGUF Q8_0 de 1,65 GB. La licencia es Apache-2.0 y los idiomas declarados son arabe y frances, con la dariya como especialidad practica.

Su relevancia actual es acotada pero concreta: cubre un nicho linguistico poco atendido por los modelos grandes (la dariya escrita en latin) y lo hace con un despliegue trivial en hardware modesto. No hay informacion publica sobre arquitectura interna, datos de entrenamiento mas alla del recuento de ejemplos ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de base no identificado; se distribuye solo como GGUF) |
| Parametros totales | 1.543.714.304 (aprox. 1,54 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | dariya marroqui (alfabeto latino), arabe, frances |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `dilweb-ai-local-v4-q8_0.gguf`, 1,65 GB); el repositorio declara pesos safetensors de 1,54 mil millones de parametros |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base: la model card no indica familia, numero de capas, tipo de atencion ni si emplea tecnicas como GQA. Por el tamano (1,54 mil millones de parametros) y el formato de distribucion, se trata de un modelo denso de escala pequena, adecuado para inferencia en CPU o GPU de gama baja mediante llama.cpp.

El ajuste se realizo sobre 581 ejemplos curados de dariya (version v4 del modelo). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento, ni la procedencia de los datos. Tampoco se documentan innovaciones tecnicas de decodificacion o atencion. La unica decision tecnica declarada es la cuantizacion Q8_0, elegida por el autor para preservar calidad en hardware modesto.

## Capacidades

- Generacion de texto conversacional en dariya marroqui escrita en alfabeto latino, con respuestas breves y directas.
- Comprension y respuesta en frances y arabe, segun los idiomas declarados en la model card.
- Asistente local de proposito general para preguntas simples y conversacion cotidiana.
- Ejecucion 100% offline: no requiere API key, conexion a internet ni suscripcion.
- Integracion con DIL Studio mediante descarga en un clic, y con cualquier runtime basado en llama.cpp.
- Soporte de system prompt personalizado (la model card recomienda uno concreto en dariya).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local para hablantes de dariya: el modelo responde en dariya latina dentro de DIL Studio, sin salir del equipo, lo que encaja con usuarios que prefieren privacidad total y no quieren depender de servicios en la nube.
- Atencion al cliente de proximidad en comercios marroquies: un chat embebido en una web o terminal puede resolver preguntas frecuentes (horarios, precios, saludos) en dariya, con la ventaja de que el Q8_0 de 1,65 GB cabe en practicamente cualquier portatil.
- Demostraciones y prototipos de producto linguistico: sirve para validar interfaces de chat en dariya antes de invertir en modelos mayores, dado su despliegue inmediato en llama.cpp u Ollama.
- Educacion y preservacion linguistica: permite generar ejemplos de conversacion en dariya latina para materiales didacticos o para ampliar corpus de entrenamiento de otros sistemas.
- Kioscos o terminales sin conectividad: en entornos con red limitada (ferias, oficinas, puntos de venta), el caracter offline del modelo evita costes de API y problemas de latencia de red.
- Filtro o primera capa de un pipeline mayor: al ser ligero, puede clasificar o reformular consultas en dariya antes de derivarlas a un modelo mas grande, reduciendo el coste de tokens en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,7-2 GB con la cuantizacion Q8_0 publicada (1,65 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU gracias a llama.cpp.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas, e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), DIL Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI en plataformas de inferencia.
- Latencia y throughput: no disponibles; por el tamano, se espera inferencia interactiva en CPU moderna y muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DilWeb AI Local v4 Expert Darija | ~1,54 B | no disponible | dariya, arabe, frances | Apache-2.0 | GGUF Q8_0 |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun su model card publica) | multilingue (incluye arabe) | Apache-2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens (segun su model card publica) | multilingue (8 idiomas oficiales, sin dariya) | Llama 3.2 Community License | safetensors, GGUF |
| Gemma 2 2B IT | 2,6 B | 8.192 tokens (segun su model card publica) | multilingue | Gemma Terms of Use | safetensors, GGUF |

La ventaja diferencial de DilWeb v4 es la especializacion en dariya latina y su tamano minimo; sus alternativas generalistas son mas capaces en razonamiento y contexto, pero no estan afinadas para ese registro linguistico. No hay datos de rendimiento comparativo publicados para DilWeb v4.

## Limitaciones y advertencias

- Modelo compacto y afinado sobre solo 581 ejemplos: el propio autor advierte que para razonamiento complejo los modelos en la nube siguen siendo superiores.
- Riesgo alto de alucinacion en preguntas factuales, matematicas o codigo, al no haberse documentado entrenamiento especifico en esas areas.
- Longitud de contexto no documentada: no es posible planificar conversaciones largas ni tareas de recuperacion con garantias.
- Cobertura linguistica limitada a dariya, arabe y frances; el rendimiento fuera de esos idiomas no esta evaluado.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de ajuste ni sobre evaluaciones de sesgo.
- La model card incluye afirmaciones de marketing (por ejemplo, "top quality") sin evidencia publicada; conviene tratarlas con cautela en produccion.
- Aunque la licencia Apache-2.0 permite uso comercial, la falta de documentacion sobre la procedencia del modelo base y de los datos de ajuste introduce un riesgo de compliance que conviene revisar antes de desplegarlo en un producto.
- Solo se publica una cuantizacion Q8_0; no hay variantes menores (Q4, Q5) para hardware mas ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adil3131/dilweb-ai-local-v4-expert-darija
- Perfil del autor: https://huggingface.co/adil3131
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
