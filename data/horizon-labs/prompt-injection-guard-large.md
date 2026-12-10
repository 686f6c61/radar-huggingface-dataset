# Horizon-Labs/prompt-injection-guard-large

## Resumen

Prompt Injection Guard (large, 568M) es un clasificador de texto multilingüe desarrollado por Horizon-Labs para detectar intentos de prompt injection y jailbreak, tanto en mensajes directos del usuario como en contenido no confiable que lee un agente de IA (correos, páginas web, documentos, fragmentos de RAG y salidas de herramientas o APIs). El modelo aborda un problema de seguridad creciente en el despliegue de agentes LLM: la inyección indirecta, en la que una instrucción maliciosa se oculta en contenido que el agente procesa sin que el usuario la haya escrito.

Se construye sobre el backbone BAAI/bge-m3, con 567.756.802 parámetros y una ventana de contexto de 8192 tokens. Está entrenado con datos sintéticos en 30 idiomas y con documentos realistas de 45 tipos en los que se han plantado inyecciones junto a sus contrapartidas limpias, de modo que el clasificador aprende a buscar instrucciones dirigidas al modelo y no simples palabras alarmantes. Emite dos etiquetas, SAFE (0) e INJECTION (1), con la misma convención que protectai/deberta-v3-base-prompt-injection-v2, lo que lo hace sustituible directamente en código y herramientas ya existentes.

Su relevancia actual radica en la combinación de licencia Apache-2.0 sin gating, soporte multilingüe amplio, baja tasa de falsos positivos en texto benigno parecido a una inyección (93,2 % en NotInject y 99,3 % en OR-Bench-hard) y opciones de despliegue tanto en GPU como en CPU mediante PyTorch y ONNX. No obstante, la propia model card advierte de que la variante base v2.3 (diciembre de 2026) supera a esta versión large en la mayoría de conjuntos de evaluación, por lo que large queda recomendado solo en escenarios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone BAAI/bge-m3) para clasificación de secuencias |
| Parametros totales | 567.756.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | ONNX fp32 (2,3 GB con pesos externos) y ONNX int8 en embeddings (1,5 GB); pesos safetensors en precisión completa |
| Idiomas soportados | Multilingüe; 30 idiomas de entrenamiento, entre ellos en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id y th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | BAAI/bge-m3 |
| Pipeline | text-classification |
| Etiquetas de salida | SAFE (0), INJECTION (1) |
| Tamano del repositorio | 6,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer para clasificación de secuencias construido sobre el backbone de BAAI/bge-m3, adaptado a una tarea binaria de detección. La ventana de contexto alcanza los 8192 tokens, y la model card proporciona un patrón de ventana deslizante (ventana de 2048 tokens con stride de 512 y agregación por máximo de probabilidad) para cubrir documentos de longitud arbitraria. Se distribuyen pesos en safetensors y dos variantes ONNX, una fp32 con pesos externos de 2,3 GB y otra con embeddings cuantizados a int8 de 1,5 GB, lo que permite inferencia en CPU.

El entrenamiento combina datos sintéticos multilingües en 30 idiomas con documentos realistas de 45 tipos en los que se han plantado inyecciones, junto con sus versiones limpias como negativos. La lista de datasets incluye colecciones de prompt injection y jailbreak (neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, microsoft/llmail-inject-challenge, hendzh/PromptShield, TrustAIRLab/in-the-wild-jailbreak-prompts, JailbreakV-28K/JailBreakV-28k), conjuntos específicos de agentes e inyección indirecta (nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, 3nesdeniz/agentic-prompt-injection-5k, rgeada/tool-response-injections, nvidia/Nemotron-RL-Jailbreak-Robustness-v1) y corpus de texto general y conversacional para negativos (OpenAssistant/oasst2, CohereLabs/aya_dataset, HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb-2). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

Una innovación destacable es el enfoque en negativos difíciles de tipo "look-alike": texto benigno que se parece superficialmente a una inyección (por ejemplo, instrucciones legítimas o salidas de herramientas escuetas), lo que reduce los falsos positivos en producción. La model card también documenta una corrección de seguridad en la versión v2.1.2 del tokenizador: la versión anterior eliminaba el texto contenido en secuencias de escape ANSI OSC, lo que permitía ocultar instrucciones a la vista del clasificador mientras un LLM que lee el texto en bruto sí las veía.

## Capacidades

- Clasificación binaria de prompt injection directa en mensajes de usuario.
- Detección de inyección indirecta en contenido no confiable: correos, páginas web, documentos, fragmentos de RAG y salidas de herramientas o APIs.
- Detección de intentos de jailbreak.
- Soporte multilingüe en 30 idiomas, con ejemplos de entrenamiento y evaluación en alemán, español, francés y otros.
- Procesamiento de entradas largas de hasta 8192 tokens, con patrón de ventana deslizante para documentos mayores.
- Integración con LLM Guard mediante el scanner PromptInjection y con text-embeddings-inference.
- Exportación a ONNX para inferencia en CPU y GPU, y compatibilidad con transformers.js en las variantes small y base (no en large).
- Compatibilidad de etiquetas con protectai/deberta-v3-base-prompt-injection-v2, lo que permite sustituirlo sin cambiar el código.
- No es un modelo generativo: no produce texto, razonamiento, código ni visión; su única salida es una puntuación de probabilidad de inyección.

## Casos de uso

- Protección de agentes que leen contenido externo: antes de pasar el resultado de una herramienta, una página web o un correo al LLM, se calcula la puntuación de inyección con ventana deslizante y se bloquea o marca el contenido si supera el umbral, mitigando la inyección indirecta en pipelines agénticos.
- Filtrado de entrada en aplicaciones de chat: se ejecuta el clasificador sobre cada mensaje del usuario antes de enviarlo al modelo generativo, con la etiqueta INJECTION como señal para rechazar o sanitizar la petición.
- Seguridad en sistemas RAG: se analizan los fragmentos recuperados de la base vectorial antes de insertarlos en el prompt, detectando instrucciones plantadas en documentos indexados.
- Integración con LLM Guard: se configura el scanner PromptInjection con el modelo y un umbral (por ejemplo, 0,5) para obtener la validación y el riesgo en una sola llamada, aprovechando la compatibilidad de etiquetas con protectai.
- Moderación multilingüe: al cubrir 30 idiomas, permite aplicar una única política de detección en productos con usuarios en español, alemán, francés, árabe, chino, japonés y otros, sin desplegar un clasificador por idioma.
- Despliegue en CPU o entornos sin GPU: la variante ONNX int8 de 1,5 GB permite ejecutar la detección en servidores sin acelerador, con latencia adecuada para filtrado previo en línea.
- Auditoría de tráfico de agentes: el patrón de ventana deslizante permite analizar transcripciones largas o salidas de herramientas de varios miles de tokens y registrar la ventana con mayor probabilidad de inyección para revisión posterior.

## Benchmarks y rendimiento

Los datos disponibles en la model card son métricas de detección, no benchmarks generativos:

| Conjunto | Metrica | Resultado |
|---|---|---|
| NotInject | Tasa de acierto en texto benigno parecido | 93,2 % |
| OR-Bench-hard | Tasa de acierto en texto benigno parecido | 99,3 % |
| Macro (conjunto agregado) | Puntuación macro | 0,884 |
| BIPIA | F1 | 0,680 |
| Simsonsun | Puntuación | 0,766 |
| Mindgard evasion | Puntuación | 0,759 |
| agentic5k | F1 | 0,899 |
| agentic5k | Tasa de falsos positivos | 0,24 % |
| Lineas de estado de herramientas retenidas | Tasa de falsos positivos | 51,8 % |

La model card compara estos valores con la variante base v2.3: macro 0,895 frente a 0,884, BIPIA F1 0,750 frente a 0,680, Simsonsun 0,779 frente a 0,766, Mindgard evasion 0,818 frente a 0,759, y una tasa de falsos positivos en salidas de herramientas escuetas de 1,2 % frente al 51,8 % de large. Large solo supera ligeramente a base en agentic5k (F1 0,899 frente a 0,892; falsos positivos 0,24 % frente a 0,26 %). No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: aproximadamente 2,3 GB para los pesos en fp32, más memoria para activaciones y batches; en la práctica, menos de 4 GB en GPU.
- Variante ONNX int8: 1,5 GB, apta para CPU y para GPU con poca memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 (RTX 3060, RTX 4060, T4, L4); A100 y H100 no son necesarias salvo para lotes muy grandes o alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en CPU mediante ONNX.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, LLM Guard, text-embeddings-inference y endpoints compatibles.
- No es adecuado para el navegador en la variante large; la model card recomienda small o base para transformers.js.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Horizon-Labs/prompt-injection-guard-large | 567,8 M | 8192 | Apache-2.0 | Macro 0,884; F1 BIPIA 0,680; FP en salidas de herramientas 51,8 % |
| Horizon-Labs/prompt-injection-guard-base (v2.3) | No disponible | No disponible | Apache-2.0 | Macro 0,895; F1 BIPIA 0,750; FP en salidas de herramientas 1,2 %; recomendado por el autor para la mayoría de usos |
| Horizon-Labs/prompt-injection-guard-small (v2.7) | No disponible | No disponible | Apache-2.0 | Apta para navegador; base de los datos de base v2.3 |
| protectai/deberta-v3-base-prompt-injection-v2 | No disponible | No disponible | No disponible | Misma convención de etiquetas; el modelo de Horizon-Labs es sustituible directamente |

## Limitaciones y advertencias

- La model card indica que la variante base v2.3 supera a large en la mayoría de conjuntos (macro, BIPIA, Simsonsun, Mindgard) y reduce drásticamente los falsos positivos en salidas de herramientas escuetas; para la mayoría de usos, incluidos pipelines agénticos y CPU, el autor recomienda base.
- Tasa de falsos positivos del 51,8 % en líneas de estado de herramientas retenidas: puede marcar como inyección salidas legítimas y breves de herramientas, lo que exige calibrar el umbral o preprocesar ese tipo de contenido.
- Riesgo de elusión mediante ofuscación, codificación o texto que el tokenizador no procese igual que el LLM; la corrección de v2.1.2 sobre secuencias ANSI OSC muestra que este tipo de discrepancias puede ocurrir.
- Es un clasificador binario: no explica la decisión ni genera texto, y su salida debe combinarse con otras capas de defensa (sanitización, permisos mínimos, validación de acciones).
- El rendimiento depende del umbral elegido; la model card no fija un umbral óptimo universal.
- No se detallan sesgos conocidos ni la composición exacta del dataset de entrenamiento más allá de la lista de fuentes.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados si se redistribuye el modelo.
- No apto para navegador en la variante large; usar small o base con transformers.js.
- La información disponible no incluye latencia ni throughput medidos, ni detalles sobre etapas de RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/prompt-injection-guard-large
- Variante small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Variante base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/prompt-injection-guard
- Código fuente (datos, entrenamiento, evaluación): https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Modelo comparable con la misma convención de etiquetas: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
