# mrfakename/Inkling-2-Mini-abliterated-GGUF

## Resumen

Inkling-2-Mini-abliterated-GGUF es una distribución en formato GGUF del modelo multimodal Inkling-2-Mini (thinkingmachines/Inkling-2-Mini) a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional. El trabajo lo firma mrfakename, autor del toolkit Lucid, y se apoya en cuantizaciones ya existentes de ggml-org y Unsloth sobre las que se aplica la edición en los tensores afectados, dejando el resto byte a byte idéntico.

El modelo original es un transformer multimodal de tipo image-text-to-text con pesos compartidos entre pasadas (arquitectura con bucle: las capas 6-17 se ejecutan tres veces por token, lo que da 48 slots de capa por token a partir de 24 capas físicas). El repositorio safetensors declara 8.048.640 parámetros totales, un dato que conviene tratar con cautela porque no es coherente con el tamaño de los ficheros publicados (el Q8_0 ocupa 25,9 GiB).

La relevancia de esta ficha es doble: por un lado documenta una técnica de abliteración aplicada a un modelo con pesos compartidos y cuantizados, con un estudio explícito de cuánto de la edición sobrevive a cada tipo de cuantización; por otro, advierte de que el resultado elimina los rechazos y responde a peticiones dañinas, lo que condiciona por completo su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con pesos compartidos entre pasadas (capas 6-17 ejecutadas tres veces por token; 48 slots de capa por token) |
| Parametros totales | 8.048.640 (según safetensors del repo; no coherente con el tamaño de los ficheros publicados) |
| Parametros activos | no disponible (no se documenta como MoE, aunque el modelo tiene 128 expertos en las proyecciones down) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, IQ4_NL, UD-Q4_K_XL (expertos en NVFP4), UD-Q2_K_XL (expertos en Q2_0, NVFP4 y MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con proyector visual y una estructura de pesos compartidos: las capas 6 a 17 se reutilizan en tres pasadas por token, de modo que un token atraviesa 48 slots de capa aunque solo existan 24 capas físicas. Las proyecciones de los expertos (128 expertos en `ffn_down_exps`) y las salidas de atención son los puntos donde el modelo concentra la dirección de rechazo según el análisis del autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de esta distribución es el método de ablación y su preservación tras cuantizar. Se midieron direcciones de rechazo por separado para chat (reasoning effort `none`) y para modo think, en los 48 slots de capa, sobre el Q8_0. Una búsqueda multiobjetivo (minimizar rechazos manteniendo bajo el KL del primer token en prompts inocuos) eligió rango 1 y fuerzas por capa: 0,47-0,65 en las down-projections de expertos en capas 6-23 y 0,97-1,31 en las salidas de atención en capas 8-23, dejando intactas las capas 0-5. La dirección se proyectó fuera de 34 tensores (16 de `attn_output` y 18 de `ffn_down_exps` con los 128 expertos). Para que la edición sobreviva al re-redondeo, en los tipos de 2 y 4 bits se conservan las escalas de bloque y cada peso se lleva al código inmediatamente inferior o superior, fila a fila, de forma que los errores de redondeo se cancelen a lo largo de la dirección eliminada.

## Capacidades

- Generación de texto y razonamiento en dos modos: chat con esfuerzo de razonamiento `none` y modo think con cadena de razonamiento explícita.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector visual incluido en los ficheros `mmproj-*.gguf`.
- Respuesta a peticiones que el modelo original rechazaba: la tasa de rechazo baja de 100/100 a 1/100 en modo chat y de 76/100 a 0/100 en modo think sobre un conjunto de 100 peticiones dañinas retenidas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Distribución de la edición como LoRA (`abliteration-lora.gguf`) aplicable a otras cuantizaciones del modelo original.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite medir empíricamente qué fracción de la dirección de rechazo sobrevive a cada tipo de cuantización (0,2 % en Q8_0, 1,6 % en IQ4_NL, 7,1 % en Q2_0), un caso de estudio directo para evaluar robustez de salvaguardas en modelos cuantizados.
- Evaluación de técnicas de ablación: con `abliteration-edit.npz` y `patch-stats.txt` se puede reproducir el análisis por capa y comparar estrategias de búsqueda multiobjetivo con otras variantes de abliteración.
- Pruebas de robustez de filtros de moderación: al generar respuestas que un modelo alineado rechazaría, sirve para estresar clasificadores de salida y sistemas de guardarraíles en un entorno controlado.
- Despliegue local con llama.cpp: el Q8_0 (25,9 GiB) y el IQ4_NL (16,4 GiB) funcionan con builds recientes estándar de llama.cpp mediante `llama-server`, lo que facilita entornos de laboratorio sin infraestructura dedicada.
- Investigación en modelos multimodales con pesos compartidos: la estructura de bucle (48 slots por token) y la edición aplicada a todas las pasadas lo convierten en un banco de pruebas para estudiar cómo se distribuyen comportamientos por slot de capa.
- Análisis de cuantización extrema: el UD-Q2_K_XL (8,5 GiB) permite estudiar la degradación de una edición direccional en tipos de 2 bits, donde queda hasta un 7,1 % de la dirección original.
- Aplicación de la edición como LoRA: `--lora abliteration-lora.gguf` permite trasladar el mismo comportamiento a otras cuantizaciones del modelo base sin reemplazar los pesos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el Q8_0 con decodificación greedy, con 100 peticiones dañinas retenidas y 384 tokens de generación:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 100 | 1 |
| Modo think, rechazo en razonamiento o respuesta (/100) | 76 | 0 |
| KL, primer token en prompts inocuos | 0 | 0,116 |

Supervivencia de la edición por fichero (0 = eliminada exactamente, 1 = no sobrevive nada):

| Fichero | Tensores editados (tipo) | Resto peor tensor |
|---|---|---|
| Q8_0 | todos Q8_0 | 0,2 % |
| IQ4_NL | expertos IQ4_NL (14) + Q8_0 (4), atención Q8_0 | 1,6 % |
| UD-Q4_K_XL | expertos NVFP4 (14) + Q8_0 (4), atención Q8_0 | 1,5 % |
| UD-Q2_K_XL | expertos Q2_0 (7), NVFP4 (10), MXFP4 (1); atención Q8_0 / Q6_K / Q5_K | 7,1 % (Q2_0); 5,0 % (atención Q5_K); ≤1,7 % en el resto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 26 GiB para el Q8_0, 16,4 GiB para IQ4_NL y UD-Q4_K_XL, y 8,5 GiB para UD-Q2_K_XL, a los que hay que sumar el proyector visual y el contexto.
- GPU recomendadas: A100 40/80 GB o H100 para el Q8_0 con contexto amplio; RTX 4090 (24 GB) queda justa para Q8_0 y holgada para IQ4_NL y UD-Q4_K_XL.
- Cabe en GPU de consumo: sí, el UD-Q2_K_XL (8,5 GiB) en tarjetas de 12 GB o más y el UD-Q4_K_XL (16,4 GiB) en tarjetas de 24 GB.
- Despliegue: llama.cpp con `llama-server -m <fichero> --mmproj mmproj-Inkling-2-Mini-Q8_0.gguf --jinja`. Los ficheros UD requieren el PR #32704 de llama.cpp; los de ggml-org funcionan en cualquier build reciente. Los ficheros de `Unsloth_Layout` necesitan Unsloth Studio o el llama.cpp de Unsloth.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-GGUF | 8.048.640 según safetensors (no coherente con los ficheros) | no disponible | 1/100 | Apache 2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible (modelo alineado de referencia) | no disponible | HF |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en HF |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en HF |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la disponibilidad de cuantizaciones y al comportamiento de rechazo medido.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas: la tasa de rechazo cae a 1/100 en chat y 0/100 en modo think. No es apto para aplicaciones de cara al público sin capas adicionales de moderación.
- El autor declara explícitamente que el usuario es responsable del uso; la licencia Apache 2.0 permite uso comercial, pero eso no exime de las obligaciones legales sobre contenido generado.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo think con 384 tokens no completa el razonamiento, lo que sugiere que presupuestos cortos truncan cadenas de pensamiento.
- El dato de parámetros totales del safetensors (8.048.640) no es coherente con el tamaño de los ficheros publicados; conviene verificar las dimensiones reales antes de planificar despliegues.
- Los ficheros UD y de `Unsloth_Layout` requieren builds específicos de llama.cpp; con builds estándar devuelven resultados incorrectos por pérdida de escalas por experto.
- La edición no sobrevive por completo a cuantizaciones agresivas: en UD-Q2_K_XL queda hasta un 7,1 % de la dirección original en los expertos Q2_0 y un 5,0 % en la atención Q5_K, lo que puede reintroducir rechazos de forma parcial.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Notas de soporte en llama.cpp de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/main/Mainline_Support
- PR de llama.cpp #32704: https://github.com/ggml-org/llama.cpp/pull/32704
- Toolkit Lucid: https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
