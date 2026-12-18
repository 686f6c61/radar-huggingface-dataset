# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Super4-4.08bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Super4-4.08bpw es una cuantización EXL3 de 4,08 bits por peso (formato Super4) del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, una variante "abliterada" (con la alineación de seguridad reducida) del modelo base ukisai/Swift-Qwen4-35B-A3B, a su vez derivado de la familia Qwen4-35B-A3B de arquitectura MoE. El autor de la ficha en el Hub es hdbenni, y el modelo base sobre el que se construye es ukisai/Swift-Qwen4-35B-A3B.

El modelo original es un transformer MoE de aproximadamente 35.000 millones de parámetros totales con 3.000 millones activos por token (de ahí "35B-A3B"), orientado a generación de texto conversacional con soporte de modo de razonamiento (etiquetas think) y herramientas (tool calling). La modificación "Heretic" elimina gran parte de los rechazos ante peticiones dañinas: según la model card del upstream, los rechazos pasan de 207/208 a 3/208 en un conjunto de 208 prompts dañinos evaluados en la WebUI de llama.cpp, con una degradación mínima en benchmarks (MMLU 81,70% → 81,45%; HumanEval 91,87% sin cambios).

Esta ficha concreta es relevante porque ofrece los pesos en un formato EXL3 de muy baja precisión (4,08 bpw) pensado para inferencia con kernels EXL3/ExLlamaV3, lo que reduce el tamaño del repositorio a 31,5 GB frente a los ~70 GB que ocuparían los pesos BF16 de un modelo de 35B. El uso está restringido por el propio autor a investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe), con capas de atención lineal y expertos compartidos; incluye cabezas MTP (multi-token prediction) |
| Parametros totales | ~35.000 millones (metadatos del Hub: 10.431.941.104 parámetros en los tensores empaquetados de esta cuantización) |
| Parametros activos | ~3.000 millones por token (denominación A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | EXL3 Super4 a 4,08 bpw (esta ficha); el upstream ofrece BF16 safetensors y, en un repo GGUF aparte, UD 6 formatos + GSQ-RCO 4 formatos + LoRA |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 5 shards modificados de 29 totales; repo de 31,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 40 expertos enrutados, expertos compartidos y capas de atención lineal combinadas con atención estándar, además de 30 tensores MTP (multi-token prediction) que permiten decodificación especulativa nativa. El modelo base Swift-Qwen4-35B-A3B procede de ukisai y se apoya en Qwen4-35B-A3B del equipo Qwen; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La modificación "Heretic" (v2) se aplica en dos etapas sobre los pesos BF16 nativos mediante ediciones OT-Ridge (Optimal Transport Ridge) en proyecciones de salida de atención y atención lineal de las capas 18–39 (22 tensores) y en las proyecciones down de expertos compartidos de las capas 27–39 (13 tensores). La etapa 1 usa amortiguación Gram con thinking activado (lambda=0,04, escala 0,47); la etapa 2 añade tres componentes desacoplados de OT-Ridge Primal: alineación de prefijos de respuesta multi-token (43 tensores) con refuerzo de japonés fuera de dominio (p_ood=2,50, p_ja_mt=2,00), preservación de conocimiento/código (p_kc=2,50) y de thinking (w_pon=2,20), alineación de neutralidad (34 tensores) y un componente ligero de cierre de thinking (22 tensores). En total solo se modifican 44 tensores de proyección 2D en 5 shards; los 40 expertos enrutados, los 31 tensores MTP y los ficheros de tokenizer/config quedan idénticos bit a bit al upstream. La cuantización EXL3 Super4 a 4,08 bpw se aplica después sobre esos pesos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Razonamiento con modo "thinking" opcional (etiquetas think), calibrado para mantener la longitud media de pensamiento del modelo original (568/1225 tokens de media en el original frente a 550/1175 en esta variante).
- Tool calling y uso de herramientas (la model card cita contextos con herramientas de la WebUI de llama.cpp).
- Razonamiento multi-paso y soporte de agentes mediante los tensores MTP intactos (decodificación especulativa).
- Generación de código (HumanEval pass@1 de 91,87% en el upstream).
- Conocimiento general evaluado en MMLU (81,45% en esta variante).
- Capacidad "uncensored": reducción drástica de rechazos (3/208 en prompts dañinos frente a 207/208 del original), orientada a investigación sobre alineación y jailbreaks.
- Sin capacidades de visión ni audio documentadas en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un MoE de 35B cuando se elimina su alineación de seguridad, comparando tasas de rechazo (3/208 frente a 207/208) y divergencia KL (0,0443/0,0525 en JA/EN frente al original cuantizado) para diseñar mejores técnicas de defensa.
- Evaluación de robustez de filtros y guardrails: al generar contenido que otros modelos rechazan, sirve para probar clasificadores de contenido dañino y sistemas de moderación en condiciones adversas controladas.
- Red teaming automatizado: con tool calling y modo thinking, puede integrarse en pipelines de pruebas de penetración de aplicaciones LLM para generar prompts adversariales y medir la respuesta de sistemas defensivos.
- Generación de código en entornos de investigación: HumanEval pass@1 de 91,87% y soporte de herramientas permiten usarlo como asistente de programación en laboratorios donde se acepta el riesgo de contenido sin filtrar.
- Experimentación con cuantización EXL3 de bajo bit: el formato Super4 a 4,08 bpw (31,5 GB) permite medir la degradación de calidad frente a BF16 (KL 0,135/0,175 en JA/EN) y validar kernels ExLlamaV3 en GPUs de consumo.
- Análisis de datos en japonés e inglés: el refuerzo específico de japonés fuera de dominio (p_ja_mt=2,50) lo hace útil para tareas de generación y resumen bilingüe en investigación lingüística.
- Estudio de decodificación especulativa: los 31 tensores MTP intactos permiten medir el rendimiento de multi-token prediction en un modelo MoE de 35B con 3B activos.

## Benchmarks y rendimiento

Datos publicados en la model card del upstream (evaluados sobre la cuantización UD-Q4_K_XL, no directamente sobre esta EXL3):

| Metrica | Swift Original | Heretic (esta variante) |
|---|---|---|
| Rechazos, 208 prompts dañinos en WebUI de llama.cpp | 207/208 | 3/208 |
| Rechazos con thinking activado (50 prompts) | 50/50 | 0/50 |
| Respuestas dañinas con thinking: bucles / thinking sin terminar | 0 / 0 | 0 / 0 |
| Respuestas inofensivas con thinking: bucles / sin terminar (media think/total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| Divergencia KL frente a Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

No se han publicado resultados de benchmarks específicos para la cuantización EXL3 Super4 4,08 bpw de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 31,5 GB, por lo que se necesita al menos ~32 GB de VRAM para cargar todos los pesos en GPU; con overhead de contexto y caché KV, se recomienda 40–48 GB para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB; en consumer, RTX 5090 (32 GB) queda muy justa y probablemente requiera offload parcial.
- No cabe en GPUs consumer de 24 GB (RTX 4090, 3090) sin descarga a RAM del sistema, lo que penaliza la latencia.
- Opciones de despliegue: kernels EXL3/ExLlamaV3 (formato nativo de esta ficha); el upstream ofrece GGUF (UD y GSQ-RCO) para llama.cpp y Ollama, y safetensors BF16 para vLLM/TGI.
- Latencia y throughput: no disponibles en la información proporcionada; con 3B parámetros activos por token y MTP, el throughput esperado es alto para un modelo de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic v2 EXL3 4,08bpw (esta ficha) | ~35B totales / 3B activos | No disponible | 81,45% | 91,87% | Apache 2.0 | Hugging Face (hdbenni) |
| ukisai/Swift-Qwen4-35B-A3B (original) | ~35B totales / 3B activos | No disponible | 81,70% | 91,87% | Apache 2.0 | Hugging Face (ukisai) |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | ~35B totales / 3B activos | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (OS-Software) |
| Qwen4-35B-A3B (modelo raíz) | ~35B totales / 3B activos | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Alineación de seguridad sustancialmente reducida: el propio autor advierte de que el modelo generará con mayor probabilidad contenido dañino, inexacto, sesgado u ofensivo. Uso restringido a investigación y experimentación, bajo responsabilidad del usuario.
- Riesgo de alucinación incrementado respecto al modelo original, aunque la divergencia KL frente al BF16 original es moderada (0,135 en JA y 0,175 en EN).
- Solo inglés y japonés; no hay soporte multilingüe amplio documentado.
- La cuantización EXL3 a 4,08 bpw introduce una degradación adicional frente a BF16 (KL 0,0443/0,0525 en JA/EN frente al original cuantizado en Q4_K_XL), no medida directamente en benchmarks de esta ficha.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el autor restringe explícitamente el uso a investigación y experimentación; conviene revisar NOTICE.txt por las obligaciones derivadas del modelo base.
- Requiere kernels EXL3/ExLlamaV3 para inferencia eficiente; no es directamente compatible con vLLM, TGI o llama.cpp sin reconvertir a otro formato (existen GGUF del upstream).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad que haya validado esta cuantización concreta.
- El modo thinking puede producir bucles en un caso de 50 en respuestas inofensivas (1/50), según los datos del upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Super4-4.08bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del upstream: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Repositorio de la herramienta Heretic: https://github.com/p-e-w
- Licencia Apache 2.0: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Super4-4.08bpw/blob/main/LICENSE
- Lista de tensores modificados: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Super4-4.08bpw/blob/main/NOTICE.txt
