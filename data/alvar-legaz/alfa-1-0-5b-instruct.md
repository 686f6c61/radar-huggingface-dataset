# alvar-legaz/Alfa-1-0.5B-Instruct

## Resumen

Alfa 1 Instruct (0.5B) es la version afinada para instrucciones y uso conversacional del modelo base Alfa 1, un modelo de lenguaje bilingue castellano/ingles de aproximadamente 520 millones de parametros preentrenado desde cero por Minaya Research. Resuelve el problema de disponer de un modelo pequeno, con licencia permisiva y con capacidad real de seguir instrucciones, mantener conversaciones multi-turno, producir JSON y ejecutar llamadas a herramientas en castellano, algo poco frecuente en el tramo de los 500 millones de parametros.

El modelo emplea una arquitectura transformer de tipo Llama con 519.691.776 parametros totales y pesos en bfloat16, distribuidos en un repositorio de 3,0 GB que incluye tanto safetensors como tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M). Esta pensado para ejecutarse en hardware modesto, incluyendo dispositivos de placa unica como una Raspberry Pi con la cuantizacion Q4_K_M de 329 MB.

Su relevancia actual radica en que combina un entrenamiento completo de ajuste supervisado (110.061 ejemplos, sin LoRA) sobre un corpus bilingue con un modo agente explicito basado en tool calling entrenado con prompts en castellano. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y la disponibilidad de GGUF con plantilla de chat embebida facilita el despliegue inmediato en llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiquetas y formato de pesos) |
| Parametros totales | 519.691.776 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Castellano (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, tal como indican las etiquetas del repositorio y el formato de los pesos (config.json compatible con Llama, safetensors en bfloat16). El modelo base Alfa 1 fue preentrenado desde cero por Minaya Research; la ficha no detalla el numero exacto de tokens de preentrenamiento, aunque la tabla de resultados incluye una metrica de "tokens/param" de 154 para Alfa 1 Instruct, lo que situa el preentrenamiento en torno a 80.000 millones de tokens para 520 millones de parametros.

El ajuste de instrucciones consistio en un SFT completo (sin LoRA) sobre 110.061 ejemplos en castellano e ingles, de los cuales 102.055 se destinaron a entrenamiento y 8.006 a validacion. El corpus cubre instrucciones generales, conversacion multi-turno, matematicas con razonamiento, programacion, extraccion de JSON, restricciones de formato, rechazos de seguridad, identidad y 1.121 trayectorias de agente. Los hiperparametros fueron: tamano de lote efectivo 48, 2 epocas, tasa de aprendizaje de 2x10^-5 a 2x10^-6 con decaimiento coseno, 100 pasos de calentamiento, precision bfloat16 y mascara de perdida limitada al tramo `<ASSISTANT>...<FIN>`. No se menciona RLHF ni DPO en la informacion disponible.

Como innovacion destacable, el modelo incorpora un formato conversacional propio sin rol de sistema dedicado (las instrucciones de sistema se anteponen al primer mensaje de usuario) y un modo agente que utiliza las etiquetas `<tool>` y `</tool>` para las llamadas estructuradas y `<turno>` para los resultados de herramientas, con `<FIN>` como token de fin de turno.

## Capacidades

- Generacion de texto conversacional multi-turno en castellano e ingles.
- Seguimiento de instrucciones con restricciones de formato y extraccion de JSON.
- Razonamiento matematico basico con pasos intermedios.
- Generacion de codigo y tareas de programacion.
- Tool calling en modo agente: el modelo emite llamadas estructuradas con nombre de herramienta y argumentos en JSON, entrenado con las herramientas `buscar` (busqueda enciclopedica) y `calcular` (calculadora).
- Razonamiento multi-paso mediante el bucle de agente: generar llamada, recibir resultado en `<turno>`, continuar hasta `<FIN>`.
- Rechazos de seguridad entrenados explicitamente.
- Identidad definida: se presenta como "Alfa1, un modelo de lenguaje desarrollado por Minaya AI".
- Capacidades multilingues limitadas a castellano e ingles.

## Casos de uso

- Atencion al cliente automatizada en castellano: el modelo mantiene conversaciones multi-turno con un formato de chat sencillo y plantilla embebida en GGUF, adecuado para desplegarse en servidores modestos o incluso en dispositivos locales sin depender de la nube.
- Asistente de calculo con herramientas: integrado en un bucle de agente que detecta la necesidad de una operacion aritmetica, emite una llamada a `calcular`, recibe el resultado y responde en lenguaje natural, lo que reduce errores de calculo frente a la generacion directa.
- Extraccion de informacion estructurada: el modelo fue entrenado en extraccion de JSON y restricciones de formato, por lo que puede usarse para convertir texto libre en registros JSON en pipelines de ingestión de datos.
- Prototipado rapido en entornos con recursos limitados: con la cuantizacion Q4_K_M (329 MB) puede ejecutarse en una Raspberry Pi o en una GPU consumer de gama baja mediante llama.cpp u Ollama, lo que lo hace util para demos y pruebas de concepto.
- Generacion de codigo en entornos educativos: su capacidad de programacion y su tamano reducido permiten usarlo como asistente local en aulas o entornos de aprendizaje sin coste de API.
- Filtrado y clasificacion de texto bilingue: con su ventana de contexto (no especificada) y su entrenamiento en castellano e ingles, puede emplearse en tareas de moderacion, etiquetado o resumen de documentos cortos.
- Base para experimentacion en investigacion: al ser un modelo preentrenado desde cero y con licencia Apache 2.0, sirve como punto de partida para estudiar el efecto del SFT completo en modelos pequenos y para reproducir el corpus de ajuste.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Alfa 1 Instruct con modelos de tamano similar. IFEval-es se expresa como fraccion de aciertos (por prompt y por instruccion, criterio estricto); MT-Bench en escala de 1 a 10 con un juez local; Spanish Bench en porcentaje.

| Modelo | Parametros | IFEval-es prompt / inst | MT-Bench ES / EN | belebele | arc | xnli | paws |
|---|:-:|:-:|:-:|--:|--:|--:|--:|
| **Alfa 1 Instruct** | **520M** | **0.202 / 0.326** | **1.66 / 1.68** | **27.3** | **25.2** | **42.7** | **46.8** |
| Control: Qwen2.5-0.5B + corpus propio | 500M | 0.233 / 0.362 | 1.91 / 3.06 | 39.9 | 23.3 | 43.0 | 50.0 |
| SmolLM2-360M-Instruct | 360M | 0.227 / 0.359 | 1.10 / 3.01 | 23.7 | 22.3 | 35.3 | 56.4 |
| Pythia-410m + Tulu v2 | 410M | 0.118 / 0.217 | 1.12 / 1.76 | 22.7 | 21.0 | 37.2 | 53.1 |
| Qwen2.5-0.5B-Instruct | 500M | 0.251 / 0.361 | 1.88 / 3.47 | 40.4 | 24.4 | 40.0 | 55.3 |
| Qwen3-0.6B | 600M | 0.519 / 0.628 | 2.81 / 4.47 | 50.4 | 27.1 | 39.5 | 61.0 |
| Azar (chance) | — | — | — | 25.0 | 25.0 | 33.3 | 50.0 |

La model card incluye ademas una tabla de MT-Bench por idioma y de la brecha ingles−castellano, emparejada por pregunta y turno (160 puntuaciones por celda: 80 preguntas x 2 turnos), donde Alfa 1 Instruct muestra una diferencia de +0.02 ±0.15 (z = +0.1), es decir, sin brecha significativa entre idiomas en esa metrica. El resto de la tabla de brecha por idioma aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en bf16 (safetensors), 1,04 GB en GGUF F16, 554 MB en Q8_0 y 329 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q8_0 o Q4_K_M; una RTX 4090, A100 o H100 no son necesarias y el modelo queda muy infrautilizado en ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Despliegue: llama.cpp (llama-server con `--jinja`), Ollama (con el Modelfile proporcionado), transformers en Python y text-generation-inference segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo esta pensado para escenarios de baja latencia en local, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval-es (inst) | MT-Bench ES | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alfa 1 Instruct | 520M | No disponible | 0.326 | 1.66 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-0.5B-Instruct | 500M | No disponible en la informacion | 0.361 | 1.88 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | No disponible en la informacion | 0.359 | 1.10 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | No disponible en la informacion | 0.628 | 2.81 | Apache 2.0 | Hugging Face |

Alfa 1 Instruct queda por debajo de Qwen2.5-0.5B-Instruct y de Qwen3-0.6B en las metricas publicadas, pero supera a SmolLM2-360M-Instruct en MT-Bench en castellano y en belebele, arc y xnli, y muestra una brecha castellano/ingles practicamente nula en MT-Bench. Su principal diferenciador frente a estos modelos es el entrenamiento nativo en castellano y el modo agente con prompts en castellano.

## Limitaciones y advertencias

- Rendimiento general modesto: en IFEval-es y MT-Bench queda por debajo de Qwen2.5-0.5B-Instruct y muy lejos de Qwen3-0.6B, por lo que no es adecuado para tareas que exijan alta precision.
- Riesgo de alucinacion: como todo modelo de 520M, puede inventar datos; la model card indica que fue entrenado para admitir cuando la informacion recuperada no basta, pero no hay garantia.
- Tool calling limitado: solo se entreno con las herramientas `buscar` y `calcular`, y la fiabilidad cae con otras herramientas. Ademas, el modo agente se usa con prompts en bruto (`/completion`), no a traves de la API de herramientas de llama-server.
- Sin rol de sistema dedicado: las instrucciones de sistema deben anteponerse al primer mensaje de usuario; los clientes que envien un rol `system` estandar pueden obtener resultados inconsistentes.
- Contexto no especificado: no se publica la longitud de contexto, lo que dificulta planificar cargas con documentos largos.
- Cobertura linguistica limitada a castellano e ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas en la ficha.
- Identidad del modelo: se presenta como "Alfa1, un modelo de lenguaje desarrollado por Minaya AI", nombre anterior de Minaya Research; puede requerir ajuste si se integra en un producto con otra marca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Modelo base: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Repositorio llama.cpp (mencionado para el despliegue): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
