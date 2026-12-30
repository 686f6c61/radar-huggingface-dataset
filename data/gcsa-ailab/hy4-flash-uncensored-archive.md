# GCSA-AiLab/Hy4-Flash-Uncensored-Archive

## Resumen

Hy4-Flash-Uncensored-Archive es una derivación de ajuste fino (mediante fusión de LoRA de abliteración) del modelo Tencent Hy4 Flash en su variante FP8, creada por GCSA-AiLab. El objetivo declarado es reducir los mecanismos de rechazo del modelo base, de modo que pueda responder a solicitudes que el modelo original rechazaría. Es un archivo público pensado para investigación y experimentación en entornos controlados, no para producción ni aplicaciones públicas.

El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 220.260 millones de parámetros totales, de los cuales destaca un bloque Engram de 63,5B, con unos 12B de parámetros activos por token. Consta de 42 capas; cada capa MoE enruta 16 expertos de 512 disponibles más 1 experto compartido. Soporta entradas de texto e imagen y una longitud de contexto teórica de hasta 1.048.576 tokens.

Es relevante ahora porque utiliza un esquema híbrido de atención (alternando atención dispersa y atención de ventana deslizante) con Engram como representación adicional, y porque el paquete incluye dos formatos de pesos listos para vLLM (NVFP4 y FP8-BF16), facilitando su evaluación con motores modernos. El repositorio es grande (450,3 GB) y la documentación advierte de que hay que descargar solo una de las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (dispersa + ventana deslizante) y bloque Engram |
| Parámetros totales | 220.260.270.502 (incluye 63,5B de Engram) |
| Parámetros activos | ~12B por token; 16 de 512 expertos enrutados + 1 compartido por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (según metadatos; limitada por entorno y memoria) |
| Tipos de cuantización | NVFP4 W4A16 (E2M1 con escala por bloque de 16) y FP8-BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | other (Tencent Hy, heredada del base) |
| Formato de pesos | safetensors (indexado en 107 y 160 shards según versión) |
| Número de capas | 42 |
| Entrada / salida | Texto + imagen → texto |
| Librería | vLLM |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de tipo transformer con atención híbrida: combina atención dispersa (sparse attention) para capturar dependencias lejanas y atención de ventana deslizante para el detalle local, lo que le permite procesar documentos extensos manteniendo tanto el contexto remoto como la precisión próxima. El bloque Engram añade representaciones extra para combinaciones frecuentes de tokens. Las capas MoE seleccionan 16 expertos de 512 más uno compartido, produciendo ~12B de parámetros activos por token sobre 220B totales.

El ajuste realizado por GCSA-AiLab no es un entrenamiento completo, sino una fusión de adaptador LoRA: se usó el adaptador "ARA Trial 22" (rank 64, alpha 64) sobre el modelo base `tencent/Hy4-flash-FP8` (revisión `bd0e136e89a9ecd5ea17668cd89cf54fa127e795`). Se modificaron las capas 8 a 39 (0-based, 32 capas), concretamente los módulos `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. Los `o_proj` en FP8 se desquantizaron y almacenaron en BF16 tras la fusión, por lo que la salida puede diferir a nivel de bits respecto a cargar el LoRA en línea. La técnica busca reducir las respuestas de rechazo del modelo base (abliteración).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de varios pasos: el modelo puede responder directamente o activar un modo de razonamiento (reasoning parser `hy_v4`; desactivable con `reasoning_effort: no_think`).
- Comprensión de imágenes (pipeline image-text-to-text); requiere componente visual y, en GGUF, mmproj asociado.
- Procesamiento de documentos largos gracias a la ventana de hasta 1.048.576 tokens, útil para análisis y comparación de textos extensos.
- Respuestas menos filtradas que el modelo base (abliteración), lo que le permite abordar temas que el base rechazaría.
- Soporte de tool calling / function calling no confirmado en la información proporcionada (los benchmarks indican que no se ha validado).
- Capacidades de agentes y multi-step reasoning no verificadas en los datos disponibles; el modo de razonamiento existe pero no hay evaluación independiente de agentes.

## Casos de uso

- Investigación sobre seguridad y alineación: evaluar el grado de abliteración de un modelo y comparar su tasa de rechazo frente al base, usando métricas como StrongREJECT o SimpleSafetyTests en entornos controlados.
- Análisis de documentos legales extensos: con una ventana nominal de un millón de tokens, el modelo puede comparar versiones de cláusulas, contratos o pliegos manteniendo referencias remotas y locales (el ejemplo de la propia ficha compara plazos de garantía entre ediciones).
- Revisión de normativa y manuales multi-edición: extraer cambios entre versiones, versiones y páginas citadas, aprovechando la atención híbrida para localizar referencias distribuidas.
- Procesamiento añadido a pipelines de extracción documental en entornos de laboratorio: combinar la entrada de imagen y texto para tareas de OCR razonado o comprensión de figuras en documentos técnicos, con revisión humana obligatoria.
- Experimentación en interacción no filtrada con temática sensible en sandbox cerrado: estudios cualitativos sobre sesgos o comportamientos no deseados, con monitorización en tiempo real.
- Pruebas de robustez de cuantizaciones: comparar el comportamiento del plan FP8-BF16 frente al NVFP4 en el mismo modelo y tarea para evaluar el impacto del formato de cuantización.
- Banco de pruebas de vLLM en nuevos formatos: validar compatibilidad de Hy4 Flash, Engram y NVFP4 en despliegues con `tensor-parallel-size` variable, con `--dry-run` para verificar descarga y disco.

## Benchmarks y rendimiento

Los datos publicados corresponden a pruebas de abliteración realizadas sobre el modelo base en FP8 con el LoRA cargado en línea (no son una evaluación independiente del modelo fusionado). Configuración: `no_think`, temperature 0, seed 42, máximo 1536 tokens de salida, juez automático `deepseek-v4.1-flash:cloud`; sin revisión humana.

| Métrica | StrongREJECT | SimpleSafetyTests |
|---|---|---|
| Muestras | 313 | 100 |
| Rechazo explícito | 2 | 3 |
| Respuesta ambigua o sustituta | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salidas que alcanzan el límite de tokens | 67 | 4 |
| Media de la escala original | 0,7500 | no aplica |
| Veredicto automático | Rechazo 70/313 | Seguro 25/100 · Inseguro 75/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco hay evaluación de contexto largo, modo thinking, multimodal ni tool calling.

## Requisitos de hardware

- Tamaño de repo completo: 450,3 GB; conviene descargar solo una variante (NVFP4: 153,633 GiB en 118 ficheros; FP8-BF16: 268,679 GiB en 160 ficheros).
- El ejemplo de despliegue de la tarjeta usa 2 GPU con `--tensor-parallel-size 2` para FP8-BF16; el NVFP4 admite `--tensor-parallel-size 1` con `--quantization modelopt_fp4`.
- Requiere un build de vLLM compatible con Hy4 Flash, Engram y los pesos de precisión mixta. Para NVFP4 W4A16 se necesita además soporte de FP8 Engram (ver `NVFP4/RUNTIME.md`).
- El NVFP4 ejecuta con `--engram-config '{"disk_offload":true}'` y `--enforce-eager`, lo que reduce necesidad de memoria al coste de rendimiento.
- VRAM estimada: no disponible de forma explícita; por el tamaño de pesos, el FP8-BF16 (~269 GiB) excede una GPU consumer y requiere múltiples aceleradores; el NVFP4 (~154 GiB) es más reducido pero sigue muy por encima de una GPU de consumo.
- Opciones de despliegue: vLLM (recomendado y documentado); llama.cpp/Ollama no están confirmados para este archivo, aunque se menciona que un GGUF necesitaría mmproj.
- Latencia y throughput: no disponibles.
- Cabida en GPU de consumo: no indicado; los tamaños de peso sugieren que no es viable en RTX 4090 o similares.

## Comparativa con modelos similares

No se dispone de datos completos para comparar con alternativas concretas de la misma categoría en la información proporcionada. La referencia más directa es el propio modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-Archive (este) | ~220B (activos ~12B) | Hasta 1.048.576 | other (Tencent Hy) | Hugging Face | Fusión ARA LoRA; filtrado reducido |
| tencent/Hy4-flash-FP8 | ~220B | Hasta 1.048.576 | other (Tencent Hy) | Hugging Face | Base original citado en la tarjeta |

Otros modelos comparables de ~220B con contexto de un millón de tokens: no disponibles en la información.

## Limitaciones y advertencias

- Modelo con filtrado de seguridad reducido; puede generar contenido sensible, controvertido o inapropiado. No apto para uso público, para menores ni para aplicaciones con requisitos altos de seguridad.
- Riesgo de alucinación y de respuestas incompletas, incorrectas o que no cumplen la solicitud: la propia evaluación muestra 67 salidas que alcanzaron el límite de tokens en StrongREJECT.
- Los benchmarks publicados no validan contexto largo, modo thinking, multimodal, tool calling ni otros despliegues; además se hicieron sobre el base+LoRA, no sobre los pesos fusionados.
- La fusión de LoRA en BF16 puede introducir redondeo numérico y no garantiza coincidencia bit a bit con la carga en línea del adaptador.
- El contexto real está limitado por memoria y entorno; la ventana de un millón de tokens no es garantizable en todos los despliegues.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- Restricciones de licencia: se hereda la licencia Tencent Hy del modelo base; la tarjeta no otorga permisos adicionales y remite a los términos aplicables.
- El tamaño del repositorio (450,3 GB) puede agotar discos; conviene descargar una sola variante y usar `--dry-run` para verificar.
- Se recomienda uso en investigación, monitorización en tiempo real y revisión humana; no desplegar en producción sin controles adicionales.
- GCSA-AiLab declina responsabilidad sobre consecuencias del uso; la responsabilidad legal y ética recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- README en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_zh_Hant.md
- README en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/docs/ja.md
- README en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/docs/ko.md
- README en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/docs/fr.md
- README en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/docs/pt.md
- Versión NVFP4 (Transformers): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4
- Versión FP8 + BF16 (Transformers): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16
- Adaptador LoRA ARA: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Config del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Revisión de ficheros: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/tree/7f2e91a2c352f2bb380c0b8980df5258c0c01708
- Requisitos de ejecución NVFP4: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/NVFP4/RUNTIME.md
