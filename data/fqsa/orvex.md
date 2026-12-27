# FQsa/orvex

## Resumen

Orvex 0.1.8 es un runtime de tensores y autograd escrito en C++20 con interfaz C, paquete Python basado en NumPy y dos herramientas experimentales de entrenamiento de modelos de lenguaje. Lo desarrolla el usuario FQsa y se distribuye bajo licencia Apache 2.0. El repositorio de Hugging Face actúa como espejo del código fuente alojado en GitHub: los pesos del modelo se suministran por separado y el tamaño del repositorio es de 0,0 GB.

El proyecto resuelve la necesidad de disponer de un motor de entrenamiento e inferencia ligero, portable y sin dependencias de grandes frameworks, con backends para CPU (BLAS dinámico y fallback con tiling), Accelerate y Metal en macOS. Incluye un transformer causal de vocabulario de 256 entradas (modelo a nivel de byte), fine-tuning con adaptadores de bajo rango (LoRA), ajuste cuantizado en INT4 (QLoRA) y entrenamiento por refuerzo con GRPO. También puede cargar modelos causales compatibles con Qwen2 (config.json, tokenizer.json y safetensors) y la configuración de texto de Qwen3.5-4B.

Su relevancia actual reside en que ofrece un stack mínimo, auditable y compilable con CMake 3.20+, útil para experimentar con RLHF/GRPO y QLoRA en hardware modesto, aunque se trata de un proyecto incipiente con 0 descargas y 2 likes en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo de ejemplo a nivel de byte); soporta carga de modelos Qwen2-style y Qwen3.5-4B (24 capas DeltaNet con puerta y 8 capas de atención completa) |
| Parametros totales | No disponible para un modelo propio; el ejemplo de entrenamiento usa 1 capa, d-model 32, 4 cabezas y d-ff 64 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma general; el ejemplo de entrenamiento usa seq-len 16 y el ejemplo LoRA seq-len 8 |
| Tipos de cuantizacion | INT4 (formato `weights.orvxq4`: grupos de 64 pesos en 32 bytes empaquetados más una escala FP16); conversión de tensores F32, F16 y BF16 a FP32 en carga |
| Idiomas soportados | Inglés (en) y árabe (ar) según las etiquetas de la model card; el tokenizador BPE integrado admite símbolos a nivel de byte |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` o shards indexados; checkpoints propios `ORVEX001` y `ORVEX002`; cuantizado `weights.orvxq4` con `manifest.json`; adaptadores en `.safetensors` |

## Arquitectura y entrenamiento

Orvex implementa un runtime de tensores y diferenciación automática en C++20 con una ABI en C y enlaces Python sobre NumPy. Los ejemplos de entrenamiento construyen un transformer causal con embeddings, capas de atención y cabeza de salida, con un vocabulario por defecto de 256 entradas (modelo de bytes). El entrenamiento se divide en tres modos: `cp` (preentrenamiento que actualiza el transformer base, embeddings y cabeza de salida), `finetune` y `rl` (que actualizan adaptadores de bajo rango y la cabeza de salida). Los checkpoints `ORVEX002` almacenan arquitectura y pesos; el estado del optimizador, el número de paso y el generador aleatorio se reinician al reanudar.

La implementación de GRPO muestrea tokens sucesivos condicionados por cada prefijo generado. La recompensa es la fracción de posiciones de referencia coincidentes exactamente hasta el límite de rollout. La pérdida combina ventajas normalizadas por grupo, una ratio de política recortada y una penalización KL frente a una instantánea congelada, con log-ratios acotados por estabilidad numérica. Cuando todas las recompensas del grupo coinciden, la ventaja relativa es cero y la CLI informa `updates=0`. El propio autor advierte de que esta recompensa simple no mide calidad de escritura ni razonamiento. Para QLoRA sobre Qwen3.5-4B, la base cuantizada permanece congelada en las tres etapas.

## Capacidades

- Generación de texto autorregresiva con modelos causales cargados desde directorios locales compatibles con Qwen2.
- Entrenamiento completo, fine-tuning con LoRA y ajuste cuantizado INT4 (QLoRA) del modelo Qwen3.5-4B de texto.
- Entrenamiento por refuerzo con GRPO sobre checkpoints propios, con recompensa por coincidencia exacta de posiciones.
- Autograd con broadcasting, atención, convoluciones, optimizadores y bloques anidados `no_grad`.
- Tokenizador BPE integrado con símbolos a nivel de byte y tokens añadidos.
- Interfaz doble: API C (cabecera `abi.h`) y paquete Python sobre NumPy.
- Soporte multilingüe declarado para inglés y árabe en las etiquetas del repositorio.
- Backends de cómputo: CPU con BLAS dinámico y fallback con tiling en Linux, Accelerate y Metal en macOS; compilación portable con `ORVEX_PORTABLE=ON`.
- Comando `orvex-update` para actualizar una instalación editable desde Git o actualizar el paquete `orvex-ai` con pip.

## Casos de uso

- Experimentación con GRPO en hardware modesto: el entrenamiento por refuerzo funciona sobre checkpoints propios de reducidas dimensiones y permite estudiar la dinámica de ventajas normalizadas y penalización KL sin infraestructura distribuida.
- Fine-tuning de Qwen3.5-4B en INT4: el formato `weights.orvxq4` reduce los pesos a 4 bits con escalas FP16 por grupo de 64, permitiendo adaptar el modelo con LoRA manteniendo la base congelada en una sola GPU de consumo.
- Enseñanza de sistemas de autograd: el paquete Python expone tensores con `requires_grad`, retropropagación y comprobaciones numéricas en `tests/test_python.py`, adecuado para docencia de diferenciación automática.
- Investigación en tokenización a nivel de byte: el modelo de ejemplo con vocabulario de 256 entradas y entrenamiento sobre bytes crudos (`--data corpus.txt`) sirve para analizar modelos de lenguaje sin tokenizador previo.
- Integración en proyectos C/C++ embebidos: la ABI en C en `include/orvex/abi.h` permite incorporar inferencia y autograd en aplicaciones nativas sin Python, con convenciones explícitas de buffers y estados.
- Evaluación cualitativa de modelos locales: los modos `generate` aceptan prompts en inglés y árabe y adaptadores `.safetensors`, útiles para comparar checkpoints antes de desplegar en producción.
- Desarrollo y validación continua: la integración con CTest y el flujo definido en `.github/workflows/ci.yml` permiten verificar builds en macOS y Ubuntu con pruebas numéricas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona mediciones locales realizadas en un único Mac en el momento de la publicación, sin cifras concretas de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- Compilador C y C++20, CMake 3.20 o superior, entorno POSIX y Python 3.9+ con NumPy 1.24 o superior.
- macOS: Accelerate y Metal habilitados por defecto; compilación solo CPU con `-DORVEX_METAL=OFF`.
- Linux: backend CPU con carga dinámica de BLAS y fallback con tiling.
- No se especifica VRAM mínima en la documentación disponible. Para el ejemplo de entrenamiento integrado (1 capa, d-model 32, d-ff 64, seq-len 16) los requisitos son mínimos y cabe en cualquier máquina moderna.
- Para QLoRA sobre Qwen3.5-4B cuantizado en INT4 el autor indica que, además de los pesos empaquetados, hacen falta espacio para el resto de parámetros y buffers de ejecución; no se aportan cifras de VRAM.
- Opciones de despliegue: CLI `orvex-train`, paquete Python `orvex-ai`, uso directo de la librería compartida C/C++ y puntos de entrada C; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Interfaz | Estado en Hugging Face |
|---|---|---|---|---|
| Orvex 0.1.8 | Runtime de tensores y autograd C++20 con entrenamiento LM | Apache 2.0 | C, C++, Python/NumPy | Espejo de código, 0 descargas, 2 likes |
| PyTorch | Framework de autograd y entrenamiento | BSD | Python, C++ | No aplica (no es un modelo) |
| llama.cpp | Motor de inferencia LLM en C/C++ | MIT | C, CLI, bindings | No aplica (no es un modelo) |
| Qwen3.5-4B | Modelo LLM el que Orvex aplica QLoRA | No disponible en la informacion | Safetensors | Repositorio oficial en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico de Orvex con estas alternativas.

## Limitaciones y advertencias

- No se distribuyen pesos del modelo en este repositorio: es un espejo del código fuente y los pesos deben obtenerse por separado.
- El tokenizador BPE integrado puede producir resultados distintos a otros tokenizadores si el modelo usa normalización, pre-tokenización o plantillas de chat personalizadas.
- El estado del optimizador, el número de paso y el generador aleatorio se reinician al reanudar un checkpoint `ORVEX002`; no se reanuda el entrenamiento desde el punto exacto.
- La recompensa de GRPO se basa en coincidencia exacta de posiciones y, según el autor, no mide calidad de escritura ni razonamiento.
- El uso directo de C++ compartiendo arenas de memoria requiere coordinación manual; las entradas C serializan el acceso al workspace compartido.
- La carga de modelos convierte F32, F16 y BF16 a FP32, lo que incrementa el consumo de memoria respecto al almacenamiento original.
- Proyecto muy reciente (creado el 19 de diciembre de 2026) con 0 descargas y 2 likes: madurez y soporte comunitario limitados.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre los modelos de terceros que carga (por ejemplo, Qwen3.5-4B tiene su propia licencia, no detallada aquí).
- No se ha documentado el comportamiento multilingüe más allá de las etiquetas de inglés y árabe; el resto de idiomas no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FQsa/orvex
- Código fuente en GitHub: https://github.com/Fq-sa/orvex
- Paquete en PyPI: https://pypi.org/project/orvex-ai/
- Configuración de Qwen3.5-4B referenciada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
