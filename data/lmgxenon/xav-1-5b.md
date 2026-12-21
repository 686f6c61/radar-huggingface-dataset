# lmgxenon/XAV-1.5B

## Resumen

XAV-1.5B es un checkpoint experimental de investigación conversacional desarrollado por el proyecto XAV, liderado por Muhammad Waleed Aamir, y distribuido por el usuario `lmgxenon` en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3-1.7B, con adaptadores fusionados, una cabeza de salida separada y cuantización posterior a Q4_K_M en formato GGUF. El autor declara un tamaño de 2.031.739.904 parámetros y un archivo de 1,282 GB para la release E082.

El modelo se publica bajo licencia Apache 2.0, heredada de Qwen3-1.7B, y está orientado a generación de texto y conversación. Su relevancia es limitada: se trata de un checkpoint de investigación con 23 descargas y 1 like en el momento de la consulta, sin resultados de benchmarks publicados y con el propio autor advirtiendo de que el razonamiento, la generación de código, el seguimiento de instrucciones y la precisión factual siguen en desarrollo activo.

La model card indica que funcionalidades de calculadora, calendario y búsqueda se proporcionan mediante herramientas de runtime separadas y no están incluidas en el modelo autónomo. El repositorio conserva artefactos de versiones anteriores como legado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-1.7B (no se detalla la configuración interna) |
| Parametros totales | 2.031.739.904 (según model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (release E082); el repositorio incluye safetensors y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (release E082); safetensors en el repositorio |

Otros datos del repositorio: tamaño total de 4,8 GB, pipeline `text-generation`, etiquetas `quantized`, `conversational`, `endpoints_compatible`. El SHA-256 del archivo GGUF E082 es `2eda08bbf120c99bcc6b86eda71eddd6024f9d44b34a35206582e4cb4dbf9c5e`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3-1.7B, un transformer de la familia Qwen3. La model card no describe la configuración de capas, cabezas de atención ni mecanismos de atención, por lo que esos detalles deben consultarse en la ficha del modelo base.

El proceso de construcción declarado incluye ajuste fino de investigación, fusión de pesos de adaptadores, una cabeza de salida separada y cuantización a Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras formas de alineación. Tampoco se documentan innovaciones técnicas propias más allá de la cabeza de salida separada mencionada.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento, generación de código, seguimiento de instrucciones y precisión factual: el autor indica explícitamente que están "en desarrollo activo", por lo que no deben asumirse como capacidades consolidadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada. La model card aclara que calculadora, calendario y búsqueda provienen de herramientas de runtime externas, no del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas figura como no disponible).
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en entornos de investigación: el modelo puede generar respuestas de chat multi-turno en formato GGUF Q4_K_M de 1,282 GB, adecuado para experimentar con pipelines conversacionales en hardware modesto.
- Evaluación comparativa de ajustes finos sobre Qwen3-1.7B: sirve como punto de referencia para medir el efecto de adaptadores fusionados y cabezas de salida separadas frente al modelo base.
- Despliegue en local con llama.cpp u Ollama: al estar en GGUF Q4_K_M, puede cargarse en equipos de consumo para pruebas de generación de texto sin infraestructura de GPU dedicada.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face Endpoints para pruebas de integración.
- Experimentos de cuantización: el repositorio conserva tanto safetensors como GGUF, lo que permite analizar diferencias de calidad entre pesos completos y cuantizados.
- Docencia y formación en ajuste fino: al documentar el proceso (fine-tuning, fusión de adaptadores, cuantización) y publicar bajo Apache 2.0, puede usarse como ejemplo didáctico de ciclo de vida de un checkpoint derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB para el archivo GGUF Q4_K_M de 1,282 GB, más overhead de contexto y runtime (estimación orientativa; no confirmada por el autor).
- GPU recomendadas: no disponibles. Por tamaño, el checkpoint cuantizado cabe en GPUs de consumo con 4 GB o más de VRAM, aunque no hay datos oficiales de latencia ni throughput.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 4 GB de VRAM para la versión Q4_K_M; la versión safetensors requiere más memoria (el repositorio completo ocupa 4,8 GB).
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM, TGI u otros servidores para safetensors (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XAV-1.5B (E082) | 2.031.739.904 (según model card) | No disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M | Checkpoint experimental, sin benchmarks |
| Qwen/Qwen3-1.7B | ~1,7B (modelo base) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base del que deriva XAV |
| Otras variantes de Qwen3-1.7B | ~1,7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Alternativas de la misma familia; no se dispone de datos comparativos |

No se dispone de datos de rendimiento de XAV-1.5B que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint experimental: el autor advierte de que razonamiento, código, seguimiento de instrucciones y precisión factual siguen en desarrollo activo.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; al ser un ajuste fino experimental, el riesgo no está cuantificado.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-1.7B y debe conservarse el aviso de licencia aplicable (el repositorio incluye `LICENSE-E082.txt`).
- Funcionalidades ausentes: calculadora, calendario y búsqueda no están en el modelo; dependen de herramientas de runtime externas.
- Recuento de parámetros sin verificar: el propio repositorio advierte de que el alcance del recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Madurez del proyecto: 23 descargas y 1 like en el momento de la consulta; el repositorio conserva artefactos legados que pueden confundir la selección de versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmgxenon/XAV-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Archivo GGUF E082: ./XAV-E082-Q4_K_M.gguf (referenciado en la model card del repositorio)
- Licencia: ./LICENSE-E082.txt (referenciada en la model card del repositorio)
