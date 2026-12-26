# ecogpt/humanizer-mini-9b-MLX-8bit

## Resumen

EcoHuman Mini 9B (MLX 8-bit) es un modelo de generacion de texto derivado de Qwen/Qwen3.5-9B, destilado a partir del modelo profesor EcoHuman-1 (122.6B) por Karsten Palmer para EcoGPT. Su proposito es reescribir borradores generados por IA para que suenen a escritura humana natural, manteniendo la voz, el registro, la estructura de parrafos y los datos numericos o fechas del original.

Es un modelo denso de aproximadamente 9.000 millones de parametros (la model card lo describe como "9B dense (Qwen3.5)"), optimizado para ejecutarse localmente en Apple Silicon mediante MLX. La cuantizacion en 8 bits deja el repositorio en 9.5 GB y, segun el autor, permite ejecutarlo en Macs de 16-24 GB o mas de memoria unificada.

Es relevante porque reduce a un formato manejable la tarea de "humanizacion" de textos, con una plantilla ChatML no-thinking que produce la reescritura en un solo paso, sin bloques de razonamiento intermedios. El autor lo evalua con un detector propio (ecogpt/dualdet-v3-9b), calibrado como sustituto de GPTZero y Pangram, replica estos resultados en el apartado de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) |
| Parametros totales | ~9B (dato del nombre y la model card; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine (MLX); existe una variante 4-bit publicada por el mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Other, con licencia denominada "mrl" (LICENSE) |
| Formato de pesos | safetensors (formato MLX), biblioteca mlx |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3.5-9B. El autor lo describe como un humanizador de reescritura de un solo paso destilado desde EcoHuman-1 (122.6B) sobre la base Qwen3.5-9B; no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

Utiliza una plantilla ChatML no-thinking, sin etiquetas think, de modo que la generacion de la reescritura es inmediata. La plantilla Jinja embebida aplica automaticamente la instruccion certificada de reescritura, por lo que basta con pasar el borrador como mensaje de usuario. El autor recomienda parametros de decodificacion concretos (temp 0.95, top-p 0.96, min-p 0.020, max-tokens 1600) junto con cache KV cuantizada (8 o 4 bits) desde el primer token para reducir el uso de memoria en documentos largos.

## Capacidades

- Reescritura de texto en un solo paso para convertir borradores de IA en prosa de estilo humano.
- Preservacion de la voz, el registro, el punto de vista y la estructura de parrafos del texto original.
- Estabilidad mecanica: el autor reporta una retencion de numeros y fechas del 0.986 y una mediana de ratio de longitud de 0.998x, es decir, reescrituras del mismo tamano que el original.
- Plantilla ChatML sin etiquetas think, con instruccion de reescritura integrada.
- Soporte de servidor compatible con OpenAI mediante `mlx_lm server` (integracion con Open WebUI, Cursor y otras aplicaciones).
- Ejecucion nativa en Apple Silicon mediante MLX, con cache KV cuantizada.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Reescritura de memorandos y correos de trabajo: el modelo recibe un borrador generado por IA y lo reformula manteniendo los datos y las cifras, gracias a su retencion reportada de numeros y fechas.
- Redaccion academica de estudiantes: convierte textos de estilo sintetico en prosa mas natural conservando la estructura de parrafos y el registro original.
- Explicaciones tecnicas y articulos de blog: reescribe documentos tecnicos para reducir marcas de estilo generativo sin alterar el contenido factual.
- Aplicaciones de escritura integradas: mediante el servidor compatible con OpenAI de `mlx_lm`, se conecta a frentes como Open WebUI o Cursor para reescribir textos desde la interfaz de usuario.
- Procesamiento local confidencial: al ejecutarse en Apple Silicon sin conexion externa, permite reescribir documentos sensibles en el dispositivo, sin enviar content al proveedor.
- Flujo de edicion en lote: la CLI de `mlx_lm generate` permite procesar borradores con parametros de muestreo certificados (temp 0.95, top-p 0.96, min-p 0.020) de forma reproducible.
- Revision estilistica previa a publicacion: combinado con el detector EcoSlop del mismo ecosistema, permite verificar la naturalidad de un texto antes de su publicacion.

## Benchmarks y rendimiento

Evaluacion sobre 64 borradores generados por IA, estrictamente separados del entrenamiento, en un solo paso (K=1). La puntuacion se realizo con el detector propio de ecogpt/dualdet-v3-9b, que el autor califica como sustituto calibrado de GPTZero 5.0b y Pangram 4.1; no son puntuaciones de API de terceros en vivo.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Mediana ratio longitud | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (MLX 8-bit) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

El mini 9B supera al modelo profesor en las seis metricas reportadas, incluyendo una reduccion de la deriva de longitud (0.998x frente a 0.956x) y una mejor retencion numerica. No se publican resultados comparativos con otros modelos de reescritura externos al ecosistema EcoGPT.

## Requisitos de hardware

- Inferencia mediante MLX en Apple Silicon: el autor recomienda Macs con 16-24 GB o mas de memoria unificada; los pesos 8-bit ocupan 9.53 GB.
- Variante 4-bit disponible por el autor (ecogpt/humanizer-mini-9b-MLX-4bit), con 5.5 GB pico y 48.8 tok/s en M5 Pro segun el autor.
- No se mencionan GPU NVIDIA ni despliegue en CUDA.
- Despliegue: CLI de `mlx_lm generate`, servidor compatible con OpenAI de `mlx_lm server` y la aplicacion LM Studio (backend MLX en macOS).
- Optimizaciones recomendadas: `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`, junto con cache KV cuantizada (`--kv-bits 8` o `4` con `--quantized-kv-start 0`) para reducir la memoria de documentos largos.
- No se dispone de datos de latencia o throughput para la variante 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B MLX 8-bit | ~9B denso | No disponible | Strict 32.8% en suite del autor | mrl | Hugging Face, MLX |
| EcoHuman-1-FP8 (profesor) | 122.6B | No disponible | Strict 20.3% en suite del autor | mrl | Hugging Face, FP8 |
| EcoHuman Mini 9B MLX 4-bit | ~9B denso | No disponible | No disponible | mrl | Hugging Face, MLX |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | Hugging Face |

No se han encontrado comparaciones externas con otros modelos de humanizacion en la informacion disponible; los datos de rendimiento proceden unicamente de la evaluacion propia del autor.

## Limitaciones y advertencias

- La evaluacion del rendimiento se realizo con un detector propio (dualdet-v3-9b) calibrado como sustituto, no con las APIs de GPTZero o Pangram en vivo; los resultados pueden no ser extrapolables a esos servicios.
- Solo soporta ingles; no se documenta capacidad multilingue.
- La longitud maxima de contexto no esta publicada.
- La licencia "mrl" es clasificada como "other", por lo que deben revisarse sus terminos antes de un uso comercial o de redistribucion.
- El recuento de parametros no esta verificado (etiqueta de Hugging Face).
- Es un modelo de reescritura: no esta destinado a tareas generales de razonamiento, generacion de codigo ni recuperacion de hechos, y puede alucinar contenido en usos fuera de su proposito.
- No se documentan sesgos especificos, aunque, como modelo derivado de Qwen3.5 entrenado en ingles, puede heredar sesgos del modelo base.
- La instruccion de reescritura esta integrada en chat_template.jinja; si el cliente no aplica la plantilla, el autor indica reelaborar el mensaje manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Detector dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Detector dualdet-v3-9b MLX 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Detector dualdet-v3-9b MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Variante mini-14b MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Variante mini-14b MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante mini-27b MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Variante mini-27b MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Variante v195b MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Pull request de MLX sobre atencion de ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Sitio de EcoGPT: https://ecogpt.com/
- Sitio de EcoGPT (frances): https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- Acerca de ecogpt.co: https://www.ecogpt.co/about
