# adil3131/dilweb-ai-local-v3-expert-darija

## Resumen

DilWeb AI Local v3 Expert Darija es un modelo de generacion de texto afinado para conversacion en dariya marroqui (en escritura latina), desarrollado por Adil para la agencia DilWeb (Casablanca y Paris). Se distribuye unicamente en formato GGUF cuantizado en Q8_0 y esta pensado para ejecutarse de forma totalmente local y offline dentro de la aplicacion DIL Studio o en cualquier runtime compatible con llama.cpp, sin necesidad de API ni conexion a internet.

El modelo parte de una base de aproximadamente 1.540 millones de parametros (1.543.714.304 segun los pesos en safetensors del repositorio) y se ha afinado sobre un conjunto curado de 581 ejemplos de dariya, lo que lo orienta a respuestas breves y directas en registro coloquial. La model card menciona la version v4, mientras que el identificador del repositorio corresponde a v3, una discrepancia que conviene tener en cuenta al desplegarlo.

Su relevancia es acotada pero concreta: cubre un nicho linguistico poco atendido por los modelos generalistas (la dariya marroqui escrita en caracteres latinos) y ofrece una via de privacidad total al no enviar conversaciones a servidores externos. No obstante, el autor reconoce explicitamente que se trata de un modelo compacto orientado a conversacion cotidiana y preguntas simples, y que para razonamiento complejo los modelos en la nube de mayor tamano siguen siendo superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje; la model card no detalla la arquitectura base) |
| Parametros totales | 1.543.714.304 (aprox. 1,54 mil millones) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado, 1,65 GB) |
| Idiomas soportados | Dariya marroqui (escritura latina), frances, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (el repositorio incluye ademas pesos en safetensors, segun los metadatos) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura base ni el numero de tokens de preentrenamiento. El modelo se presenta como un ajuste fino (fine-tuning) sobre una base compacta de aproximadamente 1.540 millones de parametros, entrenado con 581 ejemplos curados de dariya marroqui en su version v4. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, ni la composicion exacta del dataset de ajuste.

La innovacion principal no es arquitectonica sino de producto: la distribucion exclusiva en GGUF Q8_0 permite ejecucion local en hardware modesto con una calidad de cuantizacion alta, y la integracion con DIL Studio facilita la descarga en un clic. No se mencionan tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en dariya marroqui (escritura latina), con respuestas directas y de registro coloquial.
- Comprension y respuesta en frances y arabe, segun los idiomas declarados.
- Conversacion multi-turno basica orientada a asistente personal.
- Ejecucion 100% offline: no requiere internet, API key ni suscripcion.
- Uso con system prompt personalizable (la model card recomienda uno concreto en dariya).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local en dariya: el modelo puede gestionar intercambios cotidianos en dariya latina dentro de DIL Studio, aprovechando su ajuste especifico sobre 581 ejemplos para respuestas naturales y breves.
- Atencion al publico en comercios marroquies: un chatbot embebido en una web o terminal local puede responder preguntas frecuentes en dariya sin enviar datos de clientes a terceros, gracias a su ejecucion offline.
- Escritorio de ayuda interno en empresas con plantilla marroqui: despliegue en un portatil o equipo de oficina con llama.cpp para consultas internas en dariya y frances, manteniendo la confidencialidad de las conversaciones.
- Prototipado rapido de productos linguisticos: investigadores que necesiten una linea base de dariya pueden usar el GGUF Q8_0 (1,65 GB) para experimentar con prompts y evaluar calidad antes de invertir en modelos mayores.
- Educacion y preservacion linguistica: uso en entornos sin conectividad (aulas, zonas rurales) para practicar o documentar dariya escrita en caracteres latinos, con un modelo que cabe en hardware modesto.
- Integracion en aplicaciones de escritorio: al ser un unico archivo GGUF compatible con llama.cpp, puede empaquetarse dentro de apps de escritorio o moviles con requisitos de memoria moderados, sin dependencia de servicios cloud.
- Filtro o preprocesado de texto en dariya: tareas sencillas de normalizacion, reformulacion o respuesta corta en un pipeline local donde la latencia y la privacidad priman sobre la profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1,65 GB; con overhead de contexto y runtime, se puede estimar un uso de entre 2 y 3 GB de memoria, aunque no hay mediciones oficiales publicadas.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargarlo en Q8_0.
- Cabe en GPU consumer: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp y runtimes basados en el (Ollama, LM Studio, DIL Studio). No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DilWeb AI Local v3 Expert Darija | ~1,54 B | no disponible | Dariya, frances, arabe | Apache-2.0 | GGUF (Q8_0) |
| Modelos generalistas de ~1-2 B (p. ej. familias Qwen o Llama pequenas) | ~1-2 B | variable, habitualmente 8K-32K | Decenas de idiomas, dariya no especifica | Variable (muchas Apache-2.0) | GGUF, safetensors |
| Modelos multilingues centrados en arabe (p. ej. variantes Arabic de 1-3 B) | ~1-3 B | variable | Arabe estandar, a veces dialectos | Variable | GGUF, safetensors |

Los modelos comparables no se detallan en la informacion disponible; la comparativa anterior es orientativa por categoria y tamano, no una evaluacion medida.

## Limitaciones y advertencias

- Modelo compacto: el propio autor advierte que esta optimizado para conversacion cotidiana y preguntas simples, y que para razonamiento complejo los modelos cloud mayores son superiores.
- Riesgo de alucinacion: al ser un ajuste fino sobre solo 581 ejemplos, la cobertura de temas es limitada y puede generar respuestas incorrectas o inventadas fuera de su dominio.
- Contexto: no se documenta la longitud de contexto, lo que dificulta planificar conversaciones largas o documentos extensos.
- Idiomas: el foco es la dariya en escritura latina; el rendimiento en arabe estandar o frances no esta evaluado en la informacion disponible.
- Discrepancia de version: el identificador del repositorio indica v3 mientras la model card describe v4; conviene verificar que el archivo descargado corresponde a la version esperada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no incluye garantias ni soporte; el autor no documenta sesgos conocidos.
- Dependencia de DIL Studio: aunque es compatible con llama.cpp, la experiencia principal esta pensada para esa aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/adil3131/dilweb-ai-local-v3-expert-darija
- Web de DilWeb Agency: https://dilweb.site
- Pagina de producto DilWeb AI Local: https://dilweb.site/products/dilweb-ai-local
