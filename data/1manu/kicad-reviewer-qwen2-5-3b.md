# 1Manu/kicad-reviewer-qwen2.5-3b

## Resumen

KiCad Reviewer es un ajuste fino mediante LoRA y QLoRA del modelo Qwen2.5-3B-Instruct, desarrollado por el autor independiente 1Manu (manuJL) como proyecto personal. El modelo recibe un netlist en formato de texto plano de estilo KiCad y devuelve JSON estricto con una lista de errores de diseño esquemático detectados, clasificados según cinco reglas concretas: falta de condensador de desacoplo, falta de pull-up en I2C, LED sin resistencia limitadora, componente sin huella asignada y pin flotante. Resuelve un problema muy acotado del flujo de trabajo en diseño electrónico asistido por ordenador (EDA): la revisión automatizada y offline de esquemáticos sin depender de servicios en la nube.

La relevancia del modelo no reside en su rendimiento bruto, sino en su naturaleza de ejemplo completo y reproducible de especialización de un LLM pequeño para una tarea de dominio muy concreto, entrenado de extremo a extremo en una GPU gratuita (Tesla T4 de Google Colab) con datos sintéticos y desplegable localmente mediante GGUF Q4_K_M (unos 1,9 GB) en Ollama o llama.cpp. Con 3.085.938.688 parámetros y una ventana de contexto heredada de Qwen2.5-3B-Instruct, está pensado como capa opcional de sugerencias dentro de una herramienta mayor con motor de reglas determinista.

El autor advierte explícitamente de que el modelo es fiable sobre los netlists sintéticos de entrenamiento (88,3 % de coincidencia exacta) pero no es fiable sobre placas KiCad reales, donde falla en la detección de problemas de desacoplo e I2C. Por tanto, debe entenderse como material de investigación y aprendizaje, no como herramienta de validación de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 3.085.938.688 (modelo base); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (unos 1,9 GB); adaptador LoRA en safetensors; entrenamiento en 4 bits |
| Idiomas soportados | en |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |
| Libreria | peft |
| Tamano del repositorio | 2,2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | AbijahKaj/kicad-netlist-sft-dataset |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parámetros, sobre el que se aplica un ajuste fino supervisado mediante QLoRA (cuantización de 4 bits durante el entrenamiento) usando la librería Unsloth. El adaptador resultante se publica como pesos PEFT en safetensors y también se distribuye una versión GGUF Q4_K_M para inferencia local. El entrenamiento se realizó íntegramente en una única GPU Tesla T4 de la capa gratuita de Google Colab, lo que condiciona el tamaño del dataset y el alcance de la especialización.

Los datos de entrenamiento proceden del dataset AbijahKaj/kicad-netlist-sft-dataset y consisten en netlists sintéticos generados con una semilla aleatoria distinta a la del conjunto de evaluación. La tarea de ajuste es estrictamente de generación estructurada: dado un netlist con secciones COMPONENTS y NETS, producir un objeto JSON con la clave "issues" y entradas con los campos rule, ref y severity. La innovación técnica destacable no es arquitectónica sino de proceso: fijar un system prompt exacto y decodificación greedy (temperatura 0) tanto en entrenamiento como en evaluación, algo que el autor señala como determinante para reproducir los resultados. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de JSON estricto a partir de un netlist de estilo KiCad, con la estructura {"issues": [...]} o {"issues": []} cuando no hay hallazgos.
- Detección de cinco reglas de revisión de esquemáticos: decoupling (condensador de desacoplo ausente en pin de alimentación de un CI), i2c_pullup (falta de pull-up en SDA/SCL), led_resistor (LED sin resistencia en serie), footprint (componente sin huella asignada) y floating (pin RESET/EN/BOOT sin conexión).
- Clasificación de severidad por regla: high para decoupling, i2c_pullup y led_resistor; medium para footprint y floating.
- Ejecución completamente offline mediante GGUF Q4_K_M en Ollama o llama.cpp.
- Integración como adaptador PEFT sobre el modelo base en Transformers.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión automatizada de netlists sintéticos en investigación: el modelo sirve como banco de pruebas reproducible para estudiar cómo un LLM pequeño especializado genera salida estructurada fiable, con un 100 % de JSON válido y 88,3 % de coincidencia exacta sobre el conjunto de test sintético.
- Capa opcional de sugerencias dentro de la herramienta KiCad Schematic Reviewer: el motor de reglas determinista toma las decisiones y el modelo aporta hallazgos etiquetados como "AI suggestion (unverified)" de severidad baja, útil para ampliar la cobertura sin comprometer la fiabilidad del flujo principal.
- Aprendizaje de pipelines de especialización EDA: el repositorio documenta el ciclo completo (dataset sintético, QLoRA en T4 gratuita, salida JSON estricta, despliegue GGUF local) y sirve como plantilla para especializar otros modelos pequeños en tareas de dominio.
- Despliegue local en entornos sin conectividad: al ejecutarse con GGUF Q4_K_M de unos 1,9 GB en Ollama o llama.cpp, puede integrarse en estaciones de trabajo de ingeniería electrónica aisladas de red.
- Prototipado de asistentes de revisión de esquemáticos: útil para validar la viabilidad de asistentes conversacionales que responden a consultas sobre conectividad de netlists antes de invertir en modelos mayores.
- Integración en scripts y plugins de KiCad: la herramienta del autor incluye un hook para el editor de esquemáticos y un botón en la barra de herramientas del editor de PCB, de modo que el modelo puede invocarse desde el propio flujo de diseño.
- Experimentación con decodificación determinista: al requerir temperatura 0 y un system prompt fijo, sirve para estudiar la sensibilidad de la salida estructurada a los parámetros de decodificación.

## Benchmarks y rendimiento

Resultados sobre conjunto de test retenido de netlists sintéticos (semilla aleatoria distinta a la de entrenamiento):

| Modelo | n | JSON válido | Coincidencia exacta (conjunto completo de issues) |
|---|---|---|---|
| Qwen2.5-3B-Instruct (base, zero-shot) | 100 | 94 % | 7 % |
| Este modelo (LoRA, 4 bits, greedy) | 300 | 100 % | 88,3 % |
| Este modelo, GGUF Q4_K_M vía Ollama (comprobación local puntual) | 30 | 100 % | 80 % |

La coincidencia exacta se define como igualdad entre el conjunto predicho de pares (rule, ref) y el conjunto de referencia; la severidad no se puntúa.

Evaluación sobre placas reales (21 proyectos de demostración oficiales de KiCad que caben en el contexto, 28–699 tokens estimados):

| Métrica | Resultado |
|---|---|
| JSON válido | 21 / 21 |
| Placas limpias reportadas como limpias | 2 / 2 |
| Hallazgos de huella ausente | 19 correctos pero incompletos (nombra 1–2 piezas cuando faltan entre 3 y 39) |
| Hallazgos de desacoplo / I2C | 0 de 7 correctos |
| Problema real de desacoplo (sonde xilinx) | No detectado |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en GGUF Q4_K_M; el adaptador LoRA en safetensors requiere cargar el modelo base Qwen2.5-3B-Instruct completo (unos 6 GB en fp16, unos 3 GB en 4 bits).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para la versión GGUF Q4_K_M; para el adaptador PEFT en fp16 se recomienda 8 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, en tarjetas de gama media y baja con 4–8 GB de VRAM.
- Opciones de despliegue: Ollama (recomendado por el autor, con Modelfile incluido), llama.cpp, Transformers + PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Entrenamiento: viable en una única Tesla T4 (16 GB) de Google Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KiCad Reviewer (este modelo) | 3,09 B (base) + LoRA | no disponible | 88,3 % coincidencia exacta en sintético; 0/7 en desacoplo/I2C real | qwen-research | Hugging Face (adaptador + GGUF) |
| Qwen2.5-3B-Instruct (base) | 3,09 B | no disponible | 7 % coincidencia exacta zero-shot en la misma tarea | qwen-research | Hugging Face |
| Alternativas especializadas en EDA de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es fiable sobre placas KiCad reales: 0 de 7 hallazgos correctos en desacoplo e I2C, y el único problema real de desacoplo evaluado pasó desapercibido.
- Los hallazgos de huella ausente son correctos pero incompletos: nombra 1–2 componentes cuando en la placa faltan entre 3 y 39.
- No sustituye a ERC/DRC de KiCad, a un motor de reglas ni a la revisión humana; el autor lo excluye explícitamente de revisiones de aprobación y de hardware crítico para la seguridad.
- Riesgo de alucinación documentado: en la evaluación real citó componentes inexistentes (por ejemplo, "IC"), amplificadores operacionales de testbenches SPICE, fuentes de tensión y redes de antena como falsos positivos.
- Ambigüedad de etiquetas en la regla decoupling: la versión v1 nombra un CI específico, lo que puede generar inconsistencias en la referencia.
- La salida depende críticamente del system prompt de entrenamiento y de la decodificación greedy (temperatura 0); desviarse de esa configuración degrada los resultados.
- Idioma limitado al inglés.
- Licencia qwen-research: restricciones de uso comercial heredadas de Qwen2.5-3B-Instruct; conviene revisar el enlace de licencia antes de cualquier uso en producción.
- Longitud de contexto efectiva no documentada en la información disponible; el autor solo invoca el modelo para placas que caben en su contexto (28–699 tokens estimados en la evaluación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1Manu/kicad-reviewer-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio GitHub del autor (código, plugin KiCad y motor de reglas): https://github.com/manuJL/kicad-schematic-reviewer
- Perfil GitHub del autor: https://github.com/manuJL
- Perfil Hugging Face del autor: https://huggingface.co/1Manu
- Dataset de entrenamiento: https://huggingface.co/datasets/AbijahKaj/kicad-netlist-sft-dataset
