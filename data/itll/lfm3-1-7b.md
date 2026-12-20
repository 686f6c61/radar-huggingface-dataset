# ITLL/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de solo texto desarrollado por Liquid AI, publicado en el Hub de Hugging Face bajo el identificador ITLL/LFM3-1.7B como fine-tuning conversacional del checkpoint base LiquidAI/LFM3-1.7B-Base. Con 1.728.801.536 parámetros (1,73B) y una arquitectura "tri-híbrida" de 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global, el modelo está diseñado para ejecutarse en el borde (edge): a precisión de 4 bits ocupa aproximadamente 1 GB de memoria, por lo que cabe en un teléfono o un portátil convencional.

Su rasgo más diferencial es la ventana de contexto de 256.000 tokens (entrada más salida), inusualmente grande para un modelo de este tamaño, junto con un post-entrenamiento orientado a entornos agénticos (Hermes Agent, Pi, OpenClaw). Cubre 16 idiomas, entre ellos el español, y se distribuye bajo licencia LFM 1.0 (etiquetada como `other` en el Hub), con pesos en safetensors y soporte de `transformers` mediante código personalizado (`custom_code`).

Es relevante ahora porque demuestra que un modelo de menos de 2B parámetros puede asumir tareas de agente local con contexto largo sin depender de la nube, y porque su tamaño reducido permite fine-tuning rápido en una sola GPU para especializarlo en dominios, formatos y herramientas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256.000 tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits mencionado en la model card (~1 GB de memoria); no se detallan otros formatos |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (repo de 3,5 GB) |
| Vocabulario | 128.000 tokens |
| Checkpoint | Post-entrenado, solo texto |
| Modelo base | LiquidAI/LFM3-1.7B-Base |
| Libreria | transformers (requiere `custom_code`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es una mezcla híbrida de tres mecanismos de secuencia en 24 capas: 13 capas de convolución corta con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Este diseño busca combinar la eficiencia de las convoluciones (coste lineal en longitud de secuencia) con la capacidad de recuperación de la atención global, lo que explica que un modelo de 1,73B pueda sostener 256.000 tokens de contexto con un consumo de memoria reducido. El vocabulario es de 128.000 tokens, coherente con el soporte de 16 idiomas.

El checkpoint publicado es un modelo post-entrenado de solo texto, afinado a partir de LiquidAI/LFM3-1.7B-Base y orientado explícitamente a "agentic harnesses" como Hermes Agent, Pi y OpenClaw. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF, DPO o RL con verificación; esos datos figuran como no disponibles en la información proporcionada. La familia LFM3 incluye además variantes base, de visión, audio, omni y de decisión, según el blog de lanzamiento de Liquid AI.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de 256.000 tokens de entrada y salida.
- Entrenamiento específico para flujos agénticos y multi-paso (Hermes Agent, Pi, OpenClaw).
- Capacidad multilingüe en 16 idiomas, incluido el español.
- Fine-tuning rápido en una sola GPU para especialización en dominios, formatos y herramientas.
- Ejecución local en dispositivos de borde: ~1 GB de memoria a 4 bits.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no, el checkpoint es solo texto (las variantes multimodal pertenecen a otros modelos de la familia LFM3).

## Casos de uso

- Agentes locales en dispositivos de borde: el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas directamente en un portátil o teléfono, ya que a 4 bits ocupa ~1 GB y no requiere conexión a la nube.
- Asistentes conversacionales de contexto largo: con 256.000 tokens de ventana, puede mantener conversaciones con historial extenso, documentos largos o transcripciones completas sin truncado agresivo.
- Procesamiento de documentos extensos en local: resumen, extracción de entidades y preguntas y respuestas sobre contratos, informes o expedientes que superan la ventana típica de modelos de 2B.
- Atención al cliente automatizada multilingüe: cubre 16 idiomas, incluido el español, y su ventana de contexto permite arrastrar el historial completo de la conversación y la documentación de producto.
- Especialización por dominio con fine-tuning en una sola GPU: equipos con una única GPU pueden adaptar el modelo a formatos propios, jerga sectorial o herramientas internas, algo inviable con modelos de decenas de miles de millones de parámetros.
- Automatización de tareas de oficina en entornos con restricciones de privacidad: al ejecutarse en local, los datos sensibles no salen del dispositivo, lo que encaja en sectores regulados.
- Prototipado rápido de pipelines agénticos: su post-entrenamiento para harnesses como Hermes Agent u OpenClaw permite integrarlo en orquestadores de agentes existentes con menos ajuste previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` en los metadatos del Hub, pero no se incluyen tablas ni cifras concretas (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB a 4 bits según la model card; en safetensors a precisión completa (bf16/fp16) se estiman ~3,5 GB de pesos, más la caché KV para contexto largo.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, con margen amplio; también en teléfonos y portátiles según el autor.
- Opciones de despliegue: `transformers` con `custom_code` (requisito de la librería declarada). No se confirman en la información disponible soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B (este) | 1,73B | 256K | LFM 1.0 | Arquitectura tri-híbrida, orientado a edge y agentes |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 256K | LFM 1.0 | Checkpoint base del que deriva este fine-tuning |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la información disponible |

La información disponible no incluye datos de rendimiento de terceros que permitan una comparativa cuantitativa; la única comparación fiable es con el checkpoint base de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, es esperable heredar sesgos de sus datos, pero no hay evidencia publicada aquí.
- Riesgo de alucinación: no se cuantifica en la model card; en modelos de 1,7B el riesgo en tareas factuales y matemáticas complejas es habitualmente elevado.
- Limitaciones de contexto o idioma: aunque declara 16 idiomas, no se detalla la calidad relativa por idioma; el español figura en la lista, pero sin métricas.
- Restricciones de licencia: licencia LFM 1.0 (`other`), no es una licencia open source estándar; deben revisarse los términos del archivo LICENSE antes de uso comercial.
- Requiere `custom_code` en `transformers`: la arquitectura híbrida no es estándar, lo que puede complicar la integración con servidores de inferencia que no soporten código personalizado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el identificador de autor es ITLL en lugar de LiquidAI: conviene verificar la procedencia y la integridad del fine-tuning antes de usarlo en producción.
- No hay benchmarks publicados en la información disponible, por lo que no se puede validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Paper referenciado en los tags: arxiv:2612.00514
