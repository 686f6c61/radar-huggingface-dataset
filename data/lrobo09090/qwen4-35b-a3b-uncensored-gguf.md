# lrobo09090/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF de una variante "uncensored" del modelo Qwen4-35B-A3B de Alibaba (Qwen). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura "35B-A3B". La variante ha sido sometida a un proceso de abliteration (eliminación de las direcciones de rechazo en los pesos) para reducir las negativas del modelo a responder peticiones sensibles.

El repositorio, publicado por el usuario lrobo09090, distribuye cuantizaciones GGUF generadas por AtomicChat con tablas de importancia (imatrix) y dos versiones: v1.8 (original) y v6 (con una LoRA de reparación separada). El pipeline declarado es image-text-to-text, por lo que el modelo base parece soportar entrada multimodal de imagen y texto, aunque la model card no detalla las capacidades de visión.

Es relevante porque permite ejecutar localmente un modelo MoE de 35B con solo ~3B parámetros activos, lo que reduce el coste computacional por token y facilita el despliegue en hardware de consumo mediante llama.cpp, a cambio de asumir los riesgos de una variante sin salvaguardas y de un repositorio con escasa validación comunitaria (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (y otros formatos en el repo); Safetensors BF16, FP8, NVFP4 (v1.8); MLX 4-bit en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dividido en 2 shards por cuantizacion), Safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un throughput alto con un coste de memoria de pesos completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La variante "Uncensored" se ha obtenido mediante abliteration, una técnica que identifica y elimina las direcciones de activación asociadas al rechazo de peticiones. La cuantización GGUF se ha realizado con imatrix (tablas de importancia) mediante el pipeline de AtomicChat. La versión v6 incorpora una LoRA de reparación separada (Repair LoRA) que, según la model card, reduce el número de tokens de salida un 19,1% y el tiempo total un 17,1% frente a v1.8 en 2.400 ejecuciones emparejadas. No se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Capacidad multimodal image-text-to-text declarada en el pipeline (entrada de imagen y texto), aunque sin detalles sobre resolución, número de imágenes o tareas de visión soportadas.
- Procesamiento de lenguaje natural multilingüe: no se especifican idiomas concretos.
- Posible soporte de tool calling y razonamiento multi-paso: no confirmado en la información disponible.
- Modo "uncensored": el modelo responde a peticiones que el modelo base rechazaría, gracias a la abliteration.
- Compatibilidad con llama.cpp y Atomic Chat para ejecución local.
- No se mencionan capacidades de audio, thinking mode explícito ni etiquetas think en la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: evaluar cómo la abliteration afecta a la tasa de rechazo, la calidad de las respuestas y la tendencia a la alucinación en comparación con el modelo base Qwen4-35B-A3B.
- Generación de contenido creativo sin filtros: redacción de ficción, guiones o narrativa que aborde temas sensibles, aprovechando la ausencia de rechazos y la ventana de contexto del modelo base (no especificada).
- Despliegue local en estaciones de trabajo con GPU de consumo: al ser MoE con ~3B activos, las cuantizaciones IQ2/IQ3/IQ4 permiten ejecutar el modelo en GPUs de 24-48 GB de VRAM con llama.cpp, manteniendo un throughput superior al de un modelo denso de 35B.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados, siempre que se valide la calidad de la componente de visión.
- Asistentes de código y análisis técnico en entornos aislados: uso en pipelines internos donde no se requiere moderación de contenido y se prioriza el control local de los datos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples formatos (IQ2_XS hasta Q4_K_M) y dos versiones (v1.8 y v6 con Repair LoRA), lo que permite medir el impacto de la cuantización y de la LoRA en calidad y latencia.
- Chat y roleplay sin restricciones temáticas en aplicaciones de entretenimiento, con la advertencia de que el contenido generado no está moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación interna entre v1.8 y v6 con Repair LoRA: en 2.400 ejecuciones emparejadas, v6 usó un 19,1% menos de tokens de salida y tardó un 17,1% menos de tiempo. No hay datos de MMLU, HumanEval, GSM8K ni de calidad frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del modelo (35B parámetros), las cuantizaciones IQ2_XS/IQ2_XXS ocuparían aproximadamente 10-12 GB, IQ3_S ~15 GB, IQ4_XS ~18-20 GB y Q4_K_M ~20-22 GB, más overhead de contexto KV. Estas cifras son estimaciones y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 3090/4090 (24 GB) con cuantizaciones IQ2-IQ4 y contexto moderado; para Q4_K_M con contexto largo se recomendarían GPUs de 32-48 GB (A6000, RTX A6000, L40S) o A100/H100 para mayor margen.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 con cuantizaciones bajas (IQ2/IQ3/IQ4) y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat, y presumiblemente Ollama o LM Studio por compatibilidad GGUF; no se menciona vLLM ni TGI para GGUF.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, el throughput esperado es alto para su tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF, Safetensors, MLX | Variante abliterated, 0 descargas/likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | apache-2.0 (segun repo) | Safetensors oficial | Modelo original con salvaguardas |
| Otras variantes uncensored de Qwen (p. ej. Qwen3-30B-A3B abliterated) | ~30B / ~3B activos | no disponible | depende del autor | GGUF | Categoría similar, sin datos comparativos disponibles |

No se dispone de benchmarks que permitan comparar el rendimiento de esta variante con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina las salvaguardas de contenido: el modelo puede generar contenido dañino, ilegal o sensible sin rechazo, lo que lo hace inadecuado para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad; la abliteration puede degradar la coherencia y aumentar las respuestas inventadas.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni evidencia de que las cuantizaciones funcionen correctamente.
- Tamaño del repo de 517,5 GB: incluye múltiples cuantizaciones y formatos; descargar solo los shards necesarios.
- No se especifican idiomas soportados ni longitud de contexto; hay que consultar la model card del modelo base Qwen4-35B-A3B para esos datos.
- Licencia apache-2.0 declarada, pero el modelo base y la variante uncensored pueden tener condiciones adicionales; verificar antes de uso comercial.
- La capacidad de visión (image-text-to-text) está declarada en el pipeline pero no documentada; no asumir calidad en tareas de imagen sin pruebas.
- Las versiones v1.8 y v6 usan los mismos nombres de fichero: mantenerlas en carpetas separadas para evitar mezclar shards.
- El recuento de parámetros no está verificado por la plataforma; las cifras de VRAM son estimaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lrobo09090/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de AtomicChat (referenciado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
