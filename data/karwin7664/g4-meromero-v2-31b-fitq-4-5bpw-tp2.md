# karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2

## Resumen
G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 es un checkpoint cuantizado derivado de zerofata/G4-MeroMero-v2-31B, un modelo denso de 31.000 millones de parámetros orientado a generación de texto y conversación. Lo publica el usuario karwin7664 bajo el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización por red de trellis que busca mantener calidad de inferencia a muy baja tasa de bits. El checkpoint reduce el peso del modelo a 4,50 bits por parámetro (bpw), con un tamaño de repositorio de 19,94 GB, lo que permite ejecutarlo en configuraciones de dos GPUs de 16 GiB (32 GiB totales) con KV cache cuantizada en q8.

La relevancia práctica está en que habilita la inferencia de un modelo de 31B en hardware de consumo o semiprofesional, normalmente inviable en FP16 (que requeriría más de 60 GB). El autor indica que el formato .fitq es portable entre CUDA sm_70+, sm_80+ y Apple Metal, y que el checkpoint fue verificado con `fitq verify PASS`. El modelo base es el 31B de zerofata, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base G4-MeroMero-v2-31B; probable familia Gemma 4 según tags) |
| Parámetros totales | 31.000 millones (modelo base) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | 128k (objetivo declarado del checkpoint) |
| Tipos de cuantización | FITQ 1.0 (trellis quantization), 4,50 bpw; KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | .fitq (FITQ 1.0), portable en CUDA sm_70+ / sm_80+ / Metal |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura interna del modelo base más allá de tratarse de un modelo denso de 31.000 millones de parámetros (no se indica MoE ni se detalla la familia exacta). Los tags del repositorio incluyen "gemma4", lo que sugiere una ascendencia de la familia Gemma 4, pero no se aporta confirmación técnica en la información disponible.

El checkpoint es una cuantización realizada automáticamente con el pipeline FITQ 1.0 (Fewest-Instruction Trellis Quantization) y una "EPYC2 FITQ Model Factory", con verificación de integridad SHA-256. El autor indica que el checkpoint fue validado para calidad "fast" en un objetivo de 128k de contexto. Los detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline text-generation, tags "conversational").
- Contexto largo: el checkpoint está configurado para un objetivo de 128k tokens, adecuado para tareas que requieren ventana amplia.
- Capacidad de ejecución portable: el formato .fitq está diseñado para ejecutarse en CUDA sm_70+ (Volta), sm_80+ (Ampere), Ada, Hopper, Blackwell y Metal (Apple).
- No se documentan capacidades específicas de código, matemáticas, visión, tool calling, agentes ni thinking mode en la información disponible.
- Multilingüe: no disponible.

## Casos de uso
- **Inferencia local en dos GPUs de 16 GiB**: el checkpoint está optimizado exactamente para 2×16 GiB (32 GiB totales), por lo que se puede desplegar en estaciones de trabajo con dos RTX 4060 Ti 16 GB, dos RTX 4080/5070, etc., con KV en q8.
- **Chat conversacional de contexto largo**: con 128k de contexto, permite mantener conversaciones extensas o procesar documentos largos por partes en un único prompt.
- **Prototipado con contexto de hasta 128k en entornos de investigación**: útil para analizar contratos, informes o bases de código sin recortar demasiado el texto.
- **Pruebas de rendimiento y cuantización**: el checkpoint y la herramienta FITQ (fitq-Volta) permiten validar el impacto de la cuantización a 4,50 bpw respecto al modelo base original.
- **Despliegue en Apple Silicon vía Metal**: al declarar portabilidad a Metal, puede ejecutarse en equipos Mac con capacidad suficiente para 32 GiB efectivos.
- **Evaluación comparativa frente al modelo base**: funcionamiento como referencia de calidad para comparar el rendimiento de la versión cuantizada frente al base de 31B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta la verificación de integridad (`fitq verify PASS`) y el objetivo de calidad "fast" a 128k; no hay datos de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware
- **VRAM estimada**: 32 GiB totales (2×16 GiB), con KV cache en q8, según el propio autor.
- **GPU recomendadas**: el checkpoint es portable a CUDA sm_70+ (V100), sm_80/86 (A100, RTX 30), sm_89 (RTX 40, L40S), sm_90a (H100, H200), sm_100+/sm_120a (Blackwell, RTX 50, RTX PRO 6000) y Apple Metal. El requisito clave es disponer de 32 GiB de VRAM efectivos, por ejemplo dos RTX 4060 Ti 16 GB o dos RTX 4080 16 GB.
- **GPUs de consumo**: sí, en configuraciones de dos GPUs de 16 GB; en una sola GPU de consumo no cabe a 4,50 bpw.
- **Opciones de despliegue**: el checkpoint está en formato .fitq, por lo que requiere los motores Xceed (CUDAXceed o los forks por arquitectura: AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed) y la herramienta fitq-Volta. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que la comparativa numérica no está disponible. A modo estructural, las alternativas en la misma categoría (modelos densos de 30B cuantizados a ~4-5 bits para inferencia en 32 GiB) serían checkpoints GGUF/AWQ/GPTQ de modelos densos de 30B de la familia Gemma/Mistral/Qwen, pero no hay cifras de calidad, contexto ni licencia comparables en la información disponible.

## Limitaciones y advertencias
- No hay datos sobre idiomas soportados ni sobre sesgos del modelo base.
- La calidad tras la cuantización a 4,50 bpw no está documentada con benchmarks; puede degradarse en tareas de razonamiento, matemáticas o código.
- El formato .fitq es un formato nuevo y dependiente de un ecosistema propio (CUDAXceed); requiere usar los motores Xceed en lugar de herramientas estándar como llama.cpp, vLLM u Ollama.
- La licencia es apache-2.0, heredada del modelo base, por lo que el uso comercial está permitido siempre que se respete la licencia del modelo base (zerofata/G4-MeroMero-v2-31B) y la atribución correspondiente.
- No se documentan capacidades de tool calling, agentes ni thinking mode; no conviene asumirlas.
- El modelo base es de procedencia poco documentada (zerofata/G4-MeroMero-v2-31B); la falta de model card detallada del base limita la evaluación de riesgos.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Repositorio principal Xceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Sponsor: https://github.com/sponsors/wjsghk7664
- X (Twitter): https://x.com/CudaXceed
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Herramienta de cuantización: https://github.com/wjsghk7664/fitq-Volta
- Forks por arquitectura: AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense y los forks completos VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed (en https://github.com/wjsghk7664/).
