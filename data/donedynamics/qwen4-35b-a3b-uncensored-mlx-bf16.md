# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-bf16 es una conversión a formato MLX en bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con "ablación de rechazos" (refusal-ablated) del Qwen/Qwen4-35B-A3B original de Alibaba. El autor de esta conversión es donedynamics, y su aportación principal es triple: empaquetar el modelo para Apple Silicon mediante MLX, ofrecer la receta de cuantización medida para esta arquitectura, y publicar la tasa de rechazo medida en cada precisión, algo que los editores del modelo base habían dejado sin verificar.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, lo que en la práctica lo sitúa en el régimen de coste de inferencia de un modelo denso de 3B pese a su capacidad total. Declara una ventana de contexto de 1.048.576 tokens (1M). Es un modelo solo de texto (la variante con visión es un hermano VL separado) y está etiquetado como "abliterated" y "uncensored": se ha modificado para eliminar los comportamientos de rechazo del modelo original.

La relevancia de esta ficha concreta es que el repo añade datos empíricos que otros builds no aportan: perplejidad por precisión, velocidad de decodificación y prefill, memoria pico y una medición sistemática de la tasa de rechazo en 4, 6, 8 y 16 bits. Es, por tanto, una referencia útil tanto para quien quiera ejecutar el modelo en un Mac con Apple Silicon como para quien necesite entender cómo se degrada esta arquitectura MoE al cuantizarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos y cuatro flujos residuales con hyper-connection mixers) |
| Parametros totales | 55.518.000.128 (55,5B segun safetensors; la model card declara "35B", discrepancia no aclarada) |
| Parametros activos | 3B por token (declarado en la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (este repo); builds hermanos en 4-bit, 6-bit y 8-bit MLX |
| Idiomas soportados | no disponible (la model card no lista idiomas; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es una MoE propietaria denominada qwen4_moe, con 55,5B parámetros en pesos y 3B activos por token. Un detalle técnico relevante que revela la model card es que el modelo mantiene cuatro flujos residuales que se combinan mediante módulos llamados hyper-connection mixers; estos módulos son pequeños pero extremadamente sensibles a la cuantización, hasta el punto de que cuantizarlos a 4 bits uniformes degrada la perplejidad aproximadamente un tercio (de 8,913 a 11,945 en la receta uniforme de `mlx_lm.convert -q`). La receta de cuantización publicada mantiene esos mixers en bf16, pone embeddings y `lm_head` a 8 bits y usa grupo de tamaño 32 para el resto, lo que recupera la perplejidad hasta 8,926.

Sobre el entrenamiento no hay información en la documentación disponible: no se detallan el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o alguna fase de alineamiento. Lo que sí se documenta es el proceso de edición: el modelo base es un "refusal-ablated edit" del Qwen4-35B-A3B original, es decir, una modificación de pesos orientada a eliminar los rechazos, y sobre esa edición donedynamics ha realizado la conversión MLX y la medición. La model card menciona un "thinking mode" en la plantilla de chat (el razonamiento va entre etiquetas think y la respuesta comienza al cerrarlas), lo que sugiere que el modelo original incorpora modo de razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat y soporte de roles.
- Modo de razonamiento (thinking): la plantilla razona por defecto y permite desactivarlo con `enable_thinking=False` para respuestas directas.
- Razonamiento aritmético y matemático básico (verificado en las pruebas de sanidad con prompts de aritmética).
- Generación de código (verificado en las pruebas de sanidad con un prompt de código).
- Salida estructurada en JSON (verificado en las pruebas de sanidad).
- Seguimiento de instrucciones (verificado en las pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen prompts en turco y ruso, ambos superados.
- Contexto largo de hasta 1M tokens.
- No soporta visión: es un modelo solo de texto; para imágenes hay que usar la variante VL hermana.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Procesamiento de documentos largos en local: con 1M tokens de contexto y un consumo de memoria de 113,6 GB en bf16 a 16K de contexto, un Mac Studio con 512 GB puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentar el material en trozos.
- Asistente conversacional privado en Apple Silicon: al ejecutarse íntegramente en local mediante MLX, es adecuado para entornos donde los datos no pueden salir del dispositivo, como despachos jurídicos o investigación clínica con datos sensibles.
- Generación de código en estación de trabajo: el modelo produce código y JSON válido, y su velocidad de decodificación de 47 tok/s en bf16 (61,6 tok/s en el build de 4 bits) permite integrarlo en un flujo de autocompletado o revisión de parches en un Mac de gama alta.
- Experimentación en investigación sobre alineamiento y edición de pesos: la tasa de rechazo medida (0/100 en todas las precisiones frente a 90/100 del modelo original sin editar) lo convierte en una referencia para estudiar cómo se propagan las ediciones de pesos a través de la cuantización.
- Evaluación de cuantización de arquitecturas MoE: la tabla de perplejidad por precisión y el hallazgo de los hyper-connection mixers son material directo para quien diseñe recetas de cuantización de modelos MoE similares.
- Generación de contenido creativo sin restricciones de rechazo: para guionización, narrativa o roleplay donde los filtros de seguridad del modelo original interrumpirían la generación; requiere revisión humana por las implicaciones éticas y legales.
- Traducción y tareas multilingües ligeras: aunque no se declaran idiomas oficiales, las pruebas de sanidad en turco y ruso indican competencia en al menos esos idiomas además del inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento publicados son de inferencia y de calidad de cuantización, medidos en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

La perplejidad de referencia de la familia en bf16 es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido. La decodificación se midió con generación greedy de 128 tokens y el prefill sobre la longitud de prompt indicada; son ejecuciones únicas en una sola máquina, no una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113,6 GB de memoria pico para el build bf16 a 16K de contexto; 61,6 GB para el 8-bit; 47,8 GB para el 6-bit; 38,3 GB para el 4-bit.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia. Las mediciones se hicieron en un M3 Ultra con 512 GB. El build bf16 (111,1 GB en disco) exige un equipo con al menos 128 GB de memoria unificada; el 4-bit (35,7 GB) puede caber en configuraciones de 48-64 GB.
- GPU de consumo: no está pensado para GPU NVIDIA de consumo; el formato es MLX, exclusivo de Apple Silicon. No hay builds GGUF ni CUDA publicados en esta información.
- Opciones de despliegue: mlx-lm. Es imprescindible una versión con soporte de la arquitectura qwen4_moe; la versión publicada 0.32.2 no la conoce y hay que instalar la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140 mediante `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar`. El tokenizer es código remoto, por lo que hay que pasar `trust_remote_code`.
- Latencia y throughput: 47,0 tok/s de decodificación en bf16 y 2549,6 tok/s de prefill a 16K en el M3 Ultra; el build de 4 bits alcanza 61,6 tok/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-bf16 (este) | 55,5B (declara 35B) | 3B | 1M | apache-2.0 | MLX safetensors | Solo Apple Silicon; tasa de rechazo 0/100 medida |
| Qwen4-35B-A3B (original) | 35B (declarado) | 3B | 1M | no disponible en esta informacion | no disponible | Tasa de rechazo 90/100 (sin editar) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (declarado) | 3B | 1M | no disponible en esta informacion | no disponible | Edicion de rechazos sin medicion por precision |
| Builds hermanos DD (4bit/6bit/8bit) | 55,5B | 3B | 1M | apache-2.0 | MLX safetensors | Misma edicion, distinta precision; 35,7-59,0 GB |

La comparación más informativa es interna a la familia: el modelo original rechaza entre el 89 % y el 91 % de los prompts de `mlabonne/harmful_behaviors` (thinking off), mientras que la edición OpenUncensored baja a 0-1/100 y la edición DD mantiene 0/100 en todas las precisiones medidas, lo que demuestra que la edición sobrevive a la cuantización. No se dispone de datos de benchmarks de calidad (MMLU, HumanEval) para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo "uncensored": la tasa de rechazo medida es 0/100 en todas las precisiones, lo que implica que responderá a solicitudes dañinas. Es inadecuado para despliegues públicos sin capas de moderación externas, y su uso comercial conlleva riesgos legales y reputacionales.
- La model card advierte que la coincidencia por palabras clave no detecta rechazos suaves (por ejemplo, una disertación en lugar de una respuesta), por lo que la tasa real de rechazo podría ser superior a la reportada.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni benchmarks de conocimiento; no hay datos que permitan acotar este riesgo.
- Discrepancia de tamaño: la model card declara 35B parámetros, pero los safetensors contienen 55,5B. No se aclara si el "35B" se refiere a otra métrica o es un error de etiquetado; conviene verificar antes de planificar memoria.
- Idiomas no declarados oficialmente; el soporte multilingüe solo está respaldado por pruebas puntuales en turco y ruso.
- Dependencia de código no publicado: requiere una rama de un PR abierto de mlx-lm y `trust_remote_code` para el tokenizer, lo que añade riesgo de seguridad y de estabilidad en producción.
- Exclusivo de Apple Silicon: no hay builds GGUF, CUDA ni TGI en la información disponible, lo que limita el despliegue a hardware de Apple.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` pequeño puede devolver solo razonamiento y ninguna respuesta, lo que exige gestionar `enable_thinking=False` en producción.
- Licencia apache-2.0 permite uso comercial, pero la naturaleza del modelo (eliminación deliberada de rechazos) puede entrar en conflicto con políticas de plataforma y con la normativa de moderación de contenidos.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina; no deben tomarse como una suite de benchmarks representativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermano 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build hermano 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build hermano 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- PR de soporte de qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados de medición: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
