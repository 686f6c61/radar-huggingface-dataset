# HYUCarchLab/MSG-Qwen2.5-0.5B-FP8

## Resumen

MSG-Qwen2.5-0.5B-FP8 es un checkpoint derivado de Qwen2.5-0.5B-Instruct, publicado por el laboratorio HYUCarchLab como "prefetcher de solo busqueda por defecto" para sus experimentos de RAG (generacion aumentada por recuperacion) bajo la denominacion MSG. El modelo parte del instructivo de 0,5 mil millones de parametros de la familia Qwen2.5 y ha sido destilado y posteriormente convertido a cuantizacion FP8 en formato W8A8 (pesos y activaciones de 8 bits), lo que reduce el espacio en disco y la memoria de inferencia respecto al checkpoint original en precision completa.

La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion interno de un laboratorio concreto, con 24 descargas y sin resultados de evaluacion publicados en la informacion disponible. No es un modelo de proposito general ni una version oficial de Qwen; es una variante experimental pensada para un rol muy especifico dentro de un pipeline de recuperacion, por lo que debe evaluarse como tal antes de considerarlo en produccion.

Arquitectonicamente hereda el diseno transformer decoder-only de Qwen2.5 con 494.032.768 parametros reales segun los tensores safetensors, contexto nativo de la familia Qwen2.5 (no confirmado en esta ficha por falta de datos del autor) y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), cuantizado FP8 W8A8 |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 0,5 mil millones de parametros, derivado de Qwen2.5-0.5B-Instruct mediante un proceso de destilacion segun indica la model card, y posteriormente cuantizado a FP8 en esquema W8A8. La cuantizacion se empaqueta con la libreria compressed-tensors, lo que facilita su carga en transformers y su integracion con text-generation-inference y endpoints compatibles.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de destilacion, ni si se aplicaron etapas de RLHF o DPO adicionales sobre el checkpoint base. El autor describe el modelo como un "prefetcher de solo busqueda" para experimentos de RAG, lo que sugiere un ajuste orientado a generar consultas o expansiones de busqueda a partir de contexto, aunque no se detalla la metodologia exacta ni los datos usados para ese ajuste.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Generacion de consultas o expansiones de busqueda en el contexto de pipelines RAG, segun el rol declarado por el autor.
- Soporte de conversacion multi-turno mediante el formato de chat del modelo base.
- Capacidad multilingue: no confirmada en esta ficha por ausencia de datos del autor; el modelo base Qwen2.5 cubre varios idiomas, pero no se garantiza que la destilacion los preserve.
- Tool calling / function calling: no confirmado para este checkpoint concreto.
- Modo de razonamiento extendido (etiquetas think): no confirmado para este checkpoint.
- Vision y audio: no soportados.

## Casos de uso

- Prefetch de consultas en RAG: el modelo puede generar terminos de busqueda o reformulaciones a partir de una pregunta del usuario antes de lanzar la recuperacion, que es exactamente el rol para el que el autor lo declara. Su tamano reducido permite ejecutarlo en el mismo nodo que el recuperador sin competir por VRAM.
- Experimentacion academica con cuantizacion FP8: util para reproducir experimentos del laboratorio HYUCarchLab o para estudiar el impacto de W8A8 en modelos pequenos de la familia Qwen2.5.
- Clasificacion o etiquetado ligero de fragmentos: con 0,5B parametros y FP8, puede procesar lotes grandes de texto corto en CPU o GPU modesta para tareas de filtrado previo.
- Prototipado rapido de asistentes conversacionales: sirve para validar pipelines de chat antes de escalar a modelos mayores, gracias a su bajo coste de despliegue.
- Generacion de resumenes cortos o reescritura de consultas: tareas de transformacion de texto de baja complejidad donde la latencia importa mas que la calidad maxima.
- Evaluacion comparativa de checkpoints destilados: como referencia en estudios sobre perdida de capacidades tras destilacion y cuantizacion en modelos sub-1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: en torno a 0,5-0,7 GB para pesos, mas overhead de activaciones y cache KV; con contexto corto cabe comodamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo (H100, L40S, A100 con kernels adecuados) para aprovechar la cuantizacion; en GPUs sin FP8 nativo el modelo puede ejecutarse con de-cuantizacion parcial, con menor ventaja.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida para contextos cortos.
- Opciones de despliegue: transformers, text-generation-inference (declarado compatible con endpoints), y potencialmente vLLM si soporta el formato compressed-tensors del checkpoint. llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MSG-Qwen2.5-0.5B-FP8 | 494 M | no disponible | Apache 2.0 | Hugging Face, 24 descargas | Checkpoint experimental FP8 W8A8 |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, sin cuantizar |
| Qwen3-0.6B | ~600 M | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 | Hugging Face | Generacion posterior, con modo thinking |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun documentacion oficial) | Apache 2.0 | Hugging Face | Alternativa sub-1B de Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion con 24 descargas y sin evaluacion publica: no hay evidencia de calidad fuera del entorno del autor.
- La destilacion puede haber degradado capacidades del modelo base (idiomas, tool calling, seguimiento de instrucciones); no hay datos que lo confirmen ni lo descarten.
- Riesgo de alucinacion elevado por su tamano (0,5B) y por el ajuste especifico a un rol de busqueda.
- La cuantizacion FP8 W8A8 puede introducir degradacion adicional respecto al checkpoint original, especialmente en tareas de razonamiento.
- No se especifican idiomas soportados; el uso en castellano no esta garantizado.
- Aunque la licencia es Apache 2.0, conviene verificar el archivo LICENSE del repositorio y las condiciones del modelo base Qwen2.5.
- No usar como sustituto directo de Qwen2.5-0.5B-Instruct en produccion sin una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-0.5B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
