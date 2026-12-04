# deepakj111/moe-lm

## Resumen

MoE-LM es un modelo de lenguaje decoder-only con arquitectura de mezcla de expertos dispersa (sparse Mixture-of-Experts) entrenado desde cero por el desarrollador independiente deepakj111. El modelo se ha entrenado exclusivamente sobre titulos y resumenes de articulos de arXiv del dominio de aprendizaje automatico, usando el dataset CShorten/ML-ArXiv-Papers, y esta disenado para generar texto con el estilo y la terminologia propios de la literatura cientifica en ML.

Con 32.549.120 parametros totales y 18.393.344 parametros activos por token, el modelo emplea 4 capas transformer con atencion de consultas agrupadas (GQA), RoPE y una FFN de tipo MoE con 8 expertos SwiGLU y enrutamiento top-2. La ventana de contexto es de 256 tokens y el tokenizador es el BPE de GPT-2 (tiktoken), con 50.257 tokens de vocabulario.

Se trata de un modelo experimental de escala muy reducida, orientado a la investigacion y a la demostracion de arquitecturas MoE, no a produccion. Su licencia MIT y su codigo abierto en GitHub lo hacen util como referencia educativa, pero su tamano, su contexto corto y su entrenamiento limitado (500 iteraciones, ~1,95 millones de tokens) restringen severamente sus capacidades practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con sparse Mixture-of-Experts en la FFN |
| Parametros totales | 32.549.120 |
| Parametros activos | 18.393.344 por token |
| Longitud de contexto | 256 tokens (block_size=256) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseno GPT clasico con 4 capas transformer, dimension de embedding de 256 y ventana de 256 tokens. La atencion usa Grouped-Query Attention con 4 cabezas de consulta y 2 cabezas de clave/valor, RoPE para codificacion posicional y SDPA (scaled dot-product attention) de PyTorch. La normalizacion es RMSNorm pre-norm, las proyecciones no tienen sesgo y los embeddings estan atados a la capa de salida (weight tying). La FFN es una mezcla de expertos dispersa con 8 expertos SwiGLU, enrutamiento top-2 y una perdida de balanceo de carga Switch con coeficiente auxiliar de 0,01. El tokenizador es el BPE gpt2 de tiktoken, con 50.257 tokens rellenados a 50.304.

El entrenamiento se realizo sobre 10.000 articulos unicos del dataset CShorten/ML-ArXiv-Papers, con 1.954.154 tokens de entrenamiento y 221.823 de validacion. La programacion fue de 500 iteraciones, batch_size de 8, acumulacion de gradiente de 4 pasos, learning rate coseno de 6e-4 a 6e-5 con 50 pasos de calentamiento, en bfloat16. La perdida final de entrenamiento fue de 4,2839 y la mejor perdida de validacion de 3,7427. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles con estilo de resumenes cientificos de ML.
- Generacion condicionada por prefijo (por ejemplo, "Title: ") para producir continuaciones con formato de articulo.
- Muestreo configurable con temperatura, top_k y max_new_tokens.
- Capacidad limitada de razonamiento y codigo, consecuencia del corpus de entrenamiento y del reducido numero de parametros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking ni vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Demostracion educativa de arquitecturas MoE: sirve para ilustrar en clase o en articulos como funciona el enrutamiento top-2 y la perdida de balanceo de carga en una FFN dispersa, dado su tamano manejable y codigo abierto.
- Generacion de titulos sinteticos de articulos de ML: dado un prefijo "Title: ", el modelo produce continuaciones plausibles con terminologia del dominio, util para pruebas de pipelines de generacion de metadatos.
- Prototipado de pipelines de texto cientifico: permite validar rapidamente flujos de tokenizacion, inferencia y evaluacion con un modelo pequeno antes de escalar a modelos mayores.
- Investigacion sobre eficiencia de parametros: con 18,4M parametros activos frente a 32,5M totales, es un banco de pruebas para medir el ahorro computacional del enrutamiento disperso en GPUs modestas.
- Experimentos de ajuste fino en dominio cientifico: su licencia MIT y su tamano permiten reentrenarlo o ajustarlo en un corpus propio de resumenes con recursos limitados.
- Benchmark de referencia para modelos desde cero: util como linea base en estudios que comparen arquitecturas densas frente a MoE a escala pequena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de entrenamiento y validacion (4,2839 y 3,7427 respectivamente) sobre el corpus CShorten/ML-ArXiv-Papers.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (32,5M parametros ocupan aproximadamente 65 MB en bf16, mas activaciones y cache de atencion para 256 tokens).
- GPU recomendadas: cualquier GPU consumer moderna; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: el modelo se carga con safetensors y el paquete moe-lm del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano se espera inferencia en milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MoE de ~32M parametros entrenados desde cero sobre corpus cientifico). Como referencia cualitativa, modelos densos pequenos como GPT-2 small (124M) o distilgpt2 (82M) tienen mas parametros y contexto mayor, pero no son equivalentes en arquitectura ni en dominio de entrenamiento.

## Limitaciones y advertencias

- Modelo experimental de escala muy reducida: 4 capas y 256 tokens de contexto limitan severamente la coherencia y la profundidad del texto generado.
- Entrenamiento muy corto (500 iteraciones, ~1,95M tokens): la calidad del texto sera baja y propensa a incoherencias y repeticiones.
- Riesgo elevado de alucinacion: el modelo no tiene conocimiento factual fiable y puede generar afirmaciones cientificas falsas con apariencia plausible.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto de 256 tokens: insuficiente para conversaciones multi-turno o documentos largos.
- Sesgos: al entrenarse solo con resumenes de arXiv de ML, hereda los sesgos de ese corpus (predominio de ciertos temas, estilos y comunidades).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el repositorio GitHub para condiciones adicionales.
- No apto para produccion: sin benchmarks, sin cuantizaciones documentadas y con soporte de despliegue limitado al codigo propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepakj111/moe-lm
- Codigo y scripts de entrenamiento: https://github.com/deepakj111/moe-lm
- Dataset de entrenamiento: https://huggingface.co/datasets/CShorten/ML-ArXiv-Papers
