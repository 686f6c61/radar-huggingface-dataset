# mradermacher/aletheia-scribe-0.5b-GGUF

## Resumen

Aletheia Scribe 0.5B es un modelo de lenguaje de 0,5 mil millones de parametros, especializado en verificacion cientifica y generacion de JSON estructurado, desarrollado por ahrazzle y cuantizado a GGUF por mradermacher. Se construye sobre Qwen2.5-0.5B mediante un ajuste fino con LoRA (posteriormente fusionado) usando el dataset ahrazzle/Aletheia-Specialists-Dataset-mlabs. La ficha corresponde a la version cuantizada GGUF, pensada para ejecucion local en hardware modesto.

El modelo esta orientado a tareas de nicho: verificar afirmaciones de caracter cientifico y producir salidas JSON estructuradas de forma fiable. Su tamano reducido (0,5B) y su licencia Apache 2.0 lo hacen atractivo para despliegues en entornos con recursos limitados o para integrarse como componente especializado dentro de pipelines mas grandes.

La relevancia actual radica en la tendencia hacia modelos pequenos y especializados que pueden ejecutarse en CPU o GPUs de consumo, ofreciendo alternativas economicas a modelos grandes para tareas acotadas y bien definidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-0.5B) |
| Parametros totales | 0,5B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 (transformer decoder-only) de 0,5 mil millones de parametros. El autor original (ahrazzle) realizo un ajuste fino con LoRA sobre Qwen2.5-0.5B y fusiono los adaptadores en los pesos finales, segun indican las etiquetas "lora" y "merged". El entrenamiento utilizo el dataset ahrazzle/Aletheia-Specialists-Dataset-mlabs, aunque no se proporcionan detalles sobre el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La especializacion declarada se centra en dos areas: verificacion cientifica (scientific-verification) y generacion de JSON estructurado (structured-json). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. La version publicada por mradermacher es una cuantizacion estatica del modelo fusionado mediante herramientas de conversion a GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Verificacion cientifica de afirmaciones (principal especializacion declarada).
- Generacion de salida JSON estructurada (segunda especializacion declarada).
- Capacidad conversacional (etiqueta "conversational").
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Verificacion de afirmaciones cientificas en articulos o textos: el modelo puede revisar enunciados y emitir una valoracion estructurada, aprovechando su ajuste especifico en scientific-verification.
- Extraccion de datos estructurados en JSON: util para transformar texto no estructurado en objetos JSON validos en pipelines de procesamiento documental.
- Componente de validacion en pipelines de datos cientificos: integrado como paso intermedio que comprueba consistencia de afirmaciones antes de almacenarlas o publicarlas.
- Clasificacion y etiquetado de contenido cientifico: al emitir JSON estructurado, facilita la categorizacion automatica de documentos y resultados.
- Ejecucion local en entornos con recursos limitados: con cuantizaciones de 0,4-0,6 GB, puede desplegarse en CPU o GPUs de consumo para tareas de nicho sin depender de la nube.
- Prototipado rapido de asistentes especializados: sirve como base para experimentar con flujos de verificacion y salida estructurada antes de escalar a modelos mayores.
- Integracion en sistemas de control de calidad editorial: comprobacion automatica de afirmaciones factuales o cientificas en borradores antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB con cuantizaciones Q2_K a Q8_0; 1,1 GB con f16 (segun tamanos de fichero publicados).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien viable en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aletheia Scribe 0.5B (este) | 0,5B | no disponible | Apache 2.0 | GGUF | Especializado en verificacion cientifica y JSON |
| Qwen2.5-0.5B (base) | 0,5B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista sin especializacion |
| Qwen2.5-1.5B | 1,5B | no disponible | Apache 2.0 | safetensors, GGUF | Mayor capacidad general, mas recursos |

La comparativa se limita al modelo base y a su version superior de la misma familia, ya que no se dispone de datos de benchmarks ni de otros modelos especializados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen2.5-0.5B hereda los sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinacion: presente, como en todo modelo de 0,5B; la especializacion en verificacion no elimina el riesgo de afirmaciones incorrectas.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen2.5-0.5B.
- Caveats para produccion: el recuento de parametros no esta verificado; el modelo es muy pequeno (0,5B) y su rendimiento en tareas complejas sera limitado; no hay benchmarks publicados que respalden su calidad; las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/aletheia-scribe-0.5b-GGUF
- Modelo base (LoRA fusionado): https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Aletheia-Scribe-LoRA-mlabs
- Dataset: https://huggingface.co/datasets/ahrazzle/Aletheia-Specialists-Dataset-mlabs
- Modelo Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#aletheia-scribe-0.5b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
