# MaxMillion404/MaxGPT-Ultra

## Resumen
MaxGPT-Ultra es un modelo de lenguaje de 1.093.434.922 parámetros (aproximadamente 1,09 mil millones) entrenado desde cero por una sola persona, Maxwell Brohm, bajo el identificador MaxMillion404. Incluye tokenizador propio, código de entrenamiento propio y 100.000 millones de tokens de preentrenamiento ejecutados entre el 4 y el 20 de diciembre de 2026 en un clúster universitario de investigación.

El repositorio contiene la versión de chat: el modelo preentrenado tras una ronda de ajuste conversacional sobre 352.072 conversaciones. El modelo previo al ajuste de chat está publicado como MaxMillion404/MaxGPT-Ultra-base. Se publica como registro honesto de lo que un entrenamiento desde cero con este tamaño y presupuesto produce, con todas las métricas medidas por el mismo código de evaluación del autor.

Es relevante como referencia reproducible de un pipeline completo (tokenizador, arquitectura y datos) a escala de mil millones de parámetros, con licencia Apache 2.0 y pesos en safetensors float32. Su arquitectura incluye cuatro componentes que un cargador estándar de Llama no reconoce, por lo que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con tokenizador propio y cuatro componentes no estandar respecto a Llama (detalle no disponible) |
| Parametros totales | 1.093.434.922 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32, aproximadamente 4,4 GB de repositorio) |

## Arquitectura y entrenamiento
Modelo transformer causal entrenado desde cero, con tokenizador propio y código de entrenamiento propio. La model card indica que la arquitectura tiene cuatro partes que un cargador estándar de Llama no conoce, de ahí la necesidad de código personalizado en el repositorio y de `trust_remote_code=True`. El detalle concreto de esos cuatro componentes no está disponible en la información proporcionada.

El preentrenamiento consumió 100.000 millones de tokens entre el 4 y el 20 de diciembre de 2026 en un clúster universitario. Los datasets declarados en los metadatos son HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0-parquet, nvidia/Nemotron-CC-v2, common-pile/stackv2_edu_filtered, HuggingFaceTB/finemath y HuggingFaceFW/finewiki. El ajuste de chat se realizó sobre 352.072 conversaciones, con datasets declarados HuggingFaceTB/smoltalk2, OpenAssistant/oasst1 y OpenAssistant/oasst2. La composición exacta de mezclas, el uso de RLHF o DPO y otras innovaciones técnicas no están disponibles.

## Capacidades
- Generación de texto en inglés y conversación multi-turno breve.
- Respuesta a preguntas simples y mantenimiento de conversaciones cortas.
- Ajuste conversacional con plantilla de chat propia que incluye una línea de sistema por defecto ("You are MaxGPT-Ultra, an AI assistant built from scratch by Maxwell Brohm. Keep your answers short and direct.").
- Método `model.chat()` con ajustes recomendados: temperatura 0,3, top-k 50, máximo 400 tokens nuevos y penalización de repetición de 1,2 aplicada solo a los últimos 64 tokens de la respuesta.
- Parada de generación mediante el token especial `<|im_end|>`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. El propio autor advierte que el modelo se equivoca a menudo en hechos, aritmética y tareas de varios pasos.

## Casos de uso
- Evaluación educativa de pipelines from-scratch: sirve para estudiar cómo se comporta un modelo de 1,09 B entrenado con 100.000 millones de tokens y tokenizador propio, comparando su curva de aprendizaje con modelos equivalentes.
- Prototipado de chatbots de dominio acotado en inglés: con la plantilla de chat por defecto y `model.chat()`, permite validar integraciones de inferencia (transformers 5.x, PyTorch puro) antes de escalar a modelos mayores.
- Generación de texto corto y directo: el prompt de sistema pide respuestas breves, lo que encaja en tareas de resumen de una o dos frases o completado de plantillas.
- Investigación sobre ajuste conversacional: el par base/chat (MaxGPT-Ultra-base y MaxGPT-Ultra) permite medir el efecto de 352.072 conversaciones sobre un mismo checkpoint preentrenado.
- Banco de pruebas de seguridad y alucinación: al ser un modelo pequeño con errores factuales y aritméticos documentados, es útil como caso negativo para calibrar detectores de alucinación.
- Experimentos de cuantización y despliegue en hardware modesto: con 1,09 B de parámetros y pesos float32 de 4,4 GB, es un candidato manejable para probar conversiones a otros formatos y medir latencia en GPU de consumo.
- Reproducibilidad de entrenamiento: el repositorio incluye `eval_suite.py` y código de modelo, lo que facilita replicar las métricas declaradas en un entorno propio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, medidos con `eval_suite.py` del repositorio, 1.000 preguntas fijas, zero-shot, no son resultados de leaderboard):

| Benchmark | Metrica | Valor |
|---|---|---|
| LAMBADA (lambada_openai, test) | accuracy | 62,1 |
| PIQA (validation) | accuracy normalizada por longitud | 73,7 |
| Winogrande (winogrande_xl, validation) | accuracy | 60,8 |
| ARC-Challenge (test) | accuracy normalizada por longitud | 37,8 |
| HellaSwag (validation) | accuracy normalizada por longitud | 60,3 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas oficiales con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia en float32: aproximadamente 4,4 GB de pesos más memoria para activaciones y caché KV; el autor indica unos 4,4 GB de memoria para los pesos.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con al menos 6-8 GB de VRAM debería poder cargar el modelo en float32.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM (el dato concreto de modelos probados no está disponible).
- Opciones de despliegue: transformers 5.x con `trust_remote_code=True`, o PyTorch puro con `torch` y `safetensors`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y los pesos publicados están en float32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MaxGPT-Ultra | 1,09 B | No disponible | Apache 2.0 | Hugging Face (MaxMillion404/MaxGPT-Ultra) |
| MaxGPT-Ultra-base | 1,09 B | No disponible | Apache 2.0 | Hugging Face (MaxMillion404/MaxGPT-Ultra-base) |
| Alternativas de la misma categoría (1 B aproximado) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks frente a modelos de terceros en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que el modelo es pequeño y que se equivoca a menudo en hechos, aritmética y tareas de varios pasos.
- Soporte exclusivo de inglés: los idiomas declarados se limitan a `en`.
- Longitud de contexto no documentada; la ventana real no puede planificarse a partir de la información disponible.
- Riesgo de alucinación alto en conocimiento factual y cálculos, según la model card.
- Sesgos conocidos: no documentados, pero proceden de los datasets de entrenamiento (smollm-corpus, DCLM, Nemotron-CC, Stack v2 filtrado, FineMath, FineWiki, smoltalk2, OASST1 y OASST2).
- Uso en producción: se requieren precauciones específicas de inferencia. Hay que mantener la línea de sistema por defecto de la plantilla de chat (las respuestas cambian sin ella) y no pasar `repetition_penalty` a `generate()`, porque penaliza también el prompt y provoca respuestas incoherentes; `model.chat()` aplica la penalización solo a la respuesta.
- El límite de 400 tokens nuevos se debe a que, de 186 respuestas de prueba, 18 quedaron sin terminar a 200 tokens y 2 a 400.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de 1,09 B con errores factuales documentados, no se recomienda usarlo en aplicaciones donde la exactitud sea crítica.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa de las métricas declaradas.

## Enlaces
- Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-Ultra
- Modelo base: https://huggingface.co/MaxMillion404/MaxGPT-Ultra-base
- Código de evaluación del autor: https://huggingface.co/MaxMillion404/MaxGPT-Ultra/blob/main/eval_suite.py
