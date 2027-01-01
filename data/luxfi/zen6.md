# luxfi/zen6

## Resumen

Zen 6 27B (edición Lux Network, NVFP4 y FP8) es un modelo vision-language multilingüe de 27.000 millones de parámetros y arquitectura densa, derivado mediante fine-tuning del modelo canónico `zenlm/zen6` y publicado por `luxfi` con licencia Apache 2.0. Está empaquetado para GPUs NVIDIA con cuantización mixta NVFP4/FP8 de ModelOpt y con un modelo borrador complementario DFlash2 para decodificación especulativa.

El modelo combina 64 capas de texto de tipo Zen 6 Hybrid Gated DeltaNet con un codificador de visión integrado, y declara una longitud máxima de 262.144 posiciones en su `config.json`. Su pipeline declarado es `image-text-to-text` y la model card lo describe como un modelo vision-language conversacional.

Su relevancia radica en el enfoque de despliegue: cuantización NVFP4 y FP8 orientada a GPUs Blackwell, integración con motores de inferencia como vLLM y SGLang (aunque la model card solo muestra quickstart para Hanzo Engine y vLLM), y un borrador de decodificación especulativa incluido en el propio repositorio. El repositorio ocupa 25,8 GB e incluye los pesos principales en tres shards de safetensors más el borrador DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Hybrid Gated DeltaNet: 64 capas de texto más codificador de visión integrado; arquitectura densa (no MoE) |
| Parametros totales | 27B (27.000 millones) según la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 posiciones máximas (`config.json`) |
| Tipos de cuantizacion | NVFP4 y FP8, cuantización mixta con NVIDIA ModelOpt (193 módulos NVFP4, 208 módulos FP8) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2.194 tensores en 3 shards para los pesos principales, más `dflash2/model.safetensors` para el borrador especulativo) |
| Tamano del repositorio | 25,8 GB (25.770.515.176 bytes en 4 archivos de pesos) |
| Modelo base | `zenlm/zen6` (relación: finetune) |
| Pipeline | image-text-to-text |
| Motores soportados | vLLM, SGLang, Hanzo Engine |
| Decodificacion especulativa | Borrador DFlash2 incluido (`dflash2/model.safetensors`, 3.848.817.896 bytes) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida denominada Zen 6 Hybrid Gated DeltaNet con 64 capas de texto, un codificador de visión integrado y 262.144 posiciones máximas de contexto. Gated DeltaNet es una familia de mecanismos de atención lineal/estado recurrente, por lo que el diseño combina atención estándar con capas recurrentes lineales, lo que explica que pueda sostener contextos de 262K con un coste cuadrático evitado en parte. Los pesos están cuantizados con precisión mixta de ModelOpt: 193 módulos en NVFP4 y 208 módulos en FP8.

El modelo es un fine-tuning del modelo canónico `zenlm/zen6` (relación `finetune`), reempaquetado como edición Lux Network para nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento. Tampoco se documenta si el fine-tuning de la edición Lux añadió datos propios o solo ajustó la cuantización y el empaquetado. Entre las innovaciones técnicas documentadas destaca el borrador DFlash2 para decodificación especulativa y la orientación explícita a GPUs NVIDIA Blackwell.

## Capacidades

- Generación de texto conversacional multilingüe (inglés y chino declarados, además de categoría multilingüe).
- Comprensión de imagen y texto combinados: pipeline `image-text-to-text` con codificador de visión integrado.
- Contexto largo de hasta 262.144 posiciones, apto para documentos extensos o conversaciones prolongadas.
- Decodificación especulativa mediante el borrador DFlash2 incluido en el repositorio, que acelera la generación sin cambiar el modelo objetivo.
- Ejecución en GPUs NVIDIA Blackwell con peso NVFP4/FP8 y soporte mediante ModelOpt.
- Compatibilidad de despliegue con vLLM, SGLang y Hanzo Engine.
- No se documentan en la model card capacidades específicas de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Procesamiento de documentos escaneados con OCR y resumen: el modelo acepta imágenes y texto y puede resumir o extraer información estructurada de páginas, contratos o facturas, aprovechando el contexto de 262.144 posiciones para documentos completos en una sola pasada.
- Atención al cliente multimodal en inglés y chino: conversaciones multi-turno con adjuntos de imagen (capturas, fotos de producto), con ventana suficiente para mantener historial largo sin truncar.
- Asistencia a desarrolladores sobre capturas de interfaz o diagramas: el modelo puede interpretar diagramas de arquitectura, pantallas de error o gráficos y generar explicaciones o fragmentos de código asociados, integrándose vía vLLM en herramientas internas.
- Análisis de documentación técnica y manuales: ingesta de manuales con tablas e ilustraciones y respuesta a preguntas concretas sobre ellos, usando la longitud de contexto extendida.
- Generación de descripciones y etiquetas para catálogos visuales: por lotes, con servidor vLLM o SGLang en GPU Blackwell, para poblar metadatos textuales a partir de imágenes de producto.
- Despliegue en nodos distribuidos con inferencia verificable: la edición Lux está pensada para nodos de Lux Network con atestación post-cuántica y verificación on-chain de la inferencia, escenario no habitual y motivo del empaquetado específico.
- Servicios de razonamiento visual con baja latencia en GPUs Blackwell: la combinación de cuantización NVFP4 y decodificación especulativa facilita flujos interactivos con imágenes en bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño real de pesos: 21,9 GB para los pesos principales en NVFP4/FP8 y 3,85 GB adicionales para el borrador DFlash2 (25,77 GB totales en el repositorio).
- VRAM para inferencia: los pesos principales en NVFP4/FP8 ocupan alrededor de 22 GB, por lo que se necesita una GPU con al menos 24 GB de VRAM para cargarlos íntegros (por ejemplo, una RTX 4090 o L4 de 24 GB), con margen ajustado para KV cache; una A6000 o RTX A6000 (48 GB) y GPUs H100/A100 de 48-80 GB ofrecen más holgura, especialmente con contexto cercano a 262K.
- Decodificación especulativa DFlash2: suma unos 4 GB adicionales de VRAM si se carga el borrador, elevando el requisito práctico a alrededor de 26 GB para pesos más borrador.
- Cabida en consumer GPU: es viable en RTX 4090 (24 GB) solo con margen reducido y contextos cortos; no cabe en GPUs consumer de 8, 12 o 16 GB.
- GPUs objetivo declaradas: NVIDIA Blackwell, por la cuantización NVFP4 (que requiere hardware con soporte NVFP4).
- Opciones de despliegue: vLLM (`vllm serve luxfi/zen6 --trust-remote-code`), SGLang (etiquetado en tags) y Hanzo Engine (`hanzo-engine serve -m luxfi/zen6 --port 36900`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Motores | Disponibilidad |
|---|---|---|---|---|---|---|
| luxfi/zen6 | 27B densos | 262.144 | vision-language (image-text-to-text) | Apache 2.0 | vLLM, SGLang, Hanzo Engine | Hugging Face (`luxfi/zen6`) |
| zenlm/zen6 (canónico) | 27B densos | 262.144 | visión-texto | Apache 2.0 (según NOTICE) | No documentado en la model card citada | Hugging Face (`zenlm/zen6`) |
| zenlm/zen6-gguf | Derivado del canónico | Heredado | visión-texto | Apache 2.0 | llama.cpp/GGUF (probable por formato; no confirmado) | Hugging Face (`zenlm/zen6-gguf`) |
| zenlm/zen6-mlx | Derivado del canónico | Heredado | visión-texto | Apache 2.0 | Apple Silicon MLX | Hugging Face (`zenlm/zen6-mlx`) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de 27B. Las alternativas estrictamente comparables disponibles en la información son variantes del mismo modelo base (`zenlm/zen6`, `zenlm/zen6-gguf`, `zenlm/zen6-mlx`); no se incluyen modelos externos porque no hay información que permita una comparación rigurosa.

## Limitaciones y advertencias

- No hay datos de benchmarks publicados, por lo que el rendimiento en tareas concretas no está documentado.
- Los idiomas declarados son inglés y chino (más categoría multilingüe genérica), pero no se especifica cobertura real en castellano; se debe validar antes de uso en español.
- La model card no menciona alineamiento explícitamente (RLHF, DPO) ni filtros de seguridad; el riesgo de alucinación no está caracterizado en la documentación disponible.
- La cuantización NVFP4 puede degradar la calidad respecto a los pesos del modelo canónico; conviene comparar con `zenlm/zen6` en tareas sensibles.
- La cuantización NVFP4 depende de hardware NVIDIA Blackwell; en GPUs no Blackwell la ejecución puede no ser óptima o no estar soportada.
- El idioma y la licencia son Apache 2.0, compatible con uso comercial, pero la model card remite a NOTICE y LICENSE para atribuciones y obligaciones que deben revisarse.
- El borrador DFlash2 exige unos 4 GB extra de VRAM y su uso conjunto con el modelo objetivo puede complicar la configuración en GPUs de 24 GB.
- El modelo está finetuneado para un caso de uso específico (nodos Lux Network con atestación post-cuántica y verificación on-chain); fuera de ese entorno, la "edición Lux" no aporta ventajas funcionales documentadas sobre el modelo canónico.
- La model card está fechada en 2027-01-01 y el autor `luxfi` no tiene descargas ni likes en el momento de redacción; debe verificarse el soporte mantenido y la reproducibilidad con `--revision <commit-sha>`.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/luxfi/zen6
- Modelo canónico: https://huggingface.co/zenlm/zen6
- Variante MLX: https://huggingface.co/zenlm/zen6-mlx
- Variante GGUF: https://huggingface.co/zenlm/zen6-gguf
- Ficheros de licencia y avisos: https://huggingface.co/zenlm/zen6/raw/main/LICENSE · https://huggingface.co/zenlm/zen6/raw/main/NOTICE
- Sumas de verificación: https://huggingface.co/zenlm/zen6/raw/main/SHA256SUMS
- Lux Network: https://lux.network
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de Zoo: https://zoo.network
- Perfil de la CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO: https://www.linkedin.com/in/zeekay/
