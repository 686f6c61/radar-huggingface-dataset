# aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L24-pretrain

## Resumen

mhc-muon-lr2e-3-llama-400M-L24-pretrain es un checkpoint de investigación publicado por el usuario aspect-ratio-scaling en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros con 24 capas, entrenado desde cero (pretrain) con el framework OLMo-core. El nombre indica que forma parte de un barrido experimental sobre "aspect ratio scaling" y que emplea el optimizador Muon con una tasa de aprendizaje de 2e-3.

El repositorio no contiene un export listo para `from_pretrained()`, sino los ficheros de checkpoint distribuido en formato nativo de OLMo-core, preservando la estructura original del directorio de entrenamiento. Esto lo convierte en material pensado para reproducibilidad e investigación, no para uso directo en producción. El checkpoint corresponde al paso 7600 y ocupa 2,32 GiB.

Por su naturaleza (raw checkpoint, sin model card descriptiva, sin licencia declarada y sin métricas publicadas), debe tratarse como un artefacto de experimentación interna. Es relevante para quienes estudian dinámicas de entrenamiento, optimizadores alternativos a AdamW (Muon) o el efecto de la relación de aspecto en arquitecturas tipo Llama de tamaño pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (inferido del nombre: L24, 400M) |
| Parametros totales | aproximadamente 400M (segun nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de OLMo-core (no safetensors estandar, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 24 capas y aproximadamente 400 millones de parámetros, según se deduce del identificador `llama-400M-L24`. El entrenamiento se realizó con OLMo-core, la librería de entrenamiento del proyecto OLMo de AI2, y emplea el optimizador Muon (una alternativa a AdamW basada en ortogonalización de actualizaciones) con tasa de aprendizaje 2e-3. El prefijo `mhc` sugiere alguna variante experimental de la arquitectura o del esquema de entrenamiento, aunque su significado exacto no está documentado en la información disponible.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o instrucción. El checkpoint subido corresponde únicamente a la fase de pretrain en el paso 7600. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Muon y del contexto de "aspect ratio scaling" que da nombre al autor.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje causal (capacidad base esperada por arquitectura, no verificada).
- Razonamiento y conocimiento general: limitados previsiblemente por el tamaño (400M) y por tratarse solo de pretrain, sin ajuste por instrucciones.
- Código y matemáticas: capacidad no documentada; en modelos de este tamaño y sin fine-tuning específico, el rendimiento suele ser bajo.
- Tool calling / function calling: no soportado de forma nativa (no hay post-entrenamiento documentado).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingüismo: no documentado; el vocabulario del tokenizer incluido en el repo podría inspeccionarse, pero no se declara cobertura de idiomas.
- Capacidades especiales (modo thinking, visión, audio): ninguna documentada.

## Casos de uso

- Investigación sobre optimizadores: el checkpoint permite reproducir y analizar el efecto de Muon con lr=2e-3 frente a AdamW en un transformer de 400M, cargándolo con `load_model_and_optim_state()` de OLMo-core.
- Estudios de aspect ratio scaling: sirve como punto de comparación dentro del barrido experimental del autor para medir cómo la relación de aspecto (profundidad vs anchura) afecta a la pérdida y a las curvas de entrenamiento.
- Reproducibilidad de experimentos: al preservar el layout original del directorio de entrenamiento, facilita replicar exactamente el estado del paso 7600 en un pipeline de OLMo-core.
- Fine-tuning posterior como base pequeña: puede emplearse como inicialización para tareas downstream de bajo coste computacional, dado su tamaño reducido (2,32 GiB en disco).
- Conversión y estudio de formatos: útil para probar herramientas de conversión de checkpoints distribuidos de OLMo-core a safetensors o GGUF y validar pipelines de exportación.
- Docencia y experimentación académica: su tamaño permite entrenar y evaluar en hardware modesto, sirviendo como banco de pruebas para metodologías de pretrain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16 (400M parámetros) y en torno a 0,8 GB en int8; en fp32, unos 3,2 GB. Estimaciones teóricas, no verificadas con este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o fine-tuning, se recomienda RTX 4090, A100 o H100 según el tamaño de lote.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (GTX 1660 6 GB en adelante).
- Opciones de despliegue: al ser un raw checkpoint de OLMo-core, requiere cargarlo con las utilidades de OLMo-core (`load_model_and_optim_state()`); no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin una conversión previa a safetensors o GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mhc-muon-lr2e-3-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | raw checkpoint OLMo-core |
| OLMo 1B (AI2) | 1B | 2048 | Apache 2.0 | safetensors, HF `from_pretrained()` |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF, múltiples runtimes |
| Pythia 410M (EleutherAI) | 410M | 2048 | Apache 2.0 | safetensors, HF `from_pretrained()` |

La comparación directa es limitada: los tres alternativos son modelos publicados con licencia permisiva, formato estándar y documentación de entrenamiento, mientras que este checkpoint es un artefacto de investigación sin export estándar ni licencia declarada. En tamaño, el comparable más cercano es Pythia 410M.

## Limitaciones y advertencias

- No es un modelo utilizable directamente: requiere OLMo-core y código propio para cargar los pesos; no funciona con `from_pretrained()` de Transformers.
- Licencia no declarada: no hay garantía de uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- Solo pretrain: no ha pasado por instrucción, RLHF ni DPO, por lo que no sigue instrucciones y su calidad conversacional será baja.
- Sesgos y alucinaciones: al no documentarse el dataset de entrenamiento, no pueden evaluarse sesgos; el riesgo de alucinación es alto en modelos de este tamaño sin alineamiento.
- Contexto e idiomas desconocidos: no se especifica la ventana de contexto ni la cobertura lingüística, lo que impide garantizar comportamiento en castellano u otros idiomas.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento que respalde su uso en producción.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad; tratar como experimental.
- El directorio `wandb/` no está incluido, por lo que las curvas de entrenamiento no están disponibles en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L24-pretrain
- Repositorio OLMo-core (framework de carga y entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo (AI2): https://allenai.org/olmo
