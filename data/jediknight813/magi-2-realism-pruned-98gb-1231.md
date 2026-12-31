# jediknight813/MAGI-2-Realism-Pruned-98GB-1231

## Resumen
MAGI-2 Realism Pruned 98GB-1231 es una derivación no oficial de MAGI-2 (Sand AI) publicada por el usuario jediknight813 en Hugging Face. Se trata de un modelo de generación texto-a-video y audio con arquitectura de mezcla de expertos (MoE), especializado en fotorrealismo y podado en un 40,7 % (de 482,3B a 285,8B de parámetros, sin eliminar expertos) para reducir su huella a 98,66 GiB.

El modelo está cuantizado en formatos propietarios ConvRot / W4A8-ConvRot (equivalente a ~1,76 bits por peso efectivos), lo que le permite caber en máquinas de 128 GB de memoria unificada (DGX Spark, Framework Desktop, Mac Studio) sin offload y con una mejora de velocidad de inferencia de aproximadamente 1,3× frente al modelo sin podar. Su pipeline es text-to-video, y genera también audio sincronizado (lip-sync).

Es relevante ahora por su enfoque en despliegue local de modelos de vídeo de gran escala: ofrece fotorrealismo con requisitos de memoria compatibles con hardware de escritorio de gama alta, aunque con licencia comunitaria no comercial y avisos explícitos sobre degradación en estilos no fotorrealistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con proyecciones enrutadas de `d_ff` adaptativo por capa (512..2048); capas no-MoE en W4A8-ConvRot / BF16 / FP32 |
| Parametros totales | 285,8B (tras poda del 40,7 %); 34.340.429.360 parámetros en metadatos del Hub; 482,3B en el modelo base sin podar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,76 bpw efectivos; ConvRot-256, W4A8-ConvRot, INT8 (ldlq, trellis-quantization) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (solo uso no comercial; comercial requiere licencia escrita de Sand AI) |
| Formato de pesos | safetensors (41 shards: 88,1 GiB MoE + 10,6 GiB Dense), repo de 106,0 GB |

## Arquitectura y entrenamiento
La arquitectura es de mezcla de expertos con proyecciones enrutadas cuyo `d_ff` se adapta por capa en el rango 512..2048, serializadas en el formato `magi2_mul1_l12_imma_v1` (ConvRot-256). Las capas no-MoE mantienen cuantización W4A8-ConvRot junto con pesos en BF16 y FP32. La poda elimina el 40,7 % de los parámetros (482,3B → 285,8B) sin borrar expertos, y la cuantización utiliza técnicas de trellis-quantization y ldlq para alcanzar 1,76 bits por peso efectivos.

El modelo deriva del base `sand-ai/MAGI-2` mediante cuantización y poda, no mediante entrenamiento adicional documentado en la información disponible. Los datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la model card. El autor proporciona tres módulos de códec: `mul1_l12_codec.py`, `w4a8.py` y `convrot.py`, necesarios para cargar los formatos cuantizados personalizados.

## Capacidades
- Generación de vídeo a partir de texto (pipeline text-to-video), especializada en fotorrealismo.
- Generación de audio asociada y sincronización labial (lip-sync), con ejemplos a 10 s · 540p · 25 fps.
- Salida comparable a 5 s · 540p · 12,5 fps en la comparativa base vs. 98 GB.
- Cuantización y poda quirúrgicas con degradación controlada frente al modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: codificación en formatos ConvRot y W4A8-ConvRot propietarios; sin modo de razonamiento tipo etiquetas think documentado.

## Casos de uso
- Prototipado local de vídeo fotorrealista: generación de clips de 5 s a 540p en máquinas con 128 GB de memoria unificada, útil para demostraciones y pruebas de concepto sin depender de clústeres.
- Producción de vídeo con diálogo y lip-sync: el modelo genera audio sincronizado, adecuado para crear presentaciones o avatares hablantes de 10 s a 25 fps.
- Investigación en cuantización y poda de MoE: el formato ConvRot y la poda del 40,7 % sirven como referencia para estudios sobre degradación de calidad frente a memoria.
- Evaluación de despliegue en memoria unificada: permite medir latencia y RPU en DGX Spark, Framework Desktop o Mac Studio sin offload, con ~1,3× de mejora de velocidad.
- Generación de material de segunda capa en pipelines de edición: clips cortos de 5 s a 540p para insertos y planos cortos fotorrealistas.
- Docencia y experimentación con licencia no comercial: uso académico en asignaturas de difusión y vídeo generativo, siempre bajo la licencia comunitaria.
- Comparación controlada base vs. podado: el repo incluye una cuadrícula comparativa (showcase_grid_base_vs_98gb.mp4) y un demo de lip-sync, útil para benchmarking interno de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

| Metrica | MAGI-2 Realism Pruned 98GB-1231 |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| FVD / FID / CLIPSIM (video) | no disponible |

## Requisitos de hardware
- VRAM/RAM necesaria: 98,66 GiB de pesos; cabe en máquinas con 128 GB de memoria unificada sin offload.
- GPU recomendadas: DGX Spark, Framework Desktop, Mac Studio (memoria unificada de 128 GB); equivalentes con al menos ~128 GB de VRAM como A100 80GB en paralelo quedan por confirmar y no están documentados.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB sin offload; no hay datos de despliegue parcial disponibles en la información proporcionada.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los formatos ConvRot/W4A8-ConvRot requieren los códecs incluidos en el repo (`mul1_l12_codec.py`, `w4a8.py`, `convrot.py`).
- Latencia y throughput: no disponibles; el autor indica únicamente ~1,3× de velocidad de inferencia frente al modelo sin podar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Realism Pruned 98GB-1231 | 285,8B tras poda (base 482,3B) | no disponible | ~1,3× más rápido y fotorrealismo ~2,5-bit sin podar | Comunitaria no comercial | Hugging Face, derivado no oficial |
| sand-ai/MAGI-2 (modelo base) | 482,3B | no disponible | Referencia de calidad sin podar | MAGI Community License | Hugging Face, oficial |
| Otros modelos text-to-video open | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no documentados en la model card.
- Alucinación y deriva: el autor advierte que el movimiento complejo de manos y objetos puede mostrar pequeñas derivas frente al modelo sin podar.
- Estilo: la especialización en fotorrealismo degrada las salidas anime y estilizadas de forma explícita.
- Contexto e idioma: no se especifican longitud de contexto ni idiomas soportados.
- Licencia: solo uso no comercial; cualquier uso comercial requiere licencia escrita de Sand AI (opensource@sand.ai). La redistribución exige conservar `LICENSE`, `NOTICE` y las divulgaciones de modificación (sección IV).
- Estado del modelo: derivado no oficial, sin aval de Sand AI, con 0 descargas y 3 likes en el momento de redactar.
- Producción: los formatos cuantizados requieren códecs personalizados; la compatibilidad con servidores de inferencia estándar no está documentada.

## Enlaces
- Hugging Face: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Códec: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/blob/main/mul1_l12_codec.py
- Códec: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/blob/main/w4a8.py
- Códec: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/blob/main/convrot.py
- Licencia: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/blob/main/LICENSE
- Aviso legal: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/blob/main/NOTICE
- Vídeo comparativo: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/resolve/main/assets/showcase_grid_base_vs_98gb.mp4
- Demo lip-sync: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB-1231/resolve/main/assets/lip_sync_demo_98gb.mp4
