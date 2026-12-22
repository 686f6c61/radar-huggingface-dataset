# LiquidAI/LFM3-VL-2B-DSpark

## Resumen

LFM3-VL-2B-DSpark es un modelo borrador (draft model) de decodificación especulativa desarrollado por LiquidAI, diseñado para acelerar la inferencia de su modelo vision-language `LiquidAI/LFM3-VL-2B` sin degradar la calidad de las respuestas. No es un modelo autónomo: se utiliza exclusivamente como "drafter" junto al modelo objetivo dentro de un esquema de speculative decoding, prediciendo varios tokens por paso para que el modelo principal los verifique en paralelo.

Con 327,7 millones de parámetros en BF16, este DSpark se presenta como la alternativa ligera al borrador `LFM3-VL-2B-DFlash2`, pensada para dispositivos con menos capacidad de cómputo, como los chips Apple M4. El modelo fue entrenado sobre conversaciones de imagen y vídeo, lo que lo alinea con la modalidad image-text-to-text del modelo objetivo.

Su relevancia actual radica en que permite desplegar modelos de visión en el borde (edge) con latencias más bajas, un cuello de botella habitual en aplicaciones multimodales en tiempo real sobre hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas de atención completa, condicionado a los estados ocultos del modelo objetivo en las capas 2, 6, 10, 18 y 22 |
| Parametros totales | 327,7 M (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors |
| Modelo objetivo | LiquidAI/LFM3-VL-2B |
| Hidden size | 2048 |
| Intermediate size | 6144 (activación SiLU) |
| Atención | GQA, 16 cabezas de consulta / 4 de clave-valor, head_dim 128 |
| Cabezas adicionales | Markov head (rango 256) + confidence head |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DSpark, una adaptación de la familia DFlash2 de LiquidAI a la arquitectura LFM3. Su backbone consta de 5 capas de atención completa con `hidden_size=2048` e `intermediate_size=6144` con activación SiLU, usando atención con consultas agrupadas (GQA) de 16 cabezas de consulta y 4 de clave-valor con `head_dim=128`. La clave de su funcionamiento es que está condicionado a los estados ocultos del modelo objetivo extraídos de las capas 2, 6, 10, 18 y 22, lo que le permite alinear sus predicciones con la representación interna del modelo principal.

Sobre el backbone se añaden dos cabezas: una Markov head de rango 256, que modela dependencias entre tokens consecutivos para mejorar la aceptación de las propuestas, y una confidence head, que estima la probabilidad de que cada token propuesto sea aceptado por el verificador. El entrenamiento se realizó sobre conversaciones de imagen y vídeo, según indica la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre el modelo objetivo `LFM3-VL-2B`.
- Predicción de bloques de tokens con una Markov head que modela la coherencia entre tokens propuestos.
- Estimación de confianza por token mediante la confidence head, útil para ajustar dinámicamente el tamaño del bloque especulado.
- Alineación multimodal: entrenado con conversaciones de imagen y vídeo, coherente con el pipeline image-text-to-text del modelo objetivo.
- Optimizado para hardware de borde con cómputo limitado, como Apple M4.
- No es un modelo de chat ni de generación de texto autónomo: no debe usarse sin el modelo objetivo.

## Casos de uso

- Aceleración de inferencia multimodal en dispositivos de borde: emparejado con `LFM3-VL-2B` en un portátil con Apple M4, el borrador propone varios tokens por paso y reduce la latencia percibida en tareas de descripción de imágenes o preguntas sobre vídeo.
- Asistentes visuales en tiempo real: en aplicaciones de accesibilidad que describen escenas capturadas por cámara, la decodificación especulativa permite respuestas más rápidas manteniendo la calidad del modelo objetivo.
- Procesamiento de vídeo en directo en hardware consumer: al ser un borrador ligero (327,7 M de parámetros, 0,7 GB en disco), puede convivir en memoria con el modelo objetivo en GPU de gama media.
- Servidores de inferencia con restricciones de presupuesto de latencia: en despliegues con vLLM u otros motores que soporten speculative decoding, reduce el tiempo por token sin cambiar el modelo de calidad.
- Prototipado de pipelines de visión en investigación: permite medir el impacto de la decodificación especulativa en tareas image-text-to-text con un coste de memoria adicional mínimo.
- Integración en aplicaciones móviles o embebidas con NPU/GPU integrada: su tamaño reducido lo hace apto para entornos donde no cabe un borrador más grande como DFlash2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,7 GB en BF16 (327,7 M de parámetros), a lo que hay que sumar la memoria del modelo objetivo `LFM3-VL-2B` y las cachés KV.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; el modelo está orientado a dispositivos con poco cómputo como Apple M4, y por tamaño cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) junto al modelo objetivo.
- Cabe en GPU consumer: sí, al ser un borrador de menos de 1 GB en BF16.
- Opciones de despliegue: motores que soporten speculative decoding con modelos borrador; no se detallan integraciones concretas (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-DSpark | 327,7 M | Borrador de decodificación especulativa para LFM3-VL-2B, optimizado para poco cómputo | no disponible | lfm1.0 | Hugging Face (LiquidAI) |
| LFM3-VL-2B-DFlash2 | no disponible | Borrador alternativo de la familia DFlash2 para LFM3-VL-2B | no disponible | lfm1.0 | Hugging Face (LiquidAI) |
| LFM3-VL-2B | no disponible | Modelo objetivo vision-language | no disponible | lfm1.0 | Hugging Face (LiquidAI) |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador junto a `LFM3-VL-2B`; usarlo de forma independiente no produce resultados útiles.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el borrador no genera respuestas finales, pero sus propuestas son verificadas por el modelo objetivo; la calidad final depende de este último.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other" en el Hub); es necesario revisar los términos del archivo LICENSE antes de un uso comercial.
- Caveat para producción: el rendimiento real de la decodificación especulativa depende del motor de inferencia y de la tasa de aceptación de las propuestas; no se han publicado métricas de speedup en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Borrador alternativo DFlash2: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Colección de borradores LFM3: https://huggingface.co/collections/LiquidAI/lfm3-drafters-6b23ec765c7b18808ac4f99a
- Documentación de decodificación especulativa: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- Blog de LiquidAI sobre LFM3-DFlash2: https://www.liquid.ai/blog/lfm3-dflash2
- Consola de LiquidAI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Página de LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
- Referencia arXiv: arxiv:2612.00514
