# jeekoo1/qwen2.5-1.5b-text2json-lora

## Resumen

El modelo `jeekoo1/qwen2.5-1.5b-text2json-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario jeekoo1. Su proposito es transformar una oracion en un objeto JSON con entidades nombradas extraidas, siempre con las mismas ocho claves fijas (art, building, event, location, organization, other, person, product). Resuelve el problema de la extraccion de informacion estructurada fiable: el modelo base, con prompting directo, solo produce JSON valido en el 49,5% de los casos, mientras que el adaptador lo eleva al 99,9%.

Se trata de un adaptador de bajo rango (r=16) sobre un transformer decoder de 1.500 millones de parametros, con una ventana de contexto heredada del modelo base (32.768 tokens en Qwen2.5). El adaptador ocupa unos 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque demuestra como un ajuste fino barato (1,5 horas en una sola GPU T4 de Kaggle) convierte un modelo pequeno en una herramienta de extraccion de entidades con formato estricto, superando ampliamente al modelo base sin ajustar en tareas de salida estructurada.

El adaptador esta pensado exclusivamente para ingles y para texto de tipo Wikipedia, dado que se entreno sobre el corpus Few-NERD. Existe una variante con refuerzo GRPO adicional que mejora ligeramente los resultados (F1 de entidades 0,668 y exact match del 40,4%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5) con adaptador LoRA sobre todas las proyecciones de atencion y MLP |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un subconjunto de bajo rango (r=16, alpha=32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la ficha; heredada del modelo base (32.768 tokens segun especificaciones de Qwen2.5-1.5B) |
| Tipos de cuantizacion | Entrenado con QLoRA en 4-bit NF4; el adaptador se puede cargar sobre el base en precision completa o cuantizado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder causal con atencion por rotacion posicional (RoPE) y GQA. El ajuste se realizo con QLoRA: el modelo base se cuantizo a 4 bits NF4 y se insertaron adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 en todas las proyecciones de atencion y MLP. La perdida se calculo unicamente sobre la respuesta JSON, no sobre el prompt, lo que concentra el aprendizaje en el formato de salida.

Los datos de entrenamiento consistieron en 3.000 oraciones del split supervisado de Few-NERD (DFKI-SLT/few-nerd) con ocho tipos de entidad gruesos, convertidas a objetivos JSON. El entrenamiento se ejecuto durante 2 epocas con tasa de aprendizaje 2e-4, tamano de lote efectivo 16, y duro aproximadamente 1,5 horas en una unica GPU T4 de Kaggle. No se menciona uso de RLHF ni DPO en esta variante (la version GRPO si anade refuerzo). La innovacion principal es el formato de salida estrictamente fijo con ocho claves, que garantiza consistencia estructural.

## Capacidades

- Extraccion de entidades nombradas (NER) en ocho categorias fijas: art, building, event, location, organization, other, person, product.
- Generacion de JSON valido con esquema fijo (99,9% de JSON valido y esquema correcto en el conjunto de evaluacion).
- Extraccion de entidades en ingles a partir de oraciones de tipo enciclopedico.
- Salida determinista con decodificacion greedy (do_sample=False) segun el ejemplo de uso.
- No soporta tool calling ni function calling de forma nativa en el adaptador.
- No se documentan capacidades de agente ni razonamiento multi-paso especificas del adaptador.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Extraccion de entidades en pipelines de enriquecimiento de datos: procesar articulos o parrafos enciclopedicos para poblar bases de datos con personas, organizaciones y lugares, aprovechando el 99,9% de JSON valido que evita fallos de parseo en produccion.
- Preprocesamiento para motores de busqueda y sistemas de recuperacion: convertir texto libre en campos estructurados (persona, organizacion, localizacion) para indexacion y filtrado, gracias a la consistencia del esquema de ocho claves.
- Anonimizacion y deteccion de informacion sensible: identificar personas y organizaciones en textos antes de su publicacion o comparticion, usando la salida JSON como paso previo a la redaccion.
- Construccion de grafos de conocimiento: extraer entidades tipadas de forma masiva para alimentar relaciones y nodos en un grafo, con la ventaja de que el formato fijo simplifica la carga automatizada.
- Etiquetado asistido para anotacion humana: generar propuestas de entidades que un anotador revisa, reduciendo el coste de crear corpus NER, dado el F1 de 0,66 en el conjunto de prueba.
- Prototipado rapido en entornos con recursos limitados: al requerir solo una GPU consumer para inferencia y un adaptador de 0,1 GB, permite desplegar un extractor especializado en portatiles o instancias pequenas.
- Evaluacion comparativa de metodos de ajuste: servir como referencia reproducible (SFT con QLoRA frente a prompting) en experimentos de extraccion estructurada.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 oraciones reservadas del split de test de Few-NERD:

| Modelo | JSON valido | Esquema correcto | F1 de entidades | Exact match |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct, solo prompt | 49,5% | 47,3% | 0,19 | 5,9% |
| Este adaptador (SFT con QLoRA) | 99,9% | 99,9% | 0,66 | 39,2% |

F1 por tipo de entidad: person 0,85; location 0,73; art 0,63; organization 0,59; building 0,57; other 0,52; event 0,46; product 0,31.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con el modelo base en 4 bits y el adaptador cargado; en FP16 el base de 1,5B requiere unos 3 GB solo para pesos, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090); en servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: transformers con PEFT (metodo documentado), vLLM, TGI o llama.cpp tras fusionar el adaptador con el base y exportar a GGUF.
- Latencia y throughput: no disponibles; el entrenamiento se completo en 1,5 horas en una T4, lo que sugiere inferencia muy rapida para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 entidades (Few-NERD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (QLoRA sobre Qwen2.5-1.5B) | 1,5B + LoRA | heredado del base | 0,66 | Apache 2.0 | Hugging Face |
| qwen2.5-1.5b-text2json-grpo-lora (misma familia) | 1,5B + LoRA | heredado del base | 0,668 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct sin ajustar | 1,5B | 32.768 | 0,19 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores NER comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con oraciones de Wikipedia; se espera menor calidad en textos muy distintos como tuits, notas medicas o lenguaje coloquial.
- Sigue las convenciones de etiquetado de Few-NERD, por ejemplo las nacionalidades como "American" se clasifican como location, lo que puede no coincidir con la expectativa del usuario.
- Los tipos product y event son los mas debiles (F1 de 0,31 y 0,46 respectivamente), con riesgo de omisiones o errores en esas categorias.
- Solo soporta ingles; no se ha entrenado para otros idiomas.
- Requiere que la instruccion del sistema coincida exactamente con la usada en entrenamiento, ya que el modelo fue ajustado con ese prompt concreto.
- Riesgo de alucinacion en entidades no presentes o de variacion en la forma exacta de los nombres; se recomienda validar la salida contra el texto original en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen2.5-1.5B-Instruct y de los datos Few-NERD para el caso de uso concreto.
- El adaptador no incluye el modelo base; es necesario descargar Qwen/Qwen2.5-1.5B-Instruct por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeekoo1/qwen2.5-1.5b-text2json-lora
- Variante con GRPO: https://huggingface.co/jeekoo1/qwen2.5-1.5b-text2json-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo, detalles de entrenamiento y write-up: https://github.com/abdelatifel/llm-text-to-json
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
