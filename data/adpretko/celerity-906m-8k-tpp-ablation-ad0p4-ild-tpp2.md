# adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp2

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras en sus sistemas CSX y convertido posteriormente al formato de Hugging Face. Se trata de una ablación concreta dentro de un barrido experimental más amplio: la variante `ad0.4_ild_tpp2`, que explora el efecto de un schedule de dropout de atención dependiente de la capa (endpoint 0,4 con escalado lineal) sobre un modelo de aproximadamente 906 millones de parámetros entrenado con 2 tokens por parámetro nominales.

El modelo parte del checkpoint `checkpoint_6915.mdl` tras 6915 pasos de entrenamiento, lo que equivale a 1.812.725.760 tokens procesados sobre un pool de CommonPile de 103.000 millones de tokens con barajado global. La ventana de contexto máxima es de 8192 tokens y emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE.

Su relevancia es fundamentalmente de investigación: al ser una ablación aislada con 0 descargas y sin model card orientada a uso general, su interés reside en estudiar cómo afecta el dropout de atención por capas al entrenamiento de modelos pequeños con presupuesto de tokens reducido (2 TPP), no en su despliegue en producción. El repositorio ocupa 1,8 GB y requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity, Cerebras) con embeddings posicionales ALiBi |
| Parametros totales | ~906 M (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,8 GB, `custom_code`, carga con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Celerity, entrenado en 4 sistemas CSX de Cerebras con el runtime `cbcore 2.6.0`. Emplea ALiBi como esquema de posición, lo que permite extrapolación relativa de contexto sin parámetros posicionales aprendidos. La innovación central de esta ablación es el schedule de attention dropout: el valor 0,4 no es una probabilidad uniforme, sino el endpoint de un schedule lineal dependiente de la capa (`ad0.4` con `ild`, *layer-dependent*). El dropout se desactiva en evaluación con `model.eval()`.

El entrenamiento cubrió 6915 pasos con batch global de 32, learning rate pico de 0,15, weight decay de 0,001747 y `tau_ema` de 0,5518, sobre un total de 1.812.725.760 tokens (2 tokens por parámetro nominal). El dataset es CommonPile, aumentado con un pool TPP de 103.000 millones de tokens barajado globalmente, con posible repetición limitada para Pressbooks. No se aplicaron residual dropout, stochastic depth ni LayerDrop (todos a 0,0). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma del dataset CommonPile; no se confirman otros idiomas).
- Modelado de lenguaje base: no se documenta ajuste por instrucciones ni preferencias.
- Razonamiento de contexto medio gracias a ventana de 8192 tokens con ALiBi.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Investigación sobre schedules de dropout de atención: el checkpoint permite reproducir y comparar la ablación `ad0.4_ild_tpp2` frente a otras variantes del barrido, midiendo perplejidad y curvas de entrenamiento en un entorno controlado.
- Estudios de escalado con presupuesto de tokens: con 2 TPP y 906 M de parámetros, sirve como punto de referencia para analizar la relación entre tokens por parámetro y calidad en modelos pequeños.
- Evaluación de ALiBi en contextos de 8K: útil para experimentos que midan degradación de perplejidad a distintas distancias dentro de la ventana de 8192 tokens.
- Baseline para fine-tuning académico: al ser un modelo compacto (~906 M), puede ajustarse en una sola GPU de 24 GB con precisión reducida para tareas downstream de investigación.
- Reproducción de entrenamiento Cerebras: el detalle de hiperparámetros (lr, weight decay, tau_ema, batch) permite replicar el experimento en infraestructura CSX.
- Análisis de composición de dataset: permite estudiar el efecto de CommonPile aumentado con TPP sobre el comportamiento del modelo en dominios específicos como Pressbooks.
- No se recomienda su uso en producción orientada a usuario final dada la ausencia de licencia, idiomas declarados y ajuste por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~1,8 GB de pesos más overhead de activaciones y KV cache; en la práctica, 4-6 GB para contexto largo (8K).
- VRAM estimada en cuantización 8-bit: ~1 GB de pesos; en 4-bit: ~0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; A100/H100 no son necesarias para inferencia.
- Cabe holgadamente en GPU consumer, incluso en tarjetas de 8 GB con contexto completo.
- Opciones de despliegue: carga nativa con `transformers` y `trust_remote_code=True`; la conversión a GGUF para llama.cpp u Ollama no está documentada y requeriría trabajo adicional por el `custom_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (esta ablacion) | ~906 M | 8192 | no disponible | Hugging Face, 0 descargas | Checkpoint de investigacion, `custom_code` |
| Cerebras-GPT 1.3B | 1,3 B | 2048 | Apache 2.0 (segun publicacion original) | Hugging Face | Modelo base de Cerebras, contexto menor |
| Pythia 1B | 1,0 B | 2048 | Apache 2.0 | Hugging Face | Suite de ablaciones reproducibles de EleutherAI |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Entrenado con 3 TPP, orientado a uso general |

La comparación es aproximada: no se dispone de benchmarks del checkpoint Celerity para contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste por instrucciones: no está alineado para uso conversacional ni sigue instrucciones de forma fiable.
- Licencia no disponible: no puede asumirse uso comercial; debe contactarse con el autor antes de cualquier despliegue.
- Idiomas no declarados: el entrenamiento sobre CommonPile sugiere predominio del inglés, con cobertura incierta de otros idiomas.
- Riesgo de alucinación inherente a un modelo base de 906 M entrenado con solo 2 TPP; la calidad factual será limitada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de cargar en entornos sensibles.
- El attention dropout de 0,4 es un endpoint de schedule, no un valor uniforme; no interpretarlo erróneamente al reproducir el experimento.
- Posible repetición limitada de datos de Pressbooks en el pool TPP, lo que puede sesgar hacia ese corpus.
- Sin benchmarks publicados: no hay evidencia empírica de rendimiento frente a alternativas.
- Fecha de creación futura en los metadatos (2026-12-07), lo que sugiere un repositorio de pruebas o un error de registro; verificar procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp2
- Repositorio de código del runtime Cerebras `cbcore`: no disponible en la informacion proporcionada
- Paper o blog de la familia Celerity: no disponible en la informacion proporcionada
- Commit del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4` (sin URL asociada en la informacion proporcionada)
