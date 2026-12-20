# Maincode/Matilda-Quokka-1-40B-GGUF

## Resumen

Matilda Quokka 1 40B es un modelo multimodal de razonamiento desarrollado por Maincode, publicado en dos repositorios: los pesos originales en `Maincode/Matilda-Quokka-1-40B` y esta version cuantizada en formato GGUF para su uso con llama.cpp. Acepta texto e imagenes como entrada y produce texto como salida, con un total de 39.098.816.256 parametros (aproximadamente 40B) y una arquitectura propietaria denominada `quokka`, descrita en los metadatos como `retrofit-transformer`.

El modelo destaca por incorporar un modo de razonamiento (thinking) activado por defecto que devuelve el contenido en el campo `reasoning_content`, soporte de tool calling mediante `tool_calls`, y una torre de vision separada que se distribuye como fichero `mmproj` en F16 (0,93 GB). La cuantizacion GGUF permite ejecutarlo desde GPUs de 12-16 GB hasta servidores de 48 GB o mas, con diez variantes de cuantizacion documentadas con su degradacion de perplejidad respecto a BF16.

Es relevante porque combina razonamiento, vision y tool calling en un modelo de 40B con licencia Apache 2.0, y porque su arquitectura `quokka` no esta soportada por llama.cpp estandar, Ollama ni LM Studio: requiere aplicar un parche incluido en el propio repositorio contra llama.cpp `b13085`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | retrofit-transformer (arquitectura `quokka`, con capa Relay en float32 y estado recurrente) |
| Parametros totales | 39.098.816.256 (aproximadamente 40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor por defecto de llama-server); 32.768 recomendado en configuracion practica |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos cuantizados) y mmproj GGUF F16 para la torre de vision |
| Tamano del repositorio | 371,5 GB |
| Modelo base | Maincode/Matilda-Quokka-1-40B |
| Pipeline | image-text-to-text |
| Metodo de cuantizacion | importance matrix (imatrix) en Q4_K_M y menores |

Tabla de ficheros GGUF y su degradacion respecto a BF16:

| Fichero | Tamano | Perplejidad vs BF16 | Mismo token top que BF16 | Uso recomendado |
|---|---|---|---|---|
| Q8_0 | 41,6 GB | +0,02% | 98,3% | GPUs de 48 GB o mas, servidores |
| Q6_K | 32,2 GB | +0,19% | 97,2% | no especificado |
| Q5_K_M | 28,1 GB | +0,64% | 95,8% | GPUs de 32 GB |
| Q4_K_M | 24,3 GB | +0,78% | 94,4% | Solo CPU; mejor calidad en 4 bits |
| Q4_K_S | 22,6 GB | +0,93% | 93,8% | Solo CPU, algo mas rapido |
| IQ4_XS | 21,3 GB | +1,48% | 93,8% | GPUs de 24 GB (cabe completo con contexto de 32k) |
| Q3_K_M | 19,6 GB | +4,92% | 89,8% | Solo CPU, mas rapido |
| IQ3_XXS | 16,6 GB | +6,92% | 86,6% | GPUs de 16-20 GB |
| IQ2_M | 13,7 GB | +15,5% | 81,6% | GPUs de 12-16 GB |
| mmproj-F16 | 0,93 GB | n/a | n/a | Torre de vision, necesaria para entrada de imagen |

## Arquitectura y entrenamiento

La arquitectura se identifica en los metadatos como `retrofit-transformer` y la propia model card la denomina `quokka`. Los detalles internos no estan disponibles en la informacion proporcionada, pero si se conocen algunos elementos estructurales: existe una capa denominada Relay que se almacena siempre en float32 en todos los ficheros GGUF, y el modelo mantiene un estado recurrente de 224 MiB por secuencia, lo que indica un componente de tipo recurrente o SSM hibridado con la parte transformer. El consumo de memoria adicional por contexto es de aproximadamente 96 KiB por token (unos 3 GiB a 32k tokens).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta la existencia de un modo de razonamiento activado por defecto, con control mediante `enable_thinking` y `reasoning_effort` (que a valores bajos reduce aproximadamente a la mitad los tokens por respuesta). La torre de vision se distribuye como proyector separado (`mmproj`) y cada imagen consume un token por cada bloque de 32 x 32 pixeles de la imagen redimensionada; el procesador de Transformers del modelo admite hasta 16.384 tokens de imagen, aunque llama.cpp limita por defecto a 2.116 tokens (aproximadamente 1.470 x 1.470 pixeles).

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) activado por defecto, devuelto en el campo `reasoning_content`.
- Control del razonamiento por peticion: `"chat_template_kwargs": {"enable_thinking": false}` lo desactiva y `{"reasoning_effort": "low"}` reduce el numero de tokens generados.
- Entrada multimodal de imagenes y texto: soporta contenido `image_url` en estilo OpenAI con URLs `data:` en base64.
- Tool calling / function calling: las llamadas se devuelven en el campo `tool_calls`.
- Conversacion multiturno con plantilla de chat embebida en el fichero GGUF (activada con `--jinja`).
- Capacidad de razonamiento multi-paso orientada a agentes, segun las etiquetas del repositorio (`reasoning`, `conversational`).
- Contexto largo de hasta 262.144 tokens en llama-server, con 32.768 recomendado para uso practico en memoria contenida.
- Capacidades multilingues: no disponible (no se declaran idiomas en los metadatos).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con una ventana de hasta 262k tokens, lo que permite mantener historiales largos de cliente, documentacion de producto y tickets previos en el mismo contexto sin truncar.
- Analisis de documentos e imagenes: con `--mmproj` y `--image-max-tokens 4096` o hasta 16384, puede procesar paginas completas de documentos escaneados, facturas o capturas de pantalla y responder preguntas sobre su contenido.
- Agentes con acceso a herramientas: el soporte nativo de `tool_calls` permite integrarlo en flujos donde el modelo decide invocar APIs, consultar bases de datos o ejecutar busquedas, con el modo de razonamiento activado para planificar pasos intermedios.
- Asistente de programacion en local: al ejecutarse en GGUF con llama.cpp sobre GPUs de 24 GB (IQ4_XS) o 32 GB (Q5_K_M), puede desplegarse en estaciones de trabajo sin depender de APIs externas, con cuantizaciones que conservan entre el 93,8% y el 95,8% de coincidencia en el token top respecto a BF16.
- Despliegue en servidores con GPU de 48 GB o mas: la variante Q8_0 (41,6 GB, +0,02% de perplejidad) ofrece practicamente la calidad de BF16 para servicios de inferencia en produccion con `llama-server`.
- Procesamiento en CPU sin GPU: las variantes Q4_K_M y Q4_K_S estan pensadas para ejecucion en CPU; con un escritorio de doble canal DDR5 se estiman entre 2,5 y 3,5 tokens por segundo con Q4_K_M.
- Razonamiento con presupuesto de tokens ajustado: mediante `reasoning_effort: low` o desactivando el thinking se obtienen respuestas aproximadamente la mitad de largas, adecuado para tareas de clasificacion o extraccion donde no se necesita cadena de razonamiento.
- Contenedor Docker preconstruido: existe una imagen `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu` con el parche de la arquitectura `quokka`, lo que facilita el despliegue en entornos sin compilacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona metricas de calidad de cuantizacion (perplejidad en WikiText-2 frente a BF16 y porcentaje de coincidencia en el token top), recogidas en la tabla de especificaciones tecnicas.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 13,7 GB (IQ2_M) hasta 41,6 GB (Q8_0) solo para los pesos; hay que sumar el proyector de vision (0,93 GB), aproximadamente 96 KiB por token de contexto (3 GiB a 32k) y 224 MiB de estado recurrente por secuencia.
- GPUs recomendadas por cuantizacion: IQ2_M para GPUs de 12-16 GB; IQ3_XXS para 16-20 GB; IQ4_XS para 24 GB (cabe completo con contexto de 32k); Q5_K_M para 32 GB; Q8_0 para 48 GB o mas.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con IQ4_XS, y en 32 GB con Q5_K_M. En 12-16 GB solo con IQ2_M, que degrada la perplejidad un +15,5% y baja la coincidencia del token top al 81,6%.
- Opciones de despliegue: llama.cpp con el parche `0001-quokka-architecture.patch` (contra `b13085`), `llama-server`, `llama-mtmd-cli`, imagen Docker preconstruida `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu`, y build de Ollama contra el llama.cpp parcheado disponible en `MaincodeHQ/matilda-quokka`. llama.cpp estandar, Ollama y LM Studio no soportan la arquitectura `quokka` y fallan con `unknown model architecture: 'quokka'`.
- Latencia y throughput estimados: en CPU de escritorio con DDR5 de doble canal, aproximadamente 2,5 a 3,5 tokens por segundo con Q4_K_M; en GPU que aloje el fichero completo, sensiblemente mas rapido (sin cifra concreta disponible). El rendimiento en CPU esta limitado por el ancho de banda de memoria, ya que la decodificacion lee todos los pesos una vez por token.
- Ajustes recomendados: `-c 32768 -np 1` (sin ellos llama-server reserva los 262k de contexto para 4 peticiones paralelas, unos 66 GB en CPU), `--no-repack` en CPU para ahorrar unos 15 GB, `-t` igual a nucleos fisicos menos dos, y `-ctk q8_0 -ctv q8_0` en GPU para liberar espacio y cargar mas capas.
- En CPU sin GPU se recomiendan los ficheros Q*_K frente a los IQ, porque estos ultimos requieren mas computo por peso y decodifican mas lento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada que permitan contrastar este modelo con alternativas de la misma categoria. Los unicos datos comparativos disponibles son internos al propio repositorio (calidad de cada cuantizacion GGUF frente a los pesos BF16 del mismo modelo).

## Limitaciones y advertencias

- La arquitectura `quokka` no esta soportada por llama.cpp estandar, Ollama ni LM Studio: es obligatorio aplicar el parche incluido en el repositorio o usar la imagen Docker preconstruida. Cualquier actualizacion de llama.cpp puede romper la compatibilidad con el parche, que esta hecho contra `b13085`.
- La cuantizacion IQ2_M degrada la perplejidad un +15,5% y solo conserva el 81,6% de coincidencia en el token top respecto a BF16; no es adecuada para tareas sensibles a la precision.
- La cuantizacion Q3_K_M ya supone un +4,92% de perplejidad y un 89,8% de coincidencia en el token top; por debajo de Q4 la degradacion es notable.
- El modo de razonamiento esta activado por defecto, lo que incrementa el numero de tokens generados y la latencia; en produccion conviene evaluar `reasoning_effort: low` o `enable_thinking: false` segun la tarea.
- La configuracion por defecto de llama-server reserva 262k de contexto para 4 peticiones paralelas (unos 66 GB en CPU); sin ajustar `-c` y `-np` el consumo de memoria es muy superior al esperado.
- El limite por defecto de 2.116 tokens por imagen en llama.cpp reduce la resolucion efectiva (aproximadamente 1.470 x 1.470 pixeles); las imagenes mayores se reescalan, lo que puede perder detalle en documentos densos.
- La torre de vision requiere el fichero `mmproj` adicional; sin el, el servidor funciona solo en modo texto.
- No se declaran idiomas soportados en los metadatos, por lo que no hay garantia documentada de cobertura multilingue.
- No hay informacion disponible sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, debe validarse la salida en aplicaciones criticas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las obligaciones de atribucion y de la licencia del modelo base.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Maincode/Matilda-Quokka-1-40B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio GitHub con scripts de build, recetas de imagen GPU y build de Ollama: https://github.com/MaincodeHQ/matilda-quokka
- llama.cpp (requiere el parche `llama.cpp/0001-quokka-architecture.patch` incluido en el repositorio GGUF, contra `b13085`): https://github.com/ggml-org/llama.cpp
- Imagen Docker de llama-server con el parche: `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu`
