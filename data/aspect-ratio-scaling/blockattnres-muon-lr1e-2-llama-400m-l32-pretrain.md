# aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L32-pretrain

## Resumen

Blockattnres-muon-lr1e-2-llama-400M-L32-pretrain es un checkpoint de preentrenamiento publicado por el usuario aspect-ratio-scaling dentro de un experimento denominado "depthbench". Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parametros y 32 capas, entrenado con el framework OLMo-core y el optimizador Muon con una tasa de aprendizaje de 1e-2. El nombre sugiere una variante de atencion por bloques ("block attention residual") aplicada sobre una arquitectura tipo Llama.

El repositorio no contiene un export listo para `from_pretrained()`, sino los ficheros crudos del checkpoint distribuido generado durante el entrenamiento (hasta el paso 7600), junto con el tokenizador. Esto lo convierte en material de reproducibilidad e investigacion mas que en un modelo listo para produccion.

Su relevancia es acotada: sirve para estudiar el efecto de variantes arquitectonicas y de optimizadores (Muon) en modelos pequenos de la familia Llama, pero carece de model card descriptiva, licencia declarada y datos de evaluacion publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con atencion por bloques (block attention residual), segun el nombre del checkpoint |
| Parametros totales | aproximadamente 400M (segun el nombre del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido de OLMo-core (raw-checkpoint), no safetensors ni GGUF estandar |
| Pasos de entrenamiento incluidos | step7600 |
| Tamano del repositorio | 1,8 GB (1,68 GiB declarados) |
| Numero de ficheros | 110 |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo causal de 32 capas y unos 400 millones de parametros construido sobre OLMo-core. El nombre indica una arquitectura derivada de Llama con una modificacion de atencion por bloques ("blockattnres"), cuyo detalle exacto no se documenta en la model card. El entrenamiento empleo el optimizador Muon con tasa de aprendizaje 1e-2, un ajuste poco habitual frente a AdamW que sugiere un experimento comparativo dentro del benchmark de profundidad ("depthbench") del autor.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El repositorio conserva el layout original del checkpoint distribuido (110 ficheros, incluyendo directorio `tokenizer/`) y excluye por defecto los registros de `wandb/`.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje causal.
- Razonamiento basico y continuacion de texto, limitado por su tamano de 400M parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (idiomas no declarados).
- No se declaran modos especiales (thinking, vision, audio).
- Al ser un checkpoint de preentrenamiento crudo, no incluye alineacion conversacional ni plantilla de chat.

## Casos de uso

- Investigacion sobre optimizadores: permite reproducir y analizar el efecto de Muon con lr 1e-2 frente a AdamW en un modelo de 400M, cargando el checkpoint con `load_model_and_optim_state()` de OLMo-core.
- Estudio de variantes de atencion: sirve para comparar la atencion por bloques ("blockattnres") frente a atencion estandar en tareas de modelado de lenguaje, midiendo perplejidad sobre corpus de validacion propios.
- Base para fine-tuning experimental: al ser un checkpoint de preentrenamiento, puede servir como punto de partida para ajuste supervisado en dominios concretos, siempre que se convierta a un formato manejable.
- Reproducibilidad de experimentos: el layout original y el paso 7600 permiten replicar resultados del benchmark "depthbench" del autor.
- Analisis de escalado en profundidad: con 32 capas y 400M parametros, es util para estudiar relaciones entre profundidad, anchura y rendimiento en modelos pequenos.
- Docencia y prototipado de bajo coste: un modelo de 400M puede ejecutarse en hardware modesto tras la conversion adecuada, util para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,8 GB solo para pesos (400M parametros), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 0,4 GB de pesos; en 4 bits, alrededor de 0,2 GB (estimaciones teoricas, no hay versiones cuantizadas publicadas).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por capacidad; para entrenamiento o carga del checkpoint distribuido se recomienda A100 o H100 por comodidad de memoria y ancho de banda.
- Cabe holgadamente en GPU consumer, aunque requiere conversion previa del checkpoint crudo.
- Opciones de despliegue: OLMo-core para carga del checkpoint; para inferencia habria que convertir los pesos a safetensors y usar vLLM, llama.cpp u Ollama, conversion no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| blockattnres-muon-lr1e-2-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | checkpoint crudo OLMo-core | Experimental, sin evaluacion publicada |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Pesos safetensors, amplio ecosistema | Mayor tamano, alineado para chat |
| Qwen2.5 0.5B | 0,5B | 32K | Apache 2.0 | Pesos safetensors, GGUF, amplio soporte | Alternativa pequena con licencia permisiva |
| OLMo 1B | 1,2B | 2K-4K | Apache 2.0 | Pesos safetensors, documentacion completa | Modelo abierto con evaluacion publicada |

La comparacion es aproximada: el checkpoint analizado es experimental y carece de datos de rendimiento, por lo que no puede contrastarse numericamente con las alternativas.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint distribuido crudo que requiere utilidades de OLMo-core para cargarse.
- Sin licencia declarada: no hay garantia de uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Sin model card descriptiva: se desconocen datos de entrenamiento, composicion del corpus y posibles sesgos.
- Riesgo de alucinacion elevado por tratarse de un modelo de 400M sin alineacion.
- Sin idiomas declarados ni evaluacion multilingue.
- Longitud de contexto desconocida, lo que impide planificar su uso en tareas de contexto largo.
- Ausencia de benchmarks publicados: no hay evidencia de rendimiento frente a alternativas.
- El nombre sugiere una arquitectura modificada no estandar; la conversion a formatos de inferencia populares puede no ser directa.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L32-pretrain
- Repositorio OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados a este checkpoint.
