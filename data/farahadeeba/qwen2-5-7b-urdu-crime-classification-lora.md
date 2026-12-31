# farahadeeba/qwen2.5-7b-urdu-crime-classification-lora

## Resumen

`farahadeeba/qwen2.5-7b-urdu-crime-classification-lora` es un adaptador QLoRA sobre el modelo base Qwen/Qwen2.5-7B-Instruct, entrenado para clasificar eventos delictivos en articulos de prensa en urdu procedentes de Pakistan. Lo desarrolla un equipo academico vinculado a la publicacion de Iqbal, Yousuf y Adeeba en Applied Sciences (2026), y resuelve una tarea de clasificacion multi-etiqueta sobre siete categorias (`Murder`, `Robbery`, `Sexual Assault`, `Suicide`, `Terrorist Attack`, `Kidnapping` y `Other`) a partir de texto no estructurado.

El interes practico esta en que el urdu es un idioma de bajos recursos y la extraccion automatica de eventos desde prensa local apenas tiene modelos ajustados disponibles. Al publicarse como adaptador PEFT de unos 0,7 GB sobre un transformer de 7.000 millones de parametros con 2048 tokens de contexto, se puede servir con infraestructura modesta reutilizando el modelo base cuantizado en 4 bits.

El adaptador se libera con licencia Apache 2.0, reporta un micro-F1 de 0,92 sobre un conjunto de test de 9.835 articulos en urdu, y su uso previsto es la extraccion estructurada de etiquetas delictivas para investigacion en criminologia computacional y analitica de prensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre Qwen2.5-7B-Instruct |
| Parametros totales | Adaptador LoRA de rango 64 sobre los 7.000 millones de parametros del modelo base |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia usada en el ajuste) |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento (BitsAndBytes); inferencia no especificada mas alla de la carga 4-bit del ejemplo |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (safetensors) |

## Arquitectura y entrenamiento

El adaptador se anade sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El ajuste se realizo con QLoRA: el modelo base se cuantiza a 4 bits y se insertan matrices LoRA de rango 64 y alpha 128 con dropout 0,1 en los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento uso longitud maxima de 2048 tokens, 3 epocas, learning rate de 1e-4, batch de 2 por GPU con acumulacion de gradiente de 4, optimizador Paged AdamW en 8 bits y precision BF16. El checkpoint publicado corresponde al paso 5500.

Los datos provienen de articulos de prensa en urdu recopilados de los medios pakistanies Daily Pakistan, Dunya News, Urdu Point, Nawa-i-Waqt y City42. El etiquetado inicial se realizo con un enfoque basado en BERT y fue verificado manualmente. No se indica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta de eventos delictivos en articulos de prensa en urdu, con salida como lista separada por comas y sin texto adicional.
- Generacion de texto y conversacion heredadas del modelo base Qwen2.5-7B-Instruct.
- Soporte de plantillas de chat (`apply_chat_template`) con roles system y user.
- Capacidad multilingue limitada en la practica al urdu, segun la informacion disponible.
- No se documenta soporte especifico de tool calling, agentes, vision, audio ni modo de razonamiento en la model card del adaptador.

## Casos de uso

- Monitorizacion de prensa local: procesar lotes diarios de articulos en urdu de medios pakistanies y obtener de forma automatica las etiquetas delictivas por pieza, facilitando paneles de seguimiento de eventos violentos.
- Investigacion en criminologia computacional: construir series temporales de conteo por categoria delictiva a partir de corpus de articulos, base para estudios de tendencias y prediccion.
- Analisis epidemiologico de cobertura mediatica: comparar la frecuencia relativa de categorias como `Kidnapping` o `Sexual Assault` entre medios, usando el parcheo por `Other` para separar articulos no delictivos.
- Etiquetado asistido de datasets en urdu: usar el modelo como pre-anotador en un pipeline de generacion de datasets etiquetados, reduciendo el coste de anotacion manual y reservando la revision humana para validacion.
- Filtrado y enrutado de contenido en agregadores de noticias: enrutar articulos hacia secciones especificas (sucesos, terrorismo) combinando la salida multi-etiqueta con reglas del sistema.
- Servicios de analitica para organizaciones de derechos humanos o seguridad publica: cuantificar la presencia de determinados tipos de delito en la cobertura informativa regional, sabiendo que la salida refleja cobertura mediatica y no estadistica oficial.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test en urdu (n = 9.835):

| Metrica | Valor |
|---|---|
| Exact match | 0,91 |
| Precision | 0,93 |
| Recall | 0,91 |
| Micro-F1 | 0,92 |
| Macro-F1 | 0,87 |
| IoU | 0,92 |
| Errores de parseo | 0 % |

No se han publicado resultados de comparacion con otros modelos en la informacion disponible; la model card remite al articulo para resultados por clase.

## Requisitos de hardware

- VRAM para inferencia del adaptador sobre el modelo base en 4 bits: aproximadamente 5-6 GB para los pesos, con margen adicional para el contexto y la cache KV; la model card no publica cifras exactas.
- En BF16 sin cuantizar el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 15 GB de VRAM.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para BF16; una RTX 3090 o RTX 4080 es suficiente con la carga 4-bit del ejemplo.
- Cabe en GPUs consumer de 8 GB o superiores si se emplea la cuantizacion 4-bit (BitsAndBytes) mostrada en el uso de ejemplo.
- Opciones de despliegue: transformers con peft y BitsAndBytes; vLLM y TGI pueden servir adaptadores LoRA, pero las demos concretas del autor no las documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado principal | Licencia |
|---|---|---|---|---|---|
| farahadeeba/qwen2.5-7b-urdu-crime-classification-lora | LoRA sobre Qwen2.5-7B-Instruct | 7B (adaptador rango 64) | 2048 | Micro-F1 0,92 en urdu | Apache 2.0 |
| Qwen/Qwen2.5-7B-Instruct | Modelo base generalista | 7B | 32K | No disponible para esta tarea | Apache 2.0 |
| Otros modelos ajustados en urdu para clasificacion | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas especificas para clasificacion de noticias delictivas en urdu no esta disponible en la informacion consultada.

## Limitaciones y advertencias

- Los datos de entrenamiento son noticias pakistanies, por lo que las categorias reflejan la cobertura mediatica y no estadisticas oficiales de delincuencia.
- No se ha evaluado sobre otros dominios (redes sociales, informes policiales), otras regiones ni otros registros o estilos de escritura en urdu.
- Las clases menos frecuentes obtienen peores resultados: macro-F1 (0,87) por debajo de micro-F1 (0,92).
- La salida del modelo no debe usarse por si sola para tomar decisiones sobre personas concretas.
- La model card incluye un placeholder para el prompt de sistema usado en el ajuste; el usuario debe reconstruir ese prompt para replicar el rendimiento reportado.
- Riesgo de alucinacion y sesgos no documentados en la model card; el modelo base puede generar contenido fuera de las etiquetas si no se restringe la decodificacion.
- El adaptador solo esta disponible para urdu; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conlleva las obligaciones de atribucion y distribucion del aviso de licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farahadeeba/qwen2.5-7b-urdu-crime-classification-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo: https://www.mdpi.com/2076-3417/16/24/12487
- Repositorio de codigo: https://github.com/NadeemIqbal89/Crime-Event-Prediction-LLMs
