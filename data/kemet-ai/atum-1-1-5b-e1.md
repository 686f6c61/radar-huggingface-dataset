# kemet-ai/atum-1-1.5b-e1

## Resumen
Atum 1 (Semi AI) es un modelo de lenguaje de 1.500 millones de parametros (1.543.714.304 en los metadatos del Hub) desarrollado por Kemet AI. Se trata de un ajuste fino mediante LoRA del modelo base Qwen 2.5 1.5B Instruct, entrenado sobre 435 ejemplos curados y fusionado en un unico checkpoint publicado en formato safetensors con arquitectura qwen2.

El modelo esta disenado como asistente para la aplicacion Semi AI: respuestas cortas y directas, honestidad explicita sobre aquello que no puede verificar y soporte de ingles y arabe saudita cotidiano. El repositorio incluye dataset.jsonl y train.py para reproducir el entrenamiento, lo que lo convierte en un ejemplo de ajuste fino pequeno y trazable sobre una base conocida.

Su relevancia es limitada en terminos de rendimiento bruto, pero resulta interesante como caso de estudio de personalizacion de bajo coste: 435 ejemplos y LoRA sobre un modelo de 1.5B, con el conjunto de datos y el script de entrenamiento publicados. No hay informacion publicada sobre licencia, idiomas oficiales ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (tag `qwen2` en el Hub) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles y arabe saudita cotidiano (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen2, la misma del modelo base Qwen 2.5 1.5B Instruct. El ajuste se realizo con LoRA sobre 435 ejemplos curados y posteriormente se fusiono en un checkpoint unico, por lo que la inferencia no requiere adaptadores adicionales ni configuracion especial mas alla de cargar los pesos safetensors.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, la duracion del entrenamiento ni si hubo etapas de RLHF o DPO. El repositorio incluye dataset.jsonl y train.py, que permiten reproducir el proceso de ajuste. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto en ingles y arabe saudita cotidiano, con respuestas cortas y directas segun el diseno declarado.
- Comportamiento orientado a la honestidad: el modelo esta entrenado para declarar aquello que no puede verificar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues limitadas a los dos idiomas indicados en la model card; no hay evaluacion publicada.

## Casos de uso
- Asistente conversacional de respuestas breves dentro de la aplicacion Semi AI: el modelo esta ajustado especificamente para este escenario, priorizando respuestas directas y evitando afirmaciones que no puede comprobar.
- Atencion al cliente en arabe saudita coloquial: su entrenamiento en dialecto cotidiano lo hace adecuado para interacciones informales con usuarios de la region, siempre que las respuestas se limiten a informacion verificable.
- Prototipado rapido de asistentes de dominio acotado: el repositorio incluye dataset.jsonl y train.py, de modo que un equipo puede sustituir los 435 ejemplos por su propio conjunto y repetir el ajuste LoRA sobre la misma base.
- Educacion sobre comportamiento de modelos: sirve como ejemplo reproducible de ajuste fino con LoRA, fusion de adaptadores y publicacion de datos de entrenamiento.
- Filtrado o clasificacion ligera de consultas en ingles y arabe: al ser un modelo de 1.5B, puede ejecutarse en hardware modesto para tareas de enrutamiento o respuesta rapida.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en GPU de consumo y en CPU mediante cuantizacion, aunque no se publican recetas oficiales de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,1 GB en precisión completa (fp16/bf16) segun el tamano del repositorio; alrededor de 1,5-2 GB con cuantizacion de 8 bits y en torno a 1 GB con cuantizacion de 4 bits (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo no aprovecha el rendimiento de las GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser pesos safetensors con arquitectura qwen2, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama (previa creacion de Modelfile), aunque no se publican recetas oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atum 1 (Semi AI) | 1,5B | No disponible | No disponible | No disponible | Hugging Face (kemet-ai/atum-1-1.5b-e1) |
| Qwen 2.5 1.5B Instruct (base) | 1,5B | 32.768 tokens (segun documentacion del base) | Benchmarks publicados por Qwen | Apache 2.0 (segun documentacion del base) | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens (segun documentacion del base) | Benchmarks publicados por Google | Gemma Terms of Use | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (segun documentacion del base) | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face |

Nota: los datos de los modelos comparables provienen de la documentacion publica de sus respectivos autores y no de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias
- Entrenado con solo 435 ejemplos: el ajuste es muy pequeno, por lo que el comportamiento especializado puede degradarse fuera de los patrones cubiertos y conservar sesgos del modelo base.
- Riesgo de alucinacion: la model card declara honestidad sobre lo que no puede verificar, pero no hay evaluacion que cuantifique la tasa de alucinacion.
- Cobertura linguistica limitada a ingles y arabe saudita cotidiano; no hay datos sobre otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base (Qwen 2.5 1.5B Instruct) antes de cualquier despliegue en produccion.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- Sin benchmarks publicados: no es posible comparar su rendimiento de forma objetiva con alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se documentan cuantizaciones oficiales ni recetas de despliegue; cualquier conversion a GGUF u otros formatos corre por cuenta del usuario.

## Enlaces
- Hugging Face: https://huggingface.co/kemet-ai/atum-1-1.5b-e1
- Modelo base referenciado en la model card: Qwen 2.5 1.5B Instruct (no se proporciona URL directa en la informacion disponible)
- Repositorio de entrenamiento: dataset.jsonl y train.py incluidos en el propio repositorio de Hugging Face
