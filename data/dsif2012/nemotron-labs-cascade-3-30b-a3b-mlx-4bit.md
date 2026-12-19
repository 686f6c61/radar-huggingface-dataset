# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una cuantización en 4 bits (formato MLX affine, group_size=64) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario dsif2012. El modelo original es un transformer híbrido de NVIDIA que combina capas Mamba-2 con mezcla de expertos (MoE) y atención, identificado en la librería como `nemotron_h`, con 52 capas y una ventana de contexto de hasta 1.048.576 tokens. Está post-entrenado para tareas de coding agéntico, uso de terminal y flujos de ciberseguridad.

La relevancia de esta versión concreta radica en que reduce el peso en disco a 16,57 GiB y el uso de RAM activa a 16,56 GB (pico de 16,74 GB), lo que permite ejecutar un modelo de 30B parámetros totales con 3B activos en Macs de 24 o 32 GB de memoria unificada mediante `mlx-lm`. El autor reporta 183,6 tok/s de decodificación en un Mac Studio M5 Max de 128 GB, una carga en frío de 0,85 s y una prueba aritmética de cordura superada. El repo tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE + Attention (`nemotron_h`), 52 capas, 6 capas de atención con 2 KV heads |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | MLX 4-bit affine, group_size=64 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (MLX), 16,57 GiB en disco |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida `nemotron_h` que alterna capas Mamba-2 (modelo de espacio de estados) con capas de mezcla de expertos y un número reducido de capas de atención (6 de las 52, con 2 KV heads). Esta combinación reduce drásticamente la huella del KV-cache en contextos largos, lo que explica que se pueda sostener una ventana de 1.048.576 tokens con un coste de memoria contenido. El modelo es MoE con 30B parámetros totales y 3B activos por token.

El post-entrenamiento del modelo base está orientado a coding agéntico, uso de terminal y ciberseguridad, según la model card. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización MLX 4-bit es una transformación estándar de `mlx-lm` (affine, group_size=64) sin información de calibración imatrix en esta variante concreta (a diferencia de las variantes oQ del mismo autor).

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento activable mediante etiquetas think (`enable_thinking=True`).
- Coding agéntico y uso de terminal, con soporte de tool calling en formato `qwen3_coder`.
- Razonamiento multi-paso y flujos de agente, según el post-entrenamiento declarado.
- Flujos de ciberseguridad (capacidad declarada en la model card del autor de la cuantización).
- Contexto largo de hasta 1.048.576 tokens con huella de KV-cache reducida.
- Capacidades multilingües: no disponible.
- Visión, audio: no disponibles.

## Casos de uso

- Asistente de coding en local para desarrolladores en Mac: el modelo puede generar y revisar código Python, con tool calling en formato `qwen3_coder`, ejecutándose íntegramente en un Mac de 24 o 32 GB sin depender de la nube.
- Automatización de terminal y tareas de sistema: su post-entrenamiento en uso de terminal permite integrarlo en scripts que interpretan salida de comandos y proponen acciones correctivas, con el modo de razonamiento activado para tareas de varios pasos.
- Análisis de repositorios completos: la ventana de 1.048.576 tokens y el bajo coste de KV-cache permiten cargar codebases extensos o logs largos en una sola pasada para resúmenes, búsqueda semántica o detección de patrones.
- Revisión de seguridad y triaje de alertas: el post-entrenamiento en ciberseguridad lo hace adecuado para clasificar hallazgos, explicar vulnerabilidades y proponer mitigaciones en pipelines internos.
- Agentes multi-paso con herramientas: con tool calling y razonamiento activable, puede orquestar llamadas a APIs o funciones en cadenas de varios pasos, por ejemplo para consultar documentación y luego generar un parche.
- Prototipado e investigación en Apple Silicon: al ser un formato MLX estándar compatible con `mlx-lm`, LM Studio MLX, vllm-mlx y oMLX, sirve como banco de pruebas para experimentos de agentes y evaluación de modelos MoE híbridos en hardware de consumo.
- Atención al cliente técnica: conversaciones multi-turno con contexto largo para mantener el historial de incidencias y documentación de producto en la misma ventana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de ejecución en Mac Studio M5 Max (128 GB): carga en frío de 0,85 s, decodificación de 183,6 tok/s con `mlx_lm.stream_generate` y una prueba aritmética de cordura (`37 * 43 + 19 = 1610`) superada.

## Requisitos de hardware

- VRAM/RAM activa estimada: 16,56 GB en inferencia (pico de 16,74 GB), según el autor.
- Tamaño en disco: 16,57 GiB.
- Hardware objetivo declarado: Mac de 24 o 32 GB de memoria unificada (Apple Silicon).
- Verificado en Mac Studio M5 Max de 128 GB; no hay datos de rendimiento en otras GPU (A100, H100, RTX 4090) porque el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm`, LM Studio MLX, vllm-mlx y oMLX.
- Throughput reportado: 183,6 tok/s de decodificación en M5 Max; latencia de carga en frío de 0,85 s.
- No cabe en GPU consumer NVIDIA en este formato; para esas plataformas habría que usar el modelo base en otro formato de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit (este) | 30B totales / 3B activos | 1.048.576 | MLX 4-bit | openmdw-1.1 | Hugging Face (dsif2012) |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B totales / 3B activos | 1.048.576 | MLX 8-bit | openmdw-1.1 | Hugging Face (dsif2012), 31,27 GiB |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 30B totales / 3B activos | 1.048.576 | oMLX oQ4e (imatrix) | openmdw-1.1 | Hugging Face (dsif2012), 17,59 GiB |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | 1.048.576 | safetensors originales | openmdw-1.1 | Hugging Face (NVIDIA) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a modelos de otras familias; la comparativa se limita a variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- El recuento de parámetros (30B totales / 3B activos) procede del nombre del modelo y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- No hay información sobre idiomas soportados; el comportamiento multilingüe no está garantizado.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que no hay evidencia pública de rendimiento frente a alternativas.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay evaluación publicada específica para esta cuantización.
- La cuantización a 4 bits puede degradar la precisión respecto al modelo base, especialmente en tareas de razonamiento numérico o código sensible; el autor solo reporta una prueba aritmética simple.
- Licencia OpenMDW 1.1: es una licencia abierta con términos específicos que deben revisarse antes de uso comercial; no es equivalente a Apache 2.0 ni MIT.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA o AMD sin reconversión.
- El repo tiene 0 descargas y 1 like, lo que indica que es una publicación reciente y sin validación comunitaria amplia.
- El modelo está post-entrenado para ciberseguridad y uso de terminal; en producción conviene aplicar controles sobre las acciones que ejecute en entornos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de variantes MLX y oMLX: https://huggingface.co/collections/dsif2012/nemotron-labs-cascade-3-30b-a3b-omlx-oq-and-mlx-6b2612be9e589e882f435354
- Variante MLX-8bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Variante oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Variante oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Variante oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
