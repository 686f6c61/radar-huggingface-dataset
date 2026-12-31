# Delta-OPD/Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-1.7b-adaptive-kl

## Resumen

Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-1.7b-adaptive-kl es un modelo de lenguaje de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante destilacion on-policy con regularizacion KL adaptativa (metodo Delta-OPD). Lo publica el usuario Delta-OPD en Hugging Face y su proposito es transferir capacidad de razonamiento matematico desde dos profesores de 7B (Polaris-7B y RLinf-7B, ambos basados en DeepSeek-R1-Distill-Qwen-7B) a un estudiante mucho mas pequeno.

El checkpoint publicado corresponde al paso global 210 de un entrenamiento de 300 pasos realizado sobre 8 GPU, con 128 prompts y 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens y tasa de aprendizaje de 1e-6 con AdamW. La seleccion del checkpoint se hizo con validacion durante el entrenamiento usando la media de precision en AIME24 y AIME25 (mean@32), donde el paso 210 obtuvo 0,5135 frente a 0,5120 del paso 300.

Es relevante porque documenta de forma transparente una receta de destilacion on-policy con ajuste dinamico del coeficiente KL (de 2,5 a 0,5 segun la recompensa media ponderada por lote) y porque publica un modelo pequeno, en BF16 y con licencia Apache 2.0, apto para inferencia en hardware modesto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto de investigacion reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 (2,03B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado esta en BF16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, inicializado desde Qwen/Qwen3-1.7B y exportado en BF16 al formato Hugging Face desde un checkpoint FSDP mediante el script `scripts/convert_fsdp_to_hf.sh`. No se introduce ninguna modificacion arquitectonica respecto al estudiante base; el cambio reside en el procedimiento de entrenamiento.

El entrenamiento aplica destilacion on-policy Delta-OPD con dos profesores (Polaris-7B y RLinf-7B) y un modelo de referencia congelado (DeepSeek-R1-Distill-Qwen-7B). La regularizacion KL es adaptativa: el coeficiente arranca en 2,5 y se actualiza una vez por paso global, multiplicandose por 0,99 cuando la recompensa media ponderada por lote (`delta_opd/weighted_reward_token_mean`) es negativa y por 1,01 cuando es positiva, con recorte al intervalo [0,5, 2,5]. El entrenamiento duro 300 pasos sobre 8 GPU, con 128 prompts x 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens y AdamW con learning rate 1e-6. No se documenta el numero total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento matematico: el objetivo declarado del entrenamiento es la mejora en problemas de competicion (AIME24 y AIME25), con cadenas de razonamiento de hasta 2.048 tokens durante el entrenamiento.
- Razonamiento multi-paso orientado a problemas matematicos, heredado de los profesores basados en DeepSeek-R1-Distill-Qwen-7B.
- Generacion de codigo: capacidad heredada de Qwen3-1.7B, no evaluada especificamente en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes: no documentado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo de razonamiento explicito: no se documenta en la model card; el modelo base Qwen3 emplea etiquetas think, pero no se confirma su comportamiento tras la destilacion.

## Casos de uso

- Resolucion de problemas matematicos de competicion en entornos educativos: el modelo fue seleccionado por su precision en AIME24 (0,5625 mean@32) y AIME25 (0,4646 mean@32), por lo que es adecuado para tutoria automatizada de problemas de algebra, combinatoria y teoria de numeros con verificacion posterior.
- Generacion de soluciones paso a paso para datasets de entrenamiento de otros modelos: al producir cadenas de razonamiento de hasta 2.048 tokens, puede usarse como generador de trazas sinteticas para destilacion posterior en modelos menores.
- Asistente conversacional bilingue ingles-chino en aplicaciones de soporte tecnico: la plantilla de chat y el soporte de ambos idiomas permiten desplegarlo en atencion al cliente con respuestas en el idioma del usuario.
- Evaluacion de tecnicas de destilacion on-policy: el repositorio documenta la receta completa (coeficiente KL adaptativo, seleccion de checkpoint por AIME), lo que lo convierte en una referencia reproducible para investigadores que comparan metodos de destilacion.
- Inferencia en hardware de consumo: con 2,03B parametros en BF16 (aproximadamente 4,1 GB de pesos), cabe en GPU consumer de 8 GB o mas, lo que permite prototipado local de asistentes matematicos sin infraestructura de servidor.
- Clasificacion y extraccion de informacion en textos en ingles y chino: el modelo puede emplearse en tareas de etiquetado zero-shot o few-shot mediante prompts, aunque no se han publicado evaluaciones especificas para estas tareas.
- Generacion de codigo asistida en entornos de desarrollo: al estar basado en Qwen3-1.7B, conserva capacidad de generacion de codigo, aunque no hay benchmarks publicados que la cuantifiquen tras la destilacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de validacion durante el entrenamiento para la seleccion de checkpoint:

| Checkpoint | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| Paso 210 (seleccionado) | 0,5625 | 0,4646 | 0,5135 |
| Paso 300 | 0,5604 | 0,4635 | 0,5120 |

La evaluacion se realizo con 30 preguntas por dataset y 32 muestras por pregunta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de conjuntos de test held-out en la informacion disponible. Tampoco se han publicado comparaciones directas con el modelo base Qwen3-1.7B ni con los profesores de 7B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para secuencias moderadas.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2,5 GB de pesos; con 4 bits, aproximadamente 1,5 GB (no se publican versiones cuantizadas oficiales).
- GPU recomendadas para produccion: A100 40GB, H100 80GB o L40S para servir con vLLM o TGI y lotes grandes; para uso individual, RTX 4090, RTX 4080 o RTX 3090.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 (RTX 3070, RTX 4060 Ti 16GB, RTX 4070, RTX 4090) y en tarjetas de 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas oficialmente).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-1.7b-adaptive-kl | 2,03B | No disponible | AIME24 0,5625 mean@32; AIME25 0,4646 mean@32 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (profesor/referencia) | 7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Polaris-7B / RLinf-7B (profesores) | 7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks de los profesores ni del estudiante base en la informacion proporcionada, por lo que no es posible cuantificar la ganancia neta de la destilacion frente a Qwen3-1.7B sin evaluacion adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el corpus de Qwen3-1.7B y de los profesores, es previsible que reproduzca sesgos presentes en esos datos, pero no hay analisis publicado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en tareas matematicas el modelo puede producir cadenas de razonamiento plausibles pero incorrectas, por lo que se recomienda verificacion externa.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y es probable que sea inferior. La longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. Los profesores (Polaris-7B, RLinf-7B) y el modelo de referencia (DeepSeek-R1-Distill-Qwen-7B) no se redistribuyen en este repositorio y sus licencias deben consultarse por separado si se reutilizan sus pesos.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, y la validacion se realizo unicamente con AIME24/AIME25 en 30 preguntas por dataset; no hay evaluacion en conjuntos held-out ni en tareas generales, por lo que su robustez fuera del dominio matematico es incierta.
- El checkpoint publicado es el paso 210 de 300, seleccionado por una diferencia de 0,0015 en la media de AIME frente al paso 300; la seleccion se hizo con datos de validacion del entrenamiento, no con test independiente.
- No se incluyen checkpoints de entrenamiento, estados del optimizador, logs, prompts de evaluacion ni trayectorias de generacion, lo que limita la reproducibilidad completa del experimento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-1.7b-adaptive-kl
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Perfil del autor en Hugging Face: https://huggingface.co/Delta-OPD
- No se han encontrado en la busqueda web enlaces adicionales relevantes sobre este modelo; los resultados devueltos corresponden a Delta Air Lines y a la letra griega delta, sin relacion con el proyecto.
