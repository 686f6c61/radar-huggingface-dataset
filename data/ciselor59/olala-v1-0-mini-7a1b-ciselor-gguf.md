# ciselor59/Olala-v1.0-mini-7A1B-Ciselor-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje conversacional desarrollado por OVHai LLM (la división de IA del proveedor cloud francés OVHcloud). Se distribuye bajo licencia Apache 2.0 y está orientado a generación de texto con capacidades de razonamiento, con un tamaño de aproximadamente 6.775 millones de parámetros en su versión de referencia en bf16 (13,59 GB). La ficha que nos ocupa documenta una cuantización GGUF independiente publicada por el usuario ciselor59, denominada "Ciselor 3.7G", que reduce el peso a 3,72 GB manteniendo una fidelidad declarada del 88,8 % de coincidencia en el token top-1 respecto al modelo bf16.

El interés de esta publicación no reside tanto en el modelo base como en el trabajo de cuantización: la receta emplea un formato de cuantización distinto por tensor (mezcla de tipos Q) y se ha medido de forma reproducible contra las cuantizaciones oficiales de OVHcloud, logrando un archivo un 38 % más pequeño que el Q5_K_M oficial con una fidelidad superior a archivos hasta un 53 % más grandes. El paquete incluye además una plantilla de chat revisada (v4) que reduce la verbosidad de las respuestas un 44 % sin incrementar los errores.

Una advertencia crítica: el archivo GGUF emplea la arquitectura propietaria `olala`, que solo carga con el fork de llama.cpp de OVHcloud. Las herramientas estándar (llama.cpp upstream, LM Studio, Ollama, vLLM) no pueden cargarlo todavía, lo que limita seriamente su adopción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura propietaria `olala`, requiere fork de llama.cpp de OVHcloud) |
| Parametros totales | 6.775.272.608 (~6,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta por tensor (Ciselor 3.7G, ~3,72 GB); el modelo base admite bf16 y Q5_K_M oficiales |
| Idiomas soportados | no disponible (el benchmark incluye pruebas en francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único; también existe el base en bf16, 13,59 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 6,78 mil millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO; la model card del repositorio de cuantización se centra en el proceso de compresión y no en el preentrenamiento. La arquitectura se identifica internamente como `olala`, un tipo propio de OVHai LLM que no es compatible con las implementaciones estándar de llama.cpp.

La innovación técnica destacable de esta publicación es el método de cuantización: en lugar de aplicar un único tipo Q a todos los tensores, se asigna un formato de cuantización específico a cada tensor (receta mixta), verificado mediante divergencia KL contra el bf16 de referencia sobre wikitext-2 (16 fragmentos de 512 tokens). Adicionalmente, la plantilla de chat v4 introduce un parámetro `reasoning_effort` con valores `low`, `medium` y `high` (por defecto `low`), que controla la extensión del razonamiento; el valor `none` provocó bucles en las pruebas del autor. Los pesos son idénticos byte a byte entre la variante con plantilla original y la v4; solo cambia la cabecera del GGUF.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable mediante el parámetro `reasoning_effort` (low, medium, high).
- Resolución de problemas matemáticos y de lógica (incluidos en el benchmark de 40 preguntas).
- Generación de código (evaluada en el conjunto de pruebas del autor).
- Seguimiento de instrucciones y capacidad de rechazar la invención de datos (categoría "refusing to invent" del benchmark).
- Capacidades multilingües, con presencia verificada de francés en las pruebas; el resto de idiomas no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Modo thinking: sí, mediante el parámetro `reasoning_effort` de la plantilla v4.

## Casos de uso

- Despliegue en CPU sin GPU: con 3,72 GB y 23,3 tokens/s en un Intel i7-9750H de 6 hilos, es viable ejecutar el modelo en portátiles o servidores sin acelerador, algo impensable con el bf16 de 13,59 GB.
- Asistentes conversacionales de bajo consumo: la plantilla v4 genera respuestas un 44 % más cortas (16.296 tokens frente a 28.980 en el benchmark), lo que reduce el coste por interacción en aplicaciones de chat.
- Razonamiento ligero en producción: el modo `reasoning_effort: low` por defecto permite respuestas rápidas, mientras que un cliente puede solicitar `high` para tareas que requieran cadenas de razonamiento más largas.
- Evaluación de técnicas de cuantización: el repositorio incluye protocolo, preguntas y métricas reproducibles, por lo que sirve como caso de estudio para investigadores que comparen recetas mixtas frente a cuantizaciones uniformes.
- Tareas de matemáticas y lógica en entornos educativos o de validación: el benchmark cubre explícitamente estas categorías y el modelo acierta 35 de 40 preguntas en la configuración v4.
- Prototipado en francés: las pruebas incluyen gramática y expresiones francesas, lo que lo hace adecuado para demos en ese idioma, aunque la cobertura multilingüe no está documentada.
- Integración en pipelines locales de generación de texto: al ser un GGUF único, puede servirse con el fork de OVHcloud de llama.cpp en un endpoint compatible con la API de OpenAI (etiqueta `endpoints_compatible`).

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización, medidos con el fork de llama.cpp de OVHcloud en CPU (Intel i7-9750H, 6 hilos), wikitext-2 test, 16 fragmentos × 512 tokens:

| Archivo | Tamano | Perplejidad | KLD vs bf16 | Coincidencia top-1 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| OVHcloud Q5_K_M (oficial) | 5,99 GB | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| Receta compacta documentada de OVHcloud | 4,27 GB | 14,26 ± 0,64 | 0,0702 ± 0,0034 | 85,2 ± 0,6 % |
| Q4_K_M de terceros (abliterated) | 5,69 GB | 14,57 ± 0,66 | 0,0889 ± 0,0034 | 85,2 ± 0,6 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 % |

Benchmark de 40 preguntas (temperatura 0, una ejecución por pregunta, máximo 2.000 tokens):

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Velocidad (`llama-bench`, misma CPU, 5 ejecuciones, 128 tokens generados): Ciselor 3.7G 23,26 ± 0,06 tokens/s frente a 22,34 ± 0,14 tokens/s del Q5_K_M oficial (+4 %). El procesamiento de prompt es equivalente. El autor advierte que se trata de una ejecución por pregunta: son indicaciones, no estadísticas.

## Requisitos de hardware

- VRAM estimada: inferior a 4 GB para el archivo Ciselor 3.7G (3,72 GB de pesos más overhead de contexto y caché KV, que en las pruebas se cuantizó a q8_0).
- GPU recomendadas: no se especifican; el benchmark se ejecutó íntegramente en CPU. Cualquier GPU con 4-6 GB de VRAM sería suficiente en teoría, pero la compatibilidad depende del fork de OVHcloud.
- Cabe en GPU de consumo: sí, en términos de memoria (GTX 1650, RTX 3050, RTX 4060 y superiores), siempre que el fork de OVHcloud soporte la aceleración correspondiente, extremo no documentado.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (github.com/OVHai-LLM/llama.cpp). llama.cpp upstream, LM Studio, Ollama y vLLM no cargan la arquitectura `olala`. Los botones "Use this model" de Hugging Face no funcionan con este archivo.
- Latencia y throughput: 23,3 tokens/s en CPU (i7-9750H, 6 hilos); 18 minutos para 40 preguntas en el benchmark v4.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano del archivo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ciselor 3.7G v4 (esta ficha) | ~6,78 mil M | 3,72 GB | no disponible | Apache 2.0 | Requiere fork de OVHcloud |
| OVHcloud Q5_K_M oficial | ~6,78 mil M | 5,99 GB | no disponible | Apache 2.0 | Requiere fork de OVHcloud; 92,2 % top-1 |
| Receta compacta OVHcloud | ~6,78 mil M | 4,27 GB | no disponible | Apache 2.0 | 85,2 % top-1 |
| Q4_K_M de terceros (abliterated) | ~6,78 mil M | 5,69 GB | no disponible | no disponible | 85,2 % top-1; variante abliterated |

No se dispone de datos para comparar con modelos de otros desarrolladores del mismo tamaño (por ejemplo, familias de 7B convencionales), ya que la información proporcionada solo cubre cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo carga con el fork de llama.cpp de OVHcloud; las herramientas estándar del ecosistema no lo soportan. Esto es un bloqueante para la mayoría de despliegues en producción.
- Bucles de repetición: el modelo base presenta bucles con decodificación greedy (temperatura 0) hasta agotar el límite de tokens; ocurre también con el bf16 original, por lo que es un comportamiento del modelo, no de la cuantización.
- El valor `reasoning_effort: none` provocó bucles en las pruebas del autor y debe evitarse.
- Dos errores persistentes en el benchmark v4: la forma verbal francesa "je irai" en lugar de "j'irai" (el bf16 acierta) y la trampa de "cuántos meses tienen 28 días" (ningún archivo la resuelve).
- Los benchmarks son de una sola ejecución por pregunta y con 40 preguntas: no constituyen evidencia estadística sólida.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado más allá de la categoría "refusing to invent" del benchmark; el modelo base no incluye documentación al respecto en esta ficha.
- Idiomas: cobertura no documentada; solo se verifica francés en las pruebas.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork de OVHcloud puede condicionar el soporte y el mantenimiento a largo plazo.
- El autor declara no estar afiliado a OVHcloud; es una cuantización independiente del modelo oficial.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Ciselor-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Cuantización Q5_K_M v4 del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-GGUF
- Fork de llama.cpp de OVHcloud (requerido): https://github.com/OVHai-LLM/llama.cpp
