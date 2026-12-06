# asterbraid/jqweave-1.5b

## Resumen

Jqweave 1.5B es un modelo de generación de texto especializado en traducir peticiones en inglés sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla Asterbraid como un ajuste fino LoRA de Qwen2.5-Coder-1.5B-Instruct, con los pesos del adaptador fusionados en pesos estándar de Transformers para permitir inferencia local y offline sin claves de API. El modelo resuelve un problema acotado pero recurrente: escribir expresiones `jq` correctas a partir de una descripción en lenguaje natural y una muestra del JSON de entrada.

Arquitectónicamente es un transformer decoder-only denso de 1.543.714.304 parámetros, heredado íntegramente de Qwen2.5-Coder-1.5B-Instruct, por lo que mantiene la arquitectura Qwen2 con atención causal estándar. El contexto efectivo de entrenamiento se limita a 1024 tokens, muy por debajo de la ventana nativa del modelo base, porque las tareas de generación de comandos `jq` son cortas. La salida sigue un contrato estricto: un único comando `jq` sin nombre de fichero, sin tuberías de shell, sin Markdown y sin explicación.

Su relevancia actual reside en el binomio tamaño-rendimiento: con solo 1.5B parámetros reporta un 100% de comandos válidos y correctos en su split de test sintético, y un 62% de validez y 12% de corrección en un conjunto de 50 preguntas reales extraídas de Stack Overflow. Es, por tanto, una opción de baja memoria para automatizar la generación de filtros `jq` en entornos locales, con la advertencia de que su generalización fuera de distribución es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (ventana nativa del base no especificada en la informacion disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (Transformers), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, tomado de Qwen2.5-Coder-1.5B-Instruct y ajustado mediante LoRA de rango 32 y alpha 64, con dropout 0.05, aplicado a las proyecciones de atención y MLP. El adaptador se fusionó posteriormente en los pesos base, de modo que el artefacto publicado es un modelo estándar de Transformers sin dependencia de PEFT en inferencia. El entrenamiento usó FP32 para estabilidad numérica, exportación en BF16, AdamW no fusionado, norma máxima de gradiente 0.5, una época con decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024.

Los datos proceden del dataset asterbraid/jqweave-data: 31.200 filas con 3.900 reservadas para validación, generadas por gramática a partir de 39 familias de tareas. Cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, lo que constituye la verificación de ejecución que da nombre a la etiqueta `execution-verified`. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares petición/comando verificados. La innovación técnica destacable no está en la arquitectura sino en el contrato de salida y en la verificación por ejecución de cada referencia.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y una muestra del JSON de entrada.
- Salida con contrato estricto: un único comando `jq` sin nombre de fichero, sin tubería de shell, sin Markdown y sin explicación.
- Cobertura de 39 familias de tareas sintéticas (selección de campos, filtrado, transformaciones y agregaciones sobre JSON).
- Ejecución opcional mediante el CLI incluido, con guarda de seguridad que restringe la ejecución a `jq` sobre stdin/stdout.
- Soporte de tool calling / function calling: no disponible de forma nativa; la integración se hace invocando el modelo y ejecutando el comando resultante.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo emite un único comando, no planifica cadenas de comandos.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: verificación por ejecución de las referencias de entrenamiento; no hay modo thinking, visión ni audio.

## Casos de uso

- Automatización de filtros en pipelines de datos: dado un registro JSON de ejemplo y una petición como "extrae el campo name", el modelo genera el comando `jq` que se aplica sobre lotes de registros, aprovechando su contrato de salida sin Markdown para encadenarlo directamente en scripts.
- Herramienta de línea de comandos para desarrolladores: el CLI incluido permite pasar un JSON por stdin y obtener el comando `jq`, con la opción `--run` para ejecutarlo bajo la guarda de seguridad, útil en terminales locales sin conexión.
- Asistente integrado en editores o notebooks: el modelo se invoca desde Python con `generate_command` para sugerir expresiones `jq` mientras se inspecciona un JSON, con la ventaja de que corre en CPU o GPU de consumo.
- Enseñanza y documentación de `jq`: al generar comandos a partir de descripciones explícitas, sirve como apoyo para usuarios que conocen la operación deseada pero no la sintaxis, siempre revisando la salida antes de usarla.
- Procesamiento de logs y respuestas de API en local: para entornos con requisitos de privacidad, el modelo funciona offline sin claves de API y con 1.5B parámetros cabe en hardware modesto.
- Despliegue en servidores de inferencia ligeros: los builds GGUF Q4_K_M y Q8_0 permiten servirlo con llama.cpp (`llama-server`) u Ollama, integrándolo como microservicio interno de generación de comandos `jq`.
- Preprocesado en pipelines de CI/CD: validar o generar transformaciones JSON en tests y scripts de integración, con la cautela de que el conjunto de test es sintético y la generalización real es limitada.

## Benchmarks y rendimiento

Generación greedy, una predicción por fila. "Válido" significa que `jq` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en una segunda entrada.

| Modelo | Test valido | Test correcto | Preguntas reales valido | Preguntas reales correcto |
|---|---:|---:|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) | 54,0% (27/50) | 10,0% (5/50) |
| **Jqweave 1.5B** | **100,0% (3900/3900)** | **100,0% (3900/3900)** | **62,0% (31/50)** | **12,0% (6/50)** |

El split de test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribución, no competencia general. El conjunto de preguntas reales son 50 tareas revisadas manualmente a partir de preguntas de Stack Overflow, sin solapamiento de entradas ni de pares petición/comando con los datos sintéticos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,1 GB solo para pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y caché KV; en Q8_0 alrededor de 1,6 GB; en Q4_K_M alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3050, RTX 4060, T4); A100 y H100 son sobredimensionadas para este tamaño y solo se justifican por agregación de peticiones.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con cuantización Q4_K_M o Q8_0; también es viable en CPU.
- Opciones de despliegue: Transformers (con el paquete `jqweave`), llama.cpp (`llama-server -m jqweave-1.5b.Q4_K_M.gguf`), Ollama (`ollama create jqweave-1.5b -f Modelfile`) y text-generation-inference (etiqueta `text-generation-inference` presente en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el build Q4_K_M superó una prueba de humo real con `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test sintetico (correcto) | Preguntas reales (correcto) | Licencia |
|---|---|---:|---:|---:|---|
| Jqweave 1.5B | 1,54B | 1024 | 100,0% | 12,0% | Apache-2.0 |
| Jqweave 0.5B | no disponible | no disponible | 100,0% | 10,0% | Apache-2.0 |
| Jqweave 7B Real | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible | no disponible | no disponible | Apache-2.0 |

La comparación relevante es interna a la familia Jqweave: el 0.5B iguala al 1.5B en el test sintético pero rinde peor en preguntas reales (10% frente a 12%), mientras que el 7B Real se presenta como la versión de mayor precisión y el 1.5B como la opción de menor memoria. No se dispone de datos de benchmarks del modelo base en la información proporcionada para comparar la ganancia del ajuste.

## Limitaciones y advertencias

- Solo inglés y una única entrada `jq`; no admite nombres de fichero, módulos, acceso al entorno ni entradas adicionales.
- El test sintético es en distribución y no establece precisión general en el mundo real; el 12% de corrección en preguntas reales evidencia una generalización limitada.
- Las salidas pueden ser sensibles a la formulación de la petición; se recomienda usar operaciones, campos y valores explícitos.
- Riesgo de alucinación: un comando puede ser válido para `jq` pero implementar la petición equivocada; hay que revisar los comandos generados antes de usarlos.
- La guarda de ejecución de `jqweave.execution.run_jq` rechaza ficheros, opciones adicionales, módulos, acceso al entorno e inputs extra, y aplica límites de CPU, memoria, tamaño de fichero y tiempo de reloj, pero no sustituye la revisión humana.
- Licencia Apache-2.0 para código y pesos, apta para uso comercial; los datos de entrenamiento son CC-BY-4.0 y exigen atribuir a Asterbraid al redistribuirlos.
- El contexto de entrenamiento de 1024 tokens limita la longitud de las peticiones y de las muestras JSON que se pueden pasar de forma fiable.
- No se han publicado sesgos conocidos ni evaluaciones de robustez fuera del dominio `jq`; el modelo no debe usarse como generador de texto general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Versión de mayor precisión: https://huggingface.co/asterbraid/jqweave-7b-real
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
