# AKIE-LAB/akie-350m

## Resumen

AKIE 350M es un modelo de lenguaje de 350 millones de parámetros entrenado desde cero por AKIE-LAB (la iniciativa de investigación de Fluqxo, Brasil), con arquitectura, tokenizer y embeddings propios. Se trata de un experimento de preentrenamiento en portugués de Brasil sobre un corpus de aproximadamente 6.000 millones de tokens, organizado en cuatro ejes temáticos: código, razonamiento, instrucciones y diálogo, más conocimiento factual. El modelo emplea una arquitectura de tipo Llama con 26 capas, dimensión oculta de 1024, 16 cabezas de atención y embeddings compartidas entre entrada y salida.

Los pesos publicados corresponden al checkpoint base puro de preentrenamiento (`step_63989`), tras una época completa y 63.989 pasos, con una pérdida de validación final de 1,6064 en un conjunto held-out fijo. No ha recibido ajuste supervisado (SFT), por lo que completa texto pero no sigue instrucciones de forma fiable ni mantiene comportamiento de diálogo. El autor lo describe explícitamente como un artefacto de investigación histórico, no recomendado para producción, bajo licencia CC BY-NC 4.0, lo que restringe su uso a fines no comerciales.

Su relevancia radica en ser un ejemplo de entrenamiento desde cero con recursos limitados y vocabulario propio en portugués de Brasil, en contraste con modelos derivados de bases angloparlantes. El contexto máximo es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RMSNorm, SwiGLU, RoPE), 26 capas, hidden=1024, 16 cabezas, embeddings compartidas |
| Parametros totales | 366.795.776 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues de Brasil (`pt`) |
| Licencia | CC BY-NC 4.0 (Creative Commons Atribucion-NoComercial 4.0 Internacional) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con normalizacion RMSNorm, activacion SwiGLU, codificacion posicional rotatoria (RoPE) y embeddings compartidas entre la capa de entrada y la proyeccion de salida. El modelo tiene 26 capas, 16 cabezas de atencion y una dimension oculta de 1024, lo que da un total de 366.795.776 parametros segun los metadatos del Hub.

El preentrenamiento se realizo sobre un corpus de aproximadamente 6.000 millones de tokens, 100 % en portugues de Brasil mas codigo, estructurado en cuatro ejes: codigo, razonamiento, instrucciones, y dialogo con conocimiento factual. Se completo 1 epoca en 63.989 pasos, con una perdida de validacion final de 1,6064 medida sobre un conjunto held-out fijo no visto en entrenamiento. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, y el checkpoint no ha pasado por SFT. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades

- Generacion y continuacion de texto en portugues de Brasil.
- Modelado basado en corpus con presencia de codigo y conocimiento factual.
- El tokenizer y los embeddings propios implican un vocabulario disenado para portugues de Brasil.
- Capacidad multilingue: limitada al portugues de Brasil segun la model card; no se declara soporte de otros idiomas.
- Tool calling o function calling: no disponible en este checkpoint. La model card menciona que el uso de resultados de herramientas es un objetivo alcanzable con SFT futuro, pero no forma parte de las capacidades actuales.
- Agentes y razonamiento multi-paso: no disponible de forma fiable; el autor senala que el razonamiento previo mediante etiquetas think es un objetivo del proyecto, no una capacidad entregada por este checkpoint.
- Seguimiento de instrucciones y modo conversacional: no fiable, segun la model card, al tratarse de un checkpoint base sin SFT.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion academica en modelos de lenguaje en portugues de Brasil: el modelo sirve como linea base de preentrenamiento desde cero con vocabulario propio, util para estudiar curvas de preentrenamiento y comparar con modelos derivados de bases angloparlantes.
- Estudios de tokenizacion: al disponer de tokenizer y embeddings propios, permite analizar eficiencia de tokenizacion y cobertura lexica frente a tokenizers multilingues genericos.
- Punto de partida para fine-tuning supervisado: el checkpoint base puede servir como inicializacion para experimentos de SFT en tareas concretas de portugues de Brasil, tal y como anticipa el autor en la hoja de ruta del proyecto.
- Pruebas de continuacion de texto y perplejidad: util para evaluar la calidad estadistica de un corpus en portugues mediante perplexity y tareas de completado, sin esperar comportamiento de asistente.
- Docencia y formacion en preentrenamiento: por su tamano compacto (366 millones de parametros) y su documentacion de pasos y perdida, es adecuado como ejemplo didactico de entrenamiento desde cero.
- Experimentos de adaptacion de dominio: mediante fine-tuning sobre corpus sectoriales en portugues (juridico, tecnico, etc.) para estudiar la transferencia desde un modelo base pequeno con contexto de 4096 tokens.
- Evaluacion comparativa de corpus: hitos intermedios como la perdida de validacion de 1,6064 permiten usar el modelo como referencia para validar pipelines de preprocesado y mezcla de datos en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de preentrenamiento: 1,6064 sobre un conjunto held-out fijo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (366 millones de parametros), alrededor de 0,4 GB en int8 y unos 0,2 GB en int4, sin contar memoria adicional para cache KV. La informacion de cuantizaciones concretas no esta disponible.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con al menos 2 GB de VRAM resulta suficiente en fp16.
- Cabe en GPU de consumo: si, en tarjetas basicas como GTX 1060 6 GB, RTX 3060 o superiores; incluso en iGPU modernas con suficiente memoria unificada.
- Opciones de despliegue: la model card no indica frameworks concretos. Los pesos estan en safetensors y el pipeline declarado es text-generation; la carga mediante bibliotecas compatibles con Llama (como transformers o llama.cpp tras conversion a GGUF) es el enfoque habitual, aunque no esta documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card no proporciona comparativas con otros modelos, y no se dispone de datos de benchmarks para situar a AKIE 350M frente a alternativas. A modo de referencia por tamano y ambito linguistico, se listan modelos comparables en la categoria de 300-500 millones de parametros, sin datos de rendimiento comparativo disponibles:

| Modelo | Parametros | Contexto | Idioma | Licencia | Benchmark comparado |
|---|---|---|---|---|---|
| AKIE 350M | 366.795.776 | 4096 | Portugues de Brasil | CC BY-NC 4.0 | No disponible |
| Modelos Llama de ~350-400M | No disponible | No disponible | Multilingue | No disponible | No disponible |
| Otros modelos pequenos en portugues | No disponible | No disponible | Portugues | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Checkpoint base sin SFT: no sigue instrucciones de forma fiable, no tiene comportamiento de dialogo ni de asistente, y no debe usarse como chatbot.
- Modelo experimental: el autor lo declara artefacto de investigacion publicado como registro historico y explicitamente no recomendado para produccion.
- Sin evaluacion de seguridad: no ha pasado por evaluacion de seguridad ni por ajuste de instruccion.
- Riesgo de alucinacion: al ser un modelo de continuacion de texto sin alineacion ni capacidades de verificacion, puede generar contenido factualmente incorrecto con apariencia plausible.
- Usos no disponibles en este checkpoint: tool calling, razonamiento multi-paso con etiquetas think, cambio de idioma y uso de resultados de herramientas son objetivos del proyecto, no capacidades efectivas de este checkpoint.
- Limitacion idiomatica: entrenado solo en portugues de Brasil mas codigo; el rendimiento en otros idiomas o en portugues europeo no esta garantizado ni documentado.
- Ventana de contexto limitada a 4096 tokens.
- Restriccion de licencia: CC BY-NC 4.0 prohibe el uso comercial de los pesos; cualquier aplicacion comercial requeriria una licencia distinta del autor.
- Sesgos: no se documentan en la model card; al entrenarse sobre un corpus propio de ~6.000 millones de tokens, los sesgos del corpus se transfieren al modelo sin mitigacion declarada.

## Enlaces

- Hugging Face: https://huggingface.co/AKIE-LAB/akie-350m
- Pagina de investigacion de AKIE en Fluqxo: https://fluqxo.com.br/research#akie
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.pt_BR
