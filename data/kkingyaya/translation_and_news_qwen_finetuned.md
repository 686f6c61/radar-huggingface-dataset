# kkingYaya/Translation_and_News_Qwen_finetuned

## Resumen

`kkingYaya/Translation_and_News_Qwen_finetuned` es un adaptador LoRA publicado por el usuario kkingYaya que ajusta el modelo base `Qwen/Qwen2.5-1.5B-Instruct` mediante la libreria PEFT y el framework LLaMA-Factory. El ajuste se ha realizado sobre un conjunto de datos denominado `news_finetune_train`, orientado a tareas de traduccion y procesamiento de noticias, segun indica el propio nombre del repositorio.

Se trata de un modelo derivado de un transformer decoder-only de 1.500 millones de parametros con capacidad conversacional e instrucciones, por lo que hereda las capacidades del Qwen2.5-1.5B-Instruct (generacion de texto, razonamiento basico, codigo y multilingue) y anade una especializacion en el dominio de noticias y traduccion. La relevancia practica es limitada: el repositorio no documenta el dataset de entrenamiento, no publica benchmarks y no describe el caso de uso previsto, por lo que debe considerarse un experimento de ajuste mas que un modelo listo para produccion.

El adaptador se distribuye con licencia Apache 2.0 y el repositorio ocupa 6,2 GB, lo que sugiere que incluye pesos completos o artefactos adicionales ademas del propio adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste mediante LoRA/PEFT |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-1.5B-Instruct, 32.768 tokens segun especificaciones publicas del base) |
| Tipos de cuantizacion | no disponible en el repositorio; el base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad |
| Idiomas soportados | no disponible (el base Qwen2.5 soporta multiples idiomas, incluido espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con atencion causal, normalizacion RMSNorm y capas MLP con activacion SwiGLU. El ajuste se ha realizado con LLaMA-Factory y PEFT 0.18.1 sobre Transformers 5.24.1 y PyTorch 2.14.1+cu130.

Los hiperparametros documentados son: learning rate de 1e-4, batch size de entrenamiento 1 con 4 pasos de acumulacion (batch efectivo 4), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con 0,1 pasos de warmup, 3 epocas y semilla 42. La perdida de entrenamiento baja de 0,5006 en el paso 100 a 0,1811 en el paso 750, mientras que la perdida de validacion alcanza su minimo de 0,3866 en el paso 500 y repunta ligeramente hasta 0,4189 al final, lo que sugiere un cierto sobreajuste en las ultimas epocas. No se documenta el numero de tokens de entrenamiento, la composicion del dataset `news_finetune_train`, ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional en formato de chat, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Traduccion y procesamiento de textos periodisticos, segun el nombre del repositorio y el dataset de ajuste.
- Razonamiento basico y resolucion de problemas sencillos de matematicas, limitado por el tamano de 1,5B.
- Generacion de codigo basica, heredada del base.
- Soporte de tool calling y function calling segun las capacidades del base Qwen2.5-1.5B-Instruct.
- Capacidades multilingues del base (no verificadas tras el ajuste; el autor no las documenta).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de articulos periodisticos: el adaptador se ha ajustado sobre un dataset de noticias, por lo que puede emplearse para traducir y resumir textos periodisticos en pipelines de agregacion de contenido, siempre que se valide la calidad por idioma.
- Clasificacion y etiquetado de noticias: el modelo puede generar resumenes, titulares o categorias a partir de un cuerpo de texto, integrándose en un flujo de preprocesado de un CMS.
- Prototipado de asistentes conversacionales de tematica informativa: el base Qwen2.5-1.5B-Instruct soporta conversaciones multi-turno, y el adaptador anade vocabulario y estilo del dominio de noticias.
- Generacion de resumenes para boletines: el modelo puede condensar articulos largos en parrafos breves, aprovechando la ventana de contexto del base (32.768 tokens segun especificaciones publicas de Qwen2.5).
- Experimentacion academica con LoRA: el repositorio sirve como ejemplo reproducible de ajuste con LLaMA-Factory y PEFT, con hiperparametros y curva de perdida documentados.
- Evaluacion comparativa de adaptadores: util como caso de estudio para medir el efecto de un ajuste LoRA sobre un modelo pequeno en tareas de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de validacion final de 0,4189 sobre el conjunto de evaluacion del autor, sin que se describa dicho conjunto ni se comparen con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador sobre el base en fp16: aproximadamente 3-4 GB, mas el overhead del runtime.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16 o cuantizado; A100 y H100 son sobredimensionadas para 1,5B y solo tienen sentido en despliegues por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras fusionar el adaptador y convertir a GGUF), Ollama y Transformers con PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kkingYaya/Translation_and_News_Qwen_finetuned | 1,5B (base) + adaptador LoRA | no disponible (base: 32.768) | Apache 2.0 | Ajuste de dominio sin benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Modelo base oficial, con evaluaciones publicadas |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Alternativa de Meta con contexto amplio |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Gemma Terms of Use | Alternativa de Google, licencia mas restrictiva |

El adaptador no aporta mejoras verificables frente al base Qwen2.5-1.5B-Instruct en benchmarks publicos, por lo que en la practica el base oficial es la opcion de referencia salvo que se necesite especificamente el ajuste de dominio.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento (`news_finetune_train`), por lo que no es posible evaluar sesgos, cobertura linguistica ni calidad de los datos.
- La perdida de validacion repunta en las ultimas epocas (de 0,3866 en el paso 500 a 0,4189 en el 750), lo que indica sobreajuste moderado.
- No hay benchmarks publicados; el rendimiento real en traduccion o resumen es desconocido.
- Riesgo de alucinacion inherente a un modelo de 1,5B, especialmente en tareas factuales sobre noticias.
- El autor no especifica los idiomas soportados ni el par de idiomas de traduccion objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio ocupa 6,2 GB, lo que sugiere que puede contener pesos fusionados ademas del adaptador; conviene revisar los archivos antes de descargarlo.
- No se documentan limitaciones de contexto ni comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kkingYaya/Translation_and_News_Qwen_finetuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
