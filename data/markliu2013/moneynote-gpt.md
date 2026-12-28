# markliu2013/moneynote-gpt

## Resumen

moneynote-gpt es un modelo de lenguaje de tipo GPT-2 decoder-only desarrollado por el usuario de Hugging Face markliu2013. Se trata de un modelo extremadamente pequeno, de 120.640 parametros (aproximadamente 0,12 M), entrenado desde cero con inicializacion aleatoria y sin cargar ningun peso preentrenado. Su proposito declarado no es ser un asistente util, sino validar de principio a fin el ciclo de vida completo de un modelo: corpus, entrenamiento, guardado, exportacion a formato Hugging Face, cuantizacion GGUF y ejecucion en Ollama o LM Studio.

El modelo emplea una arquitectura GPT-2 clasica con 2 capas, 2 cabezas de atencion, dimension oculta de 64, dimension FFN de 256 y una longitud de contexto de 64 tokens. El tokenizador es de nivel de byte, con un vocabulario de 257 entradas (256 bytes mas un token EOS) y sin merges BPE. Fue entrenado sobre 60 lineas de conversaciones cortas en chino (1.441 bytes, equivalentes a 1.441 tokens) durante 600 pasos en CPU, con una perdida que bajo de 5,577 a 0,102.

Su relevancia es puramente didactica y de infraestructura: sirve como referencia minima para verificar que un pipeline completo de entrenamiento, exportacion y cuantizacion funciona correctamente. No debe confundirse con un modelo de proposito general ni utilizarse en tareas reales de generacion de texto o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer causal autoimplementado) |
| Parametros totales | 120.640 (0,12 M), con `wte` y `lm_head` compartidos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 64 tokens (nivel de byte) |
| Tipos de cuantizacion | F16 (MOSTLY_F16) y Q4_K_M (en la practica, mezcla de Q4_K, Q6_K, Q5_0, Q8_0, F16 y F32) |
| Idiomas soportados | Chino (`zh`), segun la model card; no hay lista de idiomas en los metadatos del Hub |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32), GGUF (F16 y Q4_K_M), configuracion JSON para transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de GPT-2 decoder-only: 2 capas (`n_layer=2`), 2 cabezas de atencion (`n_head=2`), dimension de embedding de 64 (`n_embd=64`), dimension interna de la FFN de 256 (`n_inner=256`) y codificacion posicional absoluta aprendida de 64 × 64. Usa LayerNorm con epsilon 1e-5, activacion GELU con aproximacion tanh, y comparte los pesos de la capa de embedding (`wte`) con la proyeccion de salida (`lm_head`). El repositorio contiene 28 tensores en `model.safetensors`, aproximadamente 485 KB en fp32.

El entrenamiento se realizo desde cero con inicializacion aleatoria y sin pesos preentrenados. La tarea es prediccion de siguiente token con contexto de 64. El corpus consiste en 60 lineas de dialogos cortos en chino, 1.441 bytes en UTF-8 que producen 1.441 tokens (cada caracter chino ocupa 3 bytes y, al no haber BPE, 3 tokens). Se optimizo con AdamW, tasa de aprendizaje 3e-3, weight decay 0,01 y recorte de gradiente 1,0, con lotes de 16 y 600 pasos fijos, semilla 42, en CPU con PyTorch durante aproximadamente 4,8 segundos. La perdida paso de 5,577 a 0,102, lo que indica memorizacion del corpus. La cuantizacion Q4_K_M se genero con Ollama 0.32.14, que al no cumplirse el requisito de bloques K-quant de 256 elementos (las dimensiones son 64 y 192) produjo un formato mixto en lugar de un Q4_K_M estandar.

## Capacidades

- Generacion de texto por continuacion: el modelo completa prefijos cortos con frases memorizadas del corpus de entrenamiento.
- Unico modo de operacion: es un modelo base de continuacion, sin plantilla de instrucciones ni de conversacion.
- Vocabulario de nivel de byte: puede codificar cualquier texto UTF-8, aunque con una eficiencia muy baja en chino (3 tokens por caracter).
- Capacidad multilingue: no significativa; el corpus de entrenamiento es exclusivamente en chino.
- Sin tool calling, sin function calling, sin modo de razonamiento, sin vision ni audio.
- Sin capacidad de agente ni de razonamiento multi-paso.
- No dispone de etiquetas think ni de modo de pensamiento.

## Casos de uso

- Validacion de un pipeline de entrenamiento desde cero: comprobar que la preparacion de datos, el bucle de entrenamiento en PyTorch, el guardado en safetensors y la carga mediante `GPT2LMHeadModel` producen un modelo coherente con la perdida esperada.
- Verificacion de exportacion a GGUF: generar un archivo GGUF compatible con llama.cpp a partir de un modelo propio y confirmar que la arquitectura `gpt2` se reconoce correctamente y admite inferencia.
- Prueba de cuantizacion y de sus efectos: comparar las salidas del GGUF en F16 con las de la variante Q4_K_M para observar como el plan de cuantizacion mixto (Q4_K, Q6_K, Q5_0, Q8_0, F16, F32) altera la distribucion de salida.
- Prueba de integracion con Ollama y LM Studio: crear un Modelfile y ejecutar el modelo en entornos locales para validar el flujo de importacion, el parametro `num_ctx` y la ausencia de plantilla de chat.
- Docencia y formacion: ilustrar con un ejemplo real de 0,12 M de parametros conceptos como peso compartido entre embedding y `lm_head`, codificacion posicional aprendida y tokenizacion de nivel de byte.
- Banco de pruebas de herramientas de perfilado y benchmarks: usar un modelo minimo de 4,8 segundos de entrenamiento para validar instrumentacion de latencia, memoria o registros de inferencia sin incurrir en costes de GPU.
- Prueba de regresion de conversores de formato: comparar las salidas de safetensors, GGUF F16 y GGUF Q4_K_M para detectar diferencias introducidas por el conversor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica la evolucion de la perdida de entrenamiento, de 5,577 a 0,102 en 600 pasos sobre 1.441 tokens. No consta ningun resultado de MMLU, HumanEval, GSM8K ni de tareas de evaluacion estandar.

## Requisitos de hardware

- VRAM para inferencia: inferior a 10 MB en cualquier formato. El `model.safetensors` en fp32 ocupa unos 485 KB; el GGUF F16, unos 245 KB; el GGUF Q4_K_M, unos 109 KB.
- GPU recomendadas: ninguna; el modelo esta pensado para CPU. El entrenamiento de 600 pasos se completo en CPU en aproximadamente 4,8 segundos.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU, incluso en tarjetas integradas, y funciona enteramente en CPU sin requisitos de memoria relevantes.
- Opciones de despliegue: `transformers` con `GPT2LMHeadModel`; llama.cpp con el archivo GGUF; Ollama mediante `ollama create` y un Modelfile propio; LM Studio importando el GGUF y fijando la longitud de contexto en 64.
- Latencia y throughput: no se han publicado mediciones. Dadas las dimensiones (2 capas, 64 de embedding) y el contexto de 64 tokens, la generacion es practicamente instantanea en CPU, pero no hay cifras oficiales.
- Restriccion de despliegue: en LM Studio y Ollama hay que fijar la longitud de contexto en 64 y evitar plantillas de chat; es un modelo de continuacion pura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moneynote-gpt | 120.640 (0,12 M) | 64 tokens | 257 (byte) | MIT | Hugging Face, GGUF, Ollama, LM Studio |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | 50.257 (BPE) | MIT | Hugging Face, GGUF, llama.cpp |
| GPT-2 medium (OpenAI) | 355 M | 1.024 tokens | 50.257 (BPE) | MIT | Hugging Face, GGUF |
| Modelo de juguete tipo nanoGPT entrenado en corpus propio | Del orden de 10^5-10^6 | Tipicamente 64-256 | Depende del tokenizador | Variable | Repositorios de ejemplo |

La diferencia de escala con GPT-2 small es de tres ordenes de magnitud en parametros y de una en longitud de contexto, con un vocabulario de byte frente a BPE de 50.257 entradas. moneynote-gpt no es comparable en calidad de generacion con ninguno de los modelos anteriores; la comparativa solo tiene sentido en el ambito de ejemplos didacticos de entrenamiento desde cero. No hay datos de benchmarks que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Escala minima: 120.640 parametros y un corpus de 60 lineas. El modelo basicamente reproduce frases del entrenamiento y no mantiene conversaciones, no razona y no responde preguntas.
- Memorizacion del corpus: la perdida final de 0,102 sobre 1.441 tokens refleja sobreajuste, no capacidad de generalizacion.
- Tokenizacion por byte sin BPE: cada caracter chino ocupa 3 tokens, de modo que el contexto de 64 tokens equivale a unos 21 caracteres chinos. La eficiencia computacional y expresiva es muy reducida.
- Modo de uso restringido: es un modelo de continuacion. Si se le pasa una frase completa como prompt, predice EOS de inmediato; hay que usar prefijos o medias frases.
- Riesgo de alucinacion: bajo en el sentido habitual, porque no dispone de conocimiento factual; su salida esta limitada al vocabulario byte a byte y a los patrones del corpus, y puede producir texto arbitrario o incoherente.
- Sesgos: no hay estudios de sesgo; el corpus de 60 lineas no permite hablar de sesgos sistematicos, pero tampoco los excluye.
- Idioma: solo entrenado en chino; no hay soporte efectivo en castellano ni en otros idiomas, mas alla de que un tokenizador de byte pueda codificar cualquier texto.
- Licencia MIT: permite uso comercial y modificacion con atribucion y sin garantia. No hay restricciones adicionales de uso.
- Falta de datos de comportamiento: no existe ficha tecnica de evaluacion, datos de sesgo, ni resultados reproducibles de benchmarks; el repositorio tampoco incluye el codigo de entrenamiento, con lo que la reproduccion exacta requiere reescribir los scripts.
- Cuantizacion no estandar: la variante Q4_K_M es en realidad una mezcla de tipos (Q4_K, Q6_K, Q5_0, Q8_0, F16, F32) por el limitado ancho de las matrices; las salidas pueden diferir de las del F16.
- No apto para produccion: no debe integrarse en ningun flujo real de atencion al cliente, generacion de codigo ni analisis de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markliu2013/moneynote-gpt
- Archivo de pesos safetensors: https://huggingface.co/markliu2013/moneynote-gpt/blob/main/model.safetensors
- GGUF F16: https://huggingface.co/markliu2013/moneynote-gpt/blob/main/gguf/moneynote-gpt-f16.gguf
- GGUF Q4_K_M: https://huggingface.co/markliu2013/moneynote-gpt/blob/main/gguf/moneynote-gpt-q4_k_m.gguf
- No constan otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
