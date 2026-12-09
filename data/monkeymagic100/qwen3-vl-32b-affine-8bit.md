# MonkeyMagic100/qwen3-vl-32b-affine-8bit

## Resumen

`MonkeyMagic100/qwen3-vl-32b-affine-8bit` es una distribucion no oficial del codificador de condicionamiento (text encoder y vision encoder) Qwen3-VL-32B, empaquetado en cuantizacion afin de 8 bits para su uso con el modelo de generacion de video MiniMax H3. No se trata de un modelo de chat ni de un checkpoint estandar de Transformers: es un componente intermedio que transforma texto e imagen en embeddings que alimentan al generador de video MiniMax-H3. El autor, MonkeyMagic100, publica el paquete ya convertido para evitar que el usuario tenga que descargar el codificador en BF16 y cuantizarlo localmente.

El paquete contiene 25.753.095.920 parametros en safetensors (28,7 GB de repositorio), con una torre de texto de 50 capas y tamano oculto 5120. De las matrices del codificador, 350 estan cuantizadas en 8 bits con esquema afin por grupos de 64 (cuatro codigos sin signo empaquetados por valor U32, con escalas y sesgos en FP16), mientras que otros 552 tensores, incluidos los componentes de vision y embeddings retenidos, permanecen en BF16.

Su relevancia es practica: permite ejecutar el pipeline de MiniMax H3 en hardware con memoria limitada (validado en un Apple M5 Pro con 48 GiB de RAM) sin renunciar al codificador de 32B. La licencia declarada es Apache 2.0, heredada del codificador Qwen3-VL original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador multimodal Qwen3-VL: torre de texto de 50 capas, hidden size 5120, mas vision encoder) |
| Parametros totales | 25.753.095.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin por grupos de 64 (350 matrices); BF16 para 552 tensores (vision y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis shards) con config, index, tokenizer, `manifest.json`, LICENSE y NOTICE |

## Arquitectura y entrenamiento

El modelo subyacente es el codificador Qwen3-VL-32B distribuido dentro de MiniMaxAI/MiniMax-H3. La torre de texto consta de 50 capas con hidden size 5120. La cuantizacion es afin de 8 bits en grupos de 64: cada grupo almacena cuatro codigos sin signo empaquetados en un valor U32, junto con escalas y sesgos en FP16, y la reconstruccion se realiza como `code * scale + bias` por grupo. No se trata del formato INT8 ConvRot del upstream, por lo que requiere un loader compatible con cuantizacion afin.

El paquete preserva la conversion existente del codificador en lugar de recuantizarlo para la publicacion; la revision original de conversion no quedo registrada en la instantanea disponible, y la identidad de la release se garantiza mediante valores SHA-256 por fichero en `manifest.json`. No se documentan en la informacion disponible datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO, ya que este repositorio es una redistribucion cuantizada y no un entrenamiento nuevo. La validacion funcional reportada es limitada: codificacion de texto completa de 50 capas y una generacion texto-a-video de 640 × 352, seis pasos y semilla 11 en un Apple M5 Pro con 48 GiB de RAM, con decodificacion correcta de video y audio.

## Capacidades

- Codificacion de texto: transforma prompts en embeddings de condicionamiento para el generador de video MiniMax H3.
- Codificacion de vision: conserva los componentes de vision encoder en BF16 para el procesamiento de entradas visuales del pipeline.
- Integracion en pipelines de generacion de video texto-a-video con el modelo MiniMax H3.
- Ejecucion en Apple Silicon: disenado y validado para entornos con memoria unificada (M5 Pro, 48 GiB).
- Carga mediante loader compatible con cuantizacion afin de 8 bits; no se declara compatibilidad con otras aplicaciones.
- No es un modelo de chat, de razonamiento ni de generacion de texto autonomo; no se documentan capacidades de tool calling, agentes ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de video texto-a-video con MiniMax H3 en equipos Apple Silicon: el paquete permite ejecutar el pipeline completo en un M5 Pro con 48 GiB de RAM sin descargar previamente el codificador BF16 ni convertirlo localmente.
- Despliegue reproducible de pipelines de video: al incluir `manifest.json` con SHA-256 por fichero, se puede verificar la integridad de los seis shards y de los ficheros de configuracion en entornos de produccion o CI.
- Prototipado en estaciones de trabajo con memoria unificada: la cuantizacion de 8 bits reduce la huella del codificador de 32B, lo que facilita iterar sobre prompts y parametros de muestreo en hardware de consumo profesional.
- Distribucion interna de dependencias: equipos que ya usan MiniMax H3 pueden empaquetar este codificador en sus catalogos de descarga para evitar pasos manuales de conversion.
- Investigacion sobre cuantizacion afin: sirve como referencia para comparar el esquema de 8 bits por grupos de 64 frente al BF16 o al INT8 ConvRot en tareas de condicionamiento multimodal.
- Evaluacion de calidad de generacion condicionada: permite medir como afecta la cuantizacion del text encoder a la fidelidad prompt-video en el pipeline H3, manteniendo el resto de componentes sin cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia funcional reportada es la generacion de un video de 640 × 352, seis pasos y semilla 11 en un Apple M5 Pro con 48 GiB de RAM, sin metricas de calidad, latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 28,7 GB; se requiere memoria suficiente para cargar los seis shards y el resto del pipeline de MiniMax H3 (VAE y generador no incluidos).
- Validado en Apple M5 Pro con 48 GiB de memoria unificada.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; la compatibilidad con CUDA no esta confirmada.
- GPU de consumo: no hay datos que confirmen su funcionamiento en RTX 4090 u otras tarjetas consumer.
- Despliegue: requiere un loader que soporte cuantizacion afin de 8 bits con escalas y sesgos FP16; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonkeyMagic100/qwen3-vl-32b-affine-8bit | 25,75 B | no disponible | 8 bits afin (grupos de 64) + BF16 parcial | Apache 2.0 | Hugging Face, 29 descargas |
| Codificador Qwen3-VL-32B en BF16 (via MiniMaxAI/MiniMax-H3) | no disponible | no disponible | BF16 | Apache 2.0 (segun nota de MiniMax) | Hugging Face |
| Formato INT8 ConvRot del upstream | no disponible | no disponible | INT8 ConvRot | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: no genera video, audio ni texto de forma autonoma; solo produce embeddings de condicionamiento para MiniMax H3.
- No es un checkpoint estandar de Transformers: requiere un loader compatible con cuantizacion afin de 8 bits; la compatibilidad con otras aplicaciones no esta garantizada.
- El formato no es el INT8 ConvRot del upstream, lo que impide intercambiarlo directamente con herramientas que esperen ese esquema.
- Validacion muy limitada: una sola generacion de video en un unico hardware; no constituye una cualificacion amplia de calidad, hardware o rendimiento.
- Las aplicaciones que usan la ruta de instalacion BF16 necesitan un catalogo de descarga actualizado para seleccionar este paquete automaticamente.
- La revision original de conversion no esta registrada; la trazabilidad depende de los SHA-256 de `manifest.json`.
- No hay datos sobre sesgos, alucinacion, cobertura idiomatica ni longitud de contexto.
- La licencia Apache 2.0 cubre el codificador Qwen3-VL, pero el generador de video y los VAE de MiniMax no estan incluidos y conservan sus propios terminos; verificar antes de uso comercial del pipeline completo.
- No se implica el respaldo de los autores upstream (Qwen o MiniMax).

## Enlaces

- Hugging Face: https://huggingface.co/MonkeyMagic100/qwen3-vl-32b-affine-8bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Nota de licencia del codificador de MiniMax: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Licencia de Qwen3-VL: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
