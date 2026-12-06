# greglechin/Qwen4-35B-A3B-W4A16-g64-heretic

## Resumen

Qwen4-35B-A3B-W4A16-g64-heretic es una cuantizacion int4 (W4A16, grupo de 64, AutoRound GPTQ) del modelo Qwen4-35B-A3B en su variante "heretic", una edicion de decensurado generada con la herramienta Heretic 2.1.0 sobre el modelo original de Qwen. El autor de esta ficha de pesos es greglechin, que parte del export int4 de urakozz y le inyecta la edicion de aimeri/Qwen4-35B-A3B-heretic directamente en los pesos cuantizados, de forma que el resultado se ejecuta en una sola tarjeta Intel Arc Pro B70 mediante el motor intel-arc-inference-server.

El modelo es un MoE con vision (pipeline image-text-to-text) y una arquitectura hibrida que combina atencion lineal y atencion completa, con una cabeza MTP (multi-token prediction) y una tabla n-grama `ple-int8/` para decodificacion especulativa. El checkpoint publicado ocupa 43,2 GB en safetensors, pero el dato real de parametros del repo es de 6.828.067.475 (6,8 mil millones), muy por debajo de los 35B que sugiere el nombre; esta discrepancia no queda explicada en la model card.

La relevancia de esta publicacion es doble: por un lado, demuestra una tecnica de "requantizacion quirurgica" para inyectar una edicion de comportamiento en pesos int4 sin reentrenar; por otro, elimina el comportamiento de rechazo del modelo original. Es un artefacto experimental, con cero descargas y cero likes en el momento de la consulta, pensado para hardware Intel Arc y no para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion completa), con torre de vision y cabeza MTP |
| Parametros totales | 6.828.067.475 (dato real de safetensors); el nombre indica 35B-A3B, discrepancia no aclarada |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos int4, activaciones int16/f16), grupo de 64, AutoRound GPTQ; escalas de grupo f16 con signo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (19 shards modificados de un total no especificado), mas tabla `ple-int8/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mezcla de atencion lineal y atencion completa: la model card menciona explicitamente proyecciones `linear_attn.out_proj`, `self_attn.o_proj` y `mlp.shared_expert.down_proj`, lo que confirma un diseno con expertos compartidos y atencion hibrida. Incluye una cabeza MTP (multi-token prediction) y una tabla n-grama `ple-int8/` que actua como drafter para decodificacion especulativa. La torre de vision se conserva intacta en el checkpoint (333 tensores `model.visual.*`), por lo que el modelo acepta entradas de imagen y texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica de esta ficha concreta es el metodo de inyeccion de la edicion heretic en pesos int4: Heretic modifica 31 pesos BF16 (19 `mlp.shared_expert.down_proj`, 10 `linear_attn.out_proj` y 2 `self_attn.o_proj`) con un cambio de bajo rango del 6-37 % de la norma de cada peso. Como ese cambio es del orden del error de redondeo int4, no puede sumarse a los enteros del base (solo se conservaria el 87 %), de modo que cada uno de los 31 pesos se recuantiza desde el BF16 de aimeri usando las escalas de grupo f16 con signo de urakozz, y los grupos que la edicion empuja mas de 8,5 pasos de su escala reciben una escala RTN nueva (2 x amax / 15), lo que afecta al 7-49 % de los grupos de un tensor. El resultado conserva el 99,1 % de la edicion (rango 98,3-99,5 %) con un error del 0,121 de la norma, comparable al 0,1215 del export original de urakozz. El resto de tensores (49 proyecciones del writer, expertos, cabeza MTP) son identicos al export de urakozz.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Razonamiento con modo "thinking" (la model card menciona prompts con thinking on y off, aunque las pruebas se hicieron con thinking off).
- Comprension de imagenes: torre de vision intacta, con 333 tensores `model.visual.*`; el motor la activa con `--vision on` y escala imagenes pequenas con `--vision-min-pixels 524288`.
- Decodificacion especulativa mediante drafter DFlash 2 y tabla n-grama `ple-int8/`.
- Comportamiento de rechazo eliminado: responde a peticiones que el modelo original rechaza.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola Intel Arc Pro B70: el formato W4A16 con grupo 64 y el motor intel-arc-inference-server permiten servir el modelo en una unica tarjeta de 24 GB (B70) sin offloading a CPU, lo que lo hace adecuado para estaciones de trabajo con hardware Intel.
- Investigacion sobre decensurado y alineacion: permite estudiar como una edicion de bajo rango en 31 pesos altera el comportamiento de rechazo sin reentrenar, comparando respuestas con el base int4 y con el BF16 de aimeri.
- Evaluacion de tecnicas de requantizacion: el repo incluye `heretic_export.json` con los sha256 de cada tensor reescrito, lo que sirve como caso de referencia para medir la fidelidad de la inyeccion de ediciones en pesos int4.
- Procesamiento de documentos con imagen: al conservar la torre de vision, puede extraer texto y describir figuras en capturas, escaneos o diagramas tecnicos, activando `--vision on` en el motor.
- Generacion de codigo y texto sin restricciones de contenido: util en entornos de investigacion donde se necesita estudiar respuestas del modelo ante prompts que el original rechaza, con la advertencia de responsabilidad que indica el autor.
- Pruebas de decodificacion especulativa: combinado con el drafter RadixArk/Qwen4-35B-A3B-Dflash2, sirve para medir la tasa de aceptacion del drafter sobre un modelo editado (pendiente de medir segun la model card).
- Prototipado de asistentes conversacionales en hardware Intel: el motor acepta el directorio como argumento y nombra el modelo servido segun el directorio, lo que facilita entornos de demo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la requantizacion: 99,1 % de la edicion conservada (rango 98,3-99,5 %), error de 0,121 de la norma frente al BF16 de aimeri y 0,1215 para el export de urakozz. Tambien indica que tres prompts que el base int4 rechaza son respondidos, y que en un prompt inocuo la respuesta y el top-5 apenas cambian (dos palabras casi empatadas intercambian posicion en un paso). Quedan sin medir la divergencia KL frente al base int4, los prompts con thinking activado y la aceptacion del drafter DFlash en este modelo.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 43,2 GB, pero el motor esta disenado para ejecutarse en una unica Intel Arc Pro B70, lo que sugiere que el conjunto de pesos realmente cargado en la tarjeta es menor que el tamano del repo (posiblemente por la tabla n-grama y shards no cargados). No se dispone de una cifra exacta de VRAM en la informacion proporcionada.
- GPU recomendadas: Intel Arc Pro B70 (Battlemage), objetivo declarado del export; el tag `intel-xpu` indica soporte para la pila XPU de Intel.
- GPU de consumo: no hay datos sobre ejecucion en GPUs consumer NVIDIA o AMD; el motor intel-arc-inference-server es especifico de Intel Arc.
- Opciones de despliegue: intel-arc-inference-server (fork de greglechin para vision), con comando `b70-serve <directorio> --spec dflash --draft-model <directorio del drafter>`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| greglechin/Qwen4-35B-A3B-W4A16-g64-heretic | 6.828.067.475 (segun safetensors) | no disponible | W4A16 g64 AutoRound GPTQ | Apache-2.0 | Intel Arc Pro B70 |
| urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ | no disponible | no disponible | W4A16 g64 AutoRound GPTQ | Apache-2.0 (segun base) | Intel Arc Pro B70 |
| aimeri/Qwen4-35B-A3B-heretic | no disponible | no disponible | BF16 | Apache-2.0 | GPU generica |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache-2.0 | GPU generica |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones completas de las alternativas. La diferencia clave entre las cuatro variantes es el formato (BF16 frente a int4), la presencia o no de la edicion heretic y el hardware soportado.

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado: el modelo respondera a peticiones que el original rechaza. El autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se ha medido la divergencia KL frente al base int4, por lo que no hay cuantificacion del posible deterioro en calidad.
- La edicion solo se ha verificado con thinking off; el comportamiento con thinking activado esta sin medir.
- La aceptacion del drafter DFlash sobre este modelo concreto no se ha medido, lo que puede afectar al rendimiento real de la decodificacion especulativa.
- Discrepancia entre el nombre (35B-A3B) y los parametros reales del safetensors (6,8B): conviene verificar el checkpoint antes de asumir el tamano.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- Despliegue restringido al motor intel-arc-inference-server y a hardware Intel Arc; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- La vision esta desactivada por defecto y consume memoria de la tarjeta reservada a la cache KV; hay que activarla explicitamente con `--vision on`.
- Licencia Apache-2.0 permite uso comercial, pero el decensurado puede entrar en conflicto con politicas de contenido de plataformas y con la legislacion aplicable.
- Modelo con cero descargas y cero likes: no hay validacion de la comunidad ni informes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/greglechin/Qwen4-35B-A3B-W4A16-g64-heretic
- Modelo base de la edicion: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Export int4 de referencia: https://huggingface.co/urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Motor de inferencia (original): https://github.com/urakozz/intel-arc-inference-server
- Fork del motor con vision: https://github.com/greglechin/intel-arc-inference-server
- Script de exportacion: https://github.com/greglechin/intel-arc-inference-server/blob/main/tools/quantize/qwen4exp/heretic_export.py
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
