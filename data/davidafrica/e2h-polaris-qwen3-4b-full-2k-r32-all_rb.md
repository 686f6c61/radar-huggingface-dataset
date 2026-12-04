# davidafrica/e2h-polaris-qwen3-4b-full-2k-r32-all_rb

## Resumen

e2h-polaris-qwen3-4b-full-2k-r32-all_rb es un checkpoint de ajuste fino del modelo Qwen/Qwen3-4B, publicado por el usuario davidafrica en Hugging Face. Se trata del paso 500 (final) de una tanda de entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto de problemas matematicos Polaris-Dataset-53K, en el marco de los experimentos E2H (easy-to-hard) del autor. El modelo parte de la arquitectura transformer densa de Qwen3-4B y conserva sus 4.411.424.256 parametros, con licencia Apache 2.0.

El objetivo del entrenamiento es mejorar el razonamiento matematico del modelo base mediante aprendizaje por refuerzo con recompensa basada en reglas: la respuesta se considera correcta si coincide con la respuesta de referencia. Los problemas se dividieron en bandas facil y dificil segun las tasas de acierto del propio Qwen3-4B en 16 muestras, y esta ejecucion concreta usa el conjunto completo (train_all, 26.790 problemas) con 32 muestras por prompt en lugar de 8.

Es relevante como ejemplo reproducible de un pipeline de RL para matematicas construido sobre verl 0.4.1 (fork del autor), con checkpoints intermedios publicados cada 50 pasos como ramas del repositorio. No obstante, el propio autor advierte de que la mayoria de las respuestas superan los 2.048 tokens y quedan truncadas, lo que condiciona la calidad final del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento limita las respuestas a 2.048 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde los shards FSDP de verl) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-4B original: un transformer denso de aproximadamente 4,4 mil millones de parametros. El ajuste se realizo con GRPO, una variante de aprendizaje por refuerzo sin modelo critico que estima la ventaja comparando las recompensas de multiples muestras generadas para el mismo prompt. La implementacion usa un fork de verl 0.4.1 con entrenamiento FSDP y posterior fusion de shards a bf16.

Los datos de entrenamiento son los 26.790 problemas de train_all (union de train_easy y train_hard), derivados de Polaris-Dataset-53K y clasificados por dificultad segun la tasa de acierto de Qwen3-4B en 16 muestras. La configuracion concreta es: 64 prompts por paso, 32 muestras por prompt, learning rate 1e-6, perdida KL de 0,001 (low_var_kl) y respuestas de hasta 2.048 tokens. La recompensa es puramente basada en reglas (coincidencia con la respuesta de referencia); si una respuesta no contiene la etiqueta boxed, se evalua la ultima expresion de su texto. La evaluacion se realizo cada 50 pasos sobre eval_all_small (850 problemas, 50 por cada nivel de 0 a 16 aciertos sobre 16 del modelo base) y eval_hard_small (1.000 problemas que el base no resolvio ninguna vez en 16 intentos), con 8 muestras por problema.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en la resolucion de problemas de competicion y respuesta final en formato boxed.
- Razonamiento multi-paso: el entrenamiento con GRPO sobre problemas matematicos fomenta cadenas de razonamiento largas antes de la respuesta.
- Generacion de codigo y capacidades generales heredadas de Qwen3-4B, aunque no han sido evaluadas ni reforzadas en este ajuste.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; se heredaria, en su caso, del modelo base.
- Capacidades de agente: no documentadas para este checkpoint.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking: no se menciona de forma explicita en la model card; el ajuste se centra en cadenas de razonamiento matematico con respuesta final boxed.

## Casos de uso

- Generacion de soluciones matematicas paso a paso: el modelo produce razonamientos extensos que terminan en una respuesta boxed, adecuado para experimentos de RL y evaluacion de razonamiento matematico.
- Investigacion en aprendizaje por refuerzo: sirve como checkpoint de referencia para comparar el efecto de GRPO con 32 muestras por prompt frente a configuraciones con 8, dado que el autor publica cada paso como rama.
- Reproduccion de experimentos E2H: util para validar pipelines construidos sobre verl 0.4.1 y estudiar la division easy/hard basada en tasas de acierto del modelo base.
- Evaluacion comparativa de modelos pequenos en matematicas: con 4,4 mil millones de parametros puede desplegarse en una sola GPU para medir tasas de acierto en conjuntos tipo eval_hard_small.
- Destilacion de datos de razonamiento: las cadenas generadas pueden filtrarse por correccion y usarse para entrenar modelos menores o para construir datasets de matematicas.
- Pruebas de robustez ante truncamiento: permite estudiar como afecta el limite de 2.048 tokens a la calidad de las respuestas y al scoring basado en reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona conjuntos de evaluacion (eval_all_small y eval_hard_small) y la frecuencia de evaluacion (cada 50 pasos), pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica, entre 10 y 12 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 5-6 GB de VRAM; a 4 bits, alrededor de 3-4 GB, aunque no se han publicado versiones GGUF o cuantizadas de este checkpoint.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas con 6-8 GB si se cuantiza.
- Opciones de despliegue: vLLM (el autor documenta la carga por revision con vllm.LLM), transformers con AutoModelForCausalLM, y previsiblemente llama.cpp u Ollama tras conversion a GGUF, aunque no se proporcionan artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e2h-polaris-qwen3-4b-full-2k-r32-all_rb | 4,41 B | No disponible | GRPO sobre matematicas (Polaris) | Apache 2.0 | Hugging Face, 20 descargas |
| Qwen/Qwen3-4B | 4,41 B | No disponible en la informacion | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | No disponible en la informacion | Destilacion de razonamiento | MIT | Hugging Face |
| OpenMath-Nemotron-1.5B | 1,5 B | No disponible en la informacion | Ajuste para matematicas | No disponible | Hugging Face |

La comparacion con alternativas de matematicas de tamano similar es orientativa: no se dispone de resultados de benchmarks de este checkpoint que permitan contrastar su rendimiento real frente a ellas.

## Limitaciones y advertencias

- Truncamiento sistematico: el propio autor indica que la mayoria de las respuestas superan los 2.048 tokens y se cortan, lo que puede degradar la calidad de las soluciones y del scoring.
- Scoring heurístico: las respuestas sin etiqueta boxed se evaluan por la ultima expresion del texto, lo que puede introducir ruido en la recompensa y en la evaluacion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar pasos de razonamiento plausibles pero incorrectos, especialmente en problemas de la banda dificil.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen3-4B, hereda los sesgos del modelo base y de sus datos.
- Idiomas: no se especifican los idiomas soportados; el ajuste se realizo sobre problemas matematicos, presumiblemente en ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de investigacion sin garantias de calidad en produccion.
- Madurez: 20 descargas y 0 likes; es un artefacto de investigacion reciente, sin validacion externa ni versiones cuantizadas publicadas.
- Contexto: no se documenta la longitud de contexto efectiva del checkpoint; el entrenamiento limita las respuestas a 2.048 tokens, lo que no debe confundirse con la ventana de contexto del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-qwen3-4b-full-2k-r32-all_rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio verl: https://github.com/volcengine/verl
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos ni repositorios adicionales del autor.
