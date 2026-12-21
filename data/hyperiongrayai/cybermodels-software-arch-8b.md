# HyperionGrayAI/cybermodels-software-arch-8b

## Resumen

HyperionGrayAI/cybermodels-software-arch-8b (v0.3) es un adaptador LoRA de especializacion en ingenieria de software y arquitectura de sistemas, construido sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla Hyperion Gray dentro de su familia Cybermodels, orientada a conocimiento tecnico y seguridad defensiva, y se publica bajo licencia Apache 2.0 con artefactos en formato PEFT (safetensors) y GGUF v3 para llama.cpp.

El adaptador se entrena con una tecnica denominada por el autor GPUless native averaged MeZO + pTPU VNNI, con adaptacion dispersa de rango 4 sobre la capa `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El dataset procede de preguntas y respuestas de Software Engineering StackExchange con mas votos, cubriendo arquitectura limpia, diseno de API, concurrencia, testing y mantenibilidad.

Su relevancia practica no esta en mejorar el rendimiento bruto del modelo base, sino en ofrecer un especialista ligero y desplegable en entornos sin GPU (etiqueta `gpuless`), con un indice de referencia offline SQLite FTS5 incluido para recuperacion aumentada. Los resultados publicados muestran mejoras marginales sobre el base en evaluacion cerrada y con retrieval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptacion dispersa de rango 4 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el tamano del repo es 0.0 GB y el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y GGUF v3 LoRA; no se detallan cuantizaciones del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, `adapter.gguf` (GGUF v3 LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo montado sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. La adaptacion se aplica de forma dispersa con rango 4 sobre la capa de salida `lm_head`, lo que reduce drasticamente el numero de parametros entrenables frente a un ajuste completo. El entrenamiento emplea una combinacion de MeZO (optimizacion zeroth-order sin gradientes) con promediado nativo y pTPU VNNI, una tecnica orientada a ejecutar el ajuste sin GPU dedicada (GPUless).

Los datos de entrenamiento provienen de preguntas y respuestas de Software Engineering StackExchange con mayor numero de votos, centradas en arquitectura limpia, diseno de API, concurrencia, testing y mantenibilidad. El autor declara evaluacion con cero fuga de pasajes entre train y held-out, y publica `eval/scores.json` y `release.json` con la procedencia. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; no hay informacion disponible al respecto.

## Capacidades

- Generacion de texto en ingles con enfasis en conocimiento de ingenieria de software y arquitectura de sistemas.
- Respuesta a preguntas tecnicas sobre arquitectura limpia, diseno de API, concurrencia, testing y mantenibilidad.
- Recuperacion aumentada mediante el indice offline SQLite FTS5 incluido (`references.sqlite`), que mejora notablemente la precision top-1 en la evaluacion con RAG.
- Integracion como adaptador PEFT sobre Qwen3-8B o como LoRA GGUF v3 en llama.cpp.
- Capacidades heredadas del base Qwen3-8B (razonamiento, codigo, matematicas, tool calling, etiquetas think) no estan documentadas especificamente para este adaptador; no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de arquitectura de software en equipos de desarrollo: el adaptador responde consultas sobre diseno de APIs, separacion de capas y patrones de mantenibilidad usando el conocimiento de StackExchange, y puede combinarse con el indice FTS5 para citar respuestas de referencia.
- Revision de decisiones tecnicas (ADR): integrado en un flujo de documentacion, el modelo ayuda a redactar y contrastar decisiones de arquitectura con base en preguntas y respuestas historicas de la comunidad.
- Soporte interno de desarrollo en entornos sin GPU: gracias a la naturaleza LoRA y a la etiqueta `gpuless`, puede desplegarse en servidores de CPU con llama.cpp para consultas de conocimiento tecnico interno.
- Sistema de preguntas y respuestas con RAG sobre documentacion propia: el adaptador se combina con un indice FTS5 o un motor de recuperacion para responder con pasajes citados, aprovechando la mejora de 95,06% a 95,28% en top-1 con retrieval.
- Formacion y onboarding de desarrolladores: el modelo puede generar explicaciones sobre concurrencia, testing y mantenibilidad a partir de las Q&A de referencia, como apoyo en material formativo interno.
- Clasificacion y enrutamiento de consultas tecnicas en un helpdesk de ingenieria: el adaptador puede etiquetar o resumir incidencias de arquitectura antes de escalarlas a un especialista humano.
- Evaluacion comparativa de respuestas tecnicas: el adaptador sirve como baseline especializado para medir la calidad de respuestas sobre arquitectura frente al base Qwen3-8B.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1828 | 42,01% | 42,12% | 3,236 | 3,229 |
| Con retrieval FTS5 (`test-rag`) | 2267 | 95,06% | 95,28% | 0,457 | 0,446 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las mejoras del adaptador sobre el base son marginales en ambas condiciones; el salto principal en precision proviene del uso de retrieval FTS5, no del ajuste LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre Qwen3-8B, los requisitos vendran determinados por el modelo base y la cuantizacion elegida, no por el adaptador.
- GPU recomendadas: no disponible. El autor enfatiza el entrenamiento GPUless y el despliegue con llama.cpp, lo que sugiere ejecucion en CPU como escenario principal.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion del base Qwen3-8B.
- Opciones de despliegue: PEFT con la libreria `peft` sobre Qwen3-8B, y llama.cpp mediante el adaptador `adapter.gguf` (GGUF v3 LoRA).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-software-arch-8b | Adaptador LoRA sobre Qwen3-8B (8B base) | No disponible | Top-1 42,12% cerrado / 95,28% con RAG (eval propia) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion | Top-1 42,01% cerrado / 95,06% con RAG (eval del autor) | Apache 2.0 | Hugging Face |
| Otros especialistas LoRA sobre Qwen3-8B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la unica comparacion directa documentada es frente al modelo base Qwen/Qwen3-8B.

## Limitaciones y advertencias

- Mejora marginal sobre el base: en evaluacion cerrada la ganancia es de 0,11 puntos porcentuales en top-1 y 0,007 en NLL; en RAG, 0,22 puntos y 0,011 en NLL. No debe esperarse un salto cualitativo de rendimiento.
- El conocimiento especializado esta limitado al dominio de Software Engineering StackExchange; fuera de ese ambito el adaptador no aporta ventajas sobre el base.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion heredado del modelo base Qwen3-8B; el adaptador no incorpora mecanismos de verificacion propios.
- El recuento de parametros no esta verificado y el tamano del repo es 0.0 GB; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de esos metadatos.
- El modelo se presenta como estrictamente defensivo y de ingenieria de sistemas; no hay garantia de que el ajuste elimine usos ofensivos del base.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la licencia del modelo base Qwen/Qwen3-8B y la atribucion correspondiente.
- El adaptador se publica como PEFT; su uso requiere cargar el base Qwen3-8B, no es un modelo autonomo.
- No hay informacion sobre el numero de tokens de entrenamiento ni sobre etapas de alineacion (RLHF/DPO), lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-software-arch-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
