# bartowski/fabriciocarraro_LFM3-1.7B-BR-GGUF

## Resumen

LFM3-1.7B-BR es un modelo de lenguaje conversacional de aproximadamente 1.730 millones de parametros, desarrollado por fabriciocarraro como un ajuste fino (post-entrenamiento) del modelo base LFM3-1.7B de Liquid AI. Esta orientado especificamente al portugues de Brasil y al ingles, y ha sido entrenado para tareas de agente: llamada a herramientas (tool calling), resolucion de tareas sobre contexto proporcionado e instrucciones, con modos de razonamiento (thinking) y no-thinking. La version aqui descrita es la cuantizacion GGUF realizada por bartowski mediante llama.cpp (release b12843) con soporte imatrix.

El modelo se enmarca en la familia LFM3 (Liquid Foundation Models, tercera generacion) de Liquid AI, disenada para despliegue en el borde (edge), es decir, en dispositivos con recursos limitados. Con 1,7B parametros, el objetivo es ofrecer capacidades de razonamiento y tool calling en entornos donde no es viable un modelo de mayor tamano, como moviles, portatiles o servicios con presupuesto de memoria reducido.

La relevancia actual radica en dos factores: por un lado, la especializacion en portugues de Brasil, un idioma con menos cobertura en modelos abiertos de alta calidad; por otro, la disponibilidad de cuantizaciones GGUF que reducen el peso a entre 0,93 GB y 3,47 GB, permitiendo su ejecucion en hardware consumer y su integracion en pipelines basados en llama.cpp u Ollama. El repo tiene 7090 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S, IQ4_XS, IQ3_M (y otras IQ3 en el repo) |
| Idiomas soportados | pt (portugues de Brasil), en |
| Licencia | lfm1.0 (licencia propia de Liquid AI, catalogada como "other") |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en safetensors |
| Tamano del repo | 26,6 GB |
| Soporte de decodificacion especulativa | no |
| imatrix | si |

## Arquitectura y entrenamiento

La model card disponible no detalla la arquitectura interna mas alla de identificarla como LFM3 (familia de Liquid AI) y confirmar que se trata de un transformer optimizado para edge. El modelo base LFM3-1.7B ha sido post-entrenado por fabriciocarraro para tres objetivos concretos: agentes que invocan herramientas, resolucion de tareas sobre contexto proporcionado y seguimiento de instrucciones. Incorpora dos modos de operacion, thinking y no-thinking, controlados mediante etiquetas think en el prompt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. Tampoco se documentan innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa; de hecho, la model card indica explicitamente que no hay decodificacion especulativa. La cuantizacion se realizo con llama.cpp b12843 e imatrix, lo que sugiere un calibrado de pesos por capa para preservar calidad en las cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento en modo thinking (etiquetas think) y respuestas directas en modo no-thinking.
- Tool calling / function calling: el formato de prompt incluye un bloque `<tools>` con definiciones JSON de funciones, lo que permite al modelo invocar herramientas externas.
- Ejecucion de tareas de agente multi-paso sobre contexto proporcionado.
- Seguimiento de instrucciones (instruction following) como objetivo explicito del post-entrenamiento.
- Capacidades multilingues limitadas a pt y en segun la model card.
- No se documentan capacidades de vision, audio ni otras modalidades; la entrada es solo texto.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno en pt-BR con un formato de chat definido, adecuado para bots de soporte en mercados brasileños donde los modelos abiertos suelen tener menor calidad en ese idioma.
- Agentes con tool calling en produccion: gracias al soporte de function calling mediante el bloque `<tools>`, puede integrarse en asistentes que consultan APIs (por ejemplo, precios de acciones, clima o estado de pedidos) y devuelven respuestas al usuario.
- Automatizacion de tareas sobre documentos: el post-entrenamiento incluye tareas sobre contexto proporcionado, por lo que es util para extraer respuestas o resumir informacion a partir de textos largos introducidos en el prompt.
- Despliegue en dispositivos edge: con cuantizaciones de 1,00-1,12 GB (IQ4_XS, Q4_K_M), puede ejecutarse en portatiles, mini-PC o incluso moviles mediante llama.cpp, sirviendo como asistente local sin conexion.
- Clasificacion y enrutado de consultas: su tamano reducido y su capacidad de seguir instrucciones permiten usarlo como modelo de primera capa para clasificar intenciones o decidir si se deriva a un modelo mayor.
- Prototipado rapido de agentes en investigacion: al ser un modelo pequeno con modos thinking y no-thinking, es adecuado para experimentar con tecnicas de razonamiento y tool calling sin requerir GPUs de datacenter.
- Generacion de respuestas en ingles para mercados secundarios: aunque el foco es pt-BR, la model card declara soporte de ingles, lo que permite reutilizar el mismo checkpoint en aplicaciones bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con cuantizaciones Q4 (Q4_K_M: 1,12 GB; IQ4_XS: 1,00 GB); aproximadamente 1,5-1,9 GB con Q6_K y Q8_0; aproximadamente 3,5 GB con bf16. Hay que sumar la memoria para el contexto KV.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad y throughput. En entornos de servidor, A100 o H100 no son necesarias por el tamano del modelo, aunque pueden usarse para servir muchas instancias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints (la model card indica "endpoints_compatible"). vLLM y TGI no se mencionan como soportados para este formato GGUF en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo no usa decodificacion especulativa, lo que limita las optimizaciones de velocidad documentadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la informacion proporcionada. Como alternativas de la misma categoria (modelos pequenos orientados a edge y tool calling) podrian citarse Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct o SmolLM2-1.7B-Instruct, pero no se han proporcionado sus cifras en esta ficha, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-BR (este) | 1,73B | no disponible | lfm1.0 | pt, en | Post-entrenado para tool calling y agentes en pt-BR |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Apache 2.0 | multilingue | Alternativa generica |
| Llama-3.2-1B-Instruct | 1,2B | no disponible en esta ficha | Llama 3.2 | multilingue | Alternativa generica |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible en esta ficha | Apache 2.0 | multilingue | Alternativa generica |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste sobre un modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: inherente a modelos de 1,7B parametros; la ventana de contexto no esta documentada, lo que dificulta estimar el riesgo en tareas de contexto largo.
- Limitaciones de idioma: solo se declaran pt y en; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia lfm1.0 es una licencia propia de Liquid AI catalogada como "other"; es necesario revisar el archivo LICENSE del repo antes de uso comercial.
- El modelo base es un ajuste fino de terceros (fabriciocarraro) sobre LFM3-1.7B; la calidad final depende tanto del base como del post-entrenamiento.
- No hay decodificacion especulativa, lo que puede limitar el throughput en comparacion con modelos que la soportan.
- El formato de prompt es especifico (etiquetas im_start, im_end y think); usarlo fuera de ese formato puede degradar la calidad de las respuestas.
- No se documentan capacidades multimodales ni de audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/fabriciocarraro_LFM3-1.7B-BR-GGUF
- Modelo base (ajuste fino): https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada para la cuantizacion: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Cuantizacion recomendada (Q4_K_M): https://huggingface.co/bartowski/fabriciocarraro_LFM3-1.7B-BR-GGUF/blob/main/fabriciocarraro_LFM3-1.7B-BR-Q4_K_M.gguf
