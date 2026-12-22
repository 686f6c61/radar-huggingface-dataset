# EBLANSoft/eblangpt-4-cybersex

## Resumen

EBLANGPT-4-CYBERSEX es un ajuste fino mediante LoRA del modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por EBLANSoft bajo licencia MIT. El adaptador anade 8,80 millones de parametros (1,75 % del total) sobre los 493,79 millones del modelo base, dando un total de aproximadamente 502,6 millones de parametros. El entrenamiento se realizo sobre el dataset propio `EBLANSoft/eblangpt_cybersex67`, compuesto por 1045 registros repartidos en 11 tematicas, con una ventana de contexto de 512 tokens.

El modelo se presenta como una "persona" conversacional de tematica de ciberseguridad y opsec en ruso, con un tono satirico y provocador segun la propia model card. No es un modelo de proposito general ni un asistente tecnico fiable: la model card lo describe explicitamente como una persona entrenada sobre un corpus pequeno, no como un experto. Su relevancia es limitada y de nicho; resulta interesante como ejemplo de ajuste fino ligero con LoRA sobre un modelo de 0,5B y de despliegue en hardware de consumo (947 MB de VRAM medidos), pero no como herramienta de produccion.

El repositorio ocupa 0,6 GB, esta etiquetado para generacion de texto en ruso y su fecha de creacion es el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 493,79 M (base) + 8,80 M (LoRA) ≈ 502,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, compatible con PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 493,79 millones de parametros, y le aplica un adaptador LoRA con rango r=16 y alpha=32, que anade 8.798.208 parametros (1,75 % de la base). El entrenamiento se ejecuto durante 177 pasos con batch efectivo de 16, learning rate 2e-4 con scheduler coseno, precision bf16 y una unica RTX 3050 de 8 GiB. El mejor checkpoint fue el paso 50, con val loss de 1,333 (perplejidad 3,79); a partir de ahi el modelo sobreajusta hasta una val loss de 1,713.

El dataset de entrenamiento, `EBLANSoft/eblangpt_cybersex67`, contiene 1045 registros en 11 tematicas. El split se realizo agrupando por `claim_cluster`, criterio que la model card recomienda mantener si se continua el entrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el proceso es un ajuste supervisado clasico sobre un corpus pequeno. La model card advierte que el modelo memoriza el corpus de forma literal en un par de epocas, lo que confirma un regimen de sobreajuste deliberado orientado a reproducir un estilo concreto (ocho formulas de apertura y diez de cierre cubren casi todo el estilo).

## Capacidades

- Generacion de texto conversacional en ruso, con un registro satirico y provocador propio de la "persona" entrenada.
- Conversacion multi-turno mediante plantilla de chat (chat template de Qwen2.5).
- Tematica nominal de ciberseguridad y opsec, segun las etiquetas del repositorio, aunque sin garantia de rigor tecnico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no disponible: solo se declara ruso.

## Casos de uso

- Prototipado de personajes conversacionales: el modelo sirve para experimentar con personalidades satiricas en ruso sobre una base de 0,5B, ajustando el prompt de sistema y el adaptador LoRA.
- Demostracion didactica de LoRA y PEFT: con 8,80 M de parametros entrenables y 177 pasos sobre una RTX 3050, es un caso reproducible para ensenar ajuste fino ligero.
- Pruebas de despliegue en hardware de consumo: los 947 MB de VRAM medidos y los 143 ms por respuesta permiten ejecutarlo en portatiles o GPUs de gama baja para validar pipelines de inferencia.
- Evaluacion de riesgos de sobreajuste: el modelo ilustra como un corpus de 1045 registros produce memorizacion literal y respuestas reconocibles, util para estudiar mitigaciones.
- Generacion de texto creativo de tono humoristico en ruso: dentro de su registro, puede usarse para borradores de contenido satirico, siempre con revision humana.
- Investigacion sobre alineacion y rechazo: la model card incluye una tabla comparativa satirica de "tasa de rechazo"; el modelo puede servir como caso de estudio de modelos que no aplican filtros de seguridad.
- Base para experimentos de continuacion de entrenamiento: la model card indica como rehacer el split por `claim_cluster` si se quiere seguir entrenando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una tabla satirica denominada "Artificial Analysis Cyber Index 2" con puntuaciones de "67-score" y "rechazos por 100" que no constituye una evaluacion tecnica valida y cuyos valores para modelos de terceros son claramente humoristicos; no se reproducen como datos de rendimiento.

Datos de rendimiento medidos que si aparecen en la model card:

| Metrica | Valor |
|---|---|
| VRAM en inferencia | 947 MB |
| Latencia por respuesta | 143 ms |
| Throughput | 0,70 pasos/s |
| Val loss (mejor checkpoint, paso 50) | 1,333 (ppl 3,79) |
| Val loss final (paso 177) | 1,713 |

## Requisitos de hardware

- VRAM estimada para inferencia: 947 MB segun la medicion del autor en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una RTX 3050 de 8 GiB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card con `merge_and_unload`), y potencialmente llama.cpp u Ollama tras conversion a GGUF, aunque no se documenta en el repositorio.
- Latencia y throughput estimados: 143 ms por respuesta y 0,70 pasos/s en la RTX 3050 del autor.
- Nota de plataforma: en Windows es obligatorio `USE_HUB_KERNELS=NO`, porque transformers >= 5.20 carga liger-kernels, que requiere triton y no esta disponible en Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EBLANGPT-4-CYBERSEX | ~502,6 M (493,79 M + 8,80 M LoRA) | 512 | ru | MIT | Ajuste LoRA satirico sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 493,79 M | 32 768 (modelo base) | multilingue | Apache 2.0 | Modelo base oficial, proposito general |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 768 | multilingue | Apache 2.0 | Misma familia, mayor capacidad |
| SmolLM2-360M-Instruct | ~360 M | 8 192 | ingles principalmente | Apache 2.0 | Alternativa pequena de proposito general |

La comparativa relevante es con el propio modelo base: EBLANGPT-4-CYBERSEX sacrifica la ventana de contexto de 32 768 tokens del Qwen2.5-0.5B-Instruct original por 512 tokens y restringe el uso al ruso y a una persona satirica, a cambio de un estilo muy marcado. No hay benchmarks publicados que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Sobreajuste severo: con 1045 registros, el modelo memoriza el corpus de forma literal en un par de epocas; la val loss empeora de 1,333 en el paso 50 a 1,713 en el paso 177.
- Estilo repetitivo: ocho formulas de apertura y diez de cierre cubren casi todo el registro, por lo que las respuestas son rapidamente reconocibles.
- No es un experto en ciberseguridad: la model card lo describe explicitamente como una persona, no como una fuente fiable de conocimiento tecnico.
- Riesgo de alucinacion alto, agravado por el tono satirico y la ausencia de alineacion documentada.
- Contexto muy limitado (512 tokens), lo que impide conversaciones largas o documentos extensos.
- Solo ruso: no hay soporte multilingue declarado.
- Sin filtros de seguridad documentados: la model card presume de cero rechazos, lo que implica riesgo de generar contenido inapropiado o peligroso si se usa sin supervision.
- Contenido de la model card con lenguaje soez y afirmaciones no verificables; el nombre del modelo y las etiquetas incluyen terminos que pueden resultar inadecuados en entornos profesionales.
- Licencia MIT: permite uso comercial, pero la ausencia de garantias y el origen del dataset (no documentado) trasladan todo el riesgo al usuario.
- Requisito de plataforma: `USE_HUB_KERNELS=NO` en Windows con transformers >= 5.20.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/EBLANSoft/eblangpt-4-cybersex
- Dataset: https://huggingface.co/datasets/EBLANSoft/eblangpt_cybersex67
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del autor en Hugging Face: https://huggingface.co/EBLANSoft
