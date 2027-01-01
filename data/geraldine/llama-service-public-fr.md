# Geraldine/llama-service-public-fr

## Resumen

`Geraldine/llama-service-public-fr` es un modelo de lenguaje en frances de 26,7 millones de parametros con arquitectura Llama (decoder-only), entrenado desde cero sobre las fichas practicas de service-public.fr. Lo publica el usuario Geraldine con fines pedagogicos: acompania a un cuaderno de Jupyter del repositorio `AI-models-training` en el que se explica paso a paso cada componente de la arquitectura (RMSNorm, RoPE, SwiGLU, atencion agrupada GQA y KV-cache).

El modelo no resuelve un problema productivo: su objetivo es demostrar como se construye e implementa un transformer tipo Llama minimo. Genera continuaciones de texto con el estilo de las fichas administrativas francesas, pero no sigue instrucciones ni produce informacion administrativa fiable. Su relevancia es didactica y reproducible: los pesos (safetensors en FP32) se distribuyen junto con su propio codigo de inferencia (`run_llama.py`), porque una diferencia en el agrupamiento de pares para la rotacion RoPE impide cargarlo directamente con `transformers`.

Por su tamano reducido (repositorio de 0,1 GB), su contexto corto de 512 tokens y su tokenizador BPE de 8192 tokens, se trata de un artefacto de aprendizaje mas que de una alternativa a modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama decoder-only: 8 capas, 8 cabezas de consulta y 2 cabezas clave/valor (GQA), dimension 512 |
| Parametros totales | 26.747.392 (26,7 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32; la model card menciona ejecucion en bf16 o fp16 por opcion de script) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache-2.0 (pesos y codigo); datos bajo Licence Ouverte Etalab 2.0 |
| Formato de pesos | safetensors en FP32 (con codigo propio de ejecucion en `run_llama.py`) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura Llama en miniatura: decoder de 8 capas, 8 cabezas de atencion para consultas y 2 para clave/valor (atencion agrupada GQA), dimension de modelo 512, RMSNorm, RoPE para codificacion posicional y SwiGLU en las capas feed-forward. El tokenizador es un BPE a nivel de bytes con vocabulario de 8192 tokens entrenado sobre las fichas.

El entrenamiento se realizo desde cero sobre el conjunto de datos `AgentPublic/service-public` (fichas practicas de service-public.fr, fuente DILA, Licence Ouverte Etalab 2.0) durante 1750 actualizaciones, alcanzando una perdida de validacion de 2,164 (perplejidad 8,7). No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO. La implementacion es artesanal: el agrupamiento de pares para RoPE usa pares vecinos en lugar de mitades (como hace Hugging Face), lo que impide cargar los pesos con la clase Llama de `transformers` y obliga a usar el codigo publicado en el repositorio.

## Capacidades

- Generacion de texto por continuacion: completa un texto a partir de un prompt en el estilo de las fichas administrativas francesas.
- Generacion autoregresiva con muestreo configurable (temperatura, top-k y token de fin de secuencia) en el script de ejemplo.
- Ejecucion en CPU o GPU (opciones `--device cuda --dtype bf16` o `fp16` en el script).
- No soporta instrucciones ni chat: solo continua texto.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Cobertura linguistica limitada al frances.

## Casos de uso

- Docencia de arquitecturas transformer: el modelo y su codigo sirven para mostrar la implementacion completa de un decoder Llama (RMSNorm, RoPE, SwiGLU, GQA, KV-cache) y verificar el efecto de cada componente en la generacion.
- Practicas de entrenamiento desde cero: el cuaderno `02-llama-service-public.ipynb` permite reproducir el entrenamiento en un entorno modesto (el repositorio ocupa 0,1 GB) y entender el ciclo de datos, tokenizacion y evaluacion por perplejidad.
- Experimentos de tokenizacion: su tokenizador BPE de 8192 tokens entrenado sobre fichas administrativas puede usarse para estudiar como se segmenta vocabulario administrativo en frances y comparar con tokenizadores de modelos mayores.
- Pruebas de publicacion en el Hub: el script `hub/publish_pytorch.py` del repositorio documenta el flujo de publicacion de pesos safetensors con codigo propio, replicable para otros modelos artesanales.
- Ejemplo de inferencia sin `transformers`: sirve para ilustrar como distribuir un modelo con su propio loader, calculo de RoPE y bucle de generacion, util en contextos educativos con dependencias minimas.
- Estudio de alucinacion en modelos pequenos: al imitar el estilo administrativo pero inventar cifras y plazos, es un caso controlado para analizar por que los modelos pequenos entrenados con pocos datos generan informacion factualmente falsa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de validacion de 2,164 (perplejidad 8,7) tras 1750 actualizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 26,7 M de parametros en FP32 los pesos ocupan aproximadamente 107 MB (unos 53 MB en fp16 o bf16), mas la memoria del KV-cache, despreciable con contexto de 512 tokens.
- GPU recomendadas: no se especifica ninguna; el script admite `--device cuda --dtype bf16` en GPU recientes y `--dtype fp16` en GPU mas antiguas.
- Cabe en cualquier GPU de consumo e incluso en CPU: el ejemplo oficial se ejecuta con `uv run` sin GPU.
- Opciones de despliegue: no es compatible directamente con `transformers` ni con servidores basados en esa libreria (tensorrt-llm, TGI, vLLM) por la diferencia en el agrupamiento de RoPE; el despliegue previsto es el script `run_llama.py` con PyTorch, safetensors y la libreria `tokenizers`. No se documentan integraciones con llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geraldine/llama-service-public-fr | 26,7 M | 512 tokens | Frances | Apache-2.0 | Hub de Hugging Face, codigo propio |
| Modelos Llama miniatura de otros tutoriales de decoder from-scratch | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de produccion en frances de escala 7B o superior | no disponible | no disponible | Frances y otros | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto, rendimiento y licencia; la comparativa se limita a senalar la categoria (modelos pedagogicos de decoder entrenados desde cero) y el hecho de que este se distribuye con codigo de ejecucion propio.

## Limitaciones y advertencias

- Los textos generados no son informacion administrativa fiable: el modelo imita el estilo de las fichas pero inventa importes, plazos y condiciones.
- No sigue instrucciones; solo continua texto, por lo que no es apto para asistentes conversacionales ni aplicaciones de usuario final.
- Entrenado con pocos datos y muy poca capacidad (26,7 M de parametros), lo que conlleva alta tasa de alucinacion y cobertura limitada de vocabulario y temas.
- Contexto maximo de 512 tokens: no adecuado para documentos largos ni para memoria multi-turno.
- Cobertura linguistica exclusivamente en frances.
- Restriccion tecnica de interoperabilidad: la diferencia en el agrupamiento de pares de RoPE impide cargarlo con la clase Llama de `transformers`; requiere el codigo propio del repositorio.
- Licencia Apache-2.0 para pesos y codigo, pero los datos de origen estan bajo Licence Ouverte Etalab 2.0: conviene revisar las condiciones de atribucion y redistribucion si se reutilizan.
- No apto para produccion por su proposito declaradamente pedagogico.
- No se han publicado evaluaciones estandarizadas (MMLU, HumanEval, GSM8K u otras) que permitan medir su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/llama-service-public-fr
- Dataset AgentPublic/service-public: https://huggingface.co/datasets/AgentPublic/service-public
- Cuaderno de entrenamiento: https://github.com/gegedenice/AI-models-training/blob/main/decoder-from-scratch/02-llama-service-public.ipynb
- Repositorio AI-models-training: https://github.com/gegedenice/AI-models-training
- Directorio decoder-from-scratch: https://github.com/gegedenice/AI-models-training/tree/main/decoder-from-scratch
- Script de publicacion en el Hub: https://github.com/gegedenice/AI-models-training/blob/main/hub/publish_pytorch.py
- Fuente de datos: https://www.service-public.fr
