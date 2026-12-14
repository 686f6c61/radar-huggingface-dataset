# lylybig8/Marco-Mini-Base

## Resumen

Marco-Mini-Base es un modelo de lenguaje publicado en Hugging Face por el usuario lylybig8 bajo el identificador `lylybig8/Marco-Mini-Base`. Se trata de un modelo con arquitectura de mezcla de expertos (MoE), tal y como indica la etiqueta `qwen3_moe` y la estructura de pesos, con un total de 17.406.164.992 parámetros según los metadatos del Hub. El repositorio ocupa 34,9 GB e incluye pesos finales, checkpoints intermedios y estados de optimizador/entrenador, lo que sugiere que se distribuye como un volcado de directorio de entrenamiento más que como un modelo listo para producción.

La model card es extremadamente escueta y no aporta información sobre el proceso de entrenamiento, los datos utilizados, el contexto máximo, los idiomas soportados ni la licencia. El autor remite a un manifiesto (`UPLOAD_MANIFEST.json`) para mapear los ficheros originales y a un índice de repositorio externo. No se han publicado resultados de benchmarks ni documentación técnica adicional en la información disponible.

Por su naturaleza (checkpoints de entrenamiento, ausencia de licencia declarada y cero descargas), este modelo debe considerarse un artefacto de investigación o un volcado histórico, no un modelo recomendado para despliegue en producción sin una auditoría previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen3 (etiqueta `qwen3_moe`) |
| Parametros totales | 17.406.164.992 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (etiqueta `multilingual` sin detalle) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 34,9 GB con checkpoints y estados de entrenador) |

## Arquitectura y entrenamiento

La etiqueta `qwen3_moe` y la presencia de estados de optimizador apuntan a un transformer con capas de mezcla de expertos basado en la familia Qwen3, con aproximadamente 17.400 millones de parámetros totales. Sin embargo, no se especifica el número de parámetros activos por token, el número de expertos, la estrategia de enrutamiento ni la dimensión de las capas. Tampoco se documenta la longitud de contexto nativa ni si se empleó atención lineal o decodificación especulativa.

El repositorio se describe como una auditoría de un directorio fuente de entrenamiento: contiene pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando estaban presentes. El autor advierte que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables. No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste instructivo. La model card original y los atributos Git se preservan en `original_metadata/` cuando existen, pero no se detalla su contenido.

## Capacidades

- Generación de texto autoregresiva propia de un modelo base (no se documenta un modo instruct o chat).
- Arquitectura MoE con posible capacidad multilingüe según la etiqueta `multilingual`, aunque sin lista de idiomas ni evaluación publicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- Al ser un modelo base con checkpoints de entrenamiento, su capacidad práctica está supeditada a un ajuste posterior por parte del usuario.

## Casos de uso

- Investigación sobre entrenamiento MoE: el repositorio incluye estados de optimizador y checkpoints intermedios, lo que permite estudiar la dinámica de entrenamiento de un modelo de 17.400 millones de parámetros con arquitectura de mezcla de expertos.
- Reproducción de experimentos: los checkpoints retenidos permiten comparar el estado del modelo en distintas fases, siempre que el usuario verifique qué directorios contienen pesos válidos y cuáles no son reanudables.
- Fine-tuning supervisado: al ser un modelo base, puede servir como punto de partida para ajuste con datos propios en tareas de dominio específico, previa conversión y validación de los pesos.
- Evaluación comparativa de arquitecturas MoE: útil para medir el comportamiento de una implementación Qwen3-MoE frente a alternativas densas del mismo orden de parámetros en tareas de generación.
- Estudio de multilingüismo: la etiqueta `multilingual` permite plantear experimentos de evaluación por idioma, aunque el autor no detalla la cobertura real.
- Auditoría de artefactos de entrenamiento: el manifiesto `UPLOAD_MANIFEST.json` y la preservación de metadatos originales facilitan tareas de trazabilidad y reproducibilidad en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 35 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 48 GB para un funcionamiento holgado.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB o múltiples GPU de 24 GB con paralelismo de tensor.
- Cuantización: al no documentarse variantes GGUF/AWQ/GPTQ, sería necesario generarlas localmente; en 4 bits los pesos ocuparían aproximadamente 9-10 GB, lo que permitiría ejecución en una RTX 4090 de 24 GB, aunque sin garantías de calidad al no haber evaluación publicada.
- Consumer GPU: posible en RTX 4090 (24 GB) solo tras cuantización agresiva y verificación manual; no cabe en GPU de 8-12 GB sin cuantización extrema.
- Opciones de despliegue: vLLM o TGI requerirían confirmar compatibilidad con la configuración MoE concreta; llama.cpp/Ollama dependerían de disponer de una conversión GGUF que el autor no proporciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Mini-Base | 17.406.164.992 | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-MoE (familia de referencia) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Alternativas densas de ~17B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o abstenerse de utilizarlo en producción.
- Model card mínima: no hay información sobre datos de entrenamiento, sesgos, idiomas reales ni contexto máximo, lo que impide evaluar riesgos de alucinación o sesgo de forma rigurosa.
- Repositorio de checkpoints de entrenamiento: parte de los directorios pueden no contener pesos válidos o no ser reanudables, según advierte el propio autor.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa del modelo.
- Posible retención de rutas de servidor originales en configuraciones de adaptadores: el autor recomienda cargar explícitamente el repositorio Base público correspondiente.
- Sin benchmarks publicados: no hay garantía de calidad en generación, razonamiento, código ni multilingüismo.
- Riesgo de incompatibilidad con toolchains estándar (vLLM, TGI) al no documentarse la configuración MoE ni el tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Mini-Base
- Índice del repositorio de referencia: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Manifiesto de ficheros: `UPLOAD_MANIFEST.json` dentro del repositorio del modelo
- Metadatos originales: carpeta `original_metadata/` dentro del repositorio del modelo
