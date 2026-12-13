# luvette/Golden-Inkling-2-Mini-Turbo-IQ3-Abliterated

## Resumen

Golden-Inkling-2-Mini-Turbo-IQ3-Abliterated es una cuantizacion GGUF de la familia Inkling-2-Mini, publicada por el usuario luvette, que aplica una tecnica de "abliteration" directamente sobre los tensores cuantizados del modelo. El modelo parte de la cuantizacion Golden de Da7em (nivel Turbo IQ3) y le transfiere el delta de abliteration calculado sobre el build de referencia de Huihui AI, modificando unicamente los tensores `attn_output` de las capas 8 a 12. El resultado es un GGUF de 12,5 GB que conserva el tamano, el recuento de tensores y los metadatos del fichero original, con solo cinco tensores alterados.

La relevancia de esta publicacion es metodologica: demuestra que la abliteration se puede aplicar sobre pesos ya cuantizados sin desquantizar el modelo completo, parcheando bytes in-place en los offsets originales. Esto reduce drasticamente los requisitos de computo y memoria frente a un ciclo completo de desquantizacion, edicion y recuantizacion. El modelo subyacente, Inkling-2-Mini de Thinking Machines, es un transformer de aproximadamente 26.070 millones de parametros totales segun los safetensors del modelo base, orientado a generacion de texto conversacional con un modo de computo interno por bucles ("loopcore").

El modelo esta pensado para despliegue local en GPUs de consumo: el autor verifica su funcionamiento en una RTX 3070 de 8 GB con llama.cpp y RustingStrata, con decodificacion visible de unos 53 tokens por segundo. La licencia es Apache-2.0 y el build es una contribucion comunitaria independiente, sin afiliacion con Thinking Machines, Da7em ni Huihui AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Inkling-2, con computo interno por bucles "loopcore") |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion verificada con `-c 65536`); 32K en prueba con RustingStrata |
| Tipos de cuantizacion | IQ3 (nivel Turbo) con tensores editados en Q6_K; cache KV en q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 12.523.761.056 bytes) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un transformer de unos 26.070 millones de parametros totales. La model card del build derivado menciona un mecanismo de "loopcore" por el que el modelo consume tokens en computo interno por bucles antes de emitir la salida visible; esto implica que la latencia real por respuesta es superior a la que sugiere la tasa de decodificacion de tokens visibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es el metodo de abliteration sobre pesos cuantizados. El autor desquantiza los tensores `blk.{8..12}.attn_output.weight` en tres ficheros (stock GSQ, GSQ abliterado y Golden), verifica que los 704 nombres y formas de tensor coinciden, y aplica la transplantacion `W_golden_ablated = W_golden + (W_abliterated − W_stock)`. Despues recuantiza los cinco tensores editados a Q6_K con un cuantizador NumPy propio (coseno de ida y vuelta de 0,99982 frente a la fuente en coma flotante) y parchea los bytes en los offsets originales. La verificacion reporta que la direccion del delta transplantado se conserva con coseno de 0,978 a 0,984 por tensor y magnitudes dentro del 2 % del delta origen, y que el resto de tensores permanece byte a byte identico al fichero Golden de partida. El delta de abliteration proviene del build `huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF`, que modifica unicamente esos cinco tensores de atencion.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento aritmetico con pasos intermedios: el autor verifica correctamente la operacion 17 × 24.
- Generacion de codigo: prueba superada con una implementacion iterativa de Fibonacci.
- Conteo exacto de secuencias largas: prueba de conteo de 1 a 500 con temperatura 0,7 superada sin errores.
- Modo de computo interno por bucles ("loopcore") que consume tokens antes de la salida visible; el parametro `reasoning_effort: minimal` reduce esa sobrecarga.
- Control de razonamiento mediante `--no-reasoning-preserve` en llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).

## Casos de uso

- Asistencia conversacional local en equipos de gama media: con 12,5 GB de fichero y una receta verificada para 8 GB de VRAM, el modelo se puede servir en una estacion de trabajo con RTX 3070 para chat multi-turno con contexto de hasta 65.536 tokens, sin depender de APIs externas.
- Generacion de codigo en entornos air-gapped: el modelo resuelve tareas de programacion (Fibonacci iterativo verificado) y se integra en llama.cpp mediante `llama-server`, lo que permite montar un asistente de codigo interno sin salida de datos a la nube.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada, con cache KV cuantizada en q4_0 para contener el consumo de memoria.
- Experimentacion en investigacion sobre alineacion y abliteration: al ser un build abliterado con delta documentado y verificable (SHA256 y cosenos por tensor), sirve como material reproducible para estudiar el efecto de la edicion de tensores de atencion sobre el comportamiento del modelo.
- Pruebas de razonamiento aritmetico y verificacion de pasos: util para evaluar cadenas de razonamiento en tareas de calculo con pasos intermedios, ajustando `reasoning_effort: minimal` para reducir latencia.
- Despliegue en pipelines de CI para validacion de cuantizaciones: el metodo de parcheo in-place descrito permite replicar el flujo sobre otros GGUF y comprobar la integridad byte a byte de los tensores no editados.
- Servicio de inferencia ligero con RustingStrata: el autor confirma carga como fichero unico a 32K de contexto en una RTX 3070, lo que facilita entornos de demo o prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye pruebas cualitativas locales en una RTX 3070 con RustingStrata:

| Prueba | Resultado | Condiciones |
|---|---|---|
| Conteo de 1 a 500 | Secuencia exacta | Temperatura 0,7, ~53 tok/s de decodificacion visible |
| Aritmetica (17 × 24) | Correcto con pasos intermedios | No especificado |
| Codigo (Fibonacci iterativo) | Correcto | No especificado |
| Carga y servicio | Correcto | RustingStrata 1.8.1, RTX 3070 8 GB, 32K contexto |

## Requisitos de hardware

- VRAM estimada: 8 GB es suficiente segun la receta verificada del autor, que descarga a CPU los tensores de embedding, las capas 0-7, 18-23 y las proyecciones de expertos FFN mediante `--override-tensor`.
- GPU recomendadas: RTX 3070 (verificada por el autor); cualquier GPU con 8 GB o mas puede funcionar con la misma receta de offload parcial.
- Cabe en GPU de consumo: si, verificado en RTX 3070 con 8 GB.
- Opciones de despliegue: llama.cpp b13032 o superior (`llama-server`), RustingStrata 1.8.1; compatible con endpoints.
- Parametros de inferencia verificados: `-ngl 99 -fa on -c 65536 -ctk q4_0 -ctv q4_0 -np 1 -b 256 -ub 64 -t 8 --jinja --no-op-offload --no-reasoning-preserve`.
- Rendimiento: aproximadamente 53 tokens por segundo de decodificacion visible en RTX 3070; la latencia real por respuesta es mayor porque el modelo consume tokens en computo interno antes de la salida visible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Golden-Inkling-2-Mini-Turbo-IQ3-Abliterated | ~26,07 mil millones | 65.536 | Apache-2.0 | GGUF (12,5 GB) | Build abliterado sobre cuantizacion Golden, verificado en 8 GB VRAM |
| Da7em/Golden-Inkling-2-Mini-8GB-GGUF | ~26,07 mil millones | no disponible | Apache-2.0 | GGUF | Modelo base directo de esta publicacion, sin abliteration |
| huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF | ~26,07 mil millones | no disponible | Apache-2.0 | GGUF | Fuente del delta de abliteration (build GSQ-RCO) |
| thinkingmachines/Inkling-2-Mini | ~26,07 mil millones | no disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar ni modificar |

## Limitaciones y advertencias

- La abliteration elimina o atenua mecanismos de rechazo del modelo base; el comportamiento resultante en temas sensibles no esta evaluado y puede producir respuestas que el modelo original bloquearia.
- Solo se han modificado cinco tensores de atencion (capas 8 a 12); el resto del comportamiento, incluidos sesgos y alucinaciones del modelo base, se conserva intacto.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad de este build concreto.
- Los idiomas soportados no estan declarados; no se puede asumir un rendimiento multilingue sin evaluacion previa.
- La latencia real por respuesta es superior a la que sugiere la tasa de decodificacion visible debido al computo interno por bucles; en produccion conviene medir el tiempo hasta el primer token y el tiempo total por respuesta.
- La receta de despliegue depende de una version concreta de llama.cpp (b13032 o superior) y de flags especificos (`--override-tensor`, `--no-reasoning-preserve`); otras versiones pueden requerir ajustes.
- Aunque la licencia es Apache-2.0, el build es una contribucion comunitaria independiente sin aval de Thinking Machines, Da7em ni Huihui AI; para uso comercial conviene revisar la cadena de derivacion completa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad sobre la calidad del build.

## Enlaces

- Hugging Face: https://huggingface.co/luvette/Golden-Inkling-2-Mini-Turbo-IQ3-Abliterated
- Modelo base Golden: https://huggingface.co/Da7em/Golden-Inkling-2-Mini-8GB-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fuente del delta de abliteration: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF
