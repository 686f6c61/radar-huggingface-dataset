# mudler/Agent-Venus-125BA6B-APEX-GGUF

## Resumen

Agent-Venus-125BA6B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo inclusionAI/Agent-Venus-125BA6B, publicada por el equipo de LocalAI (mudler) dentro del proyecto APEX. El modelo base es un modelo de lenguaje de tipo mixture-of-experts (MoE) orientado a generacion de texto y razonamiento con soporte de llamadas a herramientas, y esta cuantizacion permite ejecutarlo en llama.cpp sin dependencias de un runtime propietario.

El repositorio ofrece cuatro niveles con matriz de importancia (sufijo `I-`: Balanced, Quality, Compact y Mini, de 121,53 GB a 87,29 GB) y tres versiones sin importancia (Balanced, Quality y Compact). APEX asigna precision por rol de tensor y por capa en lugar de aplicar un unico formato global: los tensores de atencion y de espacio de estados se mantienen en Q6_K o Q8_0, los expertos compartidos en Q8_0 y los expertos enrutados degradan segun la capa y el nivel elegido.

El propietario indica explicitamente que se trata de una *preview* no evaluada: los archivos solo se han sometido a pruebas de humo (carga en llama.cpp en CPU, inicio de respuesta coherente y devolucion correcta de una llamada a herramienta con `llama-server --jinja`). No hay datos de calidad, velocidad, aceptacion de prediccion multi-token ni contexto largo. Es relevante ahora porque permite a desarrolladores probar localmente un MoE de gran tamano con cuantizacion de tipos estandar de llama.cpp, aunque el minimo de 87 GB lo mantiene fuera del alcance de GPUs de consumo individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con expertos enrutados y compartidos, atencion y tensores de espacio de estados (soporte `qwen4exp` en llama.cpp) |
| Parametros totales | 179.551.050.368 (segun metadatos del Hub); denominacion comercial 125BA6B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q6_K, Q5_K, Q5_1, Q5_0, IQ4_XS, IQ4_NL, IQ3_S, IQ3_XXS, IQ2_S, Q8_0 y Q4_K (segun tensor y nivel) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`other`) |
| Formato de pesos | GGUF (1086 tensores por archivo) |

## Arquitectura y entrenamiento

El modelo base es un MoE con expertos compartidos y expertos enrutados, proyecciones de atencion y un bloque de prediccion multi-token, ademas de una tabla n-gram por capa almacenada en IQ4_NL (28,8 GB, identica en todos los niveles). Las proyecciones descendentes de los expertos tienen 640 columnas, por lo que solo admiten tipos de bloque de 32 elementos y no pueden bajar de unos 4,5 bits por peso; ese limite, junto al tamano fijo de la tabla n-gram, explica que el archivo mas pequeno ocupe 87,29 GB.

La cuantizacion APEX reparte la precision por rol: los tensores de atencion y de espacio de estados permanecen en Q6_K o Q8_0 (Q4_K para los tensores pequenos `ssm_beta_alpha` en los niveles inferiores), los expertos compartidos en Q8_0, y los expertos enrutados se ajustan por capa (por ejemplo, en I-Balanced, Q6_K en los bloques primero y ultimo y Q5_K en los intermedios para gate y up; Q5_1 en los bordes y Q5_0 en el centro para down). Solo los archivos con prefijo `I-` se cuantizaron con matriz de importancia, calculada sobre el modelo BF16 con un conjunto de calibracion mixto de texto general, chat, codigo, matematicas y texto de llamadas a herramientas. La tabla por capa y el bloque de prediccion multi-token no estaban cubiertos por esa pasada de calibracion.

## Capacidades

- Generacion de texto conversacional en un unico turno y en varios turnos.
- Razonamiento previo a la respuesta: el modelo es de tipo razonamiento y puede emitir etiquetas think antes de contestar.
- Llamadas a herramientas: el autor verifico que una peticion de tool call mediante `llama-server --jinja` devuelve una llamada normal.
- Uso de la plantilla de chat propia del modelo (requiere `--jinja`).
- Prediccion multi-token incluida en el archivo, aunque su tasa de aceptacion no se ha comprobado.
- Capacidad multimodal: no disponible; la release es solo de texto y no incluye archivo `mmproj`, por lo que no hay entrada de imagen.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local con llamadas a herramientas: el modelo puede recibir definiciones de funciones y devolver llamadas estructuradas; encaja en un `llama-server` con `--jinja` para tareas de edicion o consulta de repositorio en entornos con GPU de centro de datos.
- Agente automatizado de varios pasos: la combinacion de modo razonamiento, plantilla de chat propia y soporte de tool calling permite bucles de planificacion y ejecucion sobre APIs internas.
- Evaluacion comparativa de cuantizaciones APEX: los cuatro niveles `I-` permiten medir el impacto de la matriz de importancia y del numero de bits en tareas de codigo, matematicas y tool calls antes de fijar un nivel de produccion.
- Inferencia en infraestructura propia con GPUs de 80 GB en configuracion multiple: el archivo Mini (87,29 GB) es el punto de entrada mas economico para repartir el modelo entre varias aceleradoras con llama.cpp.
- Servicio de chat interno de solo texto: al no incluir vision, es apto para atencion interna, resumenes y analisis documental textual donde la privacidad exige despliegue local.
- Banco de pruebas de longitud de contexto en MoE: la indicacion del autor de `-c 32768` sirve como punto de partida, pero el comportamiento en contexto largo esta sin verificar y debe medirse antes de usarlo en produccion.
- Integracion en LocalAI: al ser un GGUF estandar con tipos nativos de llama.cpp, puede cargarse sin runtime adicional y encaja en despliegues ya basados en LocalAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay datos de perplejidad, divergencia KL, calidad en tareas ni velocidad, y que los nombres de los niveles (Balanced, Quality, Compact, Mini) no son un ranking de calidad. Tampoco se ha comprobado la aceptacion de la prediccion multi-token ni el rendimiento en contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en disco oscila entre 87,29 GB (I-Mini) y 121,53 GB (I-Balanced y Balanced); a ello hay que sumar la cache KV y los buffers del contexto (el ejemplo oficial usa 32.768 tokens).
- GPU recomendadas: no hay recomendacion del autor. Por tamano, los archivos superan los 80 GB de una H100 o A100 de 80 GB, por lo que requieren reparto entre varias GPUs o uso de CPU/offload.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en ninguna GPU consumer actual de forma completa; como minimo serian necesarias varias tarjetas de gama alta y aun asi el minimo de 87 GB excede la suma tipica de 4 x 24 GB con contexto.
- Despliegue: llama.cpp con soporte `qwen4exp` (fusionado en agosto de 2026), lanzado como `llama-server -m <archivo>.gguf --jinja -c 32768 -ngl 99`. No requiere runtime personalizado.
- Latencia y throughput: no disponibles; la velocidad en GPU no se ha probado.

## Comparativa con modelos similares

| Aspecto | Agent-Venus-125BA6B-APEX-GGUF | Modelo original BF16 (inclusionAI/Agent-Venus-125BA6B) | Otros GGUF del mismo modelo |
|---|---|---|---|
| Parametros | 179.551.050.368 | mismos parametros en BF16 | mismos parametros |
| Tamano en disco | 87,29-121,53 GB | no disponible | no disponible |
| Contexto | no disponible (ejemplo con 32.768) | no disponible | no disponible |
| Rendimiento | sin evaluar (solo pruebas de humo) | no disponible | no disponible |
| Licencia | Qwen Community License 1.0 | Qwen Community License 1.0 | depende del publicador |
| Disponibilidad | GGUF estandar, llama.cpp | Hub de Hugging Face | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Preview no evaluada: los archivos solo superan pruebas de humo; no hay metricas de calidad, perplejidad ni velocidad. No deben considerarse listos para produccion sin evaluacion propia.
- Los nombres de nivel no implican calidad; Balanced es mas grande que Quality porque usa Q5_K en lugar de IQ4_XS en los expertos intermedios.
- Los expertos de proyeccion descendente no bajan de unos 4,5 bits por peso, y la tabla n-gram ocupa 28,8 GB fijos, lo que impide versiones mas ligeras.
- La matriz de importancia no cubrio la tabla n-gram por capa ni el bloque de prediccion multi-token.
- Solo texto: sin archivo `mmproj`, no hay entrada de imagen.
- Requiere una version de llama.cpp con soporte `qwen4exp` y la plantilla de chat propia con `--jinja`; versiones anteriores o plantillas genericas pueden degradar la salida.
- Riesgo de alucinacion y sesgos: no documentado por el autor; aplican los del modelo base.
- Longitud de contexto maxima real y comportamiento en contexto largo: sin verificar.
- Licencia: Qwen Community License 1.0, con condiciones de uso comercial que deben leerse antes de desplegar; la cuantizacion hereda la misma licencia.
- Tamano del repositorio: 742,9 GB en total, por lo que conviene descargar un unico archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mudler/Agent-Venus-125BA6B-APEX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Equipo LocalAI: https://github.com/mudler/LocalAI
