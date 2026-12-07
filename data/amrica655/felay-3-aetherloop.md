# Amrica655/FELAY-3-AETHERLOOP

## Resumen

FELAY-3-AETHERLOOP (publicado en el repositorio como AetherLoop-PoC-14M) es un modelo de lenguaje de 14.025.024 parametros fisicos entrenado desde cero por el usuario Amrica655. Se trata de una prueba de concepto que implementa una arquitectura propia denominada AetherLoop, que combina atencion multi-cabeza latente (MLA) recurrente, un mezclador de expertos (MoE) con expertos compartidos y enrutados de grano fino, y atencion de ventana deslizante hibrida en proporcion 3:1 frente a atencion global. El modelo se distribuye en formato safetensors bajo la libreria PyTorch.

El interes del modelo no reside en su rendimiento, sino en su caracter experimental: es un banco de pruebas a pequena escala de tecnicas de arquitectura modernas (MLA, MoE con sesgo dinamico sin perdida auxiliar, capas recurrentes con bucle) aplicadas de forma conjunta sobre un entrenamiento desde cero. Con 5 capas fisicas que se ejecutan en 3 bucles para dar 11 capas efectivas, el modelo explora el paradigma de los transformers recurrentes o "looped" con un coste de parametros reducido.

La relevancia es limitada para produccion: el repositorio no declara licencia, idiomas, pipeline ni datos de benchmarks, y no registra descargas ni interacciones. Debe considerarse una pieza de investigacion reproducible mas que un modelo listo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped) con MLA, MoE de grano fino y atencion hibrida 3:1 SWA/global |
| Parametros totales | 14.025.024 |
| Parametros activos | Top-2 de 8 expertos enrutados mas 1 experto compartido (por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura AetherLoop combina varios componentes. La atencion es Multi-Head Latent Attention (MLA) con dimension de compresion latente d_c=64 y dimension de RoPE d_rope=16, lo que reduce el coste de cache KV respecto a la atencion multi-cabeza clasica. La atencion es hibrida en proporcion 3:1: tres capas usan ventana deslizante (SWA) con W=128 y una capa usa atencion global. El bloque feed-forward es un MoE de grano fino con 1 experto compartido y 8 expertos enrutados, con enrutamiento Top-2 y un sesgo dinamico sin perdida auxiliar (aux-loss-free dynamic bias), una tecnica para equilibrar la carga entre expertos sin penalizacion en la funcion de perdida.

El modelo tiene 5 capas fisicas que se ejecutan en 3 bucles, dando 11 capas efectivas (num_loops=3), lo que lo convierte en un transformer recurrente con pesos compartidos entre iteraciones. Se entreno desde cero; la model card reporta una perdida final de entrenamiento de 2.7041 y una perdida de validacion de 2.5945. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (14M parametros) y por la ausencia de datos de evaluacion.
- Razonamiento y conocimiento factual muy restringidos por la escala y por la falta de informacion sobre el corpus de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no se declaran idiomas).
- No se documenta modo thinking, vision ni audio.
- El interes tecnico esta en la arquitectura (MLA, MoE, capas recurrentes), no en las capacidades de uso final.

## Casos de uso

- Investigacion en arquitecturas recurrentes: sirve como referencia reproducible para estudiar como afectan los bucles de capas (5 fisicas, 11 efectivas) al coste y a la calidad en modelos pequenos.
- Estudio de MLA en modelos pequenos: permite medir el ahorro de cache KV con d_c=64 y d_rope=16 en un entorno controlado de 14M parametros.
- Experimentacion con MoE de grano fino: util para evaluar el enrutamiento Top-2 con 8 expertos y sesgo dinamico sin perdida auxiliar en tareas de juguete.
- Pruebas de atencion hibrida SWA/global: banco de pruebas para comparar la ventana deslizante W=128 frente a atencion global en proporcion 3:1.
- Educacion y divulgacion: ejemplo didactico de como se compone un transformer moderno desde cero con pesos en safetensors y codigo PyTorch.
- Fine-tuning experimental: punto de partida para adaptar un modelo diminuto a tareas concretas de laboratorio, siempre que se resuelva la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de entrenamiento (2.7041) y de validacion (2.5945), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (14M parametros, aproximadamente 56 MB en fp32 y 28 MB en fp16), sin contar cache KV ni overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU es suficiente; tambien A100/H100 sin aprovechamiento relevante.
- Cabe en cualquier GPU consumer y en la mayoria de entornos integrados.
- Opciones de despliegue: PyTorch nativo (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada y requeriria conversion de formato y soporte de la arquitectura AetherLoop, que no es estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers recurrentes con MLA y MoE a escala de 14M parametros) con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Idiomas no declarados: se desconoce el soporte linguistico real.
- Riesgo alto de alucinacion y de texto incoherente por la escala (14M parametros) y por la perdida de validacion reportada (2.5945), que no se traduce en calidad de generacion util.
- Sin benchmarks: no hay evidencia publica de rendimiento en tareas estandar.
- Sin datos sobre el corpus de entrenamiento: no se puede evaluar sesgo, contaminacion ni cobertura.
- Arquitectura no estandar (AetherLoop): probable falta de soporte en runtimes de inferencia populares, lo que complica el despliegue en produccion.
- Repositorio sin descargas ni interacciones: no hay validacion de la comunidad ni mantenimiento conocido.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amrica655/FELAY-3-AETHERLOOP
