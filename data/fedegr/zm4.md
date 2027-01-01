# fedegr/zm4

## Resumen

`fedegr/zm4` es un modelo de decision publicado por el usuario fedegr en el Hub de Hugging Face, presentado como el "cuerpo de decision" de Zils d3-mini. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-4B, entrenado sobre items de decision redactados especificamente para este ajuste, segun la informacion disponible. El repositorio incluye etiquetas que lo clasifican como `zils`, `d3-mini` y `decision-model`, lo que apunta a un uso como cabecera o componente de toma de decisiones dentro de un pipeline mayor denominado Zils d3-mini.

El modelo ocupa aproximadamente 4.539 millones de parametros y un repositorio de 9,1 GB en formato safetensors. La model card publicada es minima, por lo que buena parte de las especificaciones (contexto, cuantizaciones, idiomas) figuran como no disponibles. La relevancia actual es acotada: es un experimento muy reciente (creado el 31 de diciembre de 2026), sin descargas ni likes, y que solo hereda las capacidades del base en la medida en que el fine-tune no las degrade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune directo de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parametros. No se publica informacion sobre la arquitectura especifica del base (configuracion de atencion, numero de capas, heads o si emplea alguna innovacion como GQA), ni sobre la ventana de contexto mantenida tras el ajuste.

En cuanto al entrenamiento, la model card indica que se trata de un fine-tune del "Zils d3-mini weekly soup (2026-w53)" sobre "newly written decision items". Esto sugiere un proceso de entrenamiento incremental por lotes que, cada semana, incorpora nuevos items etiquetados; sin embargo, no se detalla el numero de tokens, la composicion del dataset de decision, el uso de RLHF/DPO, el regimen de mezcla o cualquier tecnica de cuantizacion durante el entrenamiento.

## Capacidades

- Generacion de texto y toma de decisiones: el proposito declarado es actuar como componente de decision, heredando la capacidad de generacion del base.
- Razonamiento multi-paso, codigo y matematicas: no disponible; la model card no detalla si el fine-tune conserva estas capacidades del base Qwen.
- Tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo de pensamiento (etiquetas think) o vision: no disponible.

## Casos de uso

- Clasificacion de decisiones en un pipeline Zils: el modelo se integra como "cuerpo de decision" dentro de Zils d3-mini, recibiendo items y devolviendo una etiqueta o eleccion. Es el uso al que apunta la model card.
- Enrutamiento de solicitudes: en un sistema multi-modelo se podria usar para decidir a que componente enviar una consulta, al ser un modelo de 4.500 M de parametros.
- Aprendizaje por lotes semanales: el esquema "weekly soup" documentado sugiere su uso como base actualizable periodicamente, incorporando nuevos items de decision cada semana.
- Prototipado de clasificadores de decision: por su tamano contenido, es viable ejecutarlo en una GPU de consumo para experimentar antes de escalar a modelos mayores.
- Demostraciones de investigacion en ajuste fino: sirve como ejemplo de fine-tune sobre un modelo abierto bajo licencia Apache-2.0.
- Evaluacion comparativa de tecnicas de soup/ensemble: la referencia a un "soup" semanal lo hace util como caso de estudio en tecnicas de mezcla de pesos.
- Integracion en entornos con recursos limitados: al ser de tamano 4B, puede desplegarse en una unica GPU de gama media una vez cuantizado (sujeto a disponibilidad de cuantizaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16/fp16 (4.539 millones de parametros a 2 bytes por parametro mas overhead), alrededor de 4-5 GB en cuantizacion 4 bits y 2-3 GB en cuantizacion 8 bits.
- GPU recomendadas: A100 40 GB, H100, L4 24 GB y RTX 4090 24 GB para bf16; para cuantizaciones 4 bits, tarjetas con 8 GB o menos pueden ser suficientes.
- Cabe en GPU de consumo: si, en tarjetas de 10-12 GB o superiores en bf16 (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB) y en tarjetas de 8 GB en cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (sujeto a que existan conversiones GGUF publicadas; no se listan en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fedegr/zm4 | 4.539 M | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | no disponible | no disponible en esta ficha | Hugging Face |
| Modelos de decision tipo reward/classifier de ~4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de modelos equivalentes concretos en la informacion proporcionada. Como referencia estructural, el modelo hereda el tamano y la licencia del base Qwen/Qwen3.5-4B; el valor anadido queda restringido a los items de decision del ajuste.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, sesgos, idioma, contexto ni evaluacion.
- Riesgo de alucinacion: al ser un fine-tune sobre un modelo de 4B y con dataset de decision no verificado, no hay garantia de calibracion ni de consistencia en las decisiones.
- Sin validacion externa: cero descargas y cero likes; el modelo es un experimento reciente (31 de diciembre de 2026) sin evidencia de robustez en produccion.
- Idioma no declarado: aunque el base podria soportar varios idiomas, el ajuste podria degradar el rendimiento fuera del idioma de los items de decision.
- Sujeto a los terminos del modelo base: la licencia Apache-2.0 del fine-tune no elimina las condiciones de Qwen/Qwen3.5-4B; revisar su licencia y politica de uso antes de desplegar.
- "Weekly soup" sin documentacion: no se especifica que componentes se mezclaron ni con que pesos; la reproducibilidad no esta garantizada.
- No recomendado para decisiones criticas sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zm4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
