# LeoLiu83/Futago-4-Carbon

## Resumen

Futago-4-Carbon es un repositorio de pesos en formato FP8 publicado por el usuario LeoLiu83 en Hugging Face el 30 de diciembre de 2026. El repositorio ocupa 1258,6 GB y lleva las etiquetas `futago`, `fp8` y `region:us`. La model card disponible no contiene ficha técnica: se limita a un relato de ficción ("Model Lore") con referencias a una licencia denominada DragonSlayer-1.0 y a un supuesto proceso de extracción de pesos, sin ningún dato sobre arquitectura, entrenamiento o evaluación.

Por el tamaño del repositorio y la etiqueta FP8, el artefacto corresponde presumiblemente a pesos cuantizados a 8 bits de un modelo de gran escala (el volumen es compatible con cientos de miles de millones de parámetros en FP8), pero no hay información pública que permita confirmar el número de parámetros, la arquitectura ni la procedencia de los pesos. No existen descargas ni valoraciones registradas en el momento de la consulta.

La relevancia de esta ficha es limitada y fundamentalmente negativa: el repositorio no documenta licencia utilizable, no especifica el modelo base ni la tokenizer, y su model card emplea un tono narrativo que sugiere que los pesos podrían haberse obtenido sin autorización del autor original. Cualquier uso en producción debería considerarse bloqueado hasta que exista documentación técnica y legal verificable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (según etiqueta del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card menciona "DragonSlayer-1.0", sin texto legal asociado) |
| Formato de pesos | no disponible (el repositorio contiene 1258,6 GB de artefactos; formato exacto no especificado) |

## Arquitectura y entrenamiento

No se ha publicado ninguna descripción de arquitectura en la información disponible. La model card no menciona tipo de transformer, mecanismo de atención, número de capas, dimensiones ocultas, tokenizer ni datos de entrenamiento (tokens, composición del corpus, uso de RLHF o DPO).

El único indicio técnico es la etiqueta `fp8`, que implica que los pesos se almacenan en coma flotante de 8 bits, presumiblemente con escalas por tensor o por bloque. No se documenta el esquema de cuantización, el formato de serialización ni si existe una versión en precisión superior de referencia.

## Capacidades

No hay información verificable sobre las capacidades del modelo.

- Generación de texto, razonamiento, código o matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

No es posible recomendar casos de uso concretos porque no se documentan capacidades, licencia ni rendimiento. A modo de advertencia operativa:

- Evaluación interna de cuantización FP8: podría servir para estudiar el impacto de FP8 en la calidad de inferencia, pero solo si se identifica el modelo base, dato que no se proporciona.
- Reproducción de experimentos: inviable sin tokenizer, configuración de modelo y licencia.
- Despliegue en producción: desaconsejado por la ausencia de licencia y de documentación técnica.
- Integración en pipelines de CI/CD: no aplica, al no haber API ni formato de inferencia documentado.
- Fine-tuning: no recomendable sin conocer la licencia de los pesos originales.
- Distribución o redistribución: no procede, dado el posible origen no autorizado de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1258,6 GB en FP8; cargar el conjunto completo exige un nodo multi-GPU con al menos ese volumen de memoria de acelerador, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. Por volumen, solo configuraciones de varias GPU de clase H100/H200 o superiores podrían albergar los pesos completos.
- Cabe en GPU de consumo: no. Ni en RTX 4090 (24 GB) ni en modelos con 48 GB.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifica el modelo base ni un modelo de referencia con el que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de ficha técnica: sin arquitectura, tokenizer, contexto ni pipeline declarados.
- Licencia no disponible: la model card cita "DragonSlayer-1.0" sin archivo de licencia ni texto de términos, por lo que no hay autorización de uso comercial verificable.
- Origen de los pesos no documentado: el texto narrativo sugiere una extracción de pesos no autorizada, lo que plantea un riesgo legal relevante en producción.
- Riesgo de alucinación y sesgos: no evaluables sin documentación ni benchmarks.
- Idioma: no se declara soporte multilingüe.
- Cero descargas y cero valoraciones: no existe evidencia de uso comunitario ni de validación por terceros.
- El tamaño de 1258,6 GB hace inviable la descarga y el despliegue en entornos convencionales.
- No se proporciona ningún archivo de configuración, tokenizer ni scripts de ejemplo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeoLiu83/Futago-4-Carbon
