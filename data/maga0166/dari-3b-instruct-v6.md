# maga0166/dari-3b-instruct-v6

## Resumen
Dari 3B Instruct v6 es un modelo de generacion de texto en ruso derivado de Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino con LoRA (r=16) sobre el conjunto de datos "Dari dataset v6", entrenado durante 2 epocas en una Google Colab con GPU Tesla T4. El autor publica bajo el identificador maga0166/dari-3b-instruct-v6 tanto el adaptador LoRA (carpeta `adapter/`) como el modelo fusionado en fp16 (`model.safetensors`).

El modelo reutiliza la arquitectura Qwen2 de 3.000 millones de parametros, con foco declarado en conversacion en ruso (tags `dari`, `russian`, `lora`, `conversational`) y etiqueta de idioma `ru`. Por su tamano y su origen experimental, es un candidato para despliegues locales ligeros, prototipado rapido de asistentes en ruso y experimentos academicos de ajuste eficiente con LoRA.

Es relevante ahora como ejemplo de adaptacion barata de un modelo base ya instruido a un dominio o idioma concreto usando hardware consumer, si bien se trata de un lanzamiento recien creado (0 descargas, 0 likes) sin licencia declarada y con una advertencia explicita del autor de no desplegarlo antes de superar un examen de evaluacion v3/v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) con adaptador LoRA (r=16) |
| Parametros totales | 3B (heredado de Qwen2.5-3B-Instruct; recuento de parametros no verificado en el repo) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el repo publica adapter LoRA y modelo fusionado en fp16) |
| Idiomas soportados | rusoo (etiqueta de idioma `ru`; capacidades multilingues heredadas del modelo base no documentadas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo fusionado fp16) y adaptador LoRA en carpeta `adapter/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros de la familia Qwen2, y aplica un ajuste fino supervisado con LoRA de rango 16 sobre "Dari's dataset v6". El entrenamiento se realizo durante 2 epocas en una Google Colab con una GPU Tesla T4. No se especifican en la model card el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros adicionales (tasa de aprendizaje, batch size, secuencia maxima, etc.).

El repositorio contiene dos artefactos: el adaptador LoRA original y el modelo fusionado en precisión fp16. El autor anota explicitamente que no debe desplegarse hasta que supere "the same v3/v4 eval exam (quality gate)", lo que sugiere un proceso previo de evaluacion comparativa que no se documenta en el repositorio. No se describen innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.).

## Capacidades
- Generacion de texto conversacional en ruso.
- Hereda las capacidades de Qwen2.5-3B-Instruct: razonamiento, generacion de codigo y matematicas basicas, aunque sin evaluacion especifica publicada en el repo.
- Soporte de tool calling / function calling: presumiblemente heredado del modelo base, no verificado.
- Capacidades de agente y razonamiento multi-paso: presumiblemente heredadas del modelo base, no verificadas.
- Capacidades multilingues: etiqueta de idioma `ru`; resto de idiomas no documentados.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Asistentes conversacionales en ruso: el modelo puede atender dialogos multi-turno en ruso en aplicaciones de chat ligeras, aprovechando el ajuste con LoRA y la base instruida de Qwen2.5-3B-Instruct.
- Prototipado academico de ajuste fino con LoRA: sirve de caso de estudio reproducible con un adaptador de rango 16 y un entrenamiento en una unica T4 de menos de 16 GB de VRAM.
- Despliegue local en estaciones de trabajo: el modelo fusionado en fp16 permite inferencia en GPU consumer gracias a sus ~3B parametros, siempre que se cuantice a formatos GGUF o equivalentes para reducir el uso de VRAM.
- Experimentos de LoRA sobre modelos base ya instruidos: la combinacion adapter + modelo fusionado permite a investigadores comparar el efecto del ajuste frente a Qwen2.5-3B-Instruct original en el mismo prompt.
- Evaluacion de calidad de datasets en ruso: la referencia a un examen v3/v4 sugiere comparativas entre versiones del dataset y del adaptador, utiles para documentar mejoras por version.
- Base de demostraciones academicas: al estar etiquetado con `dari` y `russian`, puede usarse como punto de partida para datathon o demos en entornos sin acceso a modelos de mayor tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para los pesos de un modelo de 3B parametros, mas overhead de KV cache y activaciones.
- VRAM estimada en cuantizacion 4 bits/8 bits: no disponible (no se publican pesos cuantizados, aunque podrian generarse a partir del modelo fusionado).
- GPU recomendadas: el entrenamiento se hizo en Tesla T4; para inferencia son adecuadas GPUs consumer como RTX 3060/4060 (12/8 GB), RTX 4090 y GPUs de datacenter A100/H100.
- Cabe en GPU consumer: si, en una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB en fp16, y en GPUs de 8 GB tras cuantizar.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y TGI (el modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`), aunque no se aportan recetas de despliegue en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma focal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (modelo base) | 3B | heredadas | Apache 2.0 (segun el catalogo de Qwen) | multilingue | amplia |
| maga0166/dari-3b-instruct-v6 | 3B | no disponible | no disponible | ruso | recien creado, 0 descargas, 0 likes |
| Otros modelos 3B ajustados a ruso via LoRA | no disponible | no disponible | no disponible | ruso | no disponible |

En ausencia de benchmarks publicados, la comparativa con alternativas de la misma categoria no puede establecerse en terminos de rendimiento.

## Limitaciones y advertencias
- Licencia no disponible: no puede asumirse uso comercial sin consultar con el autor o revisar la licencia del modelo base Qwen2.5-3B-Instruct antes de produccion.
- Calidad no verificada: el propio autor advierte de no desplegar antes de superar el examen de evaluacion v3/v4, lo que indica un estado experimental.
- Dataset de ajuste no documentado: no se describen numero de ejemplos, composicion ni filtros, lo que dificulta estimar sesgos y cobertura.
- Sesgos conocidos: no disponible; presumiblemente los del modelo base mas los del dataset v6, sin documentar.
- Riesgo de alucinacion: no evaluado en el repositorio.
- Idioma: etiqueta `ru`; el comportamiento en castellano u otros idiomas no esta documentado.
- Recuento de parametros no verificado: el propio repositorio indica que el recuento de parametros no esta verificado y que no deben inferirse tamanos de pesos o VRAM a partir de el.
- Despliegue: sin recetas de cuantizacion, sin configuracion de generacion publicada y sin datos de contexto del modelo base confirmados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/maga0166/dari-3b-instruct-v6
- Modelo base: Qwen/Qwen2.5-3B-Instruct (referencia en el campo `base_model` del repo)
- No se han encontrado en la busqueda otros enlaces (papers, blogs, repos, demos) asociados a este modelo.
