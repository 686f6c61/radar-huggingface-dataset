# arbora-anon/arbora-qwen3-8b-dflash2-drafter

## Resumen

Arbora Qwen3-8B DFlash2 drafter es un modelo borrador (drafter) especializado para decodificación especulativa sobre el modelo objetivo Qwen3-8B. Lo desarrolla el equipo anónimo Arbora en el contexto de la publicación del paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revisión anónima. No es un modelo de propósito general: su única función es proponer tokens candidatos que el modelo objetivo verifica, acelerando así la generación sin alterar la distribución de salida.

El modelo parte del drafter z-lab/Qwen3-8B-DFlash-b16 (entrenado durante cinco épocas) y le añade las convoluciones y el selector de ruta propios de DFlash2, tras lo cual se reentrena el conjunto con la función de pérdida de DFlash2 durante una época adicional (13.325 pasos). El resultado es el drafter asociado a las filas DFlash2 sobre Qwen3-8B, y su selector de ruta es el que emplean esas mismas filas experimentales.

Con 1.169.573.120 parámetros reales en safetensors y un repositorio de 2,3 GB, se distribuye bajo licencia Apache 2.0. Su relevancia es acotada pero clara: quien despliegue Qwen3-8B con decodificación especulativa basada en block diffusion dispone aquí del componente entrenado específicamente para esa combinación, con instrucciones de uso integradas en el repositorio de código del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa basado en block diffusion (DFlash2), con convoluciones y selector de ruta añadidos sobre Qwen3-8B-DFlash-b16 |
| Parametros totales | 1.169.573.120 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un drafter para decodificación especulativa, no un generador autónomo. Su diseño parte del drafter DFlash de z-lab para Qwen3-8B (z-lab/Qwen3-8B-DFlash-b16), que fue entrenado durante cinco épocas, y le incorpora dos componentes propios de DFlash2: convoluciones adicionales y un selector de ruta (path selector). Sobre esa base modificada, el conjunto completo se reentrena con la función de pérdida de DFlash2 durante una época más, lo que supone 13.325 pasos de entrenamiento según la model card.

Los datos de entrenamiento proceden de las propias respuestas del modelo objetivo: el drafter se ajusta sobre generaciones de Qwen3-8B, y el repositorio de código del paper describe la receta y los scripts que construyen el dataset a partir de un fichero de prompts. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el entrenamiento se plantea como ajuste supervisado sobre esa pérdida específica de DFlash2. La innovación técnica destacable es el selector de ruta, que es precisamente el que utilizan las filas DFlash2 del paper sobre Qwen3-8B.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3-8B, verificados después por el modelo objetivo.
- Borrador por bloques (block diffusion drafting) con selección de ruta mediante el path selector entrenado.
- Integración con el pipeline de servicio del repositorio Arbora mediante `arbora/serving/serve.sh qwen3-8b dflash2` y la variable de entorno `DRAFT`.
- Uso como componente `DRAFTER` en los modos `path-scorer` y `experts` de `arbora/run.sh qwen3-8b`.
- No es un modelo de chat, razonamiento, código ni matemáticas por sí mismo: no genera respuestas finales de forma autónoma.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible / no aplicable a un drafter.
- Capacidades multilingües: no disponibles; dependen en todo caso del modelo objetivo Qwen3-8B.

## Casos de uso

- Aceleración de inferencia de Qwen3-8B en producción: se despliega junto al modelo objetivo y el drafter propone bloques de tokens que Qwen3-8B verifica, reduciendo el número de pasos de decodificación secuencial. Es adecuado porque está entrenado sobre las respuestas del propio Qwen3-8B.
- Servicio de chat de baja latencia: al integrarse en el pipeline `serve.sh` con la configuración `qwen3-8b dflash2`, permite atender peticiones interactivas con menor tiempo por token que la decodificación autoregresiva pura.
- Reproducción de experimentos del paper Arbora: el modelo es el drafter exacto de las filas DFlash2 sobre Qwen3-8B, por lo que sirve para replicar esos resultados con el código publicado.
- Evaluación de selectores de ruta: al incorporar el path selector de DFlash2, se puede usar en el modo `path-scorer` para estudiar cómo afecta la selección de candidatos a la tasa de aceptación.
- Comparación de estrategias de especulación: combinado con los modos `experts` del repositorio, permite medir frente a otros drafters la tasa de aceptación y el speedup efectivo en un mismo hardware.
- Generación por lotes con throughput alto: en pipelines offline donde el coste dominante es la decodificación, el drafter reduce pasos por secuencia y mejora el rendimiento agregado del servidor.
- Investigación sobre block diffusion drafters: sirve como punto de partida para estudiar el efecto de añadir convoluciones y selector de ruta a un drafter DFlash preexistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 2,3 GB en safetensors (1.169.573.120 parámetros en precisión de entrenamiento); en FP16 serían unos 2,3 GB y en cuantización de 8 bits alrededor de 1,2 GB, aunque no se publican variantes cuantizadas.
- El drafter se ejecuta junto a Qwen3-8B, de modo que el requisito real es la suma de ambos: el modelo objetivo en FP16 ronda los 16 GB, por lo que una GPU de 24 GB permite alojar objetivo y drafter con holgura.
- GPU recomendadas: A100 o H100 para servicio concurrente; RTX 4090 (24 GB) para despliegue de una sola instancia de Qwen3-8B más el drafter.
- Cabe en GPU de consumo: sí, el drafter por sí solo en cualquier GPU con 4 GB o más; el conjunto con Qwen3-8B requiere al menos 24 GB en FP16 o menos si el objetivo se cuantiza.
- Opciones de despliegue: el repositorio Arbora proporciona `arbora/serving/serve.sh qwen3-8b dflash2` y `arbora/run.sh qwen3-8b path-scorer` / `experts`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; dependen de la tasa de aceptación del drafter y del hardware, y no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-anon/arbora-qwen3-8b-dflash2-drafter | 1.169.573.120 | no disponible | Drafter especulativo DFlash2 para Qwen3-8B | Apache 2.0 | Hugging Face, 123 descargas |
| z-lab/Qwen3-8B-DFlash-b16 (modelo base) | no disponible | no disponible | Drafter DFlash para Qwen3-8B | no disponible | Hugging Face |
| Qwen3-8B (modelo objetivo) | 8B (aproximado, no confirmado en la información) | no disponible | Modelo generativo de propósito general | no disponible | Hugging Face |

La comparación con otros drafters de la misma categoría (por ejemplo, borradores EAGLE o Medusa para Qwen3-8B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Qwen3-8B y el código de Arbora no produce respuestas utilizables.
- Entrenado exclusivamente sobre respuestas de Qwen3-8B; su tasa de aceptación puede degradarse si se empareja con otro modelo objetivo o con una versión distinta de Qwen3-8B.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma del drafter; cualquier sesgo del texto generado proviene del modelo objetivo.
- No se especifican la longitud de contexto soportada ni los idiomas; no deben asumirse valores de Qwen3-8B sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los avisos de terceros del fichero `NOTICE` del repositorio.
- El paper asociado está en revisión anónima: los resultados y la receta pueden cambiar antes de la publicación final.
- No hay variantes cuantizadas publicadas ni soporte documentado para motores de inferencia estándar (vLLM, llama.cpp, TGI), lo que limita su adopción fuera del pipeline propio del repositorio.
- El repositorio tiene 123 descargas y 0 likes, por lo que la validación comunitaria es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- Modelo base: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Código e instrucciones del paper (revisión anónima): https://anonymous.4open.science/r/arbora-7ABE
- Paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters": no disponible (en revisión anónima, sin enlace público en la información proporcionada)
