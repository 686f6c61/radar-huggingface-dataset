# Dr8g0nZ/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo de lenguaje y vision de clase 2B desarrollado por el equipo Qwen (Alibaba), distribuido en formato Transformers safetensors con plantilla de chat y configuraciones de preprocesado de imagen y video. La ficha que nos ocupa corresponde a un espejo (mirror) publicado por el usuario Dr8g0nZ en Hugging Face, que replica los pesos del modelo original sin anadir cambios ni derechos adicionales.

El modelo resuelve tareas de generacion de texto y comprension de imagen y video (pipeline image-text-to-text) con un tamano de 2.274.069.824 parametros, lo que lo situa en el rango de modelos pequenos aptos para despliegue en GPU de consumo o en la nube. Su relevancia actual radica en que ofrece capacidades multimodales con una huella de memoria reducida y licencia Apache 2.0, lo que facilita su integracion en aplicaciones de produccion.

La informacion disponible proviene de los metadatos del Hub y de la model card del espejo, que remite a la documentacion oficial de Qwen/Qwen3.5-2B para detalles tecnicos y de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen/video); detalles de arquitectura no disponibles |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (no incluye GGUF ni adaptadores) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo vision-lenguaje post-entrenado de clase 2B, distribuido en formato Transformers safetensors e identificado como fine-tuning del modelo base Qwen/Qwen3.5-2B-Base. La model card del espejo no detalla la arquitectura interna (tipo de atencion, capas, dimensiones de embedding), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El repositorio incluye plantilla de chat y configuraciones de preprocesado de imagen y video, lo que confirma el soporte multimodal. No se incluye informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Para obtener estos detalles habria que consultar la documentacion oficial del modelo original en Qwen/Qwen3.5-2B.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Procesamiento de video segun las configuraciones de preprocesado incluidas en el repositorio.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.
- Capacidades de codigo y matematicas: no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar dialogos en los que el usuario adjunta imagenes y formula preguntas sobre ellas, gracias a su pipeline image-text-to-text y su plantilla de chat integrada.
- Analisis automatico de imagenes en aplicaciones de accesibilidad: generacion de descripciones textuales de imagenes para lectores de pantalla o sistemas de asistencia, aprovechando el tamano reducido del modelo para despliegue en entornos con recursos limitados.
- Procesamiento de video para resumenes: las configuraciones de preprocesado de video permiten alimentar clips y obtener descripciones o resumenes del contenido, util en herramientas de catalogacion de archivos audiovisuales.
- Clasificacion y moderacion de contenido visual: el modelo puede describir y etiquetar imagenes en flujos de moderacion, con la ventaja de que su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Prototipado rapido de aplicaciones multimodales: al ser un modelo de 2,27 B de parametros en safetensors, es adecuado para experimentacion en cuadernos de Transformers y entornos de desarrollo con GPU de consumo.
- Integracion en pipelines de atencion al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos de productos enviadas por el usuario y responder preguntas sobre ellas en conversaciones multi-turno, siempre que la ventana de contexto del modelo lo permita (dato no disponible).
- Base para fine-tuning especifico: al estar etiquetado como fine-tuning de Qwen/Qwen3.5-2B-Base y con licencia permisiva, puede servir como punto de partida para ajustes en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,57 GB en safetensors (pesos en precision completa o media, no especificada). En FP16 se estiman aproximadamente 4,5 GB de pesos mas memoria de activaciones; en cuantizacion de 8 bits o 4 bits (no incluida en el repo) se reduciria a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 3090 o RTX 4090) y con GPU de centro de datos (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, con los 4,57 GB de pesos en FP16 cabe en GPU con 8 GB o mas de VRAM, aunque el margen para activaciones y contexto dependera de la longitud de secuencia.
- Opciones de despliegue: Transformers (libreria declarada en el repositorio). No se incluye GGUF, por lo que llama.cpp u Ollama requeririan una conversion previa. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base Qwen/Qwen3.5-2B-Base, del que este espejo deriva, y el modelo original Qwen/Qwen3.5-2B, cuya documentacion oficial es la fuente autorizada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dr8g0nZ/Qwen3.5-2B (este espejo) | 2,27 B | No disponible | Apache 2.0 | Hugging Face (espejo) |
| Qwen/Qwen3.5-2B (original) | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face (upstream) |
| Qwen/Qwen3.5-2B-Base (base) | No disponible en esta ficha | No disponible | No disponible | Hugging Face (upstream) |

## Limitaciones y advertencias

- Este repositorio es un espejo personal creado por Dr8g0nZ; no anade mejoras ni derechos y puede no estar actualizado respecto al modelo original. Se recomienda usar Qwen/Qwen3.5-2B salvo que se necesite especificamente esta copia auditada.
- No se incluyen pesos cuantizados (GGUF) ni adaptadores, lo que limita el despliegue directo en dispositivos con poca memoria sin conversion previa.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en conversaciones largas o documentos extensos.
- Los idiomas soportados no estan confirmados; no se puede asegurar un rendimiento uniforme fuera del idioma principal del modelo.
- No hay datos de benchmarks publicados en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas sin consultar la documentacion oficial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 2B, cabe esperar limitaciones propias de su escala, pero no hay evidencia concreta en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones exactas se rigen por el archivo LICENSE del repositorio upstream.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Dr8g0nZ/Qwen3.5-2B
- Modelo original (upstream): https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
