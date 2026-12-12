# AndrPixel/Qwen3-30B-A3B-GGUF-mirror

## Resumen

Este repositorio es un espejo no oficial (mirror) byte a byte del archivo `Qwen3-30B-A3B-Q4_K_M.gguf` publicado originalmente por el equipo Qwen en `Qwen/Qwen3-30B-A3B-GGUF`, en la revisión `e4d4bafdfb96a411a163846265362aceb0b9c63a`. No contiene ninguna modificación sobre el original: el autor declara que el SHA-256 del archivo coincide con el del repositorio oficial (`0d003f6662faee786ed5da3e31b29c978de5ae5d275c8794c606a7f3c01aa8f5`). Por tanto, todas las capacidades, limitaciones y características técnicas del modelo son las del Qwen3-30B-A3B original.

Qwen3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, con 30.532.122.624 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Está diseñado para razonamiento, generación de código, matemáticas y conversación multilingüe, e incorpora un modo de pensamiento (thinking mode) que puede activarse o desactivarse. La relevancia de este repositorio concreto es logística: ofrece una copia del GGUF cuantizado en Q4_K_M (18,6 GB) para quienes necesiten descargarlo desde un espejo alternativo.

La licencia del artefacto es Apache 2.0, heredada del original. El repositorio no es una publicación oficial del desarrollador del modelo y no aporta documentación técnica propia más allá de la procedencia del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, según el modelo base Qwen3-30B-A3B |
| Parametros totales | 30.532.122.624 (dato real de safetensors del modelo base) |
| Parametros activos | aproximadamente 3.000 millones por token (denominación A3B del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo incluido en este espejo) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3-30B-A3B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentación de este repositorio. Por la denominación del modelo base se deduce una arquitectura Mixture-of-Experts con 30.500 millones de parámetros totales y unos 3.000 millones activos por token, pero no hay datos en la información disponible sobre número de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Cualquier detalle de este tipo debe consultarse en la documentación oficial del modelo Qwen3-30B-A3B.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y matemáticas: el modelo base Qwen3-30B-A3B está orientado a tareas de razonamiento, aunque este espejo no documenta resultados concretos.
- Generación de código: capacidad propia del modelo base, no verificada en la documentación de este repositorio.
- Modo de pensamiento (thinking mode) con etiquetas think, característica del modelo base Qwen3; no se detalla en este espejo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local con llama.cpp u Ollama: el archivo Q4_K_M de 18,6 GB puede cargarse en entornos con suficiente memoria unificada o VRAM, lo que permite ejecutar el modelo sin depender de la API oficial.
- Evaluación comparativa de cuantizaciones: al ser una copia byte a byte verificable por SHA-256, sirve como referencia reproducible para medir la degradación de calidad de Q4_K_M frente a otros niveles de cuantización.
- Integración en aplicaciones de escritorio o servidores domésticos: el formato GGUF es compatible con motores de inferencia ligeros, adecuado para prototipos de asistentes conversacionales.
- Pruebas de infraestructura y CI: el espejo permite automatizar descargas en pipelines internos sin depender de la disponibilidad del repositorio oficial de Qwen.
- Experimentación académica con modelos MoE: permite estudiar el comportamiento de un MoE de 30B con 3B activos en hardware de gama alta de consumo.
- Réplica de entornos de producción: al garantizar la identidad del archivo mediante hash, facilita la auditoría de artefactos en despliegues que exigen trazabilidad de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 18,6 GB; se recomienda al menos 20-24 GB de VRAM o memoria unificada para cargarlo con margen para el contexto.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) para el archivo completo en GPU.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB o más; en GPUs de 16 GB requeriría offloading parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; vLLM y TGI no son compatibles directamente con GGUF sin conversión.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Qwen3-30B-A3B (este espejo, Q4_K_M) | 30.532 millones | ~3.000 millones | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B (original Qwen) | 30.532 millones | ~3.000 millones | no disponible | Apache 2.0 | safetensors, GGUF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada para establecer una comparativa cuantitativa con otros modelos.

## Limitaciones y advertencias

- Este repositorio no es una publicación oficial de Qwen; el autor del modelo y titular de derechos es el equipo Qwen.
- El espejo contiene un único archivo (Q4_K_M) y no incluye otros niveles de cuantización ni pesos en safetensors.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información disponible; deben consultarse en la model card oficial de Qwen3-30B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el archivo `LICENSE` de la revisión original antes de redistuir.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la exactitud numérica se recomienda evaluar niveles superiores.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que su fiabilidad a largo plazo como espejo no está contrastada.
- El SHA-256 declarado permite verificar la integridad del archivo, pero debe comprobarse manualmente tras la descarga.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/Qwen3-30B-A3B-GGUF-mirror
- Repositorio oficial del GGUF: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Revisión original citada: `e4d4bafdfb96a411a163846265362aceb0b9c63a`
