# iq1xxs/potatoMoE-100M

## Resumen

potatoMoE-100M es un modelo de lenguaje experimental de tipo "tiny LM" desarrollado por el usuario iq1xxs y publicado en Hugging Face bajo licencia Apache 2.0. Combina una arquitectura de espacio de estados (SSM) basada en Mamba-1 con enrutamiento Mixture of Experts (MoE) de 8 expertos locales y activación Top-3 por token, con un tamaño de capa oculta de 512 y un vocabulario BPE de 50.260 tokens. El checkpoint ocupa aproximadamente 231 MB en `float16` y está orientado a dispositivos edge y sistemas embebidos de bajos recursos.

El modelo se encuentra en una fase muy temprana de entrenamiento: según la model card, ha completado únicamente una fase de calibración inicial sobre el conjunto de datos conversacional `no_robots`, alcanzando una pérdida de entropía cruzada de ~5,5. No se trata de un modelo listo para producción, sino de un prototipo arquitectónico para experimentar con la combinación Mamba + MoE en entornos con restricciones computacionales. Su relevancia actual es principalmente de investigación: demuestra que es posible instanciar un MoE sobre SSM con un presupuesto de memoria muy reducido, aunque su calidad lingüística y de razonamiento es todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State Space Model (Mamba-1 / Selective Scan) con enrutamiento Mixture of Experts (MoE) Top-3 sobre 8 expertos locales |
| Parametros totales | no disponible (tamano de pesos ~231 MB en float16; el nombre del repositorio sugiere ~100M, no confirmado en la model card) |
| Parametros activos | 3 de 8 expertos activos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible (la arquitectura SSM ofrece complejidad lineal en contexto, pero no se especifica ventana maxima) |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint en float16) |
| Idiomas soportados | Ingles (etiqueta `language: en`; vocabulario BPE optimizado para ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state_dict (`.pt`) en float16; no se distribuye GGUF ni safetensors |
| Tamano de capa oculta (d_model) | 512 |
| Vocabulario | 50.260 tokens (BPE en ingles con tokens de control `<|system|>`, `<|user|>`, `<|assistant|>`) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que sustituye la atencion cuadratica de un transformer por capas de espacio de estados Mamba-1 con Selective Scan, lo que proporciona complejidad lineal respecto a la longitud de contexto. Sobre esas capas SSM se aplica un bloque MoE con 8 expertos locales y una estrategia de enrutamiento Top-3 por token (estrictamente 3 expertos activos de 8), acompanada de una funcion de perdida auxiliar de balanceo de carga. La implementacion reside en el archivo `moe_mamba_tiny.py`, que define la clase `MambaTop3MoELayer` y el contenedor `UnifiedMambaMoE` con embedding de 50.260 x 512, bloque Mamba-MoE y cabeza LM sin sesgo.

El entrenamiento se limita, segun la model card, a una fase de calibracion inicial sobre el dataset conversacional `no_robots`, con una perdida de entropia cruzada de ~5,5. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del propio SSM. El estado del checkpoint debe considerarse experimental y no convergido.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante pipeline `text-generation`.
- Soporte de formato conversacional basico mediante tokens de control `<|system|>`, `<|user|>` y `<|assistant|>`.
- Procesamiento de secuencias con complejidad lineal gracias a la arquitectura SSM, adecuado para contextos largos en teoria (longitud maxima no especificada).
- Enrutamiento MoE Top-3 con balanceo de carga, pensado para reducir computo por token en inferencia.
- Capacidad de razonamiento, codigo, matematicas, vision, audio, tool calling y agentes: no disponible o no documentada; el estado de calibracion (loss ~5,5) sugiere que estas capacidades no estan desarrolladas.
- Multilingue: solo ingles segun la model card.

## Casos de uso

- Prototipado de arquitecturas SSM+MoE en investigacion: el modelo sirve como banco de pruebas para validar el diseno de enrutamiento Top-3 y la perdida de balanceo de carga antes de escalar a modelos mayores; su codigo (`moe_mamba_tiny.py`) es reutilizable como referencia.
- Inferencia en dispositivos edge y microcontroladores con presupuesto de memoria reducido: con ~231 MB en float16 y capas SSM de complejidad lineal, puede ejecutarse en placas como Raspberry Pi o sistemas embebidos para experimentos de generacion de texto muy basica.
- Docencia y aprendizaje sobre MoE y SSM: el repositorio incluye implementacion completa, tokenizer y script de inferencia, lo que facilita estudiar como se combinan ambos paradigmas en un modelo pequeno.
- Pruebas de integracion de pipelines de Hugging Face con checkpoints personalizados: permite validar flujos de carga de state_dict `.pt`, aliasado de modulos y tokenizer BPE en entornos de desarrollo.
- Experimentos de cuantizacion y compresion: al ser un modelo pequeno, es util para medir el impacto de tecnicas de cuantizacion sobre arquitecturas SSM-MoE antes de aplicarlas a modelos mayores.
- Generacion de texto conversacional de baja latencia en demos locales: aunque la calidad es limitada, el modelo puede emplearse para mostrar el funcionamiento de un chatbot minimo con tokens de rol en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entropia cruzada de ~5,5 tras la fase de calibracion inicial sobre `no_robots`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB en float16 (pesos ~231 MB mas activaciones y overhead de PyTorch); menos de 0,5 GB si se cuantiza a int8/int4, aunque no se distribuyen pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: inferencia nativa en PyTorch con `transformers` (`PreTrainedTokenizerFast`) y el codigo `moe_mamba_tiny.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~100M con SSM y MoE Top-3, se espera baja latencia en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| potatoMoE-100M | ~100M (no confirmado) | no disponible | Mamba-1 + MoE Top-3 | Apache 2.0 | Prototipo calibrado, loss ~5,5 |
| Mamba-130M (state-spaces) | 130M | no disponible | Mamba-1 puro | Apache 2.0 | Modelo base entrenado con corpus amplio |
| TinyLlama-1.1B | 1,1B | 2048 | Transformer | Apache 2.0 | Instruido y listo para uso general |
| SmolLM-135M | 135M | 2048 | Transformer | Apache 2.0 | Entrenado en corpus web masivo |

La comparativa es orientativa: no se dispone de datos de benchmarks de potatoMoE-100M para contrastar rendimiento real frente a estos modelos. La diferencia clave es que potatoMoE-100M es un prototipo arquitectonico sin entrenamiento completo, mientras que las alternativas citadas son modelos entrenados y evaluados.

## Limitaciones y advertencias

- Estado de entrenamiento muy temprano: loss ~5,5 tras solo una fase de calibracion, lo que implica generaciones de baja calidad y probablemente incoherentes.
- Riesgo elevado de alucinacion y de texto sin sentido; no apto para uso en produccion.
- Solo ingles; no hay soporte multilingue documentado.
- Longitud de contexto no especificada; aunque el SSM permite complejidad lineal, no se garantiza coherencia en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo desaconseja cualquier despliegue real.
- Nombres de archivo inconsistentes en el repositorio (`moe-microgpt-100m.pt` frente a `potatomoe-100m-english.pt`, y `moe_mamba_tiny.py` frente a `modeling_potatomoe.py`), lo que exige renombrado manual y aliasado de modulos para ejecutar la inferencia.
- Sin pesos en formatos estandar de despliegue (GGUF, safetensors); la integracion con ecosistemas de inferencia optimizada no esta soportada.
- Sin datos publicados de sesgos, evaluaciones de seguridad ni benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/iq1xxs/potatoMoE-100M
- Repositorio referenciado en la model card: no disponible (la model card menciona "the referenced repository" sin enlace explicito)
- Paper de Mamba-1 (referencia arquitectonica): no disponible en la informacion proporcionada
