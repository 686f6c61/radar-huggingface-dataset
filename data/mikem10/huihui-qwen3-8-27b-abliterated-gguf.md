# MikeM10/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una coleccion de cuantizaciones GGUF publicada por el usuario MikeM10 a partir del modelo Qwen/Qwen3.8-27B, una variante multimodal (image-text-to-text) de la familia Qwen3. El paquete aplica la tecnica conocida como abliteration para eliminar los rechazos del modelo original, es decir, reducir la tendencia a negarse a responder determinadas peticiones. El autor original de la receta de abliteracion es huihui-ai, y esta publicacion agrupa multiples series derivadas de distintos repositorios de cuantizacion (unsloth, ISTA-DASLab, prism-ml, ukisai y ConwayResearch).

El modelo base tiene 27B de parametros segun la nomenclatura del identificador, con una ventana de contexto que el autor documenta hasta 1.048.576 tokens mediante escalado YaRN sobre un contexto original de 262.144 tokens. La publicacion incluye variantes desde BF16 hasta cuantizaciones de 2 bits y ternarias, estas ultimas con kernels de atencion hibrida propios que requieren un fork de llama.cpp. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad de entrada de imagen mediante el archivo mmproj.

Su relevancia practica reside en ofrecer una via de despliegue local de un modelo de 27B con contexto muy largo y vision, en formatos que van desde BF16 en dos GPU de 96 GB hasta cuantizaciones de baja precision para hardware de consumo. La licencia declarada es Apache 2.0. El repositorio ocupa 865,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hibrido atencion/SSM segun la nomenclatura de pesos del autor); soporta MTP y vision |
| Parametros totales | 27B (segun el identificador del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con escalado YaRN (rope-scale 4) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, UD-DW, GSQ-RCO, ternaria (Ternary-Bonsai-2), Swift y Underdog-Saluki |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj separado para la parte visual) |

## Arquitectura y entrenamiento

La informacion disponible no documenta el proceso de preentrenamiento ni de alineacion del modelo base Qwen/Qwen3.8-27B; la model card se centra exclusivamente en el proceso de abliteration y en las cuantizaciones derivadas. Los nombres de tensores que el autor menciona al describir las conversiones (token_embd, output, ffn_down, ssm_out, attn_output) indican una arquitectura hibrida que combina capas de atencion con capas de tipo SSM, ademas de componentes MTP (multi-token prediction) y un modulo visual.

El procedimiento de abliteration aplicado no modifica las primeras capas: en la serie UD se abliteran las capas 17 a 52 (indexacion base 0) y en las series GSQ-RCO, UD-DW, Ternary, Swift y Underdog-Saluki solo las capas 22 a 52. El modulo MTP y el componente visual no se modifican. Para mejorar la calidad de respuesta, las ponderaciones objetivo de la abliteration se convierten a Q8_0 en las cuantizaciones por debajo de Q8_0 (sufijo K_L) y a BF16 en la variante Q8_0_L, lo que provoca que algunos archivos de menor bit-depth pesen mas que los de mayor bit-depth. La serie patch-unsloth anade 27 pesos nuevos y permite aplicar el parche sobre cualquier variante de unsloth/Qwen3.8-27B-GGUF, desde UD-IQ1_S hasta BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte de etiquetas think del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el archivo mmproj.
- Contexto extensible hasta 1.048.576 tokens con escalado YaRN configurado en llama-server.
- Capacidad de prediccion multi-token (MTP) conservada en el modelo base.
- Comportamiento sin rechazos (uncensored) por efecto de la abliteration.
- Compatibilidad con el formato GGUF y con llama.cpp, incluyendo soporte CUDA y Metal.
- Soporte de plantilla de chat mediante la opcion --jinja de llama-server.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Despliegue local de un modelo de 27B con vision: usando la variante BF16 y el archivo mmproj en dos RTX 6000 Pro se obtiene un servidor llama-server con entrada de imagen y contexto de 1M tokens, adecuado para analisis de documentos extensos con imagenes intercaladas.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens con YaRN permite pasar libros completos, expedientes o repositorios de codigo en una sola peticion sin troceado previo.
- Investigacion sobre seguridad y alineacion: las variantes abliterated permiten estudiar el efecto de eliminar los rechazos sobre el comportamiento del modelo, comparando series con distinto rango de capas abliteradas (17-52 frente a 22-52).
- Evaluacion de cuantizaciones extremas: la inclusion de variantes UD-IQ1_S, ternarias y GSQ-RCO facilita medir la degradacion de calidad de un modelo de 27B en regimenes de 1 a 2 bits por peso.
- Prototipado en hardware de consumo: las cuantizaciones Q2_K_L a Q5_K_L permiten ejecutar el modelo en GPU consumer con llama.cpp, aunque el autor advierte de que los archivos K_L no siguen el orden habitual de tamanos.
- Analisis de imagenes en entornos aislados: al ejecutarse con llama-server en local y con CUDA o Metal, el modelo puede atender tareas de descripcion y extraccion de informacion de imagenes sin salida a red.
- Validacion de kernels de atencion hibrida ternaria: la serie Ternary-Bonsai-2 sirve para probar el fork PrismML-Eng/llama.cpp en tareas reales de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el autor ejecuta la variante BF16 con contexto de 1.048.576 tokens en 2x RTX 6000 Pro (96 GB cada una) con -ngl 99 y cache K/V en BF16.
- GPU recomendadas: 2x RTX 6000 Pro para BF16 con contexto maximo; el resto de configuraciones no se detalla.
- GPU consumer: no se documenta que variante concreta cabe en que tarjeta; las cuantizaciones de 2 bits y ternarias estan etiquetadas como on-device, pero sin cifras de VRAM.
- Opciones de despliegue: llama-server de llama.cpp (comando documentado), con soporte CUDA y Metal. Las variantes ternarias requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estandar.
- Latencia y throughput: no disponibles.
- Nota de configuracion: el autor usa -fa on, -c 1048576, -np 1, --rope-scaling yarn, --rope-scale 4, --yarn-orig-ctx 262144, --override-kv qwen2.context_length=int:1048576, cache K/V en bf16, -b 4096, -ub 1024 y --jinja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF (esta ficha) | 27B (no verificado) | 262.144 nativos / 1.048.576 con YaRN | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B | 27B (segun identificador) | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| unsloth/Qwen3.8-27B-GGUF | 27B | no disponible en la informacion | no disponible en la informacion | GGUF en Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | no disponible en la informacion | no disponible en la informacion | GGUF en Hugging Face |

No hay datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- La abliteration es un procedimiento tosco y de prueba de concepto segun el propio autor; puede degradar capacidades del modelo original y aumentar la probabilidad de respuestas inapropiadas o incorrectas.
- Las series con abliteration parcial (capas 17-52 o 22-52) conservan capas sin modificar; el autor indica que pueden aparecer avisos o disclaimers del modelo.
- Las cuantizaciones K_L no son estandar: los archivos Q2_K_L pueden ser mayores que Q3_K o Q4_K, lo que complica la seleccion por tamano.
- Las variantes ternarias solo funcionan con el fork PrismML-Eng/llama.cpp; llama.cpp estandar no las ejecuta.
- El contexto de 1.048.576 tokens requiere escalado YaRN y una configuracion manual de llama-server; no es el comportamiento por defecto.
- La informacion no especifica idiomas soportados, por lo que no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- La licencia Apache 2.0 se declara en la model card, pero el modelo base y los repositorios de origen de las series derivadas tienen sus propias condiciones que deben verificarse antes de uso comercial.
- El recuento de parametros no esta verificado y el repositorio ocupa 865,3 GB, lo que exige planificar el almacenamiento antes de descargar.
- El modelo base y algunas series derivadas no tienen documentacion disponible en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de la receta: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Metodo de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Serie GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Serie ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Serie Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
