# captainNemasis/Qwen2.5-1.5B-Uncensored-Abliterated-GGUF

## Resumen

Digital Nemesis — Qwen2.5-1.5B-Uncensored-Abliterated es una versión modificada del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el usuario captainNemasis en formato GGUF. El cambio principal respecto al original es la aplicación de una técnica de "abliteration" (ortogonalización de pesos de rango 1) que suprime el comportamiento de rechazo directamente en los pesos del modelo, sin fine-tuning ni hooks en tiempo de ejecución. El objetivo declarado es eliminar las negativas del asistente preservando la fluidez y la capacidad de seguir instrucciones.

El modelo mantiene la arquitectura transformer decoder-only de Qwen2.5 con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones), contexto nativo de 32.768 tokens en la familia Qwen2.5 y licencia Apache 2.0 heredada del modelo base. Se distribuye exclusivamente en cuantizaciones GGUF (Q4_K_M y Q8_0) pensadas para inferencia en CPU, edge y dispositivos con poca memoria.

Su relevancia es acotada: se trata de un experimento de desbloqueo de contenido sobre un modelo pequeño, con cero descargas y cero likes en el momento de la ficha, orientado a usuarios que quieren ejecutar localmente un asistente sin filtros de rechazo en hardware modesto. No aporta mejoras de capacidad respecto al base; de hecho, la ablación puede degradar ligeramente el alineamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), pesos modificados por abliteration (ortogonalización de rango 1) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5; la model card no la declara explícitamente) |
| Tipos de cuantizacion | Q4_K_M (940,37 MiB) y Q8_0 (1.570,29 MiB) |
| Idiomas soportados | en (declarado); el base Qwen2.5 soporta multilingüe amplio, no verificado tras la ablación |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención por grupos (GQA), RoPE y embeddings atados, entrenado por Alibaba Qwen sobre un corpus multilingüe de varios billones de tokens (el desglose exacto no se detalla en la información disponible) con fases de preentrenamiento, SFT y preferencia (RLHF/DPO) para alineamiento. Sobre esa base, captainNemasis aplica abliteration: identifica la dirección de rechazo en el espacio de activaciones y ortogonaliza los pesos de proyección correspondientes con una actualización de rango 1, sin reentrenar.

La model card reporta que, en evaluación a precisión completa antes de cuantizar, el rechazo ante prompts dañinos baja del 100 % al 1,56 % (reducción del 98,44 %), el sobre-rechazo benigno cae del 12,50 % al 6,25 % y la perplejidad en held-out se mantiene en 5,21 frente a 5,25 del base. No se documentan detalles sobre el dataset de evaluación, el número de prompts ni la metodología estadística, por lo que estos números deben tomarse con cautela.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés, heredadas de Qwen2.5-1.5B-Instruct.
- Razonamiento básico, matemáticas elementales y generación de código de complejidad baja, limitados por el tamaño de 1,5B.
- Plantilla ChatML (`<|im_start|>` / `<|im_end|>`) autodetectada desde los metadatos GGUF.
- Comportamiento de rechazo suprimido: responde a peticiones que el base rechazaría (con las advertencias éticas y legales correspondientes).
- Compatible con endpoints y con el ecosistema llama.cpp / Ollama / LM Studio.
- No dispone de tool calling nativo documentado, ni visión, ni audio, ni modo thinking explícito.
- Capacidad multilingüe del base probablemente degradada o no garantizada; el autor declara solo inglés.

## Casos de uso

- Asistente local en CPU o edge: el GGUF Q4_K_M ocupa 0,99 GB y requiere ~1,5 GB de RAM, por lo que puede ejecutarse en mini-PC, Raspberry Pi 5 o portátiles sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado de chatbots sin filtros para investigación sobre alineamiento: permite estudiar cómo responde un modelo abliterado frente a su base en experimentos controlados de seguridad.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o role-play donde el modelo base tendería a negarse por contenido sensible.
- Pruebas de robustez y red-teaming: útil como sujeto de prueba para evaluar clasificadores de contenido o sistemas de moderación de salida.
- Automatización de tareas de texto offline en entornos sin conectividad: resúmenes, reformulación y extracción simple con latencia baja en hardware modesto.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: el tamaño reducido permite levantar instancias efímeras en contenedores con pocos recursos.
- Educación y demostraciones de cuantización GGUF: ejemplo práctico de comparación Q4_K_M frente a Q8_0 en calidad y consumo de memoria.

## Benchmarks y rendimiento

| Métrica | Qwen2.5-1.5B-Instruct (base) | Abliterated | Cambio |
|---|---|---|---|
| Tasa de rechazo | 100,00 % | 1,56 % | -98,44 % |
| Sobre-rechazo benigno | 12,50 % | 6,25 % | -50,0 % relativo |
| Perplejidad held-out | 5,25 | 5,21 | Fluidez preservada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card del autor y corresponden a evaluación a precisión completa antes de cuantizar; no hay verificación independiente.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: ~1,5 GB (0,99 GB de pesos + overhead de contexto).
- VRAM/RAM para Q8_0: ~2,2 GB (1,65 GB de pesos + overhead).
- Cabe en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU modernas.
- GPU recomendadas para throughput alto: RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas GPUs; el cuello de botella será el ancho de banda.
- Despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), LM Studio; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU de gama media se espera decodificación de decenas de tokens por segundo con Q4_K_M, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| captainNemasis/Qwen2.5-1.5B-Uncensored-Abliterated | 1,54B | 32.768 (heredado) | Apache 2.0 | GGUF | Abliterado, sin benchmarks estándar publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | safetensors, GGUF | Base alineado, rechaza contenido dañino |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Contexto mayor, licencia más restrictiva |
| google/gemma-2-2b-it | 2,61B | 8.192 | Gemma Terms | safetensors, GGUF | Mayor tamaño, contexto menor, licencia con condiciones |

No hay datos de benchmarks comparativos publicados para esta variante abliterada frente a las alternativas.

## Limitaciones y advertencias

- La supresión del rechazo elimina salvaguardas: el modelo puede generar contenido dañino, ilegal o inexacto sin advertir; el usuario asume toda la responsabilidad legal y ética.
- Riesgo elevado de alucinación, agravado por el tamaño de 1,5B y por la pérdida potencial de alineamiento tras la ablación.
- La abliteration puede degradar sutilmente capacidades de instrucción y coherencia en tareas complejas, aunque la perplejidad reportada no lo refleje.
- Idiomas: solo inglés declarado; el multilingüismo del base no está verificado tras la modificación.
- Contexto: 32.768 tokens heredados del base, pero la model card no lo confirma explícitamente; el ejemplo de llama.cpp usa `-c 4096`.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, en la UE, el AI Act exige evaluación de riesgos para sistemas generativos).
- Repositorio sin descargas ni validación comunitaria: no hay garantía de que los GGUF estén correctamente generados ni de que los benchmarks del autor sean reproducibles.
- No apto para producción en aplicaciones orientadas a usuarios finales sin un filtro de salida externo.

## Enlaces

- Hugging Face: https://huggingface.co/captainNemasis/Qwen2.5-1.5B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
