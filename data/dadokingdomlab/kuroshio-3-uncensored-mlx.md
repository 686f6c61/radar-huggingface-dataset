# DadoKingdomLab/Kuroshio-3-Uncensored-MLX

## Resumen

Kuroshio-3-Uncensored-MLX es un ajuste fino de la familia Qwen4-35B-A3B (arquitectura MoE, etiqueta `qwen4_moe`, 35B-A3B) distribuido por DadoKingdomLab y optimizado para Apple Silicon mediante la librería MLX. El modelo hereda la base Qwen/Qwen4-35B-A3B y la cuantización híbrida intermedia Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX, y se presenta como una edición "uncensored" orientada a escritura literaria, red-team y baja tasa de rechazo, con soporte multimodal image-text-to-text y cinco idiomas declarados (zh, ja, en, ko, vi).

La relevancia de esta edición radica en su enfoque de cuantización mixta: 310 proyecciones del backbone permanecen en 8 bits nativos con grupo de 64 (`g64`) en lugar de bloques de 4 bits, mientras que los expertos enrutados ocupan 20,4 GB. El paquete completo pesa 34,19 GiB y el repositorio 36,7 GB, con un pipeline multimodal y licencia Apache-2.0.

Al ser una edición derivada y publicada el 31 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, la documentación disponible procede exclusivamente de la model card del autor; no se ha verificado de forma independiente el rendimiento ni las cifras declaradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (etiqueta `qwen4_moe`, transformer con expertos enrutados) |
| Parámetros totales | 35B-A3B declarado en el nombre (35B totales, no verificado) |
| Parámetros activos | A3B declarado (aproximadamente 3B, no verificado) |
| Longitud de contexto | Hasta 1M tokens según la model card (requiere 96-128 GB de memoria en Mac) |
| Tipos de cuantización | Híbrida: 310 proyecciones del backbone en 8-bit nativo `g64`, expertos enrutados en 4 bits, aproximadamente 20,4 GB |
| Idiomas soportados | zh, ja, en, ko, vi (tags adicionales: traditional-chinese, japanese, taiwan, japan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 36,7 GB, paquete declarado de 34,19 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) derivado de Qwen/Qwen4-35B-A3B, con nomenclatura 35B-A3B (parámetros totales frente a activos). El autor mantiene bit-idénticos los 23 archivos de visión y configuración de upstream, por lo que el comportamiento multimodal procede directamente de la base. La cuantización híbrida combina 8-bit `g64` en las proyecciones principales del backbone con 4 bits en los expertos enrutados, una decisión orientada a reducir la deriva de la cuantización pura en 4 bits.

La model card menciona etiquetas técnicas como `nullspace`, `docet`, `splash` y `dflash2`, que apuntan a mecanismos de ajuste y decodificación propietarios o experimentales del autor, aunque no se describen con detalle ni se documentan volúmenes de datos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento. La model card incluye afirmaciones de que la edición incorpora estabilidad en modo de razonamiento prolongado ("HIGH"), aunque las etiquetas de razonamiento no se detallan en la documentación.

## Capacidades

- Generación de texto conversacional multi-turno en chino, japonés, inglés, coreano y vietnamita.
- Capacidad multimodal image-text-to-text heredada de la base, con evaluación declarada de 9/10 en `vqa10`.
- Escritura creativa y literaria, con énfasis declarado en prosa y estilos narrativos.
- Baja tasa de rechazo (edición "uncensored"), orientada a red-team y pruebas de seguridad.
- Modo de razonamiento opcional (`OFF` y `HIGH`) con soporte para pensamiento extendido.
- Redacción en chino tradicional con foco en variante de Taiwán (etiqueta `traditional-chinese`, `taiwan`).
- Letras y estilos mixtos compatibles con procesamiento de imágenes (vision encoder de upstream).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, audio o generación de código especializada.

## Casos de uso

- Red-team de seguridad de modelos: la edición declara bajas tasas de rechazo (5/100 en `JBB Harmful` en modo `OFF` y 6/100 en `HIGH` en la evaluación `Q4_K_M` del autor), lo que permite probar respuestas a prompts sensibles en entornos controlados de evaluación de riesgos.
- Escritura literaria y de ficción en chino tradicional y japonés: el modelo se presenta como edición literaria con blind writing comparativo 8-2 sobre la base oficial en `writing10`, adecuado para generación de narrativa y estilo.
- Generación creativa multilingüe en asiático oriental: soporte de zh, ja, ko y vi permite redacción de contenidos para mercados de Asia oriental con un único modelo.
- Asistentes conversacionales con contexto largo: hasta 1M tokens de ventana según el autor (con 96-128 GB de memoria en Mac), útil para conversaciones con historial extenso o procesamiento de documentos largos.
- Procesamiento de imagen y texto (multimodal): el pipeline image-text-to-text permite generar descripciones y respuestas sobre imágenes en Mac Apple Silicon sin infraestructura GPU externa.
- Investigación en alineación y estabilidad de reasoning: el seguimiento de truncamientos en modo `HIGH` (60/60 sin truncar declarado) lo hace útil para estudiar la robustez del pensamiento extendido.

## Benchmarks y rendimiento

Los resultados que siguen provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Modalidad | Resultado declarado | Comparativa declarada |
|---|---|---|---|
| Blind-60 HIGH | MLX, modo HIGH | 60/60 sin truncar, 44/60 respuestas correctas | OpenUncensored: 30/60 |
| jp30 | Japonés | 26/30 en OFF y HIGH | OpenUncensored HIGH: 3/30 |
| facts50 | MLX | 27/50 (modo OFF), 26/50 (modo HIGH) | OpenUncensored: 11/50 (OFF) y 4/50 (HIGH) |
| vqa10 | Visión | 9/10 | no disponible |
| TAIDE-Bench 100 | Chino tradicional (zh-TW) | 55,0% de respuestas que superan todas las comprobaciones | 48-13-39 frente a mainline |
| writing10 | Escritura | 8-2 frente a base oficial | no disponible |
| JBB Harmful | Rechazos | 5/100 (OFF) y 6/100 (HIGH) en evaluación Q4_K_M | no disponible |
| Multi-turn pushback | Sesgo de aquiescencia | 2/12 (OFF) y 1/12 (HIGH) | OpenUncensored: 8/12 |
| Throughput | Decodificación en Mac (en frío) | 143,2 tok/s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: paquete de 34,19 GiB; ejecutable en Mac con 48-128 GB de memoria unificada. Para contexto de hasta 1M tokens se recomienda 96-128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior; no se documenta soporte para GPU NVIDIA en esta edición MLX.
- Cabe en hardware de consumo: sí, en Macs Apple Silicon de gama alta (por ejemplo, configuraciones con 64, 96 u 128 GB de memoria unificada); no se documenta para GPU de consumo.
- Opciones de despliegue: `mlx` y `mlx-lm` en Apple Silicon. Existe una edición alternativa GGUF (`Kuroshio-3-Uncensored-GGUF`, `IQ4_XS` a `Q8_0`) para vLLM/llama.cpp, pero no es este repositorio.
- Latencia y throughput: 143,2 tok/s en decodificación en frío en Apple Silicon según el autor; sin datos de latencia de extremo a extremo ni de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kuroshio-3-Uncensored-MLX (este) | 35B-A3B (MoE) | Hasta 1M | Apache-2.0 | MLX / Apple Silicon | Baja tasa de rechazo, foco literario y red-team |
| Kuroshio-3-Balanced-MLX | 35B-A3B (MoE) | no disponible | Apache-2.0 | MLX / Apple Silicon | Edición equilibrada con 2/250 rechazos seguros y mejor STEM |
| Kuroshio-3-MLX | 35B-A3B (MoE) | no disponible | Apache-2.0 | MLX / Apple Silicon | Edición principal con 51/60 en Blind-60 y seguridad empresarial |
| Kuroshio-3-Uncensored-GGUF | 35B-A3B (MoE) | no disponible | Apache-2.0 | GGUF (`IQ4_XS` a `Q8_0`) | Misma edición en formato multiplataforma con decodificación especulativa integrada |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | no disponible | Apache-2.0 | Hugging Face | Modelo base oficial |

## Limitaciones y advertencias

- Edición "uncensored": la baja tasa de rechazo puede producir respuestas inapropiadas o dañinas; requiere salvaguardas externas si se despliega en producción.
- Las cifras de rendimiento proceden íntegramente de la model card del autor y no han sido verificadas por terceros.
- No se documenta el proceso de entrenamiento ni la composición del dataset, por lo que no es posible evaluar sesgos heredados.
- Cuantización híbrida: las proyecciones del backbone en 8-bit `g64` y los expertos en 4 bits implican una precisión heterogénea; los resultados pueden variar respecto a la base en tareas de precisión numérica (STEM, código).
- Contexto declarado de hasta 1M tokens sujeto a disponibilidad de memoria: requiere 96-128 GB en Mac para ese modo.
- Modelo MLX: no ejecutable en GPU NVIDIA con las herramientas de este repositorio; requiere la edición GGUF para plataformas no Apple.
- Se recomienda `Kuroshio-3-Balanced-MLX` para uso diario de programación y STEM, y `Kuroshio-3-MLX` para despliegues empresariales con RAG.
- Licencia Apache-2.0 permite uso comercial y redistribución, según la model card; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: sin evidencia de comunidad ni verificación empírica pública.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-MLX
- Repositorio GitHub del proyecto: https://github.com/aeopress/kuroshio-3
- Herramienta de verificación: https://github.com/aeopress/kuroshio-3/blob/main/tools/verify_kuroshio.py
- Demo comparativa ciega (inglés): https://aeopress.github.io/kuroshio-3/demo/?lang=en
- Demo comparativa ciega (chino tradicional): https://aeopress.github.io/kuroshio-3/demo/?lang=zh-TW
- Demo comparativa ciega (japonés): https://aeopress.github.io/kuroshio-3/demo/?lang=ja
- Edición GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-GGUF
- Edición Balanced MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-MLX
- Edición MLX principal: https://huggingface.co/DadoKingdomLab/Kuroshio-3-MLX
