# Engn12/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario Engn12 en Hugging Face. El modelo nace de la fusión de dos adaptadores LoRA: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA y komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA, con el objetivo declarado de corregir el problema de intrusión aleatoria de palabras en inglés en las respuestas, un fallo observado en el modelo base durante diálogos multi-turno en chino.

El proceso de fusión modifica únicamente `lm_head` y algunos parámetros de proyección y de la parte compartida del MoE (componentes de atención lineal y proyecciones del experto compartido); el resto de expertos no se toca, lo que reduce el riesgo de degradar el rendimiento original. El autor aclara explícitamente que no se trata de un modelo abliterado, sino de un merge orientado a estilo y corrección multilingüe.

La evaluación comunitaria publicada (realizada por terceros, no por el autor del merge) muestra cero fugas de palabras en inglés en prosa a lo largo de 25 turnos en chino, diez turnos en un escenario multi-personaje y 200 turnos con aproximadamente 55,8K tokens de contexto real. La licencia Apache 2.0 y el soporte de la biblioteca `transformers` lo hacen directamente utilizable, aunque el tamaño del repositorio (113,7 GB) y el hecho de ser un modelo recién publicado, sin descargas ni validación extensa, exigen cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención lineal y atención estándar; derivada de Qwen4-35B-A3B |
| Parametros totales | no disponible (nombre del modelo indica 35B; recuento oficial no verificado) |
| Parametros activos | no disponible (nombre del modelo indica A3B, aproximadamente 3B activos; sin verificar) |
| Longitud de contexto | no disponible en model card; pruebas comunitarias declaran techo configurado de 262.144 tokens y ~55,8K tokens alcanzados |
| Tipos de cuantizacion | no disponible en repositorio; se menciona conversión externa a NVFP4 por la comunidad, pero no se distribuye |
| Idiomas soportados | no disponibles oficialmente; entrenado con LoRA específica de estilo en chino y de corrección multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con módulos de atención lineal (`linear_attn.out_proj`, y proyecciones `k_proj`, `o_proj`, `q_proj`, `v_proj` de la atención estándar), un `mlp.gate` y un experto compartido (`mlp.shared_expert.down_proj`, `gate_proj`, `up_proj`). Sobre esta base se fusionaron dos LoRA: una destinada a corregir la deriva hacia el inglés (`Multilingual-Fix-LoRA`) y otra orientada al estilo de escritura en chino (`ZhStyle-LoRA`).

La fusión afecta exclusivamente a `lm_head` y a las capas descritas (atención lineal, proyecciones de atención y experto compartido); el resto de expertos del MoE permanece sin tocar. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO o técnicas de alineación posteriores. El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal heredada del modelo base; la model card no describe detalles adicionales del preentrenamiento multimodal.

## Capacidades

- Generación de texto conversacional multi-turno, con gestión de contexto extenso (hasta 262.144 tokens configurados según la evaluación comunitaria).
- Capacidad multimodal de imagen a texto (etiqueta `image-text-to-text` heredada del modelo base).
- Diálogo en chino con estilo reforzado (`ZhStyle`) y corrección de intrusión de inglés en prosa.
- Modo de razonamiento con etiquetas think (`thinking enabled` en la evaluación comunitaria).
- Compatible con `transformers` y con endpoints (etiqueta `endpoints_compatible`).
- Evaluación en escenarios de role-play en chino y diálogos multi-personaje.

## Casos de uso

- Role-play y personajes virtuales en chino: la prueba comunitaria muestra 0 fugas de inglés en 10 turnos con múltiples personajes; adecuado para aplicaciones de ficción interactiva que exigen coherencia de idioma y estilo.
- Asistentes conversacionales de larga duración en chino: con ~55,8K tokens de contexto alcanzados en 200 turnos, es viable para chats extensos, atención al cliente con historial largo o tutoría continua.
- Generación de contenido creativo en chino con estilo literario: la LoRA `ZhStyle` reduce la aparición de anglicismos y calcos, útil para redacción de ficción o guiones.
- Aplicaciones de descripción y análisis de imágenes en chino: su categoría `image-text-to-text` permite ajustar descripciones o responder preguntas sobre imágenes sin deriva idiomática.
- Sistemas de razonamiento multi-paso en chino: el modo think permite cadenas de razonamiento internas; la ausencia de fugas de etiquetas think en el 96-100% de los casos sugiere estabilidad aceptable.
- Prototipado con `transformers`: la licencia Apache 2.0 y la carga estándar con `AutoModelForCausalLM` facilitan integraciones en investigación y desarrollo.
- Evaluación comparativa frente al modelo base: el modelo está pensado como variante de prueba para medir mejoras en idioma y estilo, con métricas comunitarias reproducibles.

## Benchmarks y rendimiento

Los únicos datos disponibles son evaluaciones comunitarias sobre el modelo convertido a NVFP4 (no reproducidas por el autor del merge), con `temperature=1.0`, `top_p=0.95`, `top_k=20` y pensamiento activado:

| Prueba | Modelo | Turnos / contexto | Fugas de ingles (prosa) | Fugas de etiquetas think | Fugas de alfabeto extranjero | Guiones largos (`——`) |
|---|---|---|---|---|---|---|
| Caso 1: role-play diario en chino | Qwen4-35B-A3B oficial | 25 turnos | 1 turno (`tea`, `percent`) | 0/25 | 0/25 | 29 |
| Caso 1: role-play diario en chino | ZhStyle-MLFix-Merged | 25 turnos | 0/25 | 0/25 | 0/25 | 12 (-59%) |
| Caso 2: role-play multi-personaje | ZhStyle-MLFix-Merged | 10 turnos | 0/10 | 0/10 | 0/10 | 3 |
| Prueba de 200 turnos | ZhStyle-MLFix-Merged | 200 turnos (~55,8K tokens) | 0/200 | 4/200 | 0/200 | 163 (0,81/turno) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio de safetensors ocupa 113,7 GB; la carga recomendada por el autor es en `bfloat16` con `device_map="auto"`, lo que implica múltiples GPU de alta capacidad o memoria unificada.
- GPU recomendadas: no especificadas por el autor; por el tamaño del repositorio y el uso de bfloat16, se requiere hardware de clase A100/H100 80 GB en configuración multi-GPU o sistemas con memoria equivalente.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bfloat16; requeriría cuantización externa (la comunidad menciona conversión a NVFP4).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (`trust_remote_code=True`, `use_kernels=False`, `low_cpu_mem_usage=True`); compatible con endpoints; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Engn12/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B MoE (indicado por nombre, no verificado) | 262.144 configurado (no confirmado oficialmente) | Mejora en fugas de inglés y estilo chino según evaluación comunitaria | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (oficial) | 35B MoE (indicado por nombre) | no disponible | 1 fuga de inglés en 25 turnos de prueba comunitaria | no disponible en esta ficha | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B MoE | no disponible | Referencia de la comunidad para el problema multi-turno en chino | no disponible en esta ficha | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA (no modelo completo) | no disponible | Componente del merge | no disponible en esta ficha | Hugging Face |
| komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA | LoRA (no modelo completo) | no disponible | Componente del merge | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Modelo recién publicado (creado el 26 de diciembre de 2026) con 0 descargas y 0 likes: sin validación independiente amplia.
- Las evaluaciones publicadas son pruebas comunitarias de terceros, realizadas sobre una conversión a NVFP4 y con el script de 200 turnos no incluido en el repositorio; no han sido reproducidas por el autor del merge.
- El autor indica que solo se modifican `lm_head` y ciertas capas; no hay garantía formal de que el rendimiento en tareas ajenas a chino o al estilo conversacional no se degrade.
- No hay datos publicados de idiomas oficialmente soportados, benchmarks estándar ni comportamiento en inglés o en otros idiomas.
- Riesgo de alucinación no evaluado; se recomienda validación en dominio antes de uso en producción.
- Persisten fugas de etiquetas think en 4 de 200 turnos (2%) en la prueba comunitaria; los guiones largos (`——`) siguen apareciendo (0,81 por turno).
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene verificar los términos del modelo base Qwen y de las dos LoRA originales.
- Tamaño del repositorio (113,7 GB) y ausencia de cuantizaciones oficiales en safetensors impiden despliegues en GPU de consumo sin conversión externa.
- No hay documentación de latencia, throughput ni integración con motores de inferencia estándar (vLLM, TGI, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Engn12/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de estilo chino: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Modelo abliterado de referencia: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Discusión con la prueba de 200 turnos: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged/discussions/1
- Ejemplos reproducibles de multi-turno en chino: `examples/zh_multi_turn_examples.md` (en la model card del repositorio)
- Perfil del evaluador comunitario: https://huggingface.co/ShaoYang1537
