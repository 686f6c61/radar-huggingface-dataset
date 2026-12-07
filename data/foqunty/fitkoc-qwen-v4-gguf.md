# foqunty/fitkoc-qwen-v4-gguf

## Resumen

FitCoach v4 es un modelo de lenguaje especializado en conversación sobre gimnasio y nutrición en turco, distribuido en formato GGUF con cuantización Q4_K_M. Se trata de un ajuste fino mediante LoRA sobre Qwen3-4B-Instruct-2507, desarrollado por Sedat Çoban (usuario foqunty en Hugging Face), que fusiona la adaptación con el modelo base y lo cuantiza para su uso en Ollama y llama.cpp. El modelo cuenta con 4.022.468.096 parámetros y un repositorio de 2,5 GB.

El problema que resuelve es concreto: actuar como entrenador conversacional que invoca cuatro herramientas (tool calling) para gestionar información de entrenamiento y nutrición dentro de la aplicación FitCoach. No es un modelo de propósito general, sino un componente de producto afinado para un dominio muy específico y un único idioma.

Su relevancia actual radica en ser un ejemplo de ajuste fino pequeño y desplegable en local: un modelo de 4B cuantizado a Q4_K_M que cabe en hardware de consumo y se integra directamente con Ollama mediante un comando. La model card reporta mejoras medibles frente a su versión anterior (v3) en precisión de invocación de herramientas, aunque los números absolutos siguen siendo modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. Sobre esa base se aplicó un ajuste fino LoRA (repositorio `foqunty/fitkoc-qwen-v4-lora`) orientado a conversación casual sobre gimnasio y nutrición y a la invocación de cuatro herramientas específicas. Posteriormente, la adaptación LoRA se fusionó con el modelo base y el resultado se cuantizó a GGUF Q4_K_M, generando un artefacto de 2,5 GB listo para Ollama y llama.cpp.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que el repositorio incluye un fichero `system` con el prompt de sistema con el que se entrenó la versión v4, de modo que `ollama run` lo utiliza automáticamente; para tool calling se recomienda usar el Modelfile o la aplicación, que ejecuta las herramientas. La evaluación se realizó sobre un conjunto de test escrito a mano, comparando contra la versión v3.

## Capacidades

- Generación de texto conversacional en turco sobre temática de gimnasio y nutrición.
- Tool calling: invocación de cuatro herramientas definidas por la aplicación FitCoach.
- Conversación multi-turno orientada a un dominio acotado (entrenamiento y dieta).
- Integración directa con Ollama mediante el comando `ollama run hf.co/foqunty/fitkoc-qwen-v4-gguf:Q4_K_M`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento de propósito general más allá de lo heredado de Qwen3-4B-Instruct.

## Casos de uso

- Asistente conversacional de gimnasio dentro de la app FitCoach: el modelo gestiona diálogos sobre rutinas y nutrición e invoca las cuatro herramientas de la aplicación para consultar o registrar datos, gracias al ajuste específico sobre ese flujo.
- Recomendación de rutinas de entrenamiento: al estar afinado sobre conversación de fitness en turco, responde con terminología y estructura propias del dominio sin necesidad de prompts extensos.
- Seguimiento nutricional conversacional: interpreta consultas sobre dietas y comidas y puede derivar a las herramientas de la app para persistir o recuperar información.
- Despliegue local en hardware de consumo: al ser un GGUF de 4B en Q4_K_M (2,5 GB), puede ejecutarse en portátiles y equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Prototipado de asistentes verticales en turco: sirve como referencia de cómo adaptar un modelo de 4B a un dominio estrecho con LoRA y cuantización para producción ligera.
- Integración en pipelines de aplicaciones móviles o de escritorio: el formato GGUF y la compatibilidad con Ollama facilitan empaquetar el modelo junto a la lógica de herramientas en el cliente.

## Benchmarks y rendimiento

La model card reporta una evaluación propia sobre un conjunto de test escrito a mano, comparando v4 con v3 y con el Qwen base:

| Metrica | v3 | v4 | Qwen base |
|---|---|---|---|
| Llamadas innecesarias (sobre 79) | 32/79 | 26/79 | 5/79 |
| Herramienta correcta | 57,1% | 71,4% | no disponible |
| Escenarios equilibrados: información completa conservada | no disponible | 8/8 | no disponible |
| Escenarios equilibrados: "petición satisfecha" | 6/11 | 7/11 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q4_K_M publicada (tamaño del fichero 2,5 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para mayor throughput, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales y también en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (soporte nativo vía `ollama run`), llama.cpp; no se documenta soporte específico para vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FitCoach v4 (este modelo) | 4,02B | no disponible | Turco | Apache 2.0 | GGUF Q4_K_M | Afinado para fitness y tool calling en turco |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Multilingue | Apache 2.0 | safetensors, GGUF | Modelo generalista; la model card reporta 5/79 llamadas innecesarias frente a 26/79 de v4 |
| FitCoach v3 (`foqunty/fitkoc-qwen-gguf`) | ~4B | no disponible | Turco | Apache 2.0 | GGUF | Versión anterior; peor precisión de herramienta (57,1% frente a 71,4%) |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de 4B de la misma categoría.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado para conversación de gimnasio y nutrición en turco; su rendimiento fuera de ese ámbito no está evaluado y probablemente sea inferior al del Qwen3-4B base.
- Alto ratio de llamadas innecesarias a herramientas (26/79 en el test propio), muy por encima del modelo base (5/79); en producción conviene añadir validación o filtros antes de ejecutar herramientas.
- Precisión de herramienta correcta del 71,4%: implica que aproximadamente una de cada cuatro invocaciones selecciona la herramienta equivocada en el conjunto de evaluación del autor.
- Sesgos conocidos: no documentados en la información disponible; al estar afinado solo en turco, puede reflejar sesgos culturales y lingüísticos del dataset de ajuste.
- Riesgo de alucinación: no cuantificado; como modelo conversacional de dominio, puede generar recomendaciones de entrenamiento o nutrición sin base y sin las salvaguardas de un modelo generalista.
- Limitaciones de idioma: solo turco declarado; el soporte multilingüe de Qwen3 puede degradarse tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución y las condiciones de la licencia; conviene verificar también las condiciones del modelo base Qwen3.
- Caveat para producción: el prompt de sistema con el que se entrenó está en el fichero `system`; usar un prompt distinto puede alterar el comportamiento y la precisión de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-v4-gguf
- Modelo base LoRA (v4): https://huggingface.co/foqunty/fitkoc-qwen-v4-lora
- Versión anterior v3: https://huggingface.co/foqunty/fitkoc-qwen-gguf
- Aplicación FitCoach: https://github.com/foqunty/fitkoc-app
- Código de ajuste fino: https://github.com/foqunty/fitkoc-finetune
- Modelfile para tool calling: https://github.com/foqunty/fitkoc-finetune/blob/main/Modelfile
