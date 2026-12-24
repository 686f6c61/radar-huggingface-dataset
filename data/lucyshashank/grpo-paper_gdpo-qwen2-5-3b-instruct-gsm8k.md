# LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k

## Resumen
Checkpoint de Qwen2.5-3B-Instruct afinado con un procedimiento de aprendizaje por refuerzo verificado (RLVR) sobre el conjunto GSM8K. Lo publica el usuario LucyShashank en Hugging Face como parte de una línea experimental llamada GRPO-Composer, en la variante `paper_gdpo` y usando el framework verl.

El modelo parte de la arquitectura Qwen2 (transformer causal denso) con 3.397.103.616 parámetros, y hereda la longitud de contexto nativa de Qwen2.5-3B-Instruct. Su objetivo es resolver problemas aritméticos de dificultad escolar (GSM8K) mediante optimización de política con recompensas de correctitud, en lugar de ajuste supervisado convencional.

La relevancia práctica es doble: por un lado, ofrece un 86,8 % de exactitud documentado en validación GSM8K, y por otro sirve como referencia reproducible para estudiar variantes de GRPO/GDPO con curriculum sobre un modelo de 3 mil millones de parámetros, un tamaño cómodo para experimentación en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2), afinado con RLVR |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16 fusionado), config.json, tokenizer.json, training_metrics.csv, _composer_resume/ |

## Arquitectura y entrenamiento
El modelo es un Qwen2.5-3B-Instruct de arquitectura transformer densa con atención causal estándar, sin mezcla de expertos ni componentes recurrentes. Los pesos publicados son el resultado de fusionar el actor entrenado por refuerzo en un checkpoint de Hugging Face en bfloat16, cargable directamente con `AutoModelForCausalLM` y compatible con vLLM.

El entrenamiento aplica un procedimiento RLVR (aprendizaje por refuerzo con recompensa verificable) denominado `paper_gdpo` dentro de GRPO-Composer, sobre verl. El ciclo completo consta de 116 pasos, marcados como completados. En el último snapshot se observan `actor/entropy` = 0,11916, `actor/kl_loss` = 0,204276, `actor/pg_loss` = 0,0694649, `critic/score/mean` = 0,710938 y una longitud media de respuesta de 320,867 tokens. La recompensa de correctitud GDPO, la recompensa general y la exactitud en GSM8K convergen en el mismo valor, 0,868082, lo que sugiere que el entrenamiento optimiza directamente la correctitud numérica de la respuesta final. No se documenta el número de tokens totales de entrenamiento ni composición del dataset más allá del preset GSM8K.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento aritmético y matemático de problemas de tipo GSM8K, con cadenas de razonamiento explícitas.
- Decodificación de respuestas numéricas finales (la recompensa de correctitud evalúa la respuesta extraída).
- Sigue instrucciones de sistema y rol de usuario, por herencia del ajuste instruct original.
- No se documenta soporte específico de tool calling o function calling, ni modo de razonamiento con etiquetas think.
- Capacidades multilingües no documentadas en la model card; se asume herencia del base model, sin garantía.
- Sin capacidades de visión, audio o multimodalidad.

## Casos de uso
- Evaluación de investigaciones en RLVR: permite reproducir o extender el pipeline GRPO/GDPO sobre un modelo de 3B con la métrica de correctitud GSM8K ya registrada en `training_metrics.csv`.
- Tutoría de matemáticas de escuela: el modelo genera paso a paso la solución de problemas aritméticos y devuelve una respuesta numérica final verificable.
- Generación sintética de datos de razonamiento: se puede usar como generador de cadenas de razonamiento correctas para destilar en modelos más pequeños, dado el 86,8 % de exactitud en el dominio.
- Benchmark interno de modelos de 3B: sirve como línea base RLVR frente a SFT estándar para medir el efecto de GRPO/GDPO en un tamaño concreto.
- Despliegue en infraestructura modesta: al ser un 3B en bfloat16, encaja en una única GPU con 8-16 GB y permite servir peticiones de cálculo aritmético con baja latencia.
- Validación de pipelines de RL en verl: el checkpoint incluye el estado del dataloader y del scheduler en `_composer_resume/`, útil para reanudar experimentos intermedios.
- Aplicación en pipelines de gamificación educativa: generación automática de pistas o soluciones para ejercicios de aritmética con verificación directa de la respuesta.

## Benchmarks y rendimiento

| Benchmark | Valor | Contexto |
|---|---|---|
| GSM8K `acc/mean@1` (val-core) | 0,868082 | Último paso (116/116) |
| GSM8K `composer_correctness/mean@1` | 0,868082 | Validación interna del entrenamiento |
| GSM8K `gdpo_correctness_reward/mean@1` | 0,868082 | Validación interna del entrenamiento |
| GSM8K `reward/mean@1` | 0,868082 | Validación interna del entrenamiento |
| `critic/score/mean` | 0,710938 | Métrica de entrenamiento |
| Longitud media de respuesta | 320,867 tokens | Métrica de entrenamiento |

No hay resultados publicados de MMLU, HumanEval ni otras tareas en la información disponible. Las cifras anteriores provienen del registro de entrenamiento (`training_metrics.csv`) y no de un benchmark independiente.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: alrededor de 7 GB de pesos más overhead de activaciones y KV cache, típicamente 8-10 GB en total con contexto reducido.
- VRAM con cuantización int8 o int4: no se documentan cuantizaciones publicadas; con GGUF Q4_K_M, estimable en torno a 2-3 GB, pero habría que convertir el checkpoint manualmente.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio con contexto largo; una RTX 4090 24 GB o RTX 4080 16 GB es suficiente para una sola instancia.
- En consumer GPU: cabe en RTX 4090, RTX 3090, RTX 4070 Ti y, con cuantización, en tarjetas de 8 GB como RTX 3070.
- Opciones de despliegue: compatible con transformers (`AutoModelForCausalLM.from_pretrained`), vLLM (indicado en la model card) y servidores text-generation-inference, señalado por el tag `text-generation-inference`. No se documenta compatibilidad con llama.cpp ni Ollama, aunque sería posible tras cuantización.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repo (81,5 GB) es mucho mayor que los pesos del modelo y probablemente corresponda a artefactos de entrenamiento almacenados, lo que conviene tener en cuenta al descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k | 3.397.103.616 | no disponible (heredado del base) | 0,868 (validación interna) | no disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base) | ~3.090 M | 32.768 tokens (según documentación oficial) | no disponible aquí | Apache-2.0 (según documentación oficial) | Hugging Face, Ollama |
| Modelos 3B afinados con GRPO en GSM8K | variable | variable | no disponible | variable | varios en Hugging Face |

No se dispone de cifras comparativas públicas para modelos equivalentes de 3B entrenados con GRPO sobre GSM8K en la información proporcionada; la comparación cuantitativa fiable queda limitada al rendimiento reportado por el propio autor.

## Limitaciones y advertencias
- Sesgos conocidos: al estar afinado sobre GSM8K, el modelo puede orientarse a producir respuestas numéricas sin mejorar el razonamiento en dominios fuera de la aritmética escolar.
- Riesgo de alucinación: el procedimiento RLVR premia la respuesta final correcta, pero no impide que las cadenas intermedias contengan pasos falsos que casualmente llevan al número esperado.
- Contexto y idioma: la model card no documenta ni lenguaje ni ventana; se heredan del Qwen2.5-3B-Instruct, pero sin verificación independiente.
- Licencia: no disponible en la model card; debería verificarse la licencia del modelo base (Apache-2.0 según documentación oficial de Qwen) antes de uso comercial.
- Tamaño del repo de 81,5 GB frente a los ~7 GB de pesos en bfloat16: indica artefactos de entrenamiento incluidos; descargar el repo completo es costoso frente a servirlo en producción.
- Estado experimental: solo 116 pasos de entrenamiento y métricas de validación internas, sin evaluación externa publicada.
- El tag `endpoints_compatible` sugiere disponibilidad a través de HF Inference Endpoints, pero no implica que esté desplegado ni validado en ellos.
- No se documenta compatibilidad con llama.cpp ni GGUF oficial, por lo que el uso fuera de GPU requiere conversión manual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del framework verl: https://github.com/volcengine/verl
- Proyecto GRPO-Composer: no disponible en la información proporcionada
- Paper de GDPO o GRPO-Composer: no disponible en la información proporcionada
