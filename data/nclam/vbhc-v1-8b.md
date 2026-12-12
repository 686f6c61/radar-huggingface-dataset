# nclam/vbhc-v1-8b

## Resumen

VBHC v1 8B es un adaptador LoRA para generación de texto administrativo en vietnamita, ajustado sobre el modelo base Qwen3-8B de Alibaba Cloud en su versión cuantizada a 4 bits (`mlx-community/Qwen3-8B-4bit`). Lo desarrolla el autor independiente nclam y su objetivo es asistir en la redacción de documentos oficiales conforme al Decreto 30/2020/ND-CP de Vietnam, cubriendo cuatro tipos concretos: oficios, notificaciones, decisiones individuales y telegramas oficiales.

El adaptador es extremadamente ligero: 77,6 MB en `adapters.safetensors` con 19.398.656 parámetros entrenables (aproximadamente el 0,24% del modelo base de 8,2 mil millones de parámetros). Se distribuye bajo licencia Apache 2.0, la misma del modelo original, y está pensado para ejecutarse en Mac con Apple Silicon mediante la librería MLX.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo QLoRA reproducible sobre hardware de consumo (M1 Max de 32 GB) con métricas propias publicadas y un banco de evaluación específico (VBHC-Bench, 285 preguntas). No es un modelo de propósito general ni un sustituto de consulta legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (rango 16) |
| Parametros totales | 8,2 mil millones (modelo base); 19.398.656 en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador se entrega en safetensors sin cuantizar |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); base en formato MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA mediante `mlx-lm` sobre el modelo base Qwen3-8B cuantizado a 4 bits. La configuración reportada es: rango 16, factor de escala 20, dropout 0,05, aplicación en las 16 capas finales, 800 iteraciones y tasa de aprendizaje 1e-5 con decaimiento coseno. El entrenamiento continúa desde una iteración previa del proyecto (versión v5 del adaptador), lo que indica un proceso iterativo de refinamiento.

Los datos de entrenamiento proceden de `m7b/train.jsonl.xz`, alojado en el repositorio GitHub del proyecto, y consisten en documentos públicos de organismos estatales vietnamitas con información personal de ciudadanos anonimizada automáticamente. No se especifica el número de tokens ni la composición exacta del dataset más allá de esa descripción. La innovación técnica destacable no está en la arquitectura sino en el protocolo de evaluación: el protocolo 2.1 combina recuperación local de fundamentos legales con relleno determinista de números y fechas, de modo que el modelo no genera esos campos libremente.

## Capacidades

- Redacción de borradores de cuatro tipos de documento administrativo: oficios (công văn), notificaciones (thông báo), decisiones individuales (quyết định cá biệt) y telegramas oficiales (công điện).
- Extracción estructurada de metadatos: número de documento, fecha, tipo y resumen (trích yếu).
- Generación de texto en vietnamita con registro administrativo formal.
- Integración en un flujo con recuperación de fundamentos legales (protocolo 2.1) para citar base normativa.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al vietnamita; no se declaran otros idiomas.

## Casos de uso

- Borrador de oficios administrativos: el modelo genera un primer borrador de công văn con la estructura y el registro correctos, que un funcionario revisa, corrige y firma. Es adecuado porque ha sido ajustado específicamente sobre ese tipo documental.
- Generación de notificaciones oficiales: para comunicaciones internas de un organismo, el modelo produce el texto base en segundos (mediana de 26 segundos por borrador en M1 Max), reduciendo el tiempo de redacción inicial.
- Extracción de metadatos de documentos recibidos: dado un documento, el modelo extrae número, fecha, tipo y resumen con una puntuación reportada de 99,5 en la tarea de extracción, lo que permite alimentar sistemas de registro documental.
- Redacción de decisiones individuales: el modelo cubre este tipo documental dentro de su conjunto de entrenamiento y puede generar el borrador con la estructura requerida por el Decreto 30/2020.
- Asistencia en la redacción de telegramas oficiales: para comunicaciones urgentes entre niveles administrativos, el modelo genera el borrador con el formato esperado.
- Prototipado de herramientas de gestión documental: desarrolladores pueden integrar el adaptador en un pipeline local sobre Mac para probar flujos de generación y extracción antes de invertir en infraestructura mayor.
- Evaluación comparativa de técnicas QLoRA: investigadores pueden reproducir el entrenamiento y la evaluación con el banco VBHC-Bench y el código publicados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre VBHC-Bench (285 preguntas), protocolo 2.1, ejecutados con `mlx-lm` 0.32.2 y `mlx` 0.32.4 en un M1 Max de 32 GB:

| Metrica | VBHC v1 8B | Modelo base (Qwen3-8B-4bit) |
|---|---|---|
| Puntuacion agregada | 75,9 | 60,5 |
| Redaccion (documentos limpios de errores de cita, rol y fecha) | 34/40 | No disponible |
| Extraccion de informacion | 99,5 | No disponible |
| Deteccion de errores de formato (regla escrita a mano) | 31,9 | No disponible (la regla manual obtiene 95,7) |

Rendimiento en hardware: aproximadamente 34 tokens por segundo en M1 Max de 32 GB; mediana de 26 segundos por borrador y 11 segundos por extracción.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa 4,62 GB; con overhead de MLX y contexto, se recomienda al menos 8-10 GB de memoria unificada.
- Hardware validado: Apple Silicon M1 Max con 32 GB de memoria unificada (configuración usada en las mediciones).
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA en esta ficha (la librería es MLX, específica de Apple).
- Opciones de despliegue: `mlx-lm` (versión 0.32.2) con `mlx` 0.32.4; el adaptador se carga con `--adapter-path`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~34 tokens/s en M1 Max 32 GB; 26 s mediana por borrador y 11 s por extracción bajo el protocolo 2.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VBHC v1 8B (este) | 8,2 B (adaptador 19,4 M) | No disponible | Documento administrativo vietnamita | Apache 2.0 | Hugging Face + GitHub |
| Qwen3-8B (base) | 8,2 B | No disponible | Propósito general multilingüe | Apache 2.0 | Hugging Face |
| Qwen3-8B-4bit (MLX) | 8,2 B | No disponible | Propósito general, cuantizado | Apache 2.0 | Hugging Face |

La comparación relevante es contra el modelo base: el adaptador mejora la puntuación agregada de 60,5 a 75,9 en el banco específico, a costa de especializarse en un dominio y un idioma. No se dispone de comparación con otros adaptadores LoRA para documentos administrativos vietnamitas en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse como fuente de consulta legal: el autor indica que la base legal citada es correcta solo aproximadamente la mitad de las veces.
- No ha aprendido otros tipos documentales: instrucciones (chỉ thị), planes (kế hoạch), informes (báo cáo) y propuestas (tờ trình) quedan fuera de su alcance.
- Para detectar errores de formato, una regla escrita a mano en el repositorio supera al modelo (95,7 frente a 31,9).
- La anonimización de datos personales fue automática; la verificación manual por personas reales no se ha realizado (solo una revisión simulada por IA). El modelo puede reproducir nombres de funcionarios presentes en documentos públicos.
- El modelo solo soporta vietnamita; no se declaran capacidades multilingües.
- Las métricas están medidas con versiones concretas de `mlx-lm` y `mlx` en un hardware concreto; el autor recomienda reejecutar la verificación (`python3 ban_soan_thao/kiem_k1.py mac`) si cambia el entorno.
- Siempre requiere revisión humana antes de la firma; está diseñado como asistente de borrador, no como generador autónomo.
- Riesgo de alucinación en citas normativas y en datos que no se rellenen de forma determinista.
- Uso comercial permitido por Apache 2.0, pero sujeto a las obligaciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nclam/vbhc-v1-8b
- Dataset y banco de evaluación: https://huggingface.co/datasets/nclam/vbhc
- Código fuente, evaluador y documentación: https://github.com/nclamvn/vbhc-benchmark
- Demo web del editor (Bàn soạn thảo): https://nclamvn.github.io/vbhc-benchmark/
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
