# mradermacher/Qwen3.5-4B-Persona-Mystic-GGUF

## Resumen

Qwen3.5-4B-Persona-Mystic-GGUF es una distribucion de cuantizaciones GGUF del modelo drjoshcsimmons/Qwen3.5-4B-Persona-Mystic, un ajuste fino de la familia Qwen3.5 orientado a la investigacion en interpretabilidad mecanistica y control de personalidad mediante "neuronas de persona" (persona-neurons) y tecnicas de steering. El modelo original parte de una base Qwen3.5 de aproximadamente 4.200 millones de parametros (4.205.751.296 segun los pesos en safetensors) y este repositorio lo empaqueta en una docena de cuantizaciones para su uso con llama.cpp y herramientas compatibles.

El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, que ofrece tanto cuantizaciones estaticas (este repositorio) como versiones con imatrix en un repositorio paralelo. La relevancia actual del modelo reside en su enfoque: en lugar de optimizar para benchmarks generales, se centra en exponer y manipular representaciones internas asociadas a una personalidad concreta ("Mystic"), lo que lo convierte en una pieza util para experimentos de steering, analisis de activaciones y estudio de sesgos inducidos por ajuste fino.

La informacion publica disponible es escasa: la model card del repositorio GGUF se limita a listar las cuantizaciones y a remitir al modelo base, y no incluye datos sobre arquitectura interna, contexto, licencia o idiomas. Esta ficha refleja esa limitacion y marca explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, transformer; detalles internos no publicados) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5 de ~4,2 mil millones de parametros, etiquetado por el autor con los terminos "persona-neurons", "mechanistic-interpretability" y "steering". Estos tags sugieren que el entrenamiento no se limita a un SFT convencional, sino que incorpora tecnicas de identificacion y manipulacion de direcciones o neuronas asociadas a una personalidad concreta (denominada "Mystic"). No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las innovaciones tecnicas aplicadas durante el ajuste.

Este repositorio concreto no contiene el entrenamiento original, sino la conversion a GGUF y la cuantizacion del modelo base. Las cuantizaciones estaticas se generan sin imatrix (las versiones ponderadas/imatrix estan en un repositorio separado del mismo autor), y los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, una conversion directa desde pesos Hugging Face.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el idioma declarado (`en`).
- Control de personalidad mediante steering: el modelo esta disenado para experimentar con representaciones internas de persona, lo que permite estudiar como se comporta bajo intervenciones en activaciones.
- Investigacion en interpretabilidad mecanistica: util para localizar neuronas o direcciones asociadas a rasgos de personalidad y analizar su efecto en la generacion.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face (sujeto a las limitaciones del formato GGUF).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: cargar el modelo en llama.cpp o transformers y aplicar tecnicas de steering sobre las capas identificadas para medir el desplazamiento de la personalidad "Mystic" frente a la base. Es adecuado porque el ajuste esta disenado precisamente para exponer esas representaciones.
- Experimentos de control de estilo conversacional: usar el modelo como banco de pruebas para comparar respuestas con y sin intervencion de steering, evaluando coherencia y fidelidad al personaje en conversaciones multi-turno.
- Docencia y divulgacion sobre alineamiento: desplegar una instancia local con la cuantizacion Q4_K_M (2,8 GB) para demostrar en directo como un ajuste fino puede inducir un sesgo de personalidad y como detectarlo.
- Evaluacion de tecnicas de cuantizacion: comparar la calidad de las distintas variantes GGUF (Q2_K a Q8_0) sobre un mismo prompt y medir la degradacion introducida por cuantizaciones agresivas en un modelo pequeno de 4,2 B.
- Prototipado de asistentes con personalidad fija: en entornos controlados y no criticos, usar el modelo como base para un chatbot tematico, aprovechando su tamano reducido para ejecucion en CPU o GPU de gama media.
- Analisis de sesgos inducidos por fine-tuning: estudiar como un ajuste de personalidad afecta a la distribucion de respuestas en temas sensibles, comparando con la base Qwen3.5 sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,7-2,8 GB (Q4_K_S, IQ4_XS, Q4_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), segun los tamanos de fichero publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM puede ejecutar las cuantizaciones Q4 y Q5 con holgura; una RTX 3060/4060 o superior es suficiente. Para f16 se recomienda una GPU con 10-12 GB o mas (RTX 3080/4070 Ti, A4000). En A100/H100 el modelo es sobredimensionado para su tamano y no aporta ventajas de rendimiento.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas usando Q4_K_M; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, y servidores compatibles con la API de OpenAI. Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Persona-Mystic (este) | ~4,2 B | no disponible | no disponible | GGUF, safetensors | Ajuste de personalidad para interpretabilidad |
| Qwen3.5-4B (base) | ~4,2 B | no disponible | no disponible | safetensors | Modelo base sin ajuste de persona |
| Otros GGUF de ~4 B de la familia Qwen | ~4 B | no disponible | no disponible | GGUF | Alternativas generalistas sin steering de persona |

La comparativa con modelos de la misma categoria (ajustes de personalidad para interpretabilidad) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base y del ajuste en sus repositorios originales.
- El modelo esta ajustado para una personalidad concreta ("Mystic"); sus respuestas pueden desviarse del comportamiento esperado de un asistente neutral y no es adecuado para produccion sin una evaluacion exhaustiva.
- Riesgo de alucinacion inherente a los modelos de ~4 B, agravado por el ajuste de persona, que puede priorizar la coherencia estilistica sobre la factualidad.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- La longitud de contexto no esta publicada; no se debe asumir la ventana de la familia Qwen3.5 sin verificacion.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad; para experimentos de interpretabilidad se recomienda Q6_K o superior, o directamente el modelo en safetensors.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos de contenido.
- El repositorio tiene 0 likes y fue creado en noviembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-Persona-Mystic-GGUF
- Modelo base: https://huggingface.co/drjoshcsimmons/Qwen3.5-4B-Persona-Mystic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-Persona-Mystic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-4B-Persona-Mystic-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
