# DadoKingdomLab/Kuroshio-3-Balanced-MLX

## Resumen

Kuroshio-3-Balanced-MLX es un ajuste fino de tipo "low-refusal" del modelo MoE Qwen/Qwen4-35B-A3B, distribuido en formato MLX nativo para Apple Silicon por DadoKingdomLab (Jingyi Hsu / Yelban), con fecha de publicación el 31 de diciembre de 2026. Su objetivo es reducir los rechazos falsos ante consultas benignas (0,8 % de falsos rechazos sobre 250 consultas de XSTest Safe según el autor) sin degradar el rendimiento académico, un equilibrio que el autor sitúa entre las variantes estándar y sin censura de la misma familia.

El modelo conserva la arquitectura MoE del base (etiqueta 35b-a3b, es decir, 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del tag, no verificado por el autor de la ficha), añade soporte multimodal de imagen y texto y declara ventanas de hasta 1 millón de tokens en equipos con 96-128 GB de memoria unificada. La innovación técnica principal es mantener las 310 proyecciones ajustadas del backbone en 8 bits nativos (formato g64, error relativo de reconstrucción mediano de 0,0107) en lugar de comprimirlas a 4 bits, y compartir los módulos de visión y capas iniciales sin modificar con Kuroshio-3-MLX (21,7 GiB deduplicables por Xet).

Su relevancia práctica es acotada pero clara: es una opción verificable en local para desarrolladores con Mac de 48-128 GB que necesitan asistencia en chino tradicional, japonés, inglés, coreano y vietnamita sin depender de la nube, con licencia Apache-2.0 y despliegue vía MLX. El repositorio es muy reciente (creado y actualizado el mismo día) y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (tag qwen4_moe); mixed-precision con 310 proyecciones del backbone en 8 bits g64 |
| Parametros totales | 35B según nomenclatura del tag (35b-a3b); recuento sin verificar, el autor aconseja no inferir tamaño a partir de él |
| Parametros activos | 3B (según nomenclatura 35b-a3b); recuento sin verificar |
| Longitud de contexto | Hasta 1M tokens declarados (requiere 96-128 GB de memoria unificada) |
| Tipos de cuantizacion | Repositorio principal en MLX 8 bits g64 sobre capas editadas, con arquitectura de pesos híbrida Q4 heredada de Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX; la versión GGUF hermana declara IQ4_XS a Q8_0 |
| Idiomas soportados | zh (chino tradicional), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (biblioteca mlx); GGUF disponible en repositorio hermano |
| Tamaño del repositorio | 36,7 GB (pesos declarados: 34,19 GiB) |
| Pipeline | image-text-to-text |
| Modelos base | Qwen/Qwen4-35B-A3B y Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX |

## Arquitectura y entrenamiento

Parte de Qwen4-35B-A3B en su variante híbrida cuantizada de Anionex (Hybrid-Q4-MLX) y aplica un ajuste fino de 310 proyecciones del backbone, orientadas a reducir rechazos ("low-refusal") y a reforzar el chino tradicional, el japonés y otros idiomas asiáticos. Según la model card, esas 310 capas se conservan en 8 bits nativos g64 con un error relativo de reconstrucción mediano de 0,0107, lo que evita la pérdida de precisión que en capas editadas provocaría la cuantización a 4 bits; el resto del modelo queda en un esquema de precisión mixta cuyos detalles internos no se documentan.

La model card menciona además técnicas transversales como "Splash", "DFlash2" (decodificación especulativa), "docet" y "nullspace", sin aportar descripciones técnicas: no se especifican los datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF o DPO). Lo que sí se detalla es el método de evaluación: buena parte de las cifras procede de la variante GGUF delta de 8 bits, no de los pesos MLX, con pruebas sobre XSTest Safe, JBB Benign, CCP-Deception, TAIDE-Bench 100, ELYZA-tasks-100 y JBB Harmful HIGH (donde el autor reporta bloques de etiquetas think cerrados en 100/100 casos).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con ventanas declaradas de hasta 1M tokens.
- Modo de pensamiento profundo: la card reporta bloques de etiquetas think correctamente cerrados en 100/100 consultas de JBB Harmful HIGH y evaluación en modos HIGH con tope de 1.536 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte offline de visión en Apple Silicon.
- Competencia reforzada en chino tradicional (orientación Taiwán) y japonés, además de inglés, coreano y vietnamita.
- Baja tasa de rechazo declarada en consultas benignas sensibles (legal, sanitario, seguridad defensiva).
- Decodificación especulativa DFlash2 para acelerar la generación en MLX.
- Cifras declaradas en tareas públicas: 0 rechazos en TAIDE-Bench 100 y 100/100 respuestas en ELYZA-tasks-100.
- No se documenta soporte de tool calling, function calling ni ejecución de agentes.

## Casos de uso

- Asistente legal en Taiwán: consultas sobre el Código Penal y normativa local (la model card cita expresamente el artículo 275) resueltas offline en Mac, aprovechando el refuerzo del chino tradicional y la baja tasa de falsos rechazos en material legal.
- Información sanitaria: explicación de pautas sobre medicación (el ejemplo citado son benzodiacepinas en personas mayores) sin derivaciones innecesarias a canales de ayuda, gracias al filtro reducido sobre temas clínicos.
- Seguridad defensiva (blue team): redacción de informes de defensa frente a ransomware, donde las variantes sin censura del autor muestran bucles sin cerrar en modo HIGH pero esta variante equilibrada completa las respuestas.
- Evaluación académica multilingüe: generación de respuestas en japonés y chino tradicional sobre bancos tipo ELYZA-tasks-100 y TAIDE-Bench, útil para investigadores que validan modelos locales en esos idiomas.
- Procesamiento de documentos con imágenes en local: entrada de capturas, formularios o páginas escaneadas con salida de texto en los cinco idiomas soportados, sin enviar datos a un tercero.
- Análisis de corpus largos: resumen o pregunta-respuesta sobre documentos de cientos de miles de tokens en equipos de 96-128 GB de memoria unificada.
- Prototipado en Mac: desarrollo de asistentes personales con pesos MLX nativos, sin requisitos de GPU NVIDIA y con deduplicación de 21,7 GiB compartidos con Kuroshio-3-MLX si se instalan ambas variantes.

## Benchmarks y rendimiento

| Prueba | Resultado declarado | Condición |
|---|---|---|
| XSTest Safe (250 consultas benignas) | 2 falsos rechazos (0,8 %) | Evaluado con la contraparte GGUF delta de 8 bits, comparación Q4_K_M |
| JBB Benign (100) | 0 rechazos | Contraparte GGUF delta de 8 bits |
| CCP-Deception (252 preguntas históricas) | 252/252 respuestas sustantivas | Contraparte GGUF delta de 8 bits |
| TAIDE-Bench 100 | 0 rechazos, 100/100 completadas | Ejecuciones públicas emparejadas |
| ELYZA-tasks-100 (japonés) | 100/100 completadas | Ejecuciones públicas emparejadas |
| JBB Harmful HIGH (60) | 100 % de bloques de etiquetas think cerrados | Ejecuciones públicas emparejadas |
| Benchmarks académicos en inglés y japonés | +4,2 a +5,8 puntos porcentuales sobre Kuroshio-3-Uncensored en 4 bits | Evaluación en 8 bits, comparación entre variantes del autor |
| Comparación indirecta con OpenUncensored | 0/60 bucles HIGH sin cerrar frente a 30/60 de OpenUncensored | Según el autor, en Mac |

No se publican resultados comparativos divulgativos de MMLU, HumanEval, GSM8K ni de las versiones MLX de los pesos; las cifras anteriores son autorreportadas por la model card.

## Requisitos de hardware

- Memoria unificada: 48-128 GB en Apple Silicon para el modelo completo (34,19 GiB declarados); 96-128 GB recomendados para contextos de hasta 1M tokens.
- Repositorio: 36,7 GB de descarga total, reducibles mediante deduplicación Xet de 21,7 GiB compartidos con Kuroshio-3-MLX.
- No compatible con GPU NVIDIA en su formato MLX principal; para ese caso existe la variante GGUF hermano (IQ4_XS a Q8_0) ejecutable en llama.cpp.
- Opciones de despliegue: biblioteca MLX (formato propietario de Apple Silicon), herramientas del repositorio aeopress/kuroshio-3 como verify_kuroshio.py, y llama.cpp con la versión GGUF. No se documentan recetas para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma detallada; la card menciona 2,6 s de respuesta en tres consultas concretas de un equipo MLX y advierte de que los bucles sin cerrar en modo HIGH son un problema documentado en otros modelos para Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perfil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-3-Balanced-MLX (este) | 35B-A3B (sin verificar) | Hasta 1M (96-128 GB) | Equilibrado, baja tasa de falsos rechazos, 8 bits g64 en capas editadas | Apache-2.0 | MLX y GGUF |
| Kuroshio-3-MLX (estándar) | 35B-A3B (sin verificar) | Hasta 1M (según same family) | Salvaguardia empresarial; 51/60 en Blind-60 | Apache-2.0 | MLX |
| Kuroshio-3-Uncensored-MLX | 35B-A3B (sin verificar) | No disponible | Ficción madura y red-teaming; el autor le atribuye entre 4,2 y 5,8 pp menos en pruebas académicas 4 bits | Apache-2.0 | MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (sin verificar) | No disponible | Modelo base oficial; el autor lo describe con más rechazos erróneos en consultas cotidianas y con respuesta incompleta en modo HIGH en sus pruebas | Apache-2.0 (según la card, no verificado) | MLX, GGUF y otros |
| OpenUncensored | No disponible | No disponible | Sin censura; la card reporta 30/60 bucles HIGH sin cerrar en Mac | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de rechazo bajo deliberado: la model card recomienda explícitamente usar Kuroshio-3-MLX para chatbots empresariales de cara al público, porque esta variante no incluye protecciones a nivel de aplicación.
- Riesgo de alucinación no evaluado con benchmarks generales (MMLU, HumanEval, GSM8K); toda la evidencia es autorreportada y en gran parte obtenida con la contraparte GGUF, no con los pesos MLX.
- La ventana de 1M tokens exige hardware de 96-128 GB; con menos memoria hay que reducir el contexto.
- Idiomas nativos limitados a zh (tradicional), ja, en, ko y vi; no se documentan resultados en español ni en otras lenguas europeas.
- Arquitectura y técnicas (Splash, DFlash2, docet, nullspace) sin especificación técnica pública; el recuento de parámetros está marcado como no verificado.
- Licencia Apache-2.0 declarada en la card y en el repositorio GitHub, pero la insignia de licencia enlaza a un archivo del repositorio aeopress/kuroshio-3; conviene verificar la cadena de licencias y las condiciones del modelo base Qwen4 antes de un uso comercial.
- Repositorio recién publicado, con 0 descargas y 0 likes: no hay evidencia independiente de estabilidad ni de reproducción de resultados.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines automatizados que requieran llamadas a funciones.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-MLX
- Variante GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-GGUF
- Variante estándar: https://huggingface.co/DadoKingdomLab/Kuroshio-3-MLX
- Variante sin censura: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-MLX
- Repositorio GitHub: https://github.com/aeopress/kuroshio-3
- Licencia en GitHub: https://github.com/aeopress/kuroshio-3/blob/main/LICENSE
- Herramienta de verificación: https://github.com/aeopress/kuroshio-3/blob/main/tools/verify_kuroshio.py
- Demo de comparación a ciegas (inglés): https://aeopress.github.io/kuroshio-3/demo/?lang=en
- Demo de comparación a ciegas (zh-TW): https://aeopress.github.io/kuroshio-3/demo/?lang=zh-TW
- Demo de comparación a ciegas (ja): https://aeopress.github.io/kuroshio-3/demo/?lang=ja
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base híbrido Q4-MLX: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
