# aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L32-pretrain

## Resumen

hc-muon-lr1e-3-llama-400M-L32-pretrain es un checkpoint de entrenamiento publicado por el usuario aspect-ratio-scaling dentro de un experimento de investigación denominado "depthbench". Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 32 capas (L32), entrenado desde cero con el optimizador Muon y una tasa de aprendizaje de 1e-3. El nombre del repositorio codifica las decisiones de diseño del experimento: arquitectura tipo Llama, profundidad de 32 capas y configuración del optimizador.

El artefacto publicado no es un modelo listo para usar con `from_pretrained()`, sino un checkpoint distribuido en formato nativo de OLMo-core, la librería de entrenamiento del Allen Institute for AI. Contiene el estado del paso 7600 del entrenamiento junto con el tokenizador, distribuido en 110 ficheros que suman 2,27 GiB. Está pensado para reproducibilidad y para una eventual conversión posterior, no para inferencia directa.

Su relevancia es acotada y de carácter experimental: sirve como referencia para estudiar el efecto de la profundidad y del optimizador Muon en modelos pequeños, y como punto de partida para quien quiera reproducir o adaptar el pipeline de entrenamiento. No cuenta con model card descriptiva, licencia declarada ni resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (32 capas), entrenado con OLMo-core |
| Parametros totales | ~400M (segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento, sin versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF; requiere `load_model_and_optim_state()`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo Llama con 32 capas, según indica el sufijo L32 del nombre. El entrenamiento se realizó con OLMo-core y el optimizador Muon con tasa de aprendizaje 1e-3, una combinación que el proyecto "depthbench" parece estar evaluando en función de la profundidad de la red. El checkpoint corresponde al paso 7600 y conserva el layout original del directorio de entrenamiento, incluyendo el tokenizador.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas más allá del uso de Muon como optimizador. El repositorio excluye por defecto los registros de wandb, por lo que las curvas de entrenamiento no están incluidas en la publicación.

## Capacidades

- Generación de texto causal: es la función para la que fue entrenado, aunque no hay evaluación publicada que confirme su calidad.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el tokenizador incluido permitiría inspeccionarlas, pero no hay datos publicados.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades de código o matemáticas evaluadas.
- Al ser un checkpoint de investigación en el paso 7600, sus capacidades reales solo pueden determinarse cargándolo con las utilidades de OLMo-core y evaluándolo.

## Casos de uso

- Reproducción de experimentos: cargar el checkpoint con `load_model_and_optim_state()` para verificar los resultados del estudio "depthbench" sobre profundidad y optimizador Muon.
- Investigación sobre optimizadores: comparar el efecto de Muon con lr 1e-3 frente a AdamW en modelos de 400M y 32 capas, usando este checkpoint como referencia entrenada.
- Estudio de escalado por profundidad: analizar cómo se comporta una red de 32 capas en la escala de 400M de parámetros, un régimen poco habitual en modelos pequeños.
- Punto de partida para ajuste fino: convertir el checkpoint a un formato estándar (por ejemplo, safetensors) y continuar el entrenamiento o aplicar SFT sobre una tarea concreta.
- Análisis del tokenizador: el directorio `tokenizer/` incluido permite estudiar la cobertura lingüística y la segmentación elegidas en el experimento.
- Docencia y formación: usar el pipeline de OLMo-core con este checkpoint como ejemplo práctico de entrenamiento distribuido y gestión de checkpoints raw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~400M parámetros en fp16 requiere aproximadamente 0,8 GB de pesos, más memoria para activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp16; para cargar el checkpoint distribuido y convertirlo puede necesitarse más memoria si se procesa el estado del optimizador.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, una vez convertido a un formato estándar.
- Opciones de despliegue: el checkpoint no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; requiere OLMo-core para cargarlo y una conversión previa a safetensors para usar esos motores.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hc-muon-lr1e-3-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | checkpoint raw en OLMo-core |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | pesos safetensors, uso directo |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | pesos safetensors, amplia comunidad |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | pesos safetensors, suite de checkpoints intermedios |

La comparación es aproximada: los tres modelos alternativos son publicaciones completas con evaluación y licencia clara, mientras que este checkpoint es un artefacto de investigación sin métricas ni licencia declarada. En tamaño, el equivalente más cercano es Pythia 410M, que además ofrece checkpoints intermedios para estudiar la evolución del entrenamiento.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido que requiere OLMo-core y una conversión explícita antes de poder usarse con herramientas estándar.
- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue.
- Sin model card descriptiva: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide valorar riesgos de alucinación o sesgo.
- Estado intermedio del entrenamiento (paso 7600): la calidad del modelo puede ser inferior a la de un modelo completamente entrenado.
- Sin resultados de benchmarks: no hay evidencia publicada de su rendimiento en tareas estándar.
- Los registros de wandb no están incluidos, lo que limita la reproducibilidad del proceso de entrenamiento.
- El nombre del repositorio sugiere un tamaño de ~400M, pero la cifra exacta de parámetros no está confirmada en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L32-pretrain
- OLMo-core (librería de entrenamiento): https://github.com/allenai/OLMo-core
- Repositorio OLMo (AI2): https://github.com/allenai/OLMo
- Muon optimizer (referencia del optimizador): https://github.com/KellerJordan/Muon
