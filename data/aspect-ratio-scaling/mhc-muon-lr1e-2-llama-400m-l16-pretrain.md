# aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L16-pretrain

## Resumen

mhc-muon-lr1e-2-llama-400M-L16-pretrain es un checkpoint de investigación publicado por el usuario aspect-ratio-scaling. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con arquitectura tipo LLaMA y 16 capas, entrenado desde cero en un pipeline de preentrenamiento experimental. El nombre del repositorio codifica la configuración del experimento: variante "mhc", optimizador Muon con tasa de aprendizaje 1e-2, arquitectura LLaMA, 400M de parámetros y 16 capas.

El repositorio no contiene un modelo listo para usar con `from_pretrained()`, sino un checkpoint distribuido en formato nativo de OLMo-core, con los ficheros de estado del modelo (y presumiblemente del optimizador) tal como se generaron en el directorio de entrenamiento original. Incluye únicamente el step 7600 y el tokenizador asociado. El tamaño del repositorio es de 2,5 GB, coherente con un modelo de 400M de parámetros en precisión alta más estados auxiliares.

Su relevancia es acotada y de carácter experimental: sirve como artefacto reproducible para estudiar el efecto de decisiones de entrenamiento concretas (en este caso, el optimizador Muon y la tasa de aprendizaje) sobre modelos pequeños tipo LLaMA. No es un modelo destinado a producción ni a uso general, y no se ha publicado información sobre su rendimiento, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA (16 capas, segun el nombre del repositorio) |
| Parametros totales | Aproximadamente 400M (segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en precision de entrenamiento, sin versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors estandar ni GGUF) |

## Arquitectura y entrenamiento

La model card solo indica que se trata de un modelo causal (tag `causal-lm`) con arquitectura LLaMA y 16 capas, entrenado con el framework OLMo-core. El nombre del repositorio sugiere el uso del optimizador Muon con una tasa de aprendizaje de 1e-2, dentro de un experimento etiquetado como "mhc" y "depthbench". No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino, RLHF o DPO.

El checkpoint corresponde al step 7600 del entrenamiento, lo que indica que se conserva un estado intermedio o final de un run de preentrenamiento. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, mezcla de expertos) más allá de la elección del optimizador y la profundidad del modelo.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje causal preentrenado, puede continuar texto, pero no se documenta ninguna capacidad específica.
- Razonamiento, código y matemáticas: no disponible; no hay evaluación publicada.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de entrenamiento: el checkpoint permite reanudar o inspeccionar un run concreto de OLMo-core usando `load_model_and_optim_state()`, útil para validar resultados de investigación sobre el optimizador Muon.
- Estudio del efecto de la tasa de aprendizaje: al estar etiquetado con lr1e-2, sirve para comparar curvas de pérdida y comportamiento frente a otros runs del mismo proyecto.
- Investigación sobre escalado de profundidad: la etiqueta "depthbench" y L16 sugieren su uso en estudios de profundidad de red en modelos pequeños.
- Punto de partida para ajuste fino experimental: un modelo de 400M puede ajustarse en una sola GPU consumer para tareas concretas, aunque requeriría conversión previa del checkpoint.
- Análisis de tokenizador: el repositorio incluye el directorio `tokenizer/`, lo que permite estudiar el vocabulario empleado en el experimento.
- Docencia y divulgación: como ejemplo práctico de formato de checkpoint distribuido de OLMo-core y de flujo de carga con utilidades específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 400M en fp16 se estiman del orden de 1-2 GB de pesos, pero el checkpoint debe convertirse antes a un formato inferible.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 8 GB podría alojar el modelo una vez convertido.
- Cabe en GPU consumer: probablemente sí (RTX 3060, 4060, 4090) tras la conversión, aunque no está documentado.
- Opciones de despliegue: OLMo-core para carga del checkpoint; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mhc-muon-lr1e-2-llama-400M-L16-pretrain | ~400M | No disponible | No disponible | Checkpoint raw en HF |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente soportado |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Pesos safetensors, integrado en transformers |

La comparación es limitada: el modelo de aspect-ratio-scaling es un artefacto de investigación sin exportación estándar, mientras que las alternativas son modelos publicados con licencia clara y formatos listos para inferencia.

## Limitaciones y advertencias

- No es un modelo listo para producción: requiere OLMo-core y utilidades específicas para cargar el checkpoint; no funciona con `from_pretrained()`.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de evaluación: no hay benchmarks, por lo que se desconoce su calidad real.
- Idiomas no declarados: no se puede garantizar comportamiento en castellano ni en ningún otro idioma.
- Riesgo de alucinación: inherente a cualquier modelo causal preentrenado sin ajuste; no evaluado.
- Sesgos: no documentados; al ser un modelo experimental, no se ha realizado análisis de sesgos.
- Contexto desconocido: no se indica la longitud máxima de secuencia soportada.
- Checkpoint intermedio: el step 7600 puede no corresponder al mejor punto del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L16-pretrain
- Repositorio OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
