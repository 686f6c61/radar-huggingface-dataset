# gsoulja/Llama-3.2-1B-OpenTSLM-wind-joint

## Resumen

Llama-3.2-1B-OpenTSLM-wind-joint es un modelo derivado de Llama-3.2-1B (Meta) afinado por el usuario gsoulja para tareas de series temporales aplicadas a energia eolica, concretamente clasificacion de series temporales y question-answering sobre datos SCADA. Forma parte del ecosistema OpenTSLM, un marco que adapta modelos de lenguaje a la modalidad de series temporales mediante tecnicas de proyeccion de tokens temporales al espacio de embeddings del LLM.

El modelo hereda la arquitectura transformer decoder-only de Llama-3.2-1B, con 1.240 millones de parametros y una ventana de contexto de 131.072 tokens (segun la especificacion del modelo base). El ajuste fino se orienta a un dominio muy concreto: interpretar y responder preguntas sobre senales de turbinas eolicas registradas en sistemas SCADA, lo que lo hace relevante para investigacion aplicada en mantenimiento predictivo y analisis de datos industriales.

Al tratarse de un modelo de nicho con cero descargas y cero likes en el momento de la consulta, y con acceso restringido (gated) en Hugging Face, debe considerarse un artefacto de investigacion experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptacion OpenTSLM para series temporales |
| Parametros totales | 1.240 millones (1B, segun modelo base Llama-3.2-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (modelo base; no se especifica si se mantiene tras el ajuste) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors, PyTorch |
| Tamano del repositorio | 0.0 GB (no se ha subido contenido de pesos en el momento de la consulta) |
| Pipeline | question-answering |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y RoPE. Sobre esa base, el ajuste OpenTSLM introduce un mecanismo para codificar series temporales como tokens adicionales que el LLM puede procesar junto con texto, habilitando tareas de clasificacion y question-answering sobre senales numericas.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset SCADA utilizado, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste (por ejemplo, tipo de encoder temporal, estrategia de congelacion de capas o esquema de proyeccion). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Question-answering sobre series temporales de turbinas eolicas y datos SCADA.
- Clasificacion de series temporales (etiqueta time-series-classification en la model card).
- Procesamiento de lenguaje natural en ingles heredado del modelo base Llama-3.2-1B.
- Generacion de texto y razonamiento basico en ingles.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Mantenimiento predictivo en parques eolicos: el modelo puede recibir ventanas de senales SCADA (temperatura, vibracion, potencia) y responder preguntas sobre anomalias o clasificar el estado operativo de una turbina.
- Analisis de fallos post-mortem: dado un historial de series temporales de un aerogenerador, el modelo puede responder consultas en lenguaje natural sobre el intervalo en que se produjo un evento.
- Clasificacion automatica de regimenes operativos: etiquetar segmentos de datos SCADA en categorias como arranque, parada, operacion nominal o fallo.
- Asistente tecnico para operadores: interfaz conversacional que responde preguntas sobre el estado de una turbina a partir de sus datos historicos.
- Investigacion academica en series temporales: punto de partida para experimentos de adaptacion de LLM a dominios industriales con OpenTSLM.
- Prototipado de pipelines de question-answering sobre datos de sensores: util como componente en pruebas de concepto de analitica industrial asistida por lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB para los pesos, mas overhead de activaciones y contexto (variable segun longitud de secuencia).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,3 GB; en 4 bits: aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para fp16 con contexto moderado; A100 o H100 no son necesarias para un modelo de 1B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 6 GB de VRAM.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, Transformers con PyTorch. Para la parte de series temporales sera necesario el codigo especifico de OpenTSLM, no disponible en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-1B-OpenTSLM-wind-joint | 1,24B | 131.072 (base) | Llama 3.2 | Series temporales eolicas / SCADA |
| meta-llama/Llama-3.2-1B | 1,24B | 131.072 | Llama 3.2 | LLM generalista en ingles |
| Chronos (Amazon) | Variable (hasta 710M) | No aplica | Apache 2.0 | Series temporales (forecasting) |
| TimeGPT / Moirai | No disponible | No disponible | Propietaria / Apache 2.0 | Series temporales (forecasting) |

La comparativa con modelos especializados en series temporales como Chronos o Moirai es cualitativa: aquellos se centran en forecasting, mientras que este ajuste se orienta a question-answering y clasificacion sobre datos SCADA. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo experimental de nicho: cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria.
- Repositorio con tamano de 0.0 GB: los pesos pueden no estar disponibles o el repositorio estar incompleto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso.
- Solo ingles: no se garantiza soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a los LLM de 1B, especialmente en tareas de razonamiento numerico sobre series temporales.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Licencia Llama 3.2 Community License: restricciones para uso comercial (requiere cumplir la politica de uso aceptable de Meta y, en funcion del caso, solicitar licencia comercial).
- No se especifica si el ajuste preserva la ventana de contexto completa de 131.072 tokens.
- La ausencia de benchmarks y de documentacion de entrenamiento impide evaluar su calidad real frente a alternativas.
- Para uso en produccion seria necesario validar el modelo en el dominio concreto y disponer del codigo de inferencia OpenTSLM.

## Enlaces

- Hugging Face: https://huggingface.co/gsoulja/Llama-3.2-1B-OpenTSLM-wind-joint
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
