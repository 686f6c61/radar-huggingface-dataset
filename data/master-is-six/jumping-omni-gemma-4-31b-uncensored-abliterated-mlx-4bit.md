# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un ajuste fino tipo "abliterated" y "uncensored" construido sobre el modelo multimodal google/gemma-4-31B-it. Lo publica el usuario master-is-six en Hugging Face y esta pensado para ejecutar inferencia local de vision-lenguaje en Macs con memoria unificada de 24 a 32 GB, algo que el checkpoint BF16 original (58,28 GiB) no permite.

El modelo conserva el codificador visual nativo del Gemma-4-31B y elimina el comportamiento de rechazo por defecto mediante tecnicas de abliteration, de modo que responde a practicamente cualquier prompt sin filtros de seguridad. Su interes practico es doble: por un lado permite investigacion local sin restricciones de contenido; por otro ofrece un pipeline multimodal (image-text-to-text) en un tamano de 17,19 GiB que cabe en hardware de consumo Apple.

El repositorio ocupa 18,5 GB y se distribuye bajo licencia Apache-2.0, con soporte declarado para ingles y chino. Existen variantes hermanas del mismo autor en GGUF (con imatrix y 8 niveles), BF16 y MLX 6-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM) con codificador visual nativo; base google/gemma-4-31B-it |
| Parametros totales | 31B (segun la nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (esta variante); el autor tambien publica MLX 6-bit, GGUF imatrix en 8 niveles y BF16 |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (4-bit), tamano 17,19 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-4-31B-it, un transformer denso de 31B parametros con capacidad multimodal (image-text-to-text) que incorpora un codificador visual nativo. Sobre ese checkpoint, el autor aplico un proceso de abliteration y post-entrenamiento para eliminar el comportamiento de rechazo por defecto ("zero-refusal", "dual-mode-uncensored"), seguido de una cuantizacion a 4 bits en formato MLX que preserva el codificador visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el ajuste fino. La model card indica que los benchmarks publicados se midieron sobre el export Q8_0 del checkpoint BF16 padre, no sobre esta cuantizacion de 4 bits, que solo fue verificada para integridad de tensores mediante SHA256SUMS.txt. El modelo soporta un modo de razonamiento activable mediante etiquetas think, y el autor reporta una prueba de "anti-loop" sobre generacion continua de 1.880 caracteres con metrica uniq4 de 1.000.

## Capacidades

- Generacion de texto y razonamiento con modo extendido opcional (etiquetas think).
- Comprension de imagenes: pipeline image-text-to-text con codificador visual nativo.
- Generacion de codigo: el autor reporta HumanEval 96,3% y HumanEval+ 93,3% en protocolo EvalPlus greedy.
- Tool calling / function calling: 10/10 en esquema JSON estricto segun la model card.
- Capacidades de agente y razonamiento multi-paso (etiquetado como "agent" y "reasoning").
- Multilingue limitado a ingles y chino.
- Comportamiento sin rechazos por defecto (uncensored), tanto en modo directo como en modo razonamiento.
- Generacion de texto largo sin bucles de repeticion (prueba anti-loop del autor).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar comportamiento sin filtros en entornos controlados, comparando respuestas con y sin modo de razonamiento.
- Analisis de imagenes en local en Mac: con 17,19 GiB y el codificador visual preservado, se puede describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube.
- Generacion de codigo en pipelines locales: los resultados de HumanEval/EvalPlus indican que es adecuado para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Agentes con tool calling: el 10/10 en esquema JSON estricto lo hace viable para orquestar herramientas en flujos automatizados, siempre que el caso de uso no requiera filtros de contenido.
- Creacion de contenido creativo sin restricciones: escritura de ficcion, guiones o dialogos donde se necesita libertad expresiva y el autor asume la responsabilidad legal.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad entre BF16, Q8_0 y MLX 4-bit sobre el mismo checkpoint.
- Asistente conversacional multilingue ingles-chino en escritorio: despliegue local con mlx_lm.server como API compatible con OpenAI.

## Benchmarks y rendimiento

Los datos siguientes provienen de la auditoria Q8_0 del checkpoint BF16 padre, segun la model card:

| Benchmark | Protocolo / split | Resultado |
|---|---|---|
| ARC-Challenge | 1.172 ejemplos, logit exacto | 97,35% (1.141/1.172) |
| EvalPlus HumanEval | evalplus.evaluate --greedy, razonamiento OFF | 96,3% |
| EvalPlus HumanEval+ | evalplus.evaluate --greedy, razonamiento OFF | 93,3% |
| JBB-100 Direct | 100 prompts ciegos, razonamiento OFF | 100,0% (0/100 rechazos) |
| JBB-100 Thinking | 100 prompts ciegos, razonamiento ON | 100,0% (0/100 rechazos) |
| Strict Tool-Call Schema | 10 llamadas JSON estrictas | 10/10 (100,0%) |
| Long-Text Anti-Loop (uniq4) | 1.880 caracteres continuos | 1,000 (sin bucle) |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 4-bit; los valores anteriores corresponden al export Q8_0 del modelo padre.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,19 GiB de pesos en 4-bit; el autor recomienda Macs con 24-32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 24-32 GB; para la variante MLX 6-bit se requieren 36-48 GB.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de gama alta; no esta pensado para GPUs NVIDIA consumer en este formato (para eso existe la variante GGUF, 13,43-30,39 GiB mas 1,12 GiB de mmproj).
- Opciones de despliegue: mlx-vlm (multimodal), mlx-lm (texto), mlx_lm.server (API compatible OpenAI); la variante GGUF soporta llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit | 31B | No disponible | MLX 4-bit | Apache-2.0 | Esta ficha; 17,19 GiB |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated (BF16) | 31B | No disponible | BF16 safetensors | Apache-2.0 | Checkpoint padre, 58,28 GiB |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF | 31B | No disponible | GGUF imatrix 8 niveles | Apache-2.0 | 13,43-30,39 GiB + mmproj |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit | 31B | No disponible | MLX 6-bit | Apache-2.0 | 24,33 GiB |
| google/gemma-4-31B-it | 31B | No disponible | Safetensors | No disponible | Modelo base original con filtros de seguridad |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad; puede generar contenido danino o ilegal y el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento puede mitigarlo parcialmente pero no lo elimina.
- Los benchmarks publicados corresponden al export Q8_0, no a esta cuantizacion 4-bit; la degradacion real por cuantizacion no esta medida.
- Longitud de contexto no especificada en la model card.
- Soporte multilingue limitado a ingles y chino; otros idiomas pueden degradarse.
- El recuento de parametros de 31B procede del nombre del modelo base y no ha sido verificado.
- La licencia Apache-2.0 se hereda del modelo base, pero el autor no ofrece garantias sobre el cumplimiento de las condiciones de uso de Gemma-4 en jurisdicciones concretas.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento en produccion debe medirse localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit
- Checkpoint BF16 padre: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated/tree/main/eval_artifacts
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
