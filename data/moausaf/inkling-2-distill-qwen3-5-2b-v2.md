# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v2 es un ajuste fino experimental de Qwen/Qwen3.5-2B (2.274.069.824 parámetros) orientado al enrutamiento de herramientas (tool routing) y a la búsqueda multi-salto. Lo desarrolla el autor independiente MoAusaf y se publica en Hugging Face bajo licencia Apache 2.0. El modelo parte del checkpoint base Qwen3.5-2B y se entrena mediante dos etapas: SFT con LoRA enmascarado y GRPO on-policy sobre 499 trayectorias verificadas muestreadas de Inkling-2-Mini (Thinking Machines Lab).

La relevancia del modelo está en su orientación a entornos de cómputo en el borde (edge): el checkpoint en cuantización Q4_K_M ocupa aproximadamente 1,26 GB, lo que permite ejecutarlo en GPUs de consumo y en dispositivos con VRAM limitada. El autor acompaña los pesos con un runtime C11 y un repositorio de código (edge-gpu-compute), así como un dataset de trayectorias de entrenamiento y 12.112 registros de evaluación.

El modelo se posiciona como una alternativa de bajo coste para flujos agénticos con llamadas a funciones y búsqueda multi-salto, aunque el propio autor documenta regresiones claras frente al base sin thinking en tareas de formato estricto (IFEval) y matemáticas (GSM8K). Existe un checkpoint posterior, v3, que añade trayectorias nativas de function calling con etiquetas tools.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles internos no disponibles) |
| Parámetros totales | 2.274.069.824 (2,27 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BF16 (merge de LoRA), GGUF Q4_K_M (1,26 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-2B, un transformer de 2,27 mil millones de parámetros. El ajuste se realizó en dos fases documentadas por el autor. La primera es un SFT con LoRA enmascarado (r=64, alpha=128) aplicado a las 186 matrices lineales, con labels=-100 sobre los tramos de etiquetas tools y tool_response, entrenado sobre 339 trazas multi-turno de búsqueda/abstención y 160 trazas AST-verificadas de APIGen más Hammer-2.1 de irrelevancia. La segunda fase es GRPO on-policy con r=32, G=4 rollouts en vivo por paso, usando disable_adapter() para la referencia KL sin VRAM extra. Finalmente se fusionan ambas etapas LoRA (rango 96) a BF16 y se genera la cuantización Q4_K_M.

La innovación técnica destacable es el uso combinado de SFT enmascarado sobre spans de herramientas y GRPO on-policy con rollouts en vivo, lo que permite optimizar el enrutamiento de herramientas sin un modelo de referencia adicional en memoria. El autor indica que el dataset de evaluación y entrenamiento tiene 0 de 2.655 solapamientos de 13-gramas entre train y test, un control explícito de contaminación.

## Capacidades

- Generación de texto conversacional en inglés.
- Enrutamiento de herramientas y function calling con esquemas (evaluado en BFCL v3 Live Simple).
- Abstención ante llamadas irrelevantes (BFCL v3 Irrelevance).
- Búsqueda multi-salto (Bamboogle, Google FRAMES).
- Razonamiento matemático básico (GSM8K, con regresión frente al base).
- Seguimiento de instrucciones con formato estricto (IFEval, con regresión frente al base).
- Modo de razonamiento con etiquetas think, con longitud recomendada de 150 a 250 tokens por turno.
- Capacidad multimodal declarada por los tags (image-text-to-text), aunque no se documentan detalles en la información disponible.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo decide qué función invocar y con qué argumentos en flujos de tool calling, con un rendimiento de 65,12 % en BFCL v3 Live Simple AST, adecuado para asistentes de borde con presupuesto de tokens reducido.
- Búsqueda multi-salto en agentes de recuperación: encadena consultas intermedias para responder preguntas que requieren varias búsquedas (23,20 % Sub-Span EM en Bamboogle), útil en pipelines de RAG con reescritura iterativa de consultas.
- Abstención de llamadas a herramientas: con 74,17 % de precisión de abstención en BFCL v3 Irrelevance, sirve para filtrar invocaciones irrelevantes en sistemas con catálogos de funciones amplios.
- Asistentes conversacionales multi-turno en dispositivos de borde: el GGUF Q4_K_M de 1,26 GB cabe en GPUs de consumo y permite ejecutar diálogos con contexto moderado en portátiles o mini-PCs.
- Orquestación de agentes con planificación de consultas: el modo think corto (150-250 tokens) ayuda a la planificación de consultas y al mapeo de argumentos en cadenas de varios pasos.
- Prototipado de function calling con validación AST: el autor publica trayectorias de entrenamiento y logs de evaluación, por lo que el modelo sirve como base reproducible para experimentos de destilación de comportamiento agéntico.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) comparan el checkpoint 2B-v3 con el base 2B en modo Default think y No-Think (enable_thinking=False), bajo un límite de 512 a 1.280 tokens por turno, temperatura 0,0 y GGUF Q4_K_M en una RTX PRO 4500 de 16 slots.

| Benchmark | 2B Default think | 2B No-Think (Fair) | 2B-v3 | 2B-v3 vs. No-Think |
|---|---|---|---|---|
| Bamboogle (N=125, Sub-Span EM) | 20,00 % | 12,80 % | 23,20 % | +10,40 pts |
| Google FRAMES (N=150, Sub-Span EM) | 10,67 % | 8,67 % | 8,00 % | -0,67 pts |
| Google FRAMES (N=150, Token F1) | 1,29 % | 7,03 % | 13,01 % | +5,98 pts |
| BFCL v3 Live Simple (N=258, AST) | 65,50 % | 56,59 % | 65,12 % | +8,53 pts |
| BFCL v3 Irrelevance (N=240, abstención) | 80,00 % | 90,42 % | 74,17 % | -16,25 pts |
| Google IFEval (N=541, Prompt Strict) | 1,29 % | 64,70 % | 40,85 % | -23,85 pts |
| OpenAI GSM8K (N=200, Exact Match) | 13,00 % | 64,00 % | 53,50 % | -10,50 pts |
| Media no ponderada de 6 benchmarks (N=1.514) | 31,74 % | 49,53 % | 44,14 % | -5,39 pts |
| Tiempo de pared GPU del suite (1.514 ítems) | 712,4 s | 447,3 s | 759,9 s | - |

El autor también reporta resultados del checkpoint 0.8B-v3: Bamboogle 10,40 % frente a 7,20 % en No-Think, BFCL Live Simple 50,00 % frente a 34,11 %, IFEval 16,82 % frente a 51,94 % y GSM8K 23,50 % frente a 36,50 %. El modelo mejora la búsqueda multi-salto y el function calling con esquema, pero retrocede en formato estricto, matemáticas y abstención.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,26 GB en GGUF Q4_K_M; en BF16 el peso completo ocupa unos 4,6 GB (tamaño del repo en el Hub).
- GPU recomendadas: el autor evalúa en una RTX PRO 4500 con 16 slots; el tamaño permite también GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4070).
- Opciones de despliegue: transformers (librería declarada), GGUF con llama.cpp u Ollama; el autor publica un runtime C11 propio en edge-gpu-compute. No se documenta compatibilidad explícita con vLLM o TGI.
- Latencia y throughput: no disponibles de forma aislada; el suite completo de 1.514 ítems tarda 759,9 s en la configuración del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v2 | 2,27 B | No disponible | Media 6 benchmarks: 44,14 % (No-Think base: 49,53 %) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2,27 B | No disponible | No-Think: Bamboogle 12,80 %, BFCL Live 56,59 %, IFEval 64,70 %, GSM8K 64,00 % | Apache 2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-2B-v3 | No disponible | No disponible | +27,52 pts en BFCL Live Simple AST frente a v2 | Apache 2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | No disponible | No disponible | Bamboogle 10,40 %, BFCL Live 50,00 %, IFEval 16,82 % | Apache 2.0 | Hugging Face |

El base Qwen3.5-2B con enable_thinking=False supera al checkpoint ajustado en la media de los seis benchmarks (49,53 % frente a 44,14 %), aunque el ajuste gana en Bamboogle, FRAMES Token F1 y BFCL Live Simple.

## Limitaciones y advertencias

- Regresión en formato estricto: IFEval cae de 64,70 % (base No-Think) a 40,85 %, por lo que no es adecuado para tareas dominadas por restricciones de formato.
- Regresión en matemáticas: GSM8K baja de 64,00 % a 53,50 % frente al base No-Think.
- Regresión en abstención de herramientas: BFCL v3 Irrelevance cae de 90,42 % a 74,17 %, con mayor riesgo de invocar funciones irrelevantes.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se limita a inglés y a trayectorias de un único origen (Inkling-2-Mini).
- Riesgo de alucinación: no cuantificado; los benchmarks de búsqueda multi-salto muestran precisiones bajas (8 % en FRAMES Sub-Span EM), lo que indica respuestas incorrectas frecuentes en preguntas de varios saltos.
- Idioma: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B debe cumplir su propia licencia (Apache 2.0 según los metadatos).
- Advertencia de producción: el autor recomienda para cargas dominadas por formato estricto usar el base Qwen/Qwen3.5-2B con enable_thinking=False; además existe un checkpoint v3 posterior con mejor function calling.
- Datos de benchmarks no verificados: todos los resultados del model-index tienen verified=false.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; comunidad y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2-GGUF
- Checkpoint v3: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo destilado de origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código y runtime C11: https://github.com/AusafMo/edge-gpu-compute
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
