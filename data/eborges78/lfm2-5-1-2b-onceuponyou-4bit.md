# eborges78/LFM2.5-1.2B-OnceUponYou-4bit

## Resumen

LFM2.5-1.2B-OnceUponYou-4bit es un modelo de generacion de texto conversacional derivado de la familia LFM2.5, publicado por el usuario eborges78 en Hugging Face y ajustado para narracion de historias ("tell stories", segun el enlace de la model card). El repositorio contiene una version cuantizada a 4 bits en formato MLX, orientada a ejecucion en hardware Apple Silicon.

El modelo esta etiquetado como `lfm2` y `text-generation`, con licencia no disponible en la informacion proporcionada y soporte declarado unicamente para ingles. Su relevancia radica en que empaqueta un modelo de 1,2B de parametros en 4 bits (0,7 GB de repo) para despliegue local en dispositivos de consumo Apple, un caso de uso creciente para asistentes y generacion creativa sin conexion.

El autor documenta el proceso de entrenamiento en un articulo externo titulado "Teaching a pocket-sized AI to tell stories", que enlaza desde la model card. No se dispone de detalles sobre arquitectura interna, dataset o evaluaciones en la informacion facilitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `lfm2` en el repo) |
| Parametros totales | 1,2B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo mas alla de la etiqueta `lfm2` y de su naturaleza de modelo de generacion de texto. No se especifica si emplea atencion lineal, SSM o un transformer convencional, ni el numero de capas, dimensiones o cabezas.

Segun la model card, el modelo fue entrenado con un enfoque orientado a la narracion de historias, documentado en el blog del autor "Teaching a pocket-sized AI to tell stories". No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni innovaciones tecnicas concretas. El modelo es un ajuste/derivado del 1,2B de LFM2.5 cuantizado a 4 bits para MLX.

## Capacidades

- Generacion de texto conversacional orientada a narracion de historias.
- Conversacion multi-turno con estilo narrativo (segun el nombre y el blog del autor).
- Generacion de texto en ingles unicamente (idioma declarado: en).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.
- Vision o audio: no disponible (pipeline `text-generation`, solo texto).

## Casos de uso

- Narracion interactiva de historias: el modelo se uso para generar cuentos y ficcion conversacional, su proposito declarado segun el nombre y el blog del autor.
- Asistente creativo local en Apple Silicon: gracias a su cuantizacion 4-bit MLX y 0,7 GB de repo, puede ejecutarse en Macs de consumo para escritura asistida sin conexion.
- Generacion de ficcion por fases para escritores: conversaciones multi-turno para desarrollar personajes, tramas y escenas, manteniendo contexto dentro de la ventana (longitud no disponible).
- Chatbot de entretenimiento en aplicaciones moviles Apple: integrable via MLX para experiencias de cuentacuentos o juegos de rol en ingles.
- Prototipado rapido de pipelines conversacionales: su tamano reducido permite iterar localmente en desarrollo antes de escalar a modelos mayores.
- Demos educativas de fine-tuning y cuantizacion: el repositorio sirve como ejemplo de modelo LFM2.5 1,2B ajustado y cuantizado a 4 bits en MLX para aprender el flujo completo.
- Generacion de prompts creativos en lotes: dada su velocidad esperada en MLX, puede generar variaciones estilisticas de historias en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repo de 0,7 GB en 4-bit MLX: la VRAM/ memoria unificada necesaria para inferencia es compatible con equipos Apple Silicon de consumo (por ejemplo, MacBook Air/Pro con 8 GB o mas de memoria unificada); no se han publicado cifras oficiales de VRAM.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no esta pensado para GPUs NVIDIA.
- GPU de consumo NVIDIA: no directamente compatible con MLX; requeriria conversion a otro formato (no documentada).
- Opciones de despliegue: libreria `mlx` (MLX de Apple). No se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-OnceUponYou-4bit | 1,2B (no verificado) | no disponible | no disponible | MLX 4-bit | solo MLX/Apple Silicon |
| Base LFM2.5 1,2B (referencia de familia) | 1,2B | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para generacion multilingue.
- Licencia no disponible: no se puede confirmar el uso comercial ni redistribucion; contactar con el autor antes de produccion.
- Recuento de parametros sin verificar segun la propia informacion: no inferir VRAM ni tamanos exactos a partir de el.
- Modelo ajustado para narracion de historias: puede no ser adecuado para tareas de codigo, matematicas o razonamiento estricto.
- Riesgo de alucinacion propio de modelos pequenos (1,2B) y de generacion creativa; revisar salidas en produccion.
- Formato MLX exclusivo de Apple Silicon: no desplieganble directamente en GPU NVIDIA ni en servidores x86 convencionales.
- Descargas muy bajas (6) y 0 likes en el momento de la ficha: ecosistema reducido, poca validacion comunitaria.
- Sin datos de contexto: cuidado con conversaciones largas, ya que la ventana efectiva no esta documentada.
- No se documentan politicas de seguridad, alineamiento ni sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/eborges78/LFM2.5-1.2B-OnceUponYou-4bit
- Blog del autor sobre el entrenamiento: https://www.eborges.fr/tiny-ai-tells-stories/
