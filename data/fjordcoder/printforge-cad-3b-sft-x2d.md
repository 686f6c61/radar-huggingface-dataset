# fjordcoder/printforge-cad-3b-sft-x2d

## Resumen
printforge-cad-3b-sft-x2d es un fine-tuning mediante SFT (supervised fine-tuning) del modelo Qwen/Qwen2.5-Coder-3B-Instruct, publicado por el usuario fjordcoder bajo el proyecto PrintForge, orientado aparentemente a tareas de código aplicadas a CAD e impresión 3D (según el nombre del repositorio). Se distribuye en formato transformers y safetensors, con un tamaño de repositorio de aproximadamente 0,1 GB.

El modelo hereda la arquitectura y el tamaño de Qwen2.5-Coder-3B-Instruct (aproximadamente 3 000 millones de parámetros, contexto nativo de 32 768 tokens), aunque la model card no documenta detalles del dataset de entrenamiento, hiperparámetros, duración de entrenamiento ni evaluaciones. La información disponible se limita a las etiquetas de la model card, la referencia al modelo base y los entornos de entrenamiento empleados (TRL 1.20.0, Transformers 5.27.1, PyTorch 2.16.0).

Es relevante como ejemplo de ajuste reciente de un modelo de código pequeño (3B) para un dominio vertical concreto (generación de código para CAD y fabricación aditiva), ejecutado con Hugging Face Jobs sobre hardware A100-large. Al ser un repositorio de reciente creación, con cero descargas y cero likes, no dispone aún de validación comunitaria ni de benchmarks públicos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | ~3 000 millones (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (capacidad nativa del modelo base; no documentada explícitamente en la model card) |
| Tipos de cuantización | no disponible (el repo referencia safetensors; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el modelo base soporta inglés y varios idiomas, pero no está documentado en este repo) |
| Licencia | no disponible (la model card contiene "licence: license" sin especificar licencia concreta) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only con atención de contexto completo, entrenado originalmente por Alibaba/Qwen con datos masivos de código, matemáticas e instrucciones. Sobre esa base se aplicó un SFT adicional (supervised fine-tuning) con la librería TRL (versión 1.20.0), frameworks Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3, ejecutado mediante Hugging Face Jobs en hardware a100-large.

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF, DPO, RLAIF o preferencia, ni si se aplicó algún tipo de destilación. Tampoco se documentan técnicas específicas como decodificación especulativa, atención lineal o innovaciones propias. El entrenamiento se describe como SFT pura, y el nombre del modelo ("printforge-cad-3b-sft-x2d") sugiere que los datos podrían estar relacionados con CAD o impresión 3D/x2d, aunque esto no se confirma en la model card.

## Capacidades
- Generación de texto y código, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento de programación, generación y reparación de código en Python y otros lenguajes comúnmente representados en Qwen2.5-Coder.
- Capacidad de chat multi-turno (el snippet de la model card utiliza el pipeline con mensajes estilo chat).
- Soporte de instrucciones (instruction following), aunque no se documenta explícitamente tool calling ni function calling en este repo.
- Capacidad multilingüe limitada, no documentada; el modelo base soporta inglés y otros idiomas, pero el SFT específico puede haber sesgado la distribución.
- No se documentan capacidades de visión, audio, thinking mode (etiquetas think) ni agentes autónomos.
- No se documenta el dominio CAD/impresión 3D en la model card, aunque el nombre del proyecto lo sugiere.

## Casos de uso
- Generación de scripts de Python para CAD (por ejemplo, FreeCAD, CadQuery): el modelo puede producir código paramétrico a partir de descripciones de piezas, aprovechando su especialización en código y la posible impronta del dominio CAD del SFT.
- Automatización de pipelines de impresión 3D: generación de configuraciones, scripts de slicing (CuraEngine, PrusaSlicer CLI) o transformaciones de mallas mediante código Python.
- Asistente de desarrollo de scripts de modelado procedimental para OpenSCAD: conversión de especificaciones textuales en código OpenSCAD y corrección de errores mediante iteraciones cortas de chat.
- Extracción y transformación de metadatos de archivos STL/OBJ: escritura de utilidades Python y revisión de código en un pipeline de CI/CD con tests.
- Educación técnica y tutoriales: generación de ejemplos guiados de código para impresión 3D y modelado paramétrico.
- Prototipado rápido de herramientas internas: pequeño asistente de código auto-hospedado en un entorno con GPU consumer, dado que el tamaño de 3B permite inferencia local.
- Generación de documentación técnica de APIs de librerías CAD: docstrings, comentarios y guías basadas en firmas de funciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (3B en fp16/bf16): ~6-7 GB; en 8-bit: ~3,5 GB; en 4-bit: ~2 GB, más overhead de contexto.
- GPU recomendadas: A100, H100, L40S, RTX 4090, RTX 3090 para fp16; RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 para cuantización 4-bit/8-bit.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 4080, RTX 3090, RTX 4070 y similares con 8+ GB en 4-bit; en GPUs de 12 GB también en fp16 con contexto moderado.
- Opciones de despliegue: vLLM, TGI, llama.cpp (pendiente de conversión a GGUF), Ollama (pendiente de conversión), transformers con device_map="auto" y pipeline de texto/chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo 3B en RTX 4090 con vLLM suelen observarse decenas de tokens por segundo, pero no hay datos publicados para esta variante concreta.
- Entrenamiento original: ejecutado en a100-large en Hugging Face Jobs (según la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Base | Licencia | Notas |
|---|---|---|---|---|---|
| printforge-cad-3b-sft-x2d (este) | ~3B | 32 768 (heredado) | Qwen2.5-Coder-3B-Instruct | no disponible | SFT reciente, sin benchmarks públicos |
| Qwen/Qwen2.5-Coder-3B-Instruct | ~3B | 32 768 | Qwen2.5 | Apache 2.0 (según repo original) | Modelo base, con benchmarks públicos |
| Qwen/Qwen2.5-Coder-7B-Instruct | ~7B | 32 768 | Qwen2.5 | Apache 2.0 (según repo original) | Alternativa con más parámetros para código |
| DeepSeek-Coder-V2-Lite-Instruct | ~16B MoE (2,4B activos) | 128 000 | DeepSeek | MIT (según repo original) | Alternativa de dominio código |
| StarCoder2-3B | ~3B | 16 384 | BigCode | BigCode OpenRAIL-M | Opción de ~3B con contexto menor |

La comparativa es informativa y se basa en las características conocidas de los modelos citados; no se dispone de evaluaciones comparativas realizadas para printforge-cad-3b-sft-x2d.

## Limitaciones y advertencias
- El repositorio no documenta licencia específica (aparece "licence: license" en la model card), por lo que el uso comercial no está claramente autorizado sin consultar al autor y al modelo base.
- No hay información sobre el dataset de entrenamiento, número de pasos, learning rate ni evaluación; el riesgo de oscilación y de olvido catastrófico de las capacidades generales del modelo base es desconocido.
- Riesgo de alucinación de APIs y librerías CAD/impresión 3D en ausencia de benchmarks y de documentación de datos.
- La capacidad multilingüe no se ha verificado; el modelo base soporta varios idiomas, pero el SFT puede haber sesgado la salida hacia inglés o hacia el dominio.
- El prompt de ejemplo de la model card es genérico ("If you had a time machine…"), lo que sugiere que el autor no ha publicado una guía específica de uso para el dominio CAD.
- Al ser un checkpoint de SFT sin validación comunitaria (0 descargas, 0 likes), no hay evidencia empírica de calidad en producción.
- Persistencia de sesgos heredados del modelo base Qwen2.5-Coder-3B-Instruct, no específicamente auditados.
- La longitud máxima de contexto efectiva en inferencia depende de la configuración de RoPE y de las herramientas utilizadas; no se documenta si el SFT preservó los 32 768 tokens del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/fjordcoder/printforge-cad-3b-sft-x2d
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
