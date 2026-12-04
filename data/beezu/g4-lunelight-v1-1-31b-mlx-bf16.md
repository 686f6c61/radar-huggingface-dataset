# beezu/G4-LuneLight-v1.1-31B-mlx-bf16

## Resumen

G4-LuneLight-v1.1-31B-mlx-bf16 es una conversión al formato MLX del modelo zerofata/G4-LuneLight-v1.1-31B, un ajuste fino (finetune) de la familia Gemma 4. La conversión la firma el usuario beezu y se ha realizado con mlx-lm 0.32.2, lo que permite ejecutar el modelo de forma nativa en hardware Apple Silicon (M1/M2/M3/M4) mediante el framework MLX de Apple. El repositorio contiene pesos en bfloat16 (bf16) con safetensors, lo que da un tamaño de 61,4 GB.

El modelo cuenta con 30.697.345.280 parámetros totales (aproximadamente 30,7 mil millones), lo que lo sitúa en la gama de modelos densos de gran tamaño. Está etiquetado como text-generation y conversational, y su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Al derivar de Gemma 4, hereda la arquitectura transformer decoder-only propia de esa familia.

La relevancia de esta ficha reside en que se trata de una conversión MLX de un finetune comunitario: permite a desarrolladores con Mac aprovechar el modelo sin necesidad de GPU NVIDIA, aunque la información pública disponible es muy escasa (0 descargas, 0 likes, sin datos de benchmarks ni de idiomas). Todo lo que no consta en la model card se indica explícitamente como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles exactos no disponibles) |
| Parámetros totales | 30.697.345.280 (≈30,7 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 en el repo; MLX permite cuantización adicional (4-bit, 8-bit) mediante mlx-lm, aunque no se documenta en la ficha |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bf16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la referencia a Gemma 4 como modelo base. Por la nomenclatura y el tamaño (30,7 B), se trata de un transformer decoder-only denso, no de un modelo de mezcla de expertos (MoE), ya que no se declaran parámetros activos. El modelo original zerofata/G4-LuneLight-v1.1-31B es un finetune comunitario sobre la base Gemma 4; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT.

La innovación técnica principal de este repositorio concreto es la conversión a MLX con mlx-lm 0.32.2, que permite la inferencia en Apple Silicon con pesos bf16. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido. Cualquier detalle sobre el entrenamiento del modelo original debe consultarse en la model card de zerofata/G4-LuneLight-v1.1-31B, que no se ha incluido en la información proporcionada.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y la etiqueta conversational, por lo que está orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades heredadas de la familia Gemma 4, aunque no se documentan resultados específicos para este finetune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la ficha no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se mencionan en la model card.
- Ejecución nativa en Apple Silicon mediante MLX: capacidad diferencial de esta conversión frente al modelo original.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse con mlx-lm en un equipo Apple Silicon y gestionar conversaciones multi-turno sin conexión a servicios externos, aprovechando la licencia Apache 2.0 para uso privado y comercial.
- Prototipado de chatbots en entornos de desarrollo con macOS: al estar en formato MLX, permite iterar rápidamente en un MacBook o Mac Studio sin GPU dedicada, integrando el modelo en scripts Python con la librería mlx-lm.
- Generación de texto y redacción asistida: tareas de resumen, reescritura y generación de borradores en aplicaciones de escritorio para macOS, con inferencia local y sin coste por token.
- Investigación sobre finetunes comunitarios de Gemma 4: sirve como punto de partida para estudiar el comportamiento de un finetune de 30,7 B en hardware Apple, comparando su salida con la del modelo base.
- Evaluación de pipelines MLX en producción: permite medir latencia y throughput de un modelo de ~30 B en bf16 sobre Apple Silicon, útil para decidir si MLX es viable frente a alternativas CUDA.
- Base para cuantización y despliegue ligero: a partir de estos pesos bf16 se pueden generar versiones 4-bit u 8-bit con mlx-lm para reducir el consumo de memoria en equipos con RAM unificada limitada.
- Experimentación con ajuste fino adicional: al ser Apache 2.0 y estar en safetensors, puede servir de base para nuevos finetunes orientados a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este modelo ni para su base zerofata/G4-LuneLight-v1.1-31B. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparativas de rendimiento en la model card.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en bf16: al tratarse de 30,7 B parámetros en bf16, los pesos ocupan aproximadamente 61,4 GB, por lo que se necesita memoria unificada de al menos 64 GB en Apple Silicon (M1/M2/M3/M4 Max o Ultra) para cargar el modelo completo.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4, especialmente variantes Max y Ultra). Para GPU NVIDIA no es el formato nativo; habría que reconvertir a safetensors estándar o GGUF.
- ¿Cabe en GPU consumer?: en el ecosistema Apple, sí en equipos con 64 GB o más de memoria unificada (Mac Studio, MacBook Pro con M-Max/Ultra). En GPU NVIDIA consumer (RTX 4090 con 24 GB) no cabe en bf16; requeriría cuantización agresiva a 4-bit (≈15-16 GB) para intentarlo, aunque MLX no es el framework adecuado para ello.
- Opciones de despliegue: mlx-lm (nativo para este repo), y conversiones posteriores a llama.cpp/Ollama o vLLM si se reconvierten los pesos a GGUF o safetensors estándar.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-v1.1-31B-mlx-bf16 | ≈30,7 B | no disponible | Apache 2.0 | MLX safetensors bf16 | Hugging Face |
| zerofata/G4-LuneLight-v1.1-31B (base) | ≈30,7 B | no disponible | Apache 2.0 (según este repo) | safetensors | Hugging Face |
| Gemma 4 (modelo base de la familia) | no disponible en la información | no disponible | no disponible en la información | safetensors | Hugging Face / Google |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y formato, sin benchmarks.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta idiomas, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Riesgo de alucinación: al ser un modelo generativo de ~30 B sin datos de evaluación publicados, no hay garantías sobre la tasa de alucinación en dominios especializados.
- Sesgos conocidos: no disponibles; no se ha publicado ningún análisis de sesgos para este finetune.
- Limitaciones de contexto e idioma: se desconocen la ventana de contexto y los idiomas soportados; no debe asumirse un rendimiento multilingüe sin verificación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4 y del finetune original, ya que podrían imponer condiciones adicionales no reflejadas aquí.
- Formato específico: los pesos están en MLX bf16; para desplegar en GPU NVIDIA o en servidores x86 es necesario reconvertir los pesos, lo que añade un paso de ingeniería.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- Repositorio de 61,4 GB: requiere espacio en disco y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-bf16
- Modelo base (finetune original): https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
