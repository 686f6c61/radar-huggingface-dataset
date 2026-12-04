# Belluxx/Qwen3.8-27B-think-pi-adapted-GGUF-UD

## Resumen
Belluxx/Qwen3.8-27B-think-pi-adapted-GGUF-UD es una colección de cuantizaciones GGUF del fine-tune harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptación LoRA (ya fusionada en los pesos) del modelo Qwen3.8-27B orientada al agente de programación pi (earendil-works/pi), entrenada con el modo thinking activado. El modelo base tiene 27.320.697.856 parámetros y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El interés de este repositorio no está en un nuevo modelo, sino en la metodología de cuantización: cada fichero reutiliza las recetas por tensor y la imatrix de Unsloth Dynamic 3.1, pero aplica compensación de error GPTQ sobre los tensores que el adaptador modificó, calibrada con sesiones reales de pi. El autor publica métricas de divergencia KL y de acuerdo de top-token frente a BF16 + LoRA en tiempo de ejecución, lo que permite elegir el quant con un compromiso medido entre tamaño y fidelidad.

El resultado es un conjunto de ficheros de 13,1 GB a 29,0 GB pensados para llama.cpp, con soporte multimodal (image-text-to-text) mediante un proyector mmproj separado y decodificación especulativa MTP. Es relevante para quien despliegue agentes de código en local y necesite preservar el comportamiento específico del adaptador, algo que las cuantizaciones genéricas tienden a degradar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; incluye proyecciones de atención lineal según la model card) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Q8_0, UD-Q6_K, UD-Q5_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-IQ4_XS, UD-Q3_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj-F16.gguf separado |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3.8-27B, un transformer de 27.320 millones de parámetros. Sobre él se aplicó un fine-tune LoRA orientado al agente de programación pi, entrenado con el modo thinking activado y con ajustes de muestreo documentados de temperatura 0,8 y top-p 1,0. La model card menciona proyecciones de atención lineal en el modelo, lo que sugiere una arquitectura híbrida con capas de atención lineal junto a atención estándar, aunque no se detalla la proporción ni el esquema completo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El proceso de cuantización es el elemento técnico diferencial. Primero se fusionó la LoRA en los pesos base en FP32. Después, cada fichero replica exactamente los tipos de quant por tensor del fichero homónimo de Unsloth y su imatrix publicada. Los tensores que el adaptador no modificó se toman de los pesos oficiales de Unsloth, salvo la cabeza de salida (y en Q8_0 las proyecciones de atención lineal), que se recuantizan con redondeo simple. Los tensores modificados por el adaptador se cuantizan con compensación de error GPTQ (arxiv:2210.17323), calibrada al 75% con sesiones de pi con thinking fuera del conjunto de evaluación y al 25% con texto general. El autor advierte explícitamente que no es un quant completo de Unsloth, ya que esta aplica un paso de optimización adicional no público.

## Capacidades
- Generación de texto y razonamiento con modo thinking activado por defecto en la plantilla de chat.
- Programación y tareas de agente de código, optimizado específicamente para el harness pi.
- Soporte multimodal image-text-to-text mediante el proyector mmproj-F16.gguf.
- Integración con llama.cpp, incluida decodificación especulativa MTP (--spec-type draft-mtp).
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo tras una API.
- Conversación multi-turno con contexto de hasta 131.072 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no se documenta explícitamente en la model card; el entrenamiento orientado a agentes sugiere uso en bucles de herramientas, pero no hay confirmación formal.

## Casos de uso
- Agente de programación en local: servir el GGUF con llama-server y conectar el harness pi, aprovechando que el adaptador se entrenó sobre sesiones reales de ese agente y que los quants preservan su elección de token en un 91,8% (Q8_0) o 79,4% (UD-Q6_K).
- Asistencia de código en estaciones de trabajo sin GPU de datacenter: el fichero UD-Q4_K_XL (17,7 GB) permite ejecutar un modelo de 27B con fidelidad alta en una GPU consumer de 24 GB, manteniendo el 67,4% de las decisiones del adaptador.
- Revisión de código con contexto largo: la ventana de 131.072 tokens permite cargar repositorios o diffs extensos y razonar sobre ellos en una sola pasada con thinking activado.
- Análisis de capturas e interfaces: con el proyector mmproj, el modelo puede recibir imágenes junto a texto, útil para depurar errores a partir de screenshots o diagramas.
- Despliegue en pipelines de CI/CD: el formato GGUF y la compatibilidad con endpoints permiten levantar un servidor efímero que valide parches o genere tests automáticamente.
- Evaluación de cuantizaciones: el repositorio sirve como referencia metodológica para comparar recetas de quant con métricas de KL y acuerdo de top-token sobre un modelo fine-tuneado.
- Prototipado de agentes multi-paso: el modo thinking y la decodificación especulativa MTP reducen la latencia en cadenas de razonamiento largas.

## Benchmarks y rendimiento
La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización medidas sobre 24 sesiones reales de pi con thinking (274.000 tokens generados, razonamiento incluido), comparando cada quant con BF16 + LoRA en tiempo de ejecución:

| Fichero | Tamano | Acuerdo top-token en pi | KL en pi | Conserva la eleccion del adaptador | KL en texto general |
|---|---|---|---|---|---|
| Q8_0 | 29,0 GB | 99,7% | 0,00009 | 91,8% | 0,0021 |
| UD-Q6_K | 22,0 GB | 99,2% | 0,00076 | 79,4% | 0,013 |
| UD-Q5_K_XL | 21,0 GB | 99,0% | 0,0011 | 76,4% | 0,016 |
| UD-Q4_K_XL | 17,7 GB | 98,3% | 0,0030 | 67,4% | 0,034 |
| UD-Q4_K_M | 16,6 GB | 98,0% | 0,0047 | 64,2% | 0,037 |
| UD-IQ4_XS | 14,4 GB | 97,1% | 0,0086 | 58,2% | 0,059 |
| UD-Q3_K_XL | 13,1 GB | 96,1% | 0,0158 | 55,6% | 0,082 |

Como referencia, el Q8_0 de harness-hub obtiene 99,5% de acuerdo y 0,00028 de KL en pi, y el Q6_K de netprojects 98,6% y 0,0018. Los intervalos de confianza al 95% proceden de remuestrear las 24 sesiones de pi.

## Requisitos de hardware
- VRAM estimada: aproximadamente el tamaño del fichero más overhead de contexto KV. Q8_0 ronda 29 GB más cache; UD-Q6_K unos 22 GB; UD-Q4_K_XL unos 17,7 GB; UD-Q3_K_XL unos 13,1 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para UD-Q6_K o UD-Q4_K_XL con contexto moderado; GPUs de 16 GB para UD-IQ4_XS o UD-Q3_K_XL con contexto reducido.
- Cabe en GPU consumer: sí, desde UD-Q4_K_XL en adelante en 24 GB; los quants de 13-14 GB entran en tarjetas de 16 GB.
- Despliegue: llama.cpp (llama-server) es la vía documentada; el tag endpoints_compatible sugiere compatibilidad con servidores de API, pero no se detallan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La model card solo indica el uso de decodificación especulativa MTP (--spec-type draft-mtp), que reduce la latencia de generación sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad en pi (Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Belluxx) | 27,3B | 131.072 | 99,7% acuerdo, KL 0,00009 | Apache-2.0 | GGUF en HF |
| harness-hub/Qwen3.8-27B-think-pi-adapted-GGUF | 27,3B | no disponible | 99,5% acuerdo, KL 0,00028 | Apache-2.0 | GGUF en HF |
| netprojects/Qwen3.8-27B-think-pi-adapted-GGUF | 27,3B | no disponible | 98,6% acuerdo (Q6_K), KL 0,0018 | Apache-2.0 | GGUF en HF |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | no disponible | no aplica (sin adaptador pi) | Apache-2.0 | GGUF en HF |

La comparación se limita a las variantes del mismo modelo base, ya que la model card no ofrece referencias frente a otros modelos de la misma categoría.

## Limitaciones y advertencias
- No es un quant completo de Unsloth: el autor reconoce que Unsloth aplica un paso de optimización no público y que los tensores modificados usan GPTQ con su propia calibración, no el método exacto de Unsloth.
- Las métricas de fidelidad se miden sobre 24 sesiones de pi con thinking; pueden no generalizar a otros dominios o a texto sin razonamiento.
- En UD-Q3_K_XL la conservación de la elección del adaptador cae al 55,6%, cerca del azar, por lo que no es recomendable para tareas sensibles al comportamiento específico del fine-tune.
- El modo thinking está activado por defecto en la plantilla de chat; desactivarlo puede degradar el rendimiento respecto al entrenamiento.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación; el modelo base Qwen3.8-27B puede heredar los suyos.
- El soporte multimodal requiere descargar el mmproj-F16.gguf de otro repositorio (unsloth/Qwen3.8-27B-GGUF), lo que añade una dependencia externa.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador en sus repositorios originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Belluxx/Qwen3.8-27B-think-pi-adapted-GGUF-UD
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Quant de referencia de harness-hub: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted-GGUF
- Quant alternativo de netprojects: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- GGUFs de Unsloth (recetas, imatrix y mmproj): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Agente pi: https://github.com/earendil-works/pi
- Paper de GPTQ (compensación de error): https://arxiv.org/abs/2210.17323
