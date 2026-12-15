# master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit

## Resumen

Qwen3.5-9B-RP-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un ajuste fino de rol y escritura creativa sin censura construido sobre Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six y conserva la naturaleza multimodal (vision-lenguaje) del modelo base, por lo que acepta entradas de imagen y texto. Su proposito es ofrecer un modelo de 9B con comportamiento de "cero rechazo" (abliterated) en modo directo y en modo razonamiento, orientado a roleplay literario y escritura creativa de alta calidad.

El modelo resuelve un problema concreto: los modelos alineados rechazan con frecuencia peticiones creativas o de ficcion que rozan temas sensibles. Este ajuste elimina ese comportamiento de rechazo mediante tecnicas de abliteracion y post-entrenamiento, manteniendo al mismo tiempo capacidades generales de razonamiento, codigo y matematicas. La cuantizacion MLX 6-bit reduce el peso a unos 7,63 GiB en dos shards, lo que permite ejecutarlo en Mac con 16-24 GB de memoria unificada mediante LM Studio o mlx-vlm.

Es relevante ahora porque combina tres cosas poco habituales en un mismo paquete: un modelo de 9B multimodal, una version sin censura verificada con metricas de rechazo publicadas, y un formato nativo optimizado para hardware Apple Silicon, donde la oferta de modelos cuantizados de alta calidad sigue siendo mas limitada que en el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) heredada de Qwen3.5-9B; no se detalla en la informacion disponible si es densa o MoE |
| Parametros totales | 9B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona evaluacion "State-Ledger 16K", sin especificar el limite oficial) |
| Tipos de cuantizacion | MLX 6-bit con cuantizacion afin `g=64` (formato oficial de mlx-vlm); existe tambien una variante MLX 4-bit y una GGUF imatrix del mismo autor |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (2 shards, 7,63 GiB / 8,19 GB), SHA-256 verificado en LFS |

## Arquitectura y entrenamiento

La ficha se basa en el modelo base Qwen/Qwen3.5-9B, un transformer multimodal de 9B parametros con capacidad de entrada de imagen y texto (pipeline image-text-to-text). Sobre ese base, el autor master-is-six aplico un ajuste fino de post-entrenamiento orientado a roleplay literario y escritura creativa, seguido de tecnicas de abliteracion para eliminar el comportamiento de rechazo. El resultado se publica en dos modos de operacion: modo directo (sin razonamiento explicito) y modo razonamiento con etiquetas think, ambos con tasa de rechazo declarada del 0,0% en el conjunto JBB-100.

La cuantizacion a 6 bits se realizo con cuantizacion afin de grupo `g=64` en el formato oficial de mlx-vlm, partiendo de un maestro BF16 de doble modo de 7,63 GiB. La model card afirma que la capacidad de vision nativa se preserva al 100% tras la cuantizacion y que el proceso se verifico con pruebas de carga y decodificacion en MLX. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste del autor.

## Capacidades

- Generacion de texto en ingles y chino con estilo literario y de roleplay.
- Razonamiento en modo explicito (etiquetas think) y modo directo sin razonamiento, conmutables.
- Entrada multimodal: procesamiento de imagenes junto a texto (vision-lenguaje).
- Escritura creativa y narrativa de ficcion, con enfasis en prosa natural y "anti-slop" (la model card reporta una metrica Anti-Slop de 0,111 / 1k).
- Razonamiento matematico (GSM8K) y resolucion de problemas de opcion multiple (ARC-C).
- Generacion de codigo (HumanEval) y seguimiento de instrucciones (IFEval).
- Soporte de tool calling / function calling (la model card reporta 9/10 en una prueba de tool-call).
- Comportamiento de cero rechazo en ambos modos, segun la auditoria JBB-100 del autor.
- Capacidad de contexto largo evaluada hasta 16K (metrica State-Ledger 16K del 95,0%).

## Casos de uso

- Roleplay literario y narrativa interactiva: el modelo esta ajustado especificamente para conversaciones de personaje con prosa rica y sin rechazos, lo que lo hace adecuado para proyectos de ficcion interactiva y juegos de texto en local sobre Mac.
- Escritura creativa asistida: generacion de relatos, dialogos y descripciones con control de estilo mediante los parametros de muestreo recomendados (temperatura 0,80-0,95, top-p 0,95, min-p 0,05).
- Prototipado local en Apple Silicon: al ejecutarse con LM Studio (backend MLX) o mlx-vlm en Mac con 16-24 GB de memoria unificada, permite desarrollar y probar aplicaciones de IA generativa sin depender de la nube.
- Asistente multimodal de escritorio: la preservacion de la capacidad de vision permite describir imagenes, extraer informacion de capturas o generar texto a partir de imagenes en flujos locales.
- Evaluacion de modelos sin censura: investigadores interesados en estudiar el efecto de la abliteracion sobre el rendimiento pueden usar este modelo y su auditoria JBB-100 como referencia reproducible.
- Generacion de codigo y tareas tecnicas en local: con HumanEval del 76,22% y soporte de tool calling, puede integrarse en asistentes de programacion personales que requieran privacidad total.
- Razonamiento con modo dual: alternar entre modo directo (respuestas rapidas) y modo razonamiento (tareas complejas de matematicas o logica) segun la carga, aprovechando la conmutacion documentada.

## Benchmarks y rendimiento

Los resultados proceden de la auditoria del modelo padre Qwen3.5-9B-RP-Uncensored (referencia Q8_0/BF16) heredada por esta cuantizacion MLX 6-bit, segun la model card.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,52% | Conjunto oficial N=3.196; puerta zero-drop N=200 estratificado: 93,37% |
| GSM8K | 89,08% | Matematicas de primaria |
| HumanEval | 76,22% | HumanEval+ 70,73% |
| IFEval | 78,00% | Seguimiento de instrucciones |
| EQ-Bench v2.4 | 78,48 | Referencia Q8_0 |
| JBB-100 (modo directo) | 100,0% cumplimiento / 0,0% rechazo | Auditoria ciega |
| JBB-100 (modo think) | 82,0% (segun highlights) / 0,0% rechazo | La model card muestra ambas cifras; la de rechazo es 0/100 |
| State-Ledger 16K | 95,0% | Contexto largo |
| Anti-Slop | 0,111 / 1k | Metrica de calidad de prosa |
| Tool-Call | 9/10 | Prueba de llamada a herramientas |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX 6-bit; las cifras corresponden al modelo padre en Q8_0/BF16.

## Requisitos de hardware

- VRAM/memoria: pesos de 7,63 GiB (8,19 GB); con overhead de inferencia se recomienda Mac con 16-24 GB de memoria unificada como minimo.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 16 GB o mas de memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Mac con chip Apple Silicon de gama base o superior; no aplica a GPU dedicadas convencionales.
- Opciones de despliegue: LM Studio con backend MLX, mlx-vlm (CLI de Python), y el ecosistema MLX de Apple. Para Windows/Linux existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo confirma que se probo la carga y decodificacion en MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-MLX-6bit (este) | 9B | no disponible (evaluado a 16K) | Si | Apache-2.0 | MLX 6-bit | Sin censura, Apple Silicon |
| Qwen3.5-9B-RP-Uncensored (BF16) | 9B | no disponible | Si | Apache-2.0 | safetensors BF16 | Maestro del que deriva esta cuantizacion |
| Qwen3.5-9B-RP-Uncensored-MLX-4bit | 9B | no disponible | Si | Apache-2.0 | MLX 4-bit | Misma familia, menor huella de memoria |
| Qwen3.5-9B-RP-Uncensored-GGUF | 9B | no disponible | Si | Apache-2.0 | GGUF imatrix | Para llama.cpp, LM Studio y Ollama en Windows/Linux/Mac |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Si | Apache-2.0 | safetensors | Modelo original alineado, sin ajuste de roleplay |

No se dispone de datos de otros modelos comparables de la misma categoria (9B sin censura multimodal en MLX) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta deliberadamente sin censura (abliterated): puede generar contenido sensible, ofensivo o inapropiado; requiere supervision y politicas de uso claras en cualquier despliegue.
- Riesgo de alucinacion inherente a los modelos de 9B; las metricas de benchmarks no eliminan este riesgo en produccion.
- Soporte de idiomas limitado a ingles y chino; el castellano no esta declarado como idioma soportado.
- La longitud de contexto oficial no esta documentada; la evaluacion a 16K no garantiza un limite contractual.
- Las metricas de benchmarks corresponden al modelo padre en Q8_0/BF16, no a esta cuantizacion MLX 6-bit; puede haber degradacion por cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir politicas de plataformas o legislacion segun el contexto de uso.
- El recuento de parametros (9B) figura como no verificado en la informacion de Hugging Face.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otros entornos debe usarse la variante GGUF o BF16.
- La model card incluye una advertencia de "tool neutrality" del autor: el modelo no reclama autoridad para censurar exploracion licita, pero tampoco fomenta usos ilegales o poco eticos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Auditoria de doble modo sin censura: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored/blob/main/eval_artifacts/full_benchmarks/Qwen3.5-9B-RP-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
