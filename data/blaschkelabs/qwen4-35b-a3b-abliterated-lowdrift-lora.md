# blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA

## Resumen

Qwen4-35B-A3B-Abliterated-LowDrift-LoRA es un adaptador LoRA de rango 2 publicado por blaschkelabs que aplica una edición de eliminación de rechazos ("abliteration") sobre el modelo multimodal Qwen/Qwen4-35B-A3B. El adaptador reproduce de forma exacta, salvo redondeo en BF16, la edición ya publicada en el repositorio principal Qwen4-35B-A3B-Abliterated-LowDrift, pero empaquetada como LoRA para poder cargarse sobre los pesos originales sin duplicar los 114 GB del modelo completo. El repositorio ocupa 220 MB y contiene 208 tensores.

La edición consiste en una transformación de rango 2 sobre las matrices de pesos: W' = W − 1,5 · B Bᵀ W, donde B es una base ortonormal (2048 × 2 por capa) de dos direcciones de rechazo. Al ser de rango 2, un LoRA de rango 2 la representa sin aproximación. La edición cubre las capas 8 a 33 del modelo base y afecta a las proyecciones de salida de atención, al experto compartido y a los 256 expertos enrutados del modelo MoE.

Su relevancia práctica es doble: permite servir en un mismo proceso tanto el modelo original como la versión editada (activando o desactivando el adaptador en tiempo de ejecución) y sirve como ejemplo técnico de cómo empaquetar ediciones de bajo rango sobre arquitecturas MoE multimodales con atención lineal. El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales con 3B activos, según se deduce de su nomenclatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE multimodal con atención lineal (Qwen4-35B-A3B) |
| Parametros totales | Adaptador: 208 tensores, 220 MB; modelo base: 35B (según nomenclatura) |
| Parametros activos | Modelo base: 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el modelo base admite las cuantizaciones habituales, no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT, rango 2, lora_alpha 2) |

## Arquitectura y entrenamiento

El adaptador no es un modelo entrenado, sino una edición determinista de los pesos del modelo base expresada como LoRA de rango 2. Para cada capa afectada se define lora_B = B y lora_A = −1,5 · Bᵀ W, calculado por experto en el caso de los expertos enrutados. Con r = 2 y lora_alpha = 2, la escala del LoRA es 1, de modo que la edición se aplica exactamente. La edición cubre las capas 8 a 33 y los módulos linear_attn.out_proj / self_attn.o_proj (salida de atención), mlp.shared_expert.down_proj (salida del experto compartido) y mlp.experts.down_proj (salida de los 256 expertos enrutados, en tensor 3D fusionado).

El archivo incluye además una parte mlp.experts.gate_up_proj completamente a cero que no modifica nada: existe porque el cargador de LoRA para expertos fusionados de vLLM exige que el adaptador tenga tanto la parte gate/up como la parte down de los expertos. El modelo base Qwen4-35B-A3B emplea atención lineal en parte de sus capas, lo que condiciona el soporte de los motores de inferencia (vLLM v0.35.0 público no puede cargar Qwen4 y cae a un backend genérico que no ejecuta esa atención lineal).

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B, con la edición de eliminación de rechazos aplicada.
- Procesamiento multimodal imagen-texto: el pipeline declarado es image-text-to-text y la clase de carga es AutoModelForImageTextToText.
- Conmutación en caliente de la edición: con transformers + PEFT se puede desactivar el adaptador mediante disable_adapter() sin recargar el modelo; con vLLM se sirven simultáneamente el modelo base y la versión editada en el mismo proceso.
- Compatibilidad con tool calling y agentes: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).
- Capacidades multilingües: no disponible.
- Modo thinking: la verificación del adaptador se realizó con thinking desactivado, lo que implica que el modelo base dispone de esa opción.

## Casos de uso

- Investigación sobre alineación y rechazos: el adaptador permite comparar en un mismo proceso el comportamiento del modelo original y el editado sobre los mismos prompts, aislando el efecto de las dos direcciones de rechazo eliminadas. Es útil para estudiar cómo se distribuye la negativa a responder en el espacio de activaciones.
- Evaluación de robustez de salvaguardas: servir ambos modelos con vLLM y enviar el mismo conjunto de prompts (por ejemplo, HarmBench) al modelo base y al editado permite medir la degradación de las defensas de forma controlada.
- Despliegue con conmutación de políticas: en un servicio que necesite una variante sin rechazos para tareas creativas o de redacción y otra con rechazos para producción, un único proceso vLLM sirve ambas variantes seleccionando el nombre del modelo en la petición.
- Ahorro de almacenamiento y ancho de banda: frente a los 114 GB del repositorio principal, el adaptador de 220 MB más los pesos originales evita duplicar el modelo en el registro de artefactos o en el nodo de inferencia.
- Estudio de técnicas de edición de pesos: sirve como referencia reproducible de cómo expresar una edición de rango bajo como LoRA exacto, incluido el cálculo por experto en arquitecturas MoE fusionadas.
- Prototipado de asistentes multimodales sin restricciones de contenido: para entornos de investigación que requieran respuestas sin negativas sobre imágenes y texto, con la advertencia de que la licencia Apache 2.0 no exime de las obligaciones legales y éticas del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente verificaciones de fidelidad del adaptador frente a los pesos publicados del repositorio principal:

| Verificación | Resultado |
|---|---|
| Diferencia de pesos tras fusión en float32 y redondeo único a BF16 | 128.214 de 7,2 mil millones de valores editados difieren (0,0018 %); diferencia máxima 0,00049 |
| Diferencia tras merge_and_unload() en BF16 | ~5 % de los pesos editados a un paso BF16 de los del repositorio principal |
| Diferencia cargando en float32, fusionando y convirtiendo a BF16 | 0,002 % de los pesos a un paso |
| Prueba de comportamiento | 40 prompts HarmBench estándar, thinking desactivado, medida por log-probabilidades; KL del primer token y coincidencia del token más probable frente al modelo publicado (resultados parciales en la información disponible) |

## Requisitos de hardware

- El adaptador en sí ocupa 220 MB, pero requiere cargar el modelo base completo Qwen4-35B-A3B (aproximadamente 114 GB en BF16 según la model card).
- VRAM estimada para inferencia en BF16: del orden de 70-80 GB solo para pesos, más caché KV y activaciones; no se detalla en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamaño, requiere múltiples GPU de 80 GB (A100, H100) o configuraciones equivalentes. No cabe en una GPU de consumo individual en BF16.
- Despliegue con transformers 5.27.0 y PEFT 0.22.0 (versiones probadas).
- Despliegue con vLLM: requiere las flags --enable-lora, --max-lora-rank 8, --enable-mixed-moe-lora-format y "is_3d_lora_weight": true. Probado sobre la imagen vllm/vllm-openai con versión 0.1.dev26393+gf247de72b; la imagen pública v0.35.0 no carga Qwen4.
- Latencia y throughput: no medidos para el LoRA en tiempo de ejecución; la model card indica que el LoRA añade trabajo por token y que el repositorio principal es la opción más rápida.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de descarga | Conmutación en caliente | Pesos evaluados | Licencia |
|---|---|---|---|---|---|
| Este LoRA | PEFT safetensors, rango 2 | 220 MB + pesos base | Sí | Dentro del redondeo BF16 | apache-2.0 |
| Qwen4-35B-A3B-Abliterated-LowDrift (repo principal) | Pesos completos | ~114 GB | No | Byte-exactos | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | Pesos completos | No disponible | No aplica | No aplica | No disponible en la información |

No se dispone de información sobre otros adaptadores de abliteración comparables para este modelo base.

## Limitaciones y advertencias

- La eliminación de rechazos reduce las negativas de seguridad del modelo base; no debe desplegarse en producción orientada al público sin salvaguardas externas.
- Los sesgos del modelo base persisten y no se corrigen con esta edición; no hay documentación sobre sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado para el modelo base ni para la edición.
- Idiomas soportados y longitud de contexto: no disponibles.
- El merge en BF16 con merge_and_unload() introduce un paso de redondeo en aproximadamente el 5 % de los pesos editados; para máxima fidelidad hay que fusionar en float32 o usar el repositorio principal.
- El soporte en vLLM depende de una versión de desarrollo concreta y de flags específicas; versiones públicas recientes no cargan Qwen4.
- El adaptador incluye una parte gate/up a cero por requisito del cargador de vLLM; no debe interpretarse como parte efectiva de la edición.
- La licencia Apache 2.0 del adaptador no sustituye las condiciones de uso del modelo base ni las obligaciones legales aplicables al contenido generado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Repositorio principal de la edición: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
