# bos98/Qwen4-35B-A3B-Abliterated-BF16

## Resumen

Qwen4-35B-A3B-Abliterated-BF16 es una modificacion del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario bos98 en Hugging Face. No se trata de un reentrenamiento ni de un fine-tuning: es el checkpoint original en precision completa (BF16) al que se le ha aplicado una tecnica de "abliteration", es decir, la ortogonalizacion de las filas de escritura residual de determinados tensores contra la direccion de rechazo (estilo Arditi et al., 2024). El objetivo declarado es eliminar el "circuito de rechazo duro" del modelo base sin modificar nada mas y sin cuantizar, de modo que sirva como fuente lossless para que otros desarrolladores generen sus propias versiones cuantizadas o adaptadores.

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) segun la etiqueta `qwen4_moe`, con capacidades multimodales (el repo incluye pesos `model.visual.*`) y una cabeza MTP (multi-token prediction) embebida. El nombre comercial sugiere 35B de parametros totales y 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros, un dato que conviene tener en cuenta a la hora de planificar hardware.

La relevancia de esta ficha radica en que documenta un caso de uso muy concreto y de nicho: la investigacion sobre alineacion y seguridad de modelos, y la produccion de variantes sin censura para pipelines que requieren baja tasa de rechazo. No es un modelo para despliegue en produccion orientado al usuario final sin las salvaguardas adecuadas, y el propio autor lo advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (pesos visuales incluidos), cabeza MTP embebida |
| Parametros totales | 56.823.261.843 (recuento real de safetensors); el nombre indica 35B |
| Parametros activos | 3B segun el nombre del modelo (no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repo publica BF16 sin cuantizar; el autor remite a una variante MLX 4-bit separada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Safetensors en layout MLX (BF16), ~106 GB de pesos; repo de 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura de base es la del Qwen4-35B-A3B: un transformer con mezcla de expertos, con pesos separados para el modelo de lenguaje (`model.language_model.*`), el codificador visual (`model.visual.*`) y una cabeza de prediccion multi-token (`mtp.*`). El autor no detalla en la model card el numero de capas, la dimension oculta ni la composicion exacta de los expertos, por lo que esos datos deben consultarse en la model card del modelo base.

El entrenamiento original corresponde integramente a Qwen/Qwen4-35B-A3B; esta variante no anade datos ni pasos de fine-tuning. La unica intervencion es una abliteration: se ortogonalizaron las filas de escritura residual de 36 tensores (`o_proj`, `out_proj` y `down_proj` de expertos MoE, en las capas 7 a 28) contra la direccion de rechazo, con una intensidad de 0,7. El autor afirma que la regresion medida es nula en 40 ejecuciones ciegas de codigo (Python, TypeScript, Rust, Next.js, AWS) frente a un modelo instruct de clase frontier, con cero diferencias en correccion del codigo ejecutado y dos victorias de comparacion. Tambien indica que se eliminan los rechazos duros (0 rechazos en las pruebas) pero se conserva aproximadamente el 30% del margen de activacion del hedging suave. Estos datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo en multiples lenguajes (Python, TypeScript, Rust, React/Next.js), segun las pruebas declaradas por el autor.
- Capacidades multimodales: el repo incluye pesos visuales (`model.visual.*`), por lo que el modelo conserva la vision del base.
- Prediccion multi-token (MTP) mediante la cabeza embebida, util para decodificacion especulativa.
- Tasa de rechazo reducida: el autor reporta 0 rechazos duros en las pruebas realizadas, con hedging suave parcialmente conservado.
- Compatibilidad con el tokenizer nativo de Qwen4 (`encoding_qwen4.py` + `tiktoken`) y con los ficheros de tokenizer rapido de Hugging Face incluidos en `tokenizer-compat/`.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; se heredaria del modelo base si este lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como base lossless para estudiar el efecto de la abliteration sobre el comportamiento de rechazo, comparando directamente contra el checkpoint original sin artefactos de cuantizacion.
- Generacion de variantes cuantizadas: al ser BF16 sin modificar, cualquier equipo puede aplicar sus propios esquemas de cuantizacion (MLX 4-bit, GGUF, AWQ) partiendo de una base ya abliterada, en lugar de ablacionar sobre un 4-bit de terceros.
- Generacion de codigo en pipelines internos: las pruebas del autor cubren Python, TypeScript, Rust y Next.js con verificacion estricta de tipos y tests, lo que lo hace adecuado para tareas de generacion de codigo donde se quiere evitar que el modelo rechace peticiones legitimas por precaucion excesiva.
- Desarrollo de adaptadores y forks de investigacion: la preservacion del nombrado HF (`model.language_model.*`, `model.visual.*`, `mtp.*`) facilita integrar LoRAs y adaptadores sobre esta base.
- Procesamiento de documentos con componente visual: al conservar los pesos visuales, puede emplearse en tareas de comprension de imagenes o documentos escaneados en entornos de investigacion.
- Experimentacion con decodificacion especulativa: la cabeza MTP embebida permite probar tecnicas de decodificacion acelerada en el ecosistema MLX.
- Evaluacion de sesgos y robustez: util para medir como cambia la tasa de rechazo y el hedging al aplicar abliteration con distintas intensidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta una comparacion interna de 40 ejecuciones ciegas de codigo frente a un modelo instruct de clase frontier no identificado, con 2 victorias de comparacion y cero diferencias en correccion del codigo ejecutado. Estos datos no constituyen un benchmark reproducible y no se presentan cifras absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 106 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 120-140 GB de memoria unificada o VRAM.
- GPU recomendadas para BF16: configuraciones multi-GPU como 2x A100 80 GB, 2x H100 80 GB o una H200 de 141 GB. No cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) en BF16.
- Consumer GPU: solo mediante cuantizacion. El autor remite a la variante MLX 4-bit (bos98/Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP) para equipos Apple Silicon; para GPUs NVIDIA seria necesario generar una cuantizacion propia a partir de este BF16.
- Opciones de despliegue: el formato es safetensors en layout MLX, por lo que el camino natural es MLX en Apple Silicon. El autor indica que tambien carga en cualquier framework que lea el layout MLX. Para vLLM, llama.cpp, Ollama o TGI seria necesario convertir los pesos a un formato compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bos98/Qwen4-35B-A3B-Abliterated-BF16 | 56,8B reales (35B nominales, 3B activos) | no disponible | Apache-2.0 | Safetensors MLX BF16 | Abliterated, sin cuantizar |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | Apache-2.0 | Safetensors | Modelo original con alineacion de seguridad intacta |
| bos98/Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP | 35B nominales, 3B activos | no disponible | Apache-2.0 | MLX 4-bit | Variante cuantizada del mismo autor, con vision y MTP |

No se dispone de datos de rendimiento comparativos verificables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce el comportamiento de rechazo tambien en dominios sensibles para la seguridad, por lo que el modelo puede responder con confianza donde el base habria advertido, y puede estar confiadamente equivocado.
- No ha sido alineado para seguridad en usos de alto riesgo; las salidas no constituyen consejo medico, legal, financiero ni de seguridad.
- El autor declara explicitamente que el modelo se ofrece "as-is", sin garantia de ningun tipo, y no acepta responsabilidad por su uso o despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor solo afirma que no hay regresion medible en correccion de codigo, no en veracidad factual general.
- Sesgos conocidos: no documentados en la informacion disponible; se heredarian los del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la model card.
- El recuento real de parametros (56,8B) difiere del nominal (35B), lo que puede afectar a las estimaciones de memoria y a la planificacion de despliegue.
- El formato MLX limita el uso directo fuera del ecosistema Apple Silicon sin conversion previa.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de alineacion de seguridad hace desaconsejable su despliegue directo ante usuarios finales sin filtros adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bos98/Qwen4-35B-A3B-Abliterated-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit del mismo autor: https://huggingface.co/bos98/Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP
- Referencia metodologica de abliteration (Arditi et al., 2024): no disponible como enlace en la informacion proporcionada
