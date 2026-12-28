# isaev4lex/AppSec-Auditor-27B

## Resumen

AppSec-Auditor-27B es un modelo de pesos abiertos (Apache-2.0) especializado en auditoría defensiva de seguridad de código, publicado por el usuario de Hugging Face `isaev4lex`. Se trata de un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.8-27B`, de 27.781 millones de parámetros, orientado a análisis de causa raíz de vulnerabilidades clasificadas por CWE, verificación de fronteras de autorización y bloqueo, y generación de parches de remediación listos para aplicar con `git apply`.

El modelo aborda un problema concreto: la revisión de seguridad de repositorios locales, revisiones de pull requests y discrepancias de código (`git diff`), con énfasis en la supresión de falsos positivos. Según la model card, reportar `verdict: "no_issues"` sobre código seguro es un resultado recompensado de forma explícita, junto con la emisión de reglas Semgrep YAML sin ruido y trazas de flujo de datos y de grafo de llamadas.

Es relevante ahora porque combina un modelo de lenguaje de gran tamaño con un pipeline de alineación por recompensas verificables (GRPO/ORPO) y ofrece variantes cuantizadas (GGUF y MLX) que caben en hardware de 24 GB, lo que permite auditorías locales sin depender de APIs cerradas. La fecha de creación es el 26 de diciembre de 2026 y la última actualización el 28 de diciembre de 2026; el repositorio acumula 32 descargas y 0 likes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención completa (familia Qwen3.5 / qwen3_5); 64 capas, de las cuales 48 son de atención lineal y 16 de atención completa |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 posiciones máximas según la model card; las variantes GGUF se distribuyen con contexto calibrado de 32.000 tokens |
| Tipos de cuantizacion | BF16 (pesos fusionados); GGUF `UD-IQ4_XS`, `UD-Q4_K_XL`, `Q5_K_M`, `Q8_0`; MLX 4 bits |
| Idiomas soportados | Inglés (`en`); el modelo base Qwen3.8-27B puede tener más, pero la model card solo declara inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de `transformers`), GGUF (variante separada), MLX (variante separada); el repositorio principal ocupa 55,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `Qwen/Qwen3.8-27B`, un transformer híbrido de 27,8 B de parámetros con 64 capas: 48 de atención lineal y 16 de atención completa, con ventana máxima de 262.000 posiciones. El ajuste se realiza con LoRA restringida a las proyecciones del decodificador de texto; según la model card, la torre de visión queda congelada. Esto implica que el modelo conserva la arquitectura multimodal del base (etiqueta `image-text-to-text`), aunque el pipeline publicado se declara como `text-generation`.

El entrenamiento consta de tres etapas documentadas. La etapa S3 (destilación de trazas) emplea únicamente profesores de pesos abiertos con licencia Apache-2.0 (`Qwen/Qwen3.8-27B` y `google/gemma-4-31B-it`), filtrados mediante recompensas verificables deterministas en `pipeline/rewards`, sin salidas de API cerradas. La etapa S4 es un SFT con BF16 rsLoRA (`r=64`, `alpha=64`), longitudes de secuencia entre 16k y 32k tokens y parada temprana sobre validación disjunta por familia. La etapa S5 aplica alineación de preferencias con ORPO sobre pares de margen de recompensa compuesta verificable: control de formato, penalización dominante de `-2.0` por falsos positivos sobre código seguro, F1 de localización, recall de clases de equivalencia, tasa de acierto de trazas, verificación de parches en sandbox, higiene de código y política de uso de herramientas. La comparación de ablación SFT frente a SFT+GRPO aparece en la model card, pero con todos los valores marcados como TBD.

## Capacidades

- Generación de texto y razonamiento técnico sobre código fuente en el dominio de seguridad defensiva.
- Análisis de causa raíz de vulnerabilidades CWE con trazado de flujo de datos y de grafo de llamadas.
- Verificación de fronteras de autorización y de bloqueo (authorization y lock boundaries).
- Barrido de clases de equivalencia de escritores, lectores, bloqueos y trabajadores hermanos (sibling writers/readers/locks/workers).
- Emisión de parches de remediación unificados listos para `git apply`, acompañados de pruebas de regresión de frontera negativa.
- Síntesis de reglas Semgrep YAML sin ruido.
- Supresión de falsos positivos: devuelve `verdict: "no_issues"` sin hallazgos ni parche sobre código seguro, comportamiento recompensado de forma explícita.
- Capacidad multimodal heredada del base (torre de visión congelada, etiqueta `image-text-to-text`), aunque la model card no detalla el uso de imagen en el flujo de auditoría.
- Soporte multilingüe: declarado solo inglés (`en`).
- Integración con servidores de inferencia locales (Ollama, llama.cpp, LM Studio, MLX, vLLM) mediante la CLI `appsec-auditor`.
- Uso declarado en herramientas tipo agente y política de herramientas evaluada en la suite E6 ("Self-Agent Policy"), si bien no se detallan mecanismos de function calling.

## Casos de uso

- Auditoría de repositorios locales: la CLI `appsec-auditor audit .` permite lanzar un escaneo completo sobre el árbol de código y recibir hallazgos CWE con trazas de flujo de datos, usando la ventana de 262k posiciones del base o 32k en las variantes GGUF.
- Revisión de pull requests y `git diff`: el modelo analiza la diferencia entre ramas (`appsec-auditor diff main...HEAD`) y emite parches de remediación en formato unificado aplicable con `git apply`, útil en flujos de integración continua antes de fusionar cambios.
- Supresión de falsos positivos en pipelines de seguridad: al recompensarse explícitamente la devolución de `verdict: "no_issues"` sobre código seguro, sirve como capa de filtrado que reduce el ruido de escáneres estáticos como Semgrep OSS.
- Síntesis de reglas Semgrep YAML: el modelo genera reglas a medida sin ruido para patrones de vulnerabilidad detectados en el propio repositorio, reutilizables después en escaneos deterministas.
- Análisis de vulnerabilidades multiarchivo (carreras, IDOR, RLS): la model card incluye la suite E2 dedicada a competiciones de concurrencia, control de acceso a nivel de objeto (IDOR) y seguridad a nivel de fila (RLS), casos que requieren trazar relaciones entre varios ficheros y clases de equivalencia.
- Auditoría de infraestructura y CI/CD: la suite E3 cubre específicamente infraestructura y pipelines, escenario en el que el modelo revisa configuraciones y flujos de despliegue en busca de fallos de autorización y bloqueo.
- Despliegue en hardware de consumo: las variantes GGUF `UD-IQ4_XS` y `UD-Q4_K_XL` con calibración imatrix permiten ejecutar la auditoría en Mac Apple Silicon de 24 GB o en GPUs de 24 GB (RTX 3090 / 4090), lo que facilita auditorías sobre código sensible sin salir de la máquina.

## Benchmarks y rendimiento

La model card define cinco suites de evaluación, pero todos los valores están marcados como TBD (pendientes), tanto para el modelo como para las líneas base:

- E1: benchmark emparejado de CVE con partición temporal posterior al 2026-08-05 y repositorios disjuntos. Métricas: tasa de detección, tasa de falsos positivos sobre CVE corregidos, exactitud emparejada (P−C), F1 de localización y validez del parche.
- E2: carreras multiarchivo, IDOR y RLS (F1 de localización, falsos positivos, recall de equivalencia, validez de parche).
- E3: infraestructura y CI/CD (F1 de localización).
- E4: benchmarks públicos (exactitud emparejada).
- E5: estudio de caso apartado con 46 hallazgos nunca vistos en entrenamiento (aciertos sobre 46, recall, duplicados, falsos hallazgos, validez de formato).
- E6: política de agente propio (exactitud de política).
- Ablación SFT frente a SFT+GRPO: delta en tasa de falsos positivos, exactitud emparejada, F1 de localización y recall de equivalencia.

Los sistemas de comparación declarados son el base `Qwen3.8-27B`, `Gemma-4-31B-it` y Semgrep OSS. Puesto que todos los números están sin publicar en la información disponible, no se pueden extraer conclusiones cuantitativas.

## Requisitos de hardware

- Pesos BF16 fusionados: 27,78 B de parámetros implican aproximadamente 55,6 GB de pesos en full precision; la model card indica H100 o A100 de 80 GB, o configuración multi-GPU.
- GGUF `UD-Q4_K_XL`: objetivo de GPU de 24 GB (RTX 3090 / 4090), calibrado con imatrix del dominio.
- GGUF `UD-IQ4_XS`: objetivo de Mac Apple Silicon de 24 GB; la model card estima unos 2 GB de caché KV a 32k de contexto.
- GGUF `Q5_K_M` y `Q8_0`: requieren 32 GB o más de memoria unificada o 48 GB o más de VRAM.
- MLX 4 bits: Mac Apple Silicon de 24 GB o más, con backend nativo `mlx-lm` en proceso.
- Adaptador LoRA separado (`isaev4lex/AppSec-Auditor-27B-LoRA`) para ajuste adicional o servicio LoRA en vLLM; solo afecta a proyecciones del decodificador de texto.
- Opciones de despliegue: Ollama (mediante `Modelfile`), llama.cpp / `llama-server` (ejemplo con `--ctx-size 32768 --reasoning-format none -np 2`), LM Studio (preset incluido), MLX para Apple Silicon y vLLM para servidores GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| System | Parametros | Contexto | Rendimiento (suite emparejada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AppSec-Auditor-27B (BF16) | 27,78 B | 262k (32k en GGUF) | TBD en todas las suites | Apache-2.0 | Hugging Face, variantes GGUF, MLX y LoRA |
| Qwen3.8-27B (base) | 27,78 B | 262k | TBD | Apache-2.0 | Hugging Face (modelo base) |
| Gemma-4-31B-it | 31 B (según nombre) | No disponible | TBD | No disponible en la información | Usado como profesor en S3; no se detalla su disponibilidad |
| Semgrep OSS | No es un LLM (motor estático) | No aplica | TBD | No disponible en la información | Herramienta OSS de análisis estático |

La comparación no puede cerrarse con datos numéricos porque todas las celdas de evaluación están marcadas como TBD en la model card. La diferencia estructural clave es que AppSec-Auditor-27B se ajusta sobre Qwen3.8-27B, conserva licencia Apache-2.0 y añade variantes cuantizadas calibradas para 24 GB, mientras que Semgrep OSS es un motor de reglas determinista sin inferencia generativa, y Gemma-4-31B-it aparece solo como profesor de destilación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un ajuste sobre Qwen3.8-27B hereda los sesgos del base, no cuantificados aquí.
- Riesgo de alucinación: el propio diseño del ajuste penaliza con `-2.0` los falsos positivos sobre código seguro, lo que sugiere que el modelo puede generar hallazgos no verificables; no hay métricas publicadas de tasa de falsos positivos.
- Limitaciones de idioma: solo se declara inglés (`en`); el análisis de código y de documentación en otros idiomas no está soportado explícitamente.
- Limitaciones de contexto: la ventana máxima del base es de 262k posiciones, pero las variantes GGUF se recomiendan con 32k y unos 2 GB de KV; superar ese contexto en cuantización de 4 bits puede degradar la calidad.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, con las obligaciones habituales de atribución y conservación de avisos; la model card indica que el uso ofensivo queda fuera de alcance, aunque la licencia en sí no impone esa restricción.
- Caveats para producción: todas las evaluaciones publicadas están pendientes (TBD), por lo que no hay evidencia cuantitativa del rendimiento frente al base, a Gemma-4-31B-it o a Semgrep OSS; el repositorio es reciente (creado el 26 de diciembre de 2026), con 32 descargas y 0 likes; el modelo es un ajuste LoRA sobre el decodificador de texto con torre de visión congelada, por lo que las capacidades visuales no se han adaptado al dominio de auditoría.
- El pipeline declarado es `text-generation`, mientras que la etiqueta de arquitectura es `image-text-to-text`; la documentación no aclara qué funcionalidad multimodal permanece activa tras el ajuste.
- La model card incluye secciones con marcadores `TBD` y bloques generados automáticamente, lo que sugiere que la evaluación completa no está cerrada.

## Enlaces

- Modelo principal: https://huggingface.co/isaev4lex/AppSec-Auditor-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador LoRA: https://huggingface.co/isaev4lex/AppSec-Auditor-27B-LoRA
- Variante GGUF: https://huggingface.co/isaev4lex/AppSec-Auditor-27B-GGUF
- Variante MLX 4 bits: https://huggingface.co/isaev4lex/AppSec-Auditor-27B-MLX-4bit
- Estudio de caso público (E5): https://github.com/isaev4lex/product-security-review-case-study
- Profesor Gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
