# ggufvault/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF de MiniCPM5-2B, un modelo de lenguaje de 2,52 mil millones de parametros desarrollado por OpenBMB. Esta publicacion, realizada por ggufvault, convierte los pesos originales a cuantizaciones K-Quants estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp para facilitar su despliegue local en entornos como Ollama, LM Studio, Jan o Open WebUI.

El modelo emplea la arquitectura LlamaForCausalLM con una ventana de contexto de 131.072 tokens y esta orientado a generacion de texto conversacional, llamada a herramientas (tool calling) y razonamiento de multiples pasos, con soporte para ingles y chino. Su tamano compacto lo hace especialmente adecuado para inferencia en dispositivos con recursos limitados (edge AI) sin renunciar a un contexto muy amplio.

La relevancia de esta ficha radica en que ofrece una alternativa lista para produccion y con licencia Apache 2.0, sin necesidad de infraestructura de GPU de gran escala, manteniendo las capacidades del modelo base y una cuantizacion calibrada con un corpus mixto de chat, herramientas, codigo y cadena de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 (2,52 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); iQuants ponderados disponibles en repositorio separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura LlamaForCausalLM, un transformer decoder-only con 2,52 mil millones de parametros. La plantilla de chat es ChatML (estilo Qwen), con tokens de parada `<|im_end|>` y `<|im_start|>`, y admite modo de razonamiento (thinking-ready) segun la model card.

Los datos de entrenamiento del modelo base incluyen los conjuntos openbmb/Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La model card del modelo base hace referencia a una fase de refuerzo (RL) y a destilacion on-policy (OPD), reflejada en la grafica de ganancias publicada por OpenBMB, aunque no se detallan el numero exacto de tokens ni la composicion porcentual del corpus en la informacion disponible.

La cuantizacion GGUF se ha realizado mediante llama.cpp con calibracion `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y CoT), compuesta por el corpus de calibracion de Bartowski, OpenHermes-2.5, GSM8K y un conjunto de instrucciones de codigo Python. Esta calibracion estratificada busca preservar el rendimiento en tareas de funcion y codigo tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Llamada a funciones y herramientas (tool calling) mediante el formato XML `<tool_call>` y `<function>` incluido en la plantilla Jinja.
- Razonamiento multi-paso y modo de pensamiento (thinking-ready) segun la plantilla ChatML.
- Razonamiento matematico y de cadena de pensamiento (entrenado sobre UltraData-Math y GSM8K como parte de la calibracion).
- Generacion y comprension de codigo (entrenado sobre UltraData-Code).
- Soporte bilingue: ingles y chino.
- Compatibilidad con multiples runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Despliegue en dispositivos con recursos reducidos (edge AI).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 128K tokens, manteniendo el historial de la sesion sin truncamiento en practicamente cualquier caso realista, y desplegarse en local para evitar enviar datos sensibles a terceros.
- Asistentes de codigo integrados en el editor: gracias a la calibracion con instrucciones de codigo y a las capacidades de tool calling, puede completar fragmentos, explicar funciones y sugerir llamadas a herramientas dentro de flujos tipo LM Studio o Jan.
- Agentes automatizados con llamadas a herramientas: la plantilla ChatML con definiciones `<tools>` permite construir agentes que invocan APIs, consultas SQL o scripts de shell de forma estructurada en multiples pasos.
- Resumen y analisis de documentos largos: con 131.072 tokens de contexto puede procesar informes extensos, contratos o hilos de correo completos sin perder informacion del inicio.
- Chat bilingue espanol-ingles/chino en productos SaaS: aunque el espanol no figura como idioma oficialmente declarado, su uso puede destinarse a tareas donde el intercambio principal sea en ingles o chino, por ejemplo soporte tecnico en mercados asiaticos.
- Asistencia en matematica y resolucion de problemas escolares: el entrenamiento sobre UltraData-Math y la calibracion con GSM8K le permiten generar explicaciones paso a paso de problemas aritmeticos y algebraicos.
- Prototipado offline en portatiles o equipos sin GPU: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF remite a la grafica de ganancias de RL y OPD del modelo base (openbmb/MiniCPM5-2B) sin incluir tablas numericas de MMLU, HumanEval, GSM8K u otras metricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun el tamano de 2,52 B y la cuantizacion):
  - Q8_0: en torno a 3 GB.
  - Q6_K: en torno a 2,4 GB.
  - Q5_K_M: en torno a 2 GB.
  - Q4_K_M: en torno a 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M, como GTX 1650, RTX 3050 o integradas modernas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 pueden ejecutar el modelo con holgura y dejan espacio para contextos largos.
- Cabe en GPU de consumo: si, en la mayoria de modelos recientes; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; no se documenta soporte nativo de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este) | 2,52 B | 131.072 | Apache 2.0 | GGUF en Hugging Face |
| MiniCPM5-2B (base) | 2,52 B | 131.072 | Apache 2.0 | Hugging Face (pesos originales) |
| MiniCPM5-2B-i1-GGUF | 2,52 B | 131.072 | Apache 2.0 | GGUF iQuant en Hugging Face |
| Qwen2.5-3B-Instruct | 3 B | no disponible en esta fuente | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento numerico entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte oficial de idiomas es unicamente ingles y chino; el rendimiento en espanol u otros idiomas no esta garantizado ni medido en los datos disponibles.
- La cuantizacion introduce perdida de precision; se recomienda validar Q4_K_M y Q5_K_M en tareas de codigo o matematicas antes de produccion.
- Riesgo de alucinacion inherente a modelos de 2,52 B, especialmente en contextos largos y preguntas factuales.
- No se documentan sesgos especificos, pero el modelo hereda las limitaciones de los datasets de entrenamiento de OpenBMB.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base exige cumplir las condiciones del repositorio original; conviene revisar posibles avisos adicionales de OpenBMB.
- El modo "thinking" y el tool calling dependen de que el runtime respete la plantilla Jinja embebida; no todos los clientes aplican la plantilla completa.
- El repositorio ocupa 8,6 GB e incluye todas las cuantizaciones; descargar solo el archivo deseado para ahorrar espacio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio iQuant: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
