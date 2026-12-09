# CruzJuan04/Llama-3.2-3B-OwnHelp-GGUF

## Resumen

Llama-3.2-3B-OwnHelp-GGUF es un ajuste fino QLoRA del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por CruzJuan04 como proyecto de fin de estudios (capstone). El modelo esta especializado en atencion al cliente fundamentada en documentos (grounded customer support): recibe un prompt con una politica de sistema, fragmentos de documentos recuperados y la pregunta de un cliente, y devuelve un JSON con la accion a tomar (responder o escalar a un humano), la respuesta, un nivel de confianza y las fuentes citadas. Es el motor detras de OwnHelp, un asistente de soporte autoalojado y multi-inquilino con recuperacion sobre MongoDB Atlas.

El modelo no pretende ser un asistente de proposito general, sino un componente de un pipeline RAG con una tarea acotada y un formato de salida estricto. Con 3.212.749.888 parametros y una ventana de contexto configurada de 4.096 tokens, se distribuye unicamente en formato GGUF (Q8_0 y Q4_K_M) para su uso local con Ollama, Docker Model Runner o llama.cpp. Su relevancia practica radica en que demuestra como un ajuste fino pequeno y barato puede mejorar de forma medible la fidelidad de un sistema de soporte frente al modelo base, con un aumento de respuestas correctas del 60 al 121 sobre 194 preguntas en recuperacion real.

El repositorio tiene 349 descargas y 1 like, esta etiquetado como compatible con endpoints y solo declara soporte para ingles. La licencia es la Llama 3.2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino QLoRA sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (segun configuracion del Modelfile); contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | Q8_0 (3,4 GB, recomendada) y Q4_K_M (2,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct-bnb-4bit` y se entrena con QLoRA en 4 bits: rango 16, alpha 16, tasa de aprendizaje 2e-4, batch efectivo de 8 y semilla 42. La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales; el ajuste se limita a los adaptadores LoRA fusionados posteriormente en los pesos.

El conjunto de entrenamiento consta de 4.697 conversaciones de soporte sinteticas sobre negocios ficticios, de las cuales 750 son negativos duros (preguntas que los documentos no pueden responder y que deben provocar un escalado). Un inquilino (`harbor_view`) se reservo como conjunto de validacion. Los datos de entrenamiento no se publican. No se menciona en la informacion disponible el uso de RLHF o DPO; el ajuste es supervisado sobre pares prompt-respuesta en formato JSON. La innovacion principal no es arquitectonica sino de formato y comportamiento: la salida estructurada con `action`, `answer`, `confidence` y `cited_sources`, y el entrenamiento explicito para abstenerse y escalar cuando la evidencia no alcanza.

## Capacidades

- Generacion de respuestas de soporte al cliente fundamentadas exclusivamente en fragmentos de documentos recuperados.
- Salida en JSON estructurado con los campos `action` (answer o escalate), `answer`, `confidence` y `cited_sources`.
- Deteccion de preguntas no respondibles a partir de los documentos y escalado a un agente humano.
- Citacion de fuentes a partir de los fragmentos proporcionados en el prompt.
- Conversacion multi-turno dentro del contexto configurado de 4.096 tokens.
- Integracion con pipelines RAG (recuperacion sobre MongoDB Atlas en el caso de OwnHelp).
- Despliegue local mediante Ollama, Docker Model Runner o llama.cpp con la plantilla de chat y los parametros del Modelfile incluido.
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada sobre base documental: el modelo recibe los fragmentos recuperados de la base de conocimiento y responde solo si la evidencia lo permite, escalando en caso contrario. Es adecuado por su entrenamiento especifico en negativos duros y su salida con nivel de confianza.
- Asistente de soporte autoalojado para pymes: al ejecutarse en GGUF con Ollama o llama.cpp, puede desplegarse en infraestructura propia sin dependencia de APIs externas, con el coste de hardware de un modelo de 3B.
- Widget de chat embebible en una web: la salida JSON con `action` y `confidence` permite al frontend decidir si muestra la respuesta o deriva a un formulario de contacto humano.
- Filtro de escalado en mesas de ayuda: el campo `action` y la reconciliacion con `confidence` (umbral 0,9 en OwnHelp) permiten enrutar automaticamente los casos no cubiertos por la documentacion a agentes humanos.
- Sistema multi-inquilino de soporte: el modelo se entreno con negocios ficticios y un inquilino reservado, lo que lo hace apto para servir a varias empresas con politicas y documentos distintos inyectados en el prompt.
- Prototipado rapido de asistentes RAG: sirve como base para equipos que quieran validar un pipeline de recuperacion mas generacion con un modelo pequeno y cuantizado antes de escalar a modelos mayores.
- Generacion de respuestas con trazabilidad: los campos `cited_sources` permiten auditar que fragmento sustenta cada respuesta, util en entornos con requisitos de compliance.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test congelado de un negocio no visto en entrenamiento (Saltbridge Ceramics, 194 preguntas: 90 respondibles y 104 que deberian escalarse), con recuperacion real y con contexto de referencia. Las respuestas fueron juzgadas por gpt-5.4-mini bajo una rubrica estricta; el juez es una ayuda de evaluacion, no verdad de referencia.

| Modelo | Aciertos juzgados, recuperacion real (de 194) | Aciertos juzgados, contexto de referencia (de 194) |
|---|---|---|
| Llama 3.2 3B Instruct sin ajustar | 60 | 95 |
| Ajuste fino anterior (full01 q8) | 96 | 150 |
| Este modelo (Q8_0) | 121 | 160 |

La mejora frente al modelo sin ajustar es significativa en ambos modos (test de signos emparejado, p < 0,0001). La precision de accion de este modelo es del 84,5 % con recuperacion real y del 96,4 % con contexto de referencia. El archivo Q4_K_M obtuvo peores resultados que Q8_0 (mas preguntas respondibles escaladas); el autor recomienda Q8_0 salvo restriccion de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con Q8_0 (3,4 GB de pesos mas overhead de contexto) y unos 2,5-3 GB con Q4_K_M (2,0 GB de pesos mas overhead).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para Q8_0; 4 GB o mas para Q4_K_M. Una RTX 3060, RTX 4060 o superior es suficiente. Para servir varias peticiones concurrentes conviene una RTX 4090, L4 o A10.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp a velocidad reducida.
- Opciones de despliegue: Ollama (recomendado, con el Modelfile incluido), Docker Model Runner, llama.cpp. No se mencionan vLLM ni TGI en la informacion disponible, aunque al tratarse de GGUF el soporte nativo es de llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-OwnHelp-GGUF | 3,2B | 4.096 tokens (configurado) | Soporte al cliente con RAG y escalado | Llama 3.2 Community | GGUF |
| Llama 3.2 3B Instruct (base) | 3,2B | 128K tokens (nativo del modelo base) | Proposito general | Llama 3.2 Community | safetensors, GGUF |
| Ajuste fino anterior (full01 q8) | 3,2B | no disponible | Soporte al cliente | Llama 3.2 Community | GGUF |

Frente al modelo base, el ajuste mejora la fidelidad en la tarea especifica (121 frente a 60 aciertos con recuperacion real) a costa de perder generalidad y de limitar el contexto configurado a 4.096 tokens. No se dispone de datos de otros modelos especializados en soporte al cliente para una comparacion mas amplia.

## Limitaciones y advertencias

- Sobreescala: aproximadamente 1 de cada 8 preguntas respondibles (12 de 90 con recuperacion real) se deriva a un humano en lugar de responderse; cerca de la mitad de esos casos no tenian un pasaje de soporte recuperado.
- Cuando se recupera un pasaje relacionado pero que no responde a la pregunta, el modelo a veces responde a partir de el con alta confianza.
- Las respuestas juzgadas como correctas pueden contener afirmaciones menores sin respaldo, y el juez penaliza las promesas genericas de derivacion.
- Solo soporta ingles y el contexto esta configurado en 4.096 tokens; textos o documentos mas largos requieren troceado previo.
- Evaluado en un unico negocio reservado; los resultados pueden diferir en otros dominios.
- No apto para asesoramiento medico, legal, financiero ni para sistemas criticos de seguridad; los casos escalados deben revisarse por una persona.
- La salida puede contradecirse entre `action` y `confidence`, ya que el modelo escribe la accion antes de la respuesta; en OwnHelp se reconcilian ambos campos con un umbral de 0,9.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); el uso esta sujeto ademas a la Llama 3.2 Acceptable Use Policy.
- Los datos de entrenamiento no se publican, lo que limita la auditoria del ajuste.
- El repositorio tiene muy pocas descargas (349) y un unico like; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CruzJuan04/Llama-3.2-3B-OwnHelp-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo de partida del ajuste: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable Llama 3.2: https://www.llama.com/llama3_2/use-policy/
