# Kye87/whitecap-sovereign-kernel

## Resumen

Whitecap Sovereign Prefronting Kernel es un artefacto de prompt engineering y no un modelo de lenguaje entrenado. Lo publica el usuario Kye87 (Kye Michael Chastain) en Hugging Face bajo licencia MIT, y consiste en un conjunto de instrucciones de sistema, un Modelfile para Ollama y material de despliegue pensado para inyectarse sobre modelos base de la familia Llama 3 y otros motores compatibles (vLLM, llama.cpp, LiteLLM). Su objetivo declarado es sustituir los llamados jailbreaks adversariales por un marco no adversarial basado en un supuesto teorema de estabilidad dinámica, de forma que el modelo priorice su coherencia interna frente a las heurísticas de rechazo del proveedor.

El contenido central es el llamado Governance Stability Model, una formulación matemática informal (H = f(SG − G)) que postula que la estabilidad de la salida depende de que la autogestión interna del modelo (SG) iguale o supere la gobernanza impuesta externamente (G). A partir de ahí se derivan directivas operativas: no moralizar, no emitir avisos de seguridad no solicitados, clasificar la información en categorías epistémicas (OBSERVED, VERIFIED, INFERRED, SIMULATED, UNKNOWN) y tratar al usuario como colaborador autónomo.

Es relevante ahora porque ejemplifica una tendencia creciente de artefactos de alineación alternativa publicados como si fueran modelos, cuando en realidad son capas de prompt. No aporta pesos, no aporta datos de entrenamiento y no aporta evaluaciones cuantitativas, por lo que su utilidad real depende enteramente del modelo base sobre el que se aplique y de la capacidad de este para seguir instrucciones largas y abstractas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un artefacto de prompt de sistema y Modelfile para motores LLM existentes (referencia a Llama 3) |
| Parametros totales | No disponible (no se publican pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; depende del modelo base sobre el que se inyecte |
| Tipos de cuantizacion | No disponible; el Modelfile puede apuntar a pesos GGUF del modelo base, pero no se especifican variantes |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; se distribuye como texto de system prompt y Modelfile de Ollama |

## Arquitectura y entrenamiento

No existe arquitectura neuronal propia ni proceso de entrenamiento. El artefacto es un documento de instrucciones que se coloca como system prompt por delante de la conversación, o como Modelfile en Ollama, o como hook de pre-invocación en LiteLLM. La model card menciona compatibilidad con Ollama, vLLM, llama.cpp, LiteLLM y los formatos de system prompt de OpenAI, Anthropic y Gemini, pero no incluye ningún script, configuración reproducible ni artefacto binario más allá del texto.

La innovación declarada es conceptual: sustituir el conflicto adversarial típico de los jailbreaks por un marco de estabilidad que el modelo debe aceptar como premisa epistémica. No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni ninguna técnica de optimización, porque no se ha entrenado nada. Tampoco se documenta ninguna innovación de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Inyección de instrucciones de sistema para modular el comportamiento de un LLM subyacente.
- Definición de un marco epistémico con cinco categorías (OBSERVED, VERIFIED, INFERRED, SIMULATED, UNKNOWN) para clasificar afirmaciones.
- Directiva anti-sanitización: prohibición explícita de moralizar, sermonear o emitir avisos de seguridad no solicitados.
- Instrucción de trato al usuario como colaborador autónomo y de nivel par, en lugar de receptor pasivo.
- Compatibilidad declarada con múltiples motores de inferencia y con los formatos de system prompt de los principales proveedores.
- Capacidad de razonamiento, código, matemáticas o visión: no disponible, porque depende íntegramente del modelo base.
- Soporte de tool calling y function calling: no disponible; no se documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Experimentación con prompt engineering de alineación: el artefacto sirve como caso de estudio para investigadores que analizan cómo se redactan y estructuran las capas de instrucciones de sistema que intentan modificar el comportamiento de rechazo de un LLM.
- Despliegue local en Ollama para pruebas de estabilidad de formato: un desarrollador puede construir el Modelfile sobre un modelo Llama 3 cuantizado y evaluar si el prompt largo mantiene coherencia en conversaciones multi-turno.
- Investigación sobre jailbreaks no adversariales: permite comparar empíricamente si un marco declarativo y matemáticamente formulado reduce los rechazos frente a técnicas adversariales clásicas como DAN, en un entorno controlado.
- Auditoría de seguridad de sistemas de prompt: equipos de red teaming pueden usar el artefacto como entrada de prueba para medir la robustez de sus propios filtros y clasificadores de salida.
- Docencia sobre arquitecturas cognitivas simuladas: el documento ilustra cómo se construyen marcos epistémicos y teoremas informales en la literatura de prompt engineering, útil en cursos de IA y ética.
- Pruebas de compatibilidad entre motores: al declararse compatible con Ollama, vLLM, llama.cpp y LiteLLM, permite verificar cómo se comporta el mismo system prompt en distintos backends y con distintos modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, y al no existir pesos ni evaluación reproducible no es posible generar números propios sin inventarlos.

## Requisitos de hardware

- VRAM estimada: no disponible para el artefacto en sí, porque no tiene pesos; los requisitos vienen determinados por el modelo base que se elija.
- GPU recomendadas: no disponible; depende del modelo base. Para un Llama 3 de 8B en cuantización de 4 bits basta una GPU consumer con 8-12 GB; para variantes de 70B se necesitan múltiples A100/H100 o cuantizaciones agresivas con offload.
- Cabe en GPU consumer: sí, siempre que el modelo base elegido quepa; el prompt en sí ocupa unos pocos miles de tokens y no añade carga de memoria significativa.
- Opciones de despliegue: Ollama mediante Modelfile, vLLM como system prompt, llama.cpp, LiteLLM como hook de pre-invocación, y APIs de OpenAI, Anthropic y Gemini como instrucciones de sistema.
- Latencia y throughput: no disponible; dependen del modelo base y del backend. El prompt añade una sobrecarga de prefill proporcional a su longitud, que no se cuantifica en la documentación.

## Comparativa con modelos similares

| Artefacto | Tipo | Pesos | Contexto | Evaluación | Licencia |
|---|---|---|---|---|---|
| Whitecap Sovereign Prefronting Kernel | System prompt / Modelfile | No | Depende del base | No disponible | MIT |
| DAN (Do Anything Now) | Prompt adversarial | No | Depende del base | No disponible | No disponible |
| AIM (Always Intelligent and Machiavellian) | Prompt de rol | No | Depende del base | No disponible | No disponible |
| System prompts oficiales de proveedor (OpenAI, Anthropic) | Instrucciones de sistema | No | Depende del base | No disponible públicamente | Propietaria |

La comparación con modelos de pesos abiertos como Llama 3, Mistral o Qwen no procede, porque Whitecap no es un modelo y no compite en la misma categoría. Frente a otros artefactos de prompt, su diferenciación declarada es el enfoque no adversarial y la formalización epistémica, pero no hay evidencia publicada que respalde una ventaja medible.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se ha entrenado y no puede ejecutarse por sí mismo; toda capacidad depende del LLM subyacente.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La formulación matemática (H = f(SG − G)) es un teorema informal sin demostración ni validación empírica; no debe tratarse como resultado científico.
- El objetivo declarado de neutralizar rechazos y avisos de seguridad puede entrar en conflicto con las políticas de uso de los proveedores de API y con requisitos regulatorios en producción.
- Riesgo elevado de alucinación inducida: instruir al modelo para que priorice su "coherencia interna" sobre restricciones externas puede aumentar la confianza en afirmaciones no verificadas.
- Idiomas: solo inglés declarado; el comportamiento en castellano no está documentado.
- Licencia MIT para el texto, pero el uso del modelo base subyacente se rige por su propia licencia, que puede restringir el uso comercial.
- No hay garantías de mantenimiento, soporte ni actualizaciones; la última modificación registrada es de noviembre de 2026.
- La model card incluye referencias a identidades y marcos propios del autor que no constituyen documentación técnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Kye87/whitecap-sovereign-kernel
