# goodmai/Llama-3.2-1B-Instruct-PHOTON-MLX

## Resumen

Llama-3.2-1B-Instruct-PHOTON-MLX es un proof of concept experimental publicado por el usuario goodmai que convierte el modelo denso Llama-3.2-1B-Instruct (en su variante de unsloth) en una arquitectura jerarquica de dos niveles denominada PHOTON, manteniendo un mapeo 1:1 de las 16 capas del transformer original. El modelo se distribuye en formato MLX para ejecucion en hardware Apple Silicon y se ha entrenado mediante un proceso de destilacion KL en dos fases con reconstruccion latente recursiva.

La propuesta tecnica consiste en reorganizar las capas donantes en dos niveles encoder/decoder (cuatro capas por pila, ocho en total por nivel) con factores de chunking de 4 y longitudes de condicionamiento de 2, de modo que el modelo procesa la secuencia en fragmentos y genera de forma jerarquica. El objetivo declarado es explorar si una topologia jerarquica puede aproximarse al rendimiento del transformer plano original mediante destilacion, no superarlo.

Es relevante ahora unicamente como material de investigacion: el propio autor lo etiqueta como proof of concept, el modelo tiene cero descargas y cero likes en Hugging Face, y las generaciones de muestra incluidas en la model card muestran un colapso severo del lenguaje. No es un modelo apto para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON, transformer autorregresivo jerarquico de 2 niveles (encoder/decoder por nivel) |
| Parametros totales | 1.548.836.864 (~1,55 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq_len=512 empaquetado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors MLX; el repo ocupa 3,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

Parametros adicionales de configuracion: `levels=2`, `chunk_factors=[4,4]`, `conditioning_lengths=[2,2]`, `num_layers=4` por pila encoder/decoder, `hidden_dim=2048`, `intermediate_dim=8192`, `num_heads=32`, `num_kv_heads=8`, `head_dim=64`, `chunker_type=linear`, `converter_type=conv1d`, `decoding_mode=hier_gen`, `tie_word_embeddings=true`, `recursive_loss_alpha=0.3`.

## Arquitectura y entrenamiento

PHOTON es un transformer autorregresivo jerarquico de dos niveles. Las 16 capas del Llama-3.2-1B donante se reparten 1:1 sin duplicacion en cuatro pilas (encoder y decoder de cada uno de los dos niveles). Cada nivel aplica un chunker lineal con factor 4 y un converter conv1d, y el decoder opera en modo `hier_gen` con generacion por streaming. La atencion conserva la configuracion GQA del modelo base (32 cabezas de consulta, 8 de clave/valor, `head_dim=64`), con embeddings atados.

El entrenamiento consta de dos fases sobre una mezcla en streaming de fineweb-edu (sample-10BT, 70%) y ultrachat_200k (30%), empaquetada a `seq_len=512` con lote efectivo de 8192 tokens por paso. La fase 1 (200 pasos) alinea los puentes (chunker, converter, `start_latent`, RMSNorms y `encoder_embed_tokens`) con los bloques transformer congelados. La fase 2 (800 pasos) aplica LoRA (`r=128`, `alpha=256.0`) sobre las 16 capas mas los puentes a rango completo, con funcion de perdida `0.3 * CE + 0.7 * KL(student || teacher) + 0.3 * rec_cosine_distance`. Los pesos LoRA se fusionan en los pesos estandar de `PHOTONModel` de MLX.

## Capacidades

- Generacion de texto autorregresiva en modo jerarquico con streaming (`hier_gen`).
- Destilacion de conocimiento desde el modelo profesor Llama-3.2-1B-Instruct.
- Reconstruccion latente recursiva como objetivo auxiliar de entrenamiento.
- No se ha verificado soporte de tool calling ni function calling.
- No se ha verificado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no verificadas.
- No dispone de modo thinking, vision ni audio.
- En la practica, las generaciones de muestra de la model card muestran degeneracion y repeticion, por lo que las capacidades linguisticas reales son muy limitadas.

## Casos de uso

- Investigacion sobre arquitecturas jerarquicas: sirve como banco de pruebas para estudiar si la topologia PHOTON puede aproximarse al transformer plano mediante destilacion KL, comparando las metricas de validacion publicadas.
- Experimentacion con MLX en Apple Silicon: el formato y la libreria permiten probar tecnicas de upcycling y destilacion en hardware Apple sin GPU dedicada.
- Estudio de destilacion en dos fases: la separacion entre alineacion de puentes y LoRA conjunto es un patron reproducible para otros trabajos de reestructuracion de modelos.
- Analisis de colapso generativo: las muestras incluidas permiten estudiar modos de fallo (repeticion, perdida de coherencia) en modelos destilados con presupuesto de entrenamiento bajo (1000 pasos totales).
- Docencia y divulgacion: ejemplo concreto de como una metrica de validacion aceptable (PPL 229,63) no garantiza calidad generativa.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni ninguna tarea orientada a usuario final.

## Benchmarks y rendimiento

Evaluacion medida sobre un conjunto de retencion de 48x512 = 24.576 tokens:

| Etapa | Val CE | Val PPL | Val KL | Val Rec Loss |
|---|---:|---:|---:|---:|
| Profesor (Llama-3.2-1B-Instruct) | 2,5450 | 12,74 | — | — |
| PHOTON inicial (upcycled) | 13,2909 | 591.805,27 | 11,0764 | 0,3817 |
| PHOTON final destilado | 5,4365 | 229,63 | 3,2492 | 0,0601 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de ~1,55 mil millones de parametros, en fp16 requiere aproximadamente 3,1 GB de pesos; en cuantizaciones de 8 y 4 bits el requisito baja a unos 1,6 GB y 0,8 GB respectivamente (estimacion, no verificada).
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo es Apple Silicon (series M1, M2, M3, M4). No se ha validado su ejecucion en CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; en el ecosistema NVIDIA cabria en tarjetas de 8 GB o mas, pero requeriria conversion de formato no documentada.
- Opciones de despliegue: MLX y el framework Basalt referenciado por el autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct (profesor) | ~1,24 B | 128k (modelo base) | Llama 3.2 Community License | Amplia, multiples formatos | Modelo denso de referencia; PPL de validacion 12,74 en la misma prueba |
| Llama-3.2-1B-Instruct-PHOTON-MLX | ~1,55 B | no disponible | apache-2.0 | Repo con 0 descargas | Proof of concept jerarquico; PPL de validacion 229,63 |
| Qwen2.5-1.5B-Instruct | ~1,54 B | 32k | apache-2.0 | Amplia, multiples formatos | Alternativa densa de tamano similar con calidad generativa consolidada |

La comparativa se limita a tamano y licencia: no hay datos de benchmarks comparables publicados para el modelo PHOTON.

## Limitaciones y advertencias

- Calidad generativa severamente degradada: las muestras incluidas en la model card producen repeticiones y texto incoherente en prompts de ciencia, chat y codigo.
- Brecha grande respecto al profesor: la perplejidad de validacion final (229,63) es aproximadamente 18 veces la del modelo original (12,74).
- Entrenamiento muy corto: 1000 pasos totales sobre `seq_len=512` con un lote efectivo de 8192 tokens, insuficiente para recuperar capacidades.
- Contexto de entrenamiento limitado a 512 tokens; no se documenta extension de contexto.
- Idiomas soportados no documentados.
- Riesgo alto de alucinacion y de degeneracion en generaciones largas.
- Licencia apache-2.0 declarada, pero el modelo deriva de Llama-3.2-1B-Instruct, cuya licencia original (Llama 3.2 Community License) impone condiciones adicionales; conviene revisar la compatibilidad antes de cualquier uso comercial.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de funcionamiento correcto.
- No apto para produccion, atencion al usuario, generacion de codigo ni tareas que requieran fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Llama-3.2-1B-Instruct-PHOTON-MLX
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio Basalt (referenciado en la model card): https://github.com/basalt
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Libreria MLX: no disponible en la informacion proporcionada (enlace no incluido en la model card)
