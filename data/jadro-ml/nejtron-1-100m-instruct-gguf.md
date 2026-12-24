# Jadro-ML/Nejtron-1-100M-Instruct-GGUF

## Resumen
Nejtron-1-100M-Instruct-GGUF es la distribucion en formato GGUF del modelo Jadro-ML/Nejtron-1-100M-Instruct, un modelo de lenguaje conversacional de 105,4 millones de parametros desarrollado por Jadro ML. Se trata de un modelo entrenado desde cero sobre cuentos infantiles sencillos (estilo TinyStories) y posteriormente ajustado mediante instrucciones con aproximadamente 20.000 conversaciones simples en ingles. Su finalidad es demostrar que un modelo de tamano muy reducido puede mantener intercambios basicos de chat, dar respuestas cortas, consejos simples y contar historias breves.

La relevancia de esta publicacion reside en su distribucion: el repositorio ofrece todas las cuantizaciones que soporta llama.cpp, desde F16 (211,1 MB) hasta 1 bit (19,4 MB), lo que permite ejecutar el modelo integramente en navegador, como demuestra la demo disponible en chat.jadroml.com con el fichero Q4_K_M. Esto lo convierte en un caso practico de estudio para despliegues en entornos con recursos extremadamente limitados, aprendizaje sobre cuantizacion y evaluacion de compromisos calidad/tamano en modelos pequenos.

Es importante matizar su alcance: el propio autor indica que el modelo conoce muy poco del mundo real y obtiene puntuaciones cercanas al azar en la mayoria de benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA). Es un modelo experimental orientado a historia y chat basico, no una alternativa generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se especifica el detalle de capas y dimensiones en la informacion disponible) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio, Ollama y derivados) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la configuracion interna del transformer (numero de capas, dimension de embeddings, cabezas de atencion ni mecanismo de atencion). Si se indica que el modelo se entrena desde cero: primero aprende a predecir el siguiente token sobre cuentos infantiles sencillos (etiqueta tinystories) y despues se ajusta sobre aproximadamente 20.000 conversaciones simples en ingles. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas como RLHF, DPO o SFT adicionales mas alla del ajuste por instrucciones descrito.

El detalle tecnico mas relevante de esta distribucion GGUF es el uso de una matriz de importancia (importance matrix) calculada sobre 1.500 conversaciones del conjunto de entrenamiento para generar las cuantizaciones distintas de F16 y Q8_0. La tabla de tokens se mantiene a mayor precision en todas las cuantizaciones; dado que en un modelo tan pequeno esta tabla representa una fraccion grande de los pesos, los bits por peso efectivos quedan por encima de lo que sugiere el nombre del tipo de cuantizacion. Los ficheros incluyen la plantilla de chat, detienen la generacion con `<|end|>` y no anteponen el token `<s>` al prompt, tal como se entreno el modelo.

## Capacidades
- Generacion de texto conversacional en ingles: saludos, respuestas cortas a preguntas sencillas y consejos basicos.
- Narracion de cuentos e historias breves y simples, herencia directa del entrenamiento sobre cuentos infantiles.
- Chat con plantilla integrada en los ficheros GGUF y parada automatica de la respuesta.
- Ejecucion en navegador con el fichero Q4_K_M mediante llama.cpp compilado para web.
- No se dispone de informacion sobre soporte de codigo, matematicas, vision, audio, tool calling, agentes, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Demo web embebida en navegador: al incluir todas las cuantizaciones y pesar solo 64,5 MB en Q4_K_M, el modelo puede cargarse en una pagina web con llama.cpp compilado a WebAssembly para ofrecer un chat de demostracion sin instalacion ni backend, tal como hace chat.jadroml.com.
- Prototipado rapido de aplicaciones de chat: sirve como sustituto ligero de un modelo conversacional para desarrollar y probar interfaces, plantillas de prompt y flujos de conversacion antes de migrar a un modelo mayor.
- Generacion de cuentos infantiles: plenamente alineado con el entrenamiento sobre TinyStories, puede producir historias cortas sencillas para tareas de ejemplo, pruebas sinteticas o material didactico de evaluacion de modelos pequenos.
- Estudio de cuantizacion: la disponibilidad de 30 variantes desde F16 hasta 1 bit permite analizar experimentalmente la degradacion de calidad segun los bits por peso, con umbrales documentados (IQ2_XXS aun conversa, IQ1_M e IQ1_S pierden identidad, Q2_0 y Q1_0 estan rotos).
- Entornos de recursos extremos y dispositivos embebidos: con ficheros de 25 a 65 MB puede ejecutarse en Raspberry Pi, moviles o sistemas con poca RAM para validar pipelines de inferencia en local.
- Educacion y formacion en IA: su desarrollo explicado paso a paso y sus graficas de perdida de validacion, calidad de historias y comparativas con modelos base pequenos lo hacen util como caso de estudio sobre escalado y datos de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye graficas de perdida de validacion durante el entrenamiento, calidad de historias evaluada a ciegas frente a otros modelos base pequenos y puntuaciones en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA, pero las cifras solo aparecen en imagenes y no se facilitan tabuladas. El texto indica que, como modelo base, escribe cuentos sencillos de forma comparable a otros modelos entrenados con historias y mejor que GPT-2, mientras que en la mayoria de benchmarks estandar puntua cerca de la adivinacion. En chat el autor senala que el modelo queda por detras de alternativas, si bien la descripcion disponible se interrumpe ("30 questions...").

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: desde aproximadamente 25,8 MB en IQ1_S o 64,5 MB en Q4_K_M hasta 112,3 MB en Q8_0 y 211,1 MB en F16 (tamano del fichero; el consumo real anade la KV cache y el contexto).
- GPU: el modelo cabe folgadamente en cualquier GPU moderna, incluidas GTX 1050 o integradas; las recomendadas del autor (F16, Q8_0, Q5_K_M y Q4_K_M) ocupan entre 64,5 y 211,1 MB.
- Consumer GPU: si, en cualquier GPU de consumo actual; incluso puede ejecutarse integramente en CPU o en navegador.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, aplicaciones basadas en llama.cpp y compilaciones WebAssembly para el navegador; disponible como endpoint compatible segun los metadatos del Hub.
- Latencia y throughput: no disponibles; no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-100M-Instruct-GGUF | 105,4 M | No disponible | Cuentos base comparables a otros modelos de historias y mejores que GPT-2; benchmarks estandar cercanos al azar; chat por detras de alternativas segun el autor | Apache 2.0 | GGUF, 30 cuantizaciones, ejecutable en navegador |
| GPT-2 (referencia citada en la model card) | 124 M (GPT-2 small) | 1024 tokens (estandar) | Mejor calidad de cuentos que GPT-2 en la evaluacion a ciegas del autor | MIT | Varias (safetensors, GGUF, etc.) |
| Otros modelos TinyStories (categoria de generacion de historias) | No disponibles | No disponible | Comparados graficamente en la model card sin cifras tabuladas | No disponible | No disponible |

La comparativa exhaustiva con cifras no puede completarse con la informacion disponible; la model card remite a graficas para el contraste con otros modelos base pequenos.

## Limitaciones y advertencias
- Conocimiento del mundo real practicamente nulo: puntuaciones cercanas al azar en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA; no es apto para tareas factuales ni de razonamiento general.
- Riesgo alto de alucinacion y errores factuales: al estar entrenado sobre cuentos y conversaciones muy simples, no debe usarse como fuente de informacion.
- Calidad de chat limitada segun el propio autor; el rendimiento cae respecto a otros modelos en conversacion.
- Solo ingles; no hay soporte multilingue declarado.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones de contexto largo.
- Cuantizaciones muy bajas degradan el modelo: IQ2_XXS mezcla hechos, IQ1_M e IQ1_S pierden la identidad ("I am the Mosk Cloud"), y Q2_0 y Q1_0 estan rotos (ensalada de palabras y repeticiones).
- Uso comercial permitido por la licencia Apache 2.0, pero su baja fiabilidad desaconseja aplicaciones en produccion orientadas al usuario final.
- Los ficheros no anaden `<s>` al inicio del prompt; integrarlo manualmente puede alterar el comportamiento esperado.
- No se documentan sesgos; dado el corpus de entrenamiento tan restringido, no puede descartarse sesgo heredado de los cuentos empleados.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Demo de chat en navegador: https://chat.jadroml.com
- Paper de referencia (TinyStories, arXiv 2305.07759): https://arxiv.org/abs/2305.07759
