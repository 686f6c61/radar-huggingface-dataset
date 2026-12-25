# amundson-labs/Eleos-Small-v1

## Resumen

Eleos-Small-v1 es un modelo de lenguaje pequeno (SLM) de tipo Mixture-of-Experts (MoE) desarrollado por Amundson Labs (Ryan Amundson) y publicado en Hugging Face el 24 de diciembre de 2026. El modelo combina una arquitectura de atencion Multi-Head Latent Attention (MLA) con una organizacion inspirada en la neuroanatomia: dos subcorrientes de atencion ("hemisferios" logico y generativo) conectadas por un "Corpus Callosum" con inhibicion interhemisferica, y un controlador de inferencia activa basado en el principio de energia libre (Free Energy Principle) denominado `MoralGovernor`. El autor lo presenta como un experimento de alineacion moral y especializacion cognitiva integradas en la arquitectura, en lugar de aplicadas como filtros posteriores.

El modelo declara 415M parametros totales y 260M activos (metadatos del Hub: 494.080.569 parametros en safetensors), con una ventana de contexto de referencia de 4.096 tokens y un KV cache comprimido de 15,0 KB/token en BF16. Entrena nativamente en PyTorch mediante una bifurcacion de TorchTitan (`ryanamundson1/torchtitan`). Su relevancia actual es limitada pero interesante como prueba de concepto: es un modelo muy pequeno, solo en ingles, con cero descargas registradas y un unico "like" en el momento de redactar esta ficha, por lo que debe considerarse un lanzamiento experimental de investigacion mas que un modelo listo para produccion.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, aunque el requisito de `trust_remote_code=True` implica ejecutar codigo personalizado del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Multi-Head Latent Attention (MLA), doble hemisferio de atencion, Corpus Callosum interhemisferico y MoE en capas 2-23 (capas 0-1 densas SwiGLU) |
| Parametros totales | 415,44M segun la model card; 494.080.569 segun metadatos de pesos del Hub |
| Parametros activos | 259,72M (~62,5% del total); ~0,52 GFLOPs/token |
| Longitud de contexto | 4.096 tokens (referencia usada para calcular el KV cache; no se declara contexto maximo entrenado) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB; requiere `custom_code` / `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Eleos-Small-v1 es un transformer decoder-only de 24 capas con tres innovaciones declaradas. La primera es la atencion MLA con compresion KV de rango bajo (`kv_lora_rank = 256` mas una clave RoPE desacoplada de 64 dimensiones, 320 flotantes por capa), que reduce el cache a 15,0 KB/token en BF16 (60 MB con contexto de 4.096 tokens), entre 6,4x y 7,5x menos que GPT-2 Medium, Pythia-410M o Qwen3-0.6B-Base. Los cabezales se reparten entre dos subcorrientes con un calendario de profundidad gradual: las capas iniciales asignan el 67% de cabezales al hemisferio "logico" y el 33% al "generativo", invirtiendo la proporcion en las capas profundas, con temperatura de logits aprendida por hemisferio y QK-RMSNorm con compuerta por cabezal. La segunda es el Corpus Callosum, que conecta 15 de las 24 capas con fibras de bajo rango (r=48 en las zonas anterior y posterior; r=96 en el cuerpo central, capas 7-14), con transferencia excitatoria asimetrica del hemisferio logico al generativo e inhibicion interhemisferica en sentido contrario, regulada por una compuerta dependiente del contexto. La tercera es el `MoralGovernor`, un controlador de inferencia activa de Friston que infiere una creencia gaussiana variacional sobre la divergencia entre hemisferios, selecciona la politica de enrutamiento mediante Energia Libre Esperada y minimiza una Energia Libre Variacional no negativa como objetivo auxiliar, con un `AdversarialDetector` como anulacion de seguridad. El Corpus Callosum y el `MoralGovernor` suman un 0,91% y un 2,88% de sobrecoste en parametros, respectivamente.

En las capas 2-23 el bloque FFN es un MoE de grano fino con un experto compartido siempre activo mas `top-2 de 8` expertos enrutados SwiGLU, con equilibrio de carga por sesgo dinamico sin perdida auxiliar. El entrenamiento emplea optimizacion hibrida Muon + AdamW, estabilizacion de logits con Z-loss y un cabezal de prediccion multi-token en dos pasos (Soft-MTP) que, segun el autor, no anade coste en inferencia. La model card no documenta el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion por muestreo (temperatura, top-p, penalizacion de repeticion).
- Cache KV latente comprimido de complejidad O(T) en la implementacion nativa de `transformers` (`use_cache=True`).
- Razonamiento de tipo deductivo y sintesis contextual, segun la separacion funcional declarada entre hemisferios.
- Especializacion MoE con 8 expertos enrutados mas uno compartido en 22 de las 24 capas.
- Cabezal auxiliar de prediccion multi-token (Soft-MTP) que el autor describe como de coste cero en inferencia.
- Modulacion interna asociada al controlador `MoralGovernor` y al detector adversarial integrado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking" con etiquetas think.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion arquitectonica: el modelo sirve como banco de pruebas reproducible para medir si la inhibicion interhemisferica y el `MoralGovernor` reducen comportamientos indeseados frente a una linea base de igual tamano, gracias a que los modulos estan aislados y cuantificados en sobrecoste de parametros (0,91% y 2,88%).
- Experimentos academicos de compresion de KV cache: con 15,0 KB/token en BF16 y un cache de 60 MB a 4.096 tokens, es adecuado para validar tecnicas de MLA y de atencion latente en GPUs de gama media antes de escalar a modelos mayores.
- Prototipado de MoE de grano fino: la configuracion de 1 experto compartido mas top-2 de 8 sobre 24 capas permite estudiar equilibrio de carga sin perdida auxiliar (sesgo dinamico) en un presupuesto de entrenamiento reducido.
- Generacion de texto en ingles en entornos con VRAM muy limitada: al activar solo 259,72M parametros y ~0,52 GFLOPs/token, cabe en GPUs consumer de 8-12 GB en BF16 y en equipos de CPU con cuantizacion (no documentada por el autor).
- Docencia y demostraciones de arquitecturas hibridas: el repositorio incluye diagrama de bloques, referencias bibliograficas de neuroanatomia y codigo de modelado autocontenido, lo que facilita usarlo como ejemplo didactico de MLA, MoE y atencion dual.
- Evaluacion de objetivos auxiliares no wireheading: el objetivo VFE no negativo con equilibrio de coste cero en tokens benignos se puede replicar y comparar con perdidas auxiliares clasicas en tareas de generacion corta.
- No se recomienda para atencion al cliente, generacion de codigo en produccion, agentes ni tareas multilingues: no hay evidencia publicada de esas capacidades y el modelo solo declara ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HellaSwag, GSM8K, HumanEval ni de evaluaciones de seguridad. Las unicas cifras tecnicas publicadas son de eficiencia: 415,44M parametros totales, 259,72M activos, ~0,52 GFLOPs/token, KV cache de 15,0 KB/token en BF16 (60 MB a 4.096 tokens) y una reduccion de cache de 6,4x a 7,5x frente a GPT-2 Medium, Pythia-410M y Qwen3-0.6B-Base.

## Requisitos de hardware

- VRAM estimada en BF16: los 494.080.569 parametros de safetensors equivalen a ~0,92 GB de pesos (1,0 GB de repo), mas el cache KV de 15,0 KB/token (60 MB a 4.096 tokens) y las activaciones; el total cabe comodamente en 3-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 8 GB, como RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, L4 o A10G. En A100 y H100 el modelo quedaria infrautilizado salvo para pruebas de batch grande.
- Cabe en GPU consumer: si, en practicamente toda la gama actual de 8 GB o mas; en BF16 el peso de los pesos ocupa menos de 1 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soportado de forma nativa con cache latente O(T)). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI; al requerir codigo personalizado y carecer de pesos GGUF publicados, el despliegue en esos motores exigiria trabajo adicional no disponible.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de tokens/s ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | KV cache | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Eleos-Small-v1 | 415M (494M en safetensors) | 259,72M | 4.096 | 15,0 KB/token (BF16) | Ingles | Apache 2.0 | Hugging Face, `trust_remote_code=True` |
| Pythia-410M | ~410M | Densos | 2.048 | Referencia de 6,4-7,5x en el texto del autor | Ingles | Apache 2.0 | Hugging Face, `transformers` nativo |
| GPT-2 Medium | ~355M | Densos | 1.024 | Referencia de 6,4-7,5x | Ingles | MIT | Hugging Face, `transformers` nativo |
| Qwen3-0.6B-Base | ~0,6B | Densos | No disponible en la informacion | Referencia de 6,4-7,5x | Multilingue | No disponible en la informacion | Hugging Face |

Los tres modelos de referencia aparecen citados por el autor unicamente como terminos de comparacion del tamano de KV cache. No hay datos publicados de rendimiento en tareas (MMLU, HumanEval, GSM8K) para Eleos-Small-v1, por lo que no es posible compararlo en calidad con ninguno de ellos. La ventaja declarada de Eleos es el cache latente mas pequeno y el sobrecoste de los modulos de alineacion, no la calidad de generacion.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y un solo "like": no hay validacion externa ni evidencia publica de su calidad de generacion.
- Ausencia total de benchmarks: no se puede afirmar que su rendimiento iguale o supere al de modelos densos de tamano similar.
- Solo declara ingles; cualquier uso en castellano u otros idiomas carece de garantia.
- Riesgo de alucinacion no cuantificado: no se publican tasas de factualidad ni resultados de evaluaciones de veracidad.
- Sesgos conocidos: no disponibles. El autor no documenta evaluacion de sesgos de genero, raza o ideologia.
- El controlador `MoralGovernor` y el `AdversarialDetector` no tienen evaluacion publicada de eficacia; sus afirmaciones de alineacion son propuestas tecnicas sin resultados reproducidos en la model card.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; debe auditarse antes de usarlo en produccion.
- Configuracion de ejecucion imprecisa: los metadatos del Hub (494.080.569 parametros, 1,0 GB) no coinciden con los 415,44M declarados en la model card; conviene verificar el estado real de los pesos.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ) ni integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion ni soporte del autor, no es recomendable para cargas de produccion en estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amundson-labs/Eleos-Small-v1
- Organizacion Amundson Labs en Hugging Face: https://huggingface.co/amundson-labs
- Repositorio de entrenamiento (fork de TorchTitan): https://github.com/ryanamundson1/torchtitan
- Referencias de arquitectura y guia de literatura: https://github.com/ryanamundson1/torchtitan/blob/main/docs/eleos_paper_references.md
- Diagrama de arquitectura: `./eleos_architecture.svg` en la raiz del repositorio de Hugging Face
