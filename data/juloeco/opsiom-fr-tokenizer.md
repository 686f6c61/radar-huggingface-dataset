# JuloEco/opsiom-fr-tokenizer

## Resumen

Opsiom-fr-tokenizer es el repositorio asociado al proyecto de investigación independiente Opsiom, centrado en el desarrollo desde cero de modelos de lenguaje en francés. Aunque el identificador del repositorio hace referencia al tokenizer, el contenido publicado corresponde a la familia de modelos Opsiom, cuyo miembro más reciente es Opsiom-Kaïro, un Transformer decoder-only de aproximadamente 511 millones de parámetros entrenado con un vocabulario BPE propio de 16.000 tokens diseñado específicamente para francés.

El proyecto abarca el ciclo completo de desarrollo: diseño del tokenizer, preparación de corpus, implementación de la arquitectura en PyTorch, preentrenamiento a gran escala y gestión de checkpoints. La arquitectura sigue principios modernos inspirados en LLaMA y Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-Cache y weight tying), lo que lo sitúa como una alternativa reproducible y transparente para investigación en modelos centrados en francés.

Su relevancia radica en la escasez de proyectos abiertos que documenten el entrenamiento completo de un LLM en francés desde pesos aleatorios, con licencia Apache 2.0 y código y configuración publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, GQA, SwiGLU, KV-Cache, weight tying) |
| Parametros totales | ~511M (Opsiom-Kaïro); familia: ~25M, ~45M, ~197M, ~511M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 11,6 GB en formato transformers) |

## Arquitectura y entrenamiento

Opsiom implementa un Transformer decoder-only en PyTorch con normalización RMSNorm, codificación posicional rotatoria (RoPE), atención causal con Scaled Dot-Product Attention optimizada mediante PyTorch SDPA, Grouped-Query Attention (GQA) para reducir el uso de memoria en inferencia, capas feed-forward SwiGLU, KV-Cache para decodificación autorregresiva y weight tying en la proyección de salida. Opsiom-Kaïro consta de 24 capas Transformer y aproximadamente 511 millones de parámetros.

El entrenamiento se realiza desde pesos inicializados aleatoriamente sobre corpus de texto en francés a gran escala. El tokenizer es un BPE a nivel de byte con vocabulario propio de 16.000 tokens y token de fin de texto `<|endoftext|>`, entrenado específicamente sobre francés en lugar de reutilizar vocabularios orientados al inglés. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La generación soporta temperature sampling, top-k, top-p, repetition penalty y decodificación greedy.

## Capacidades

- Generación de texto en francés con decodificación autorregresiva y KV-Cache.
- Tokenización BPE a nivel de byte optimizada para francés (vocabulario de 16.000 tokens).
- Muestreo configurable: temperature, top-k, top-p, repetition penalty y greedy decoding.
- Capacidad de investigación reproducible: checkpoints, configuraciones y código de entrenamiento publicados.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el proyecto está orientado exclusivamente al francés.

## Casos de uso

- Investigación académica en tokenización francesa: el tokenizer BPE de 16.000 tokens permite estudiar el impacto de vocabularios específicos de francés frente a tokenizers multilingües en tareas de modelado de lenguaje.
- Experimentación reproducible en entrenamiento desde cero: el proyecto publica configuraciones y checkpoints de cuatro generaciones (25M, 45M, 197M y 511M), lo que facilita reproducir curvas de escalado en un entorno controlado.
- Generación de texto en francés para prototipos: con ~511M de parámetros, Opsiom-Kaïro puede servir para generar borradores o completar texto en aplicaciones internas donde no se requiere un modelo de frontera.
- Fine-tuning específico de dominio en francés: al ser un modelo pequeño con licencia Apache 2.0, es viable ajustarlo con datasets propios (legal, administrativo, educativo) en una sola GPU.
- Evaluación comparativa de arquitecturas: la implementación con GQA, RoPE y SwiGLU permite medir el efecto de cada componente frente a implementaciones de referencia tipo LLaMA.
- Docencia y formación: el código PyTorch explícito y modular lo hace adecuado para enseñar el ciclo completo de construcción de un LLM, desde el tokenizer hasta la decodificación.
- Despliegue en entornos con recursos limitados: el tamaño de 511M permite inferencia en GPU de consumo con cuantización adecuada, aunque no se documentan formatos de cuantización concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (~511M parámetros), en FP16 se sitúa en torno a 1-2 GB de pesos más overhead de KV-Cache, y en cuantización de 8 o 4 bits sería inferior, aunque el proyecto no publica formatos de cuantización.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o superiores, así como en A100/H100 para entrenamiento o fine-tuning.
- Cabe en GPU de consumo: previsiblemente sí para inferencia en FP16 o cuantizado, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: el repositorio usa la librería transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Opsiom-Kaïro | ~511M | No disponible | Francés | Apache 2.0 | Hugging Face (repo JuloEco/opsiom-fr-tokenizer) |
| Modelos comparables de ~500M en francés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre corpus en francés, heredará los sesgos presentes en esas fuentes.
- Riesgo de alucinación: propio de modelos de ~511M parámetros; la capacidad de razonamiento y verificación factual será limitada en comparación con modelos de mayor escala.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide garantizar ventanas largas en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datasets de entrenamiento, no detallados.
- Caveats para producción: no se documentan benchmarks, cuantizaciones soportadas ni integraciones con servidores de inferencia; el proyecto es de investigación y no está orientado a despliegue productivo.
- El repositorio se denomina "opsiom-fr-tokenizer" pero contiene la documentación de toda la familia Opsiom; conviene revisar los archivos reales antes de asumir qué pesos están incluidos.
- El tamaño del repositorio (11,6 GB) sugiere la presencia de múltiples checkpoints o pesos sin cuantizar, lo que puede complicar su descarga y uso en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/JuloEco/opsiom-fr-tokenizer
