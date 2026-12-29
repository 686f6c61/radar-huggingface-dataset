# FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4

## Resumen

Gemma-3-12B-Text-Encoder-INT8-INT4 es una version cuantizada a INT8 e INT4 del text encoder del modelo de video LTX-2.3, derivada directamente de los pesos bf16 originales de google/gemma-3-12b-it. La publica el usuario FrugalSDCPP y esta pensada para alimentar el flujo de trabajo de FrugalSDCPP, una herramienta de generacion de video con stable-diffusion.cpp. Su funcion no es conversacional: se utiliza para leer el prompt de texto que condiciona al modelo de difusion.

Las dos variantes reducen el modelo base de 24,38 GB (bf16) a 13,50 GB en INT8 y 8,05 GB en INT4, lo que permite ejecutar el encoder en equipos con menos VRAM. La cuantizacion se hizo desde los pesos originales, no desde una copia ya comprimida, y emplea el layout `comfy_quant` de ComfyUI.

Es relevante porque permite abaratar el componente de texto de un pipeline de difusion sin depender de pesos en coma flotante completa, a costa de renunciar al uso conversacional del modelo y a la comprobacion en frameworks distintos de FrugalSDCPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base google/gemma-3-12b-it; arquitectura interna no detallada por el autor) |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 y INT4 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors con layout `comfy_quant` (convrot) de ComfyUI |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del text encoder original del modelo de video LTX-2.3, que a su vez se basa en google/gemma-3-12b-it. El autor indica que los pesos INT8 e INT4 se obtuvieron directamente desde el safetensors bf16 original de 24,38 GB (repackaged por Comfy-Org), en lugar de partir de una version ya en fp8 o similar. Las dos variantes disponibles son `gemma_3_12B_it_fsdcpp_int8.safetensors` (13,50 GB) y `gemma_3_12B_it_fsdcpp_int4.safetensors` (8,05 GB), con sumas de comprobacion en `SHA256SUMS`.

No hay informacion sobre detalles de entrenamiento adicionales, composicion del dataset ni si hubo RLHF o DPO despues de la conversion. La conversa no añade entrenamiento: solo comprime los pesos y los formatea para FrugalSDCPP y ComfyUI. El autor advierte explicitamente que no se trata de un modelo de chat y que no es un lanzamiento oficial de los autores originales.

## Capacidades

- Lectura de prompts de texto como text encoder para el modelo de difusion de video LTX-2.3.
- Inferencia en dos niveles de compresion: INT8 (mas fiel al original) e INT4 (menor, orientado a equipos con 32 GB de RAM).
- Compatibilidad exclusiva verificada con FrugalSDCPP y con el formato `comfy_quant` de ComfyUI.
- No es un modelo conversacional: no se recomienda su uso para generacion de texto abierta, razonamiento ni asistencia multi-turno.
- No se describen en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Condicionamiento textual en generacion de video: se emplea como encoder del prompt dentro de FrugalSDCPP al seleccionar el modelo LTX-2.3, sustituyendo al safetensors bf16 de 24,38 GB.
- Despliegue en equipos con poca VRAM: la version INT4 (8,05 GB) permite ejecutar el encoder en estaciones con 32 GB de RAM, mientras que la INT8 (13,50 GB) se reserva para entornos con mas memoria disponible.
- Integracion en ComfyUI: los archivos usan el layout `comfy_quant`, por lo que encajan en flujos de trabajo que ya gestionan ese formato.
- Reproduccion de un pipeline de generacion local sin servicios externos: al cargar el encoder desde `models/text_encoders`, FrugalSDCPP lo detecta automaticamente al elegir LTX-2.3.
- Comparativa de calidad de cuantizacion: el par INT8/INT4 permite evaluar la perdida de fidelidad frente al bf16 original en la condicion de prompts de video.
- Empaquetado de modelos para distribucion: los tamaños reducidos y las sumas SHA256 facilitan distribuir pesos verificables en flujos de trabajo reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Los tamaños de los ficheros (13,50 GB INT8 y 8,05 GB INT4) dan una cota inferior del espacio necesario en disco; la VRAM real de inferencia no se detalla.
- GPU recomendadas: no disponible. El autor solo precisa que la variante INT4 esta pensada para un PC con 32 GB de RAM.
- Compatibilidad con GPU de consumo: no confirmada. No se especifica si el modelo cabe en tarjetas consumer concretas.
- Opciones de despliegue: FrugalSDCPP (Windows y Linux, version 0.3.0 o posterior) y flujos de ComfyUI que soporten el layout `comfy_quant`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-12B-Text-Encoder-INT8-INT4 | 12B | no disponible | Sin benchmarks publicados | Gemma Terms | Hugging Face (descargas 0, likes 0) |
| google/gemma-3-12b-it (base) | 12B | no disponible | No consta en esta informacion | Gemma Terms | Modelo oficial de Google |
| safetensors bf16 LTX-2.3 (Comfy-Org) | 12B | no disponible | No consta en esta informacion | Gemma Terms | Comfy-Org |

## Limitaciones y advertencias

- La pagina es nueva: en el momento de la publicacion los ficheros INT8 e INT4 se estaban subiendo y podrian no estar disponibles todavia.
- El modelo no es un chat model: su uso fuera del encoder de LTX-2.3 no esta soportado ni documentado.
- La comprobacion se realizo unicamente en FrugalSDCPP; no se garantiza su funcionamiento en ComfyUI ni en otros frameworks, aunque el layout sea `comfy_quant`.
- El autor aclara que no es un lanzamiento oficial de Google ni de los autores del modelo original, y que no cuenta con su respaldo.
- Uso comercial restringido: se aplica la seccion 3.2 de los Gemma Terms of Use, incluida la Gemma Prohibited Use Policy; hay que distribuir tambien `LICENSE` y `NOTICE`.
- Los pesos se ofrecen "as is", sin garantia, con los descargos de responsabilidad aplicables a los autores originales.
- No hay datos sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni rendimiento real de las cuantizaciones.
- El README del autor contiene un aviso de que el contenido se estaba elevando; cualquier valor de esta ficha puede cambiar en futuras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Text encoder original en Comfy-Org: https://huggingface.co/Comfy-Org/ltx-2/tree/main/split_files/text_encoders
- Modelo de video: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4
- Repositorio: https://github.com/Rogala/FrugalSDCPP
- Terminos de licencia Gemma: https://gemma.ai/resources/terms/
