# BuilderHelm/Kanso-Koi-0.9

## Resumen

Kanso Koi 0.9 es un modelo de limpieza y formateo de dictado desarrollado por BuilderHelm AI (anteriormente publicado como ZenPolish v2.2) para su producto ZenVoice, una aplicación de dictado para macOS. No es un modelo de propósito general: es un ajuste fino mediante LoRA sobre Qwen3-1.7B en cuantización de 4 bits, especializado en transformar la salida cruda de un sistema de reconocimiento automático del habla (ASR) en texto escrito correcto. Su tarea concreta incluye restaurar puntuación y mayúsculas, eliminar muletillas y falsos arranques, aplicar normalización inversa de texto (números, dinero, fechas, horas, porcentajes, correos, URL y teléfonos) y reparar la gramática sin alterar el significado del hablante.

El modelo se distribuye en un formato peculiar: un peso base de 4 bits (968 MB) más un adaptador LoRA en bf16 (70 MB) que debe aplicarse en caliente, sin fusionarse con los pesos base. El autor advierte explícitamente que fusionar el adaptador degrada el comportamiento en la normalización de dinero y la eliminación de muletillas. El paquete completo ocupa 1,05 GB y está pensado para ejecutarse íntegramente en el dispositivo mediante MLX sobre Apple Silicon, sin conexión a la nube.

Su relevancia radica en que, según los datos publicados por el autor, este modelo de 1.700 millones de parámetros supera en todas las métricas al modelo anterior de 4B (v3) en la suite de evaluación de 234 filas, con una tasa de error de palabra (WER) del 9,9 % frente al 17,2 %. El contexto es el de un modelo de nicho, con 54 descargas, orientado a un caso de uso muy delimitado y desplegado en un ecosistema concreto (MLX, Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino mediante LoRA sobre base cuantizada en 4 bits |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); adaptador LoRA en bf16 |
| Idiomas soportados | No disponible (la model card no declara idiomas; el entrenamiento y las evaluaciones están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); base cuantizada + adaptador LoRA separado en `adapters/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-1.7B, un transformer decoder-only, cargado en su variante cuantizada a 4 bits publicada por mlx-community. Sobre esa base se entrena un adaptador LoRA con rango 32, alpha 64 y escala 2.0, con decaimiento coseno de la tasa de aprendizaje de 1e-4 a 1e-6, 100 pasos de calentamiento, dropout de 0,05 y 3.500 iteraciones. El adaptador se mantiene en bf16 y se aplica en tiempo de inferencia mediante `LoRAContainer` de mlx-swift-lm; el autor insiste en no fusionarlo con los pesos base.

El corpus de entrenamiento consta de aproximadamente 90.000 pares procedentes de diez fuentes: pares de limpieza de dictado y de ASR real, muletillas intraoracionales de DisfluencySpeech, entonación interrogativa de Hansard, normalización de cantidades monetarias de transcripciones de llamadas de resultados empresariales, patrones combinados de muletillas y dinero de BudgieScribe, minería de exclamaciones de Gutenberg, objetivos expresivos de go_emotions, negativos de identidad (passthrough) y el corpus reetiquetado de v2.1. Se aplican políticas de consistencia de etiquetas: eliminación de muletillas intraoracionales, dinero siempre en formato `$`, exclamaciones preservadas y mayúscula al inicio de oración. No se documenta uso de RLHF ni DPO.

## Capacidades

- Limpieza de dictado: restauración de puntuación y mayúsculas en texto procedente de ASR.
- Eliminación de muletillas al inicio y en medio de la oración, y de falsos arranques.
- Normalización inversa de texto: números, cantidades monetarias, fechas, horas, porcentajes, correos electrónicos, URL y números de teléfono.
- Reparación gramatical que preserva el significado y las palabras del hablante.
- Adaptación de tono y capitalización según una línea de contexto `app:` proporcionada en el prompt.
- Modo sin razonamiento explícito: la plantilla de chat se aplica con `enable_thinking=False`; el autor no documenta el modo de razonamiento de Qwen3 para esta tarea.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Dictado en dispositivo para macOS: integrado en ZenVoice, el modelo recibe la salida cruda del ASR y devuelve texto listo para insertar en cualquier aplicación, con una huella de 1,05 GB y 1,19 GB de memoria pico que cabe holgadamente en un Mac con Apple Silicon.
- Normalización de actas y notas de reuniones: convierte expresiones habladas de dinero, fechas y horas en sus formas escritas (`dos mil quinientos dólares con cincuenta` → `$2,500.50`), lo que resulta adecuado para transcripciones de llamadas de resultados o reuniones financieras.
- Postprocesado de transcripciones ASR en pipelines propios: al ser un modelo pequeño y determinista con decodificación greedy (temperatura 0.0), puede insertarse como etapa de limpieza entre el motor ASR y el almacenamiento del texto.
- Limpieza de correos y mensajes dictados: la normalización de direcciones de correo y URL evita errores típicos del dictado por voz en clientes de correo y mensajería.
- Preparación de subtítulos y guiones: la restauración de puntuación y mayúsculas y la preservación de exclamaciones permiten generar subtítulos legibles a partir de audio transcrito.
- Ajuste de tono por aplicación: la línea `app:` del prompt permite adaptar la capitalización y el registro al contexto (por ejemplo, un chat informal frente a un documento formal), útil en asistentes de escritura integrados en el sistema operativo.

## Benchmarks y rendimiento

Suite de 500 dictados (`eval_v500`, control de fuga), decodificación greedy, Apple M5, MLX 0.32.2. La columna "Subida anterior" corresponde a la revisión `53bd03b`:

| Metrica | Esta revision | Subida anterior |
|---|---|---|
| WER | 5,5 % | 6,7 % |
| Coincidencia exacta | 65,8 % | 53,6 % |
| F1 de puntuacion | 0,863 | 0,759 |
| Inicio de oracion correcto | 94,4 % | 91,6 % |
| Tamano del paquete | 1,05 GB | 1,55 GB |
| Memoria pico | 1,19 GB | 1,77 GB |
| Velocidad de decodificacion | 73 tok/s | 51 tok/s |

Suite de 234 filas con control de fuga, publicada para v2.2:

| Metrica | v2.2 | v3 (4B) | v2.1 | v2 | Qwen3-1.7B original |
|---|---|---|---|---|---|
| WER | 9,9 % | 17,2 % | 12,6 % | 30,5 % | 11,0 % |
| Coincidencia exacta | 50,4 % | 41,0 % | 29,9 % | 23,1 % | 5,0 % |
| F1 de puntuacion | 0,832 | 0,750 | 0,573 | 0,649 | 0,634 |
| Precision de mayusculas | 98,3 % | 95,6 % | 97,0 % | 92,4 % | 96,3 % |
| Inicio de oracion correcto | 90,9 % | 80,7 % | 86,2 % | 62,1 % | 74,9 % |
| Alucinacion | 0,0–7,2 % | 10,8 % | 7,2 % | 23,0 % | 0,9 % |

La revisión actual, con adaptador en bf16, obtiene WER 9,7 %, coincidencia exacta 50,4 % y F1 de puntuación 0,831 en las mismas 234 filas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,19 GB de memoria pico en inferencia (dato medido por el autor en Apple M5).
- Plataforma: exclusivamente Apple Silicon mediante MLX; no se distribuyen pesos GGUF ni safetensors estándar para CUDA.
- GPU recomendadas: no aplica en el sentido convencional; el modelo está diseñado para chips Apple (M1 en adelante, medido en M5).
- Cabe en cualquier Mac con Apple Silicon; no se documenta soporte para GPU de consumo NVIDIA ni para CPU x86.
- Opciones de despliegue: `mlx-lm` en Python (carga de base + adaptador con `adapter_path`) y `mlx-swift-lm` (`LoRAContainer`) para aplicaciones nativas; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 73 tok/s de decodificación en Apple M5 con decodificación greedy; el autor indica que la revisión actual decodifica aproximadamente un 40 % más rápido que la anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (suite 234) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanso Koi 0.9 (esta revision) | 1,7B (LoRA sobre 4 bits) | No disponible | 9,7 % | Apache-2.0 | Hugging Face, MLX |
| Kanso Satori 0.9 / v3 | 4B | No disponible | 17,2 % | Apache-2.0 | Hugging Face, MLX |
| ZenPolish v2.1 (Koi anterior) | 1,7B | No disponible | 12,6 % | Apache-2.0 | Hugging Face, MLX |
| Qwen3-1.7B original | 1,7B | No disponible | 11,0 % | Apache-2.0 | Hugging Face, MLX |

La comparativa se limita a la propia familia del autor y a la base Qwen3, que son los únicos datos publicados. No se dispone de comparaciones con modelos de limpieza de dictado de otros proveedores.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente conversacional ni un modelo de propósito general; su uso fuera de la limpieza de dictado no está evaluado.
- Idioma: la model card no declara idiomas soportados y todas las evaluaciones están en inglés; el rendimiento en castellano no está documentado.
- Alucinación: el autor reporta un rango de 0,0–7,2 % en la suite de 234 filas, medido como introducción de contenido no presente en la entrada; es un riesgo relevante en producción.
- El adaptador no debe fusionarse con los pesos base: el autor documenta que la fusión daña mediblemente la normalización de dinero y la eliminación de muletillas.
- Dependencia de plataforma: requiere MLX y Apple Silicon; no hay pesos para CUDA, GGUF ni despliegue en servidores Linux convencionales.
- Longitud de contexto no documentada; no se garantiza el comportamiento en dictados muy largos.
- Licencia Apache-2.0 para los pesos; los datos de entrenamiento son de fuentes MIT, Apache-2.0, CC-BY-4.0 y CC0, con lista de atribuciones en el repositorio de ZenVoice.
- Advertencia de nombres: el modelo se publicó anteriormente como ZenPolish v2.2 y como `imYChaudhary22/Kanso-Koi-0.9`; los enlaces antiguos redirigen, pero las revisiones fijadas pueden apuntar a versiones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Koi-0.9
- Perfil del autor: https://huggingface.co/BuilderHelm
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Licencia del base Qwen3: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Página de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
