# AiRukua/150M-Kilat-SMALL-10B

## Resumen

Kilat SMALL 150M es un modelo de lenguaje base preentrenado desde cero por AiRukua sobre la arquitectura propietaria Kilat v2.0 Macro-Synergy. Combina tres innovaciones tecnicas: atencion lineal recurrente con decaimiento exponencial global (sub-cuadratica), atencion latente multi-cabeza (MLA) inspirada en DeepSeek-V2 y un mezcla de expertos de grano fino (DeepSeekMoE) con 8 expertos enrutados y 1 experto compartido. El resultado es un modelo compacto de 170,7 millones de parametros totales que activa aproximadamente 66,5 millones por token, lo que reduce el coste computacional de inferencia de forma notable.

El modelo se entrena sobre 10 mil millones de tokens del corpus educativo FineWeb-Edu, lo que lo posiciona como una base solida para tareas de continuacion de texto y como punto de partida para ajuste supervisado (SFT), optimizacion de preferencias (DPO) o adaptacion de dominio. No es un asistente conversacional ni un modelo instruido: no incorpora plantillas de chat ni etiquetas de rol, y esta disenado exclusivamente para completar texto de forma continua.

Su relevancia actual radica en la combinacion de un diseno de atencion sub-cuadratica con MLA y MoE en un modelo de menos de 200 millones de parametros, lo que permite explorar tecnicas propias de modelos frontier (DeepSeek-V2, DeepSeekMoE) en un rango de hardware muy asequible. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de investigacion y produccion ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy: transformer hibrido con atencion lineal recurrente (global exponential decay), MLA y DeepSeekMoE |
| Parametros totales | 170.765.124 |
| Parametros activos | Aproximadamente 66,5M por token (segun model card; el dato de safetensors refleja 170,7M totales) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente compatibles con cuantizacion estandar via transformers/llama.cpp, pero no confirmado) |
| Idiomas soportados | Ingles (segun model card y dataset FineWeb-Edu) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

Kilat v2.0 Macro-Synergy es un transformer hibrido que sustituye la atencion cuadratica clasica por un mecanismo de atencion lineal recurrente con decaimiento exponencial global, lo que permite procesar secuencias en tiempo lineal y mantener un estado recurrente de tamano constante. Sobre esa base se anade atencion latente multi-cabeza (MLA), que comprime las representaciones de clave y valor en un espacio latente de menor dimension, reduciendo el coste de memoria del cache KV. La capa de mezcla de expertos sigue el diseno DeepSeekMoE: 8 expertos enrutados con activacion top-2 y un experto compartido dedicado, lo que da un total de 170,7M de parametros pero solo unos 66,5M activos por token.

El preentrenamiento se realizo desde cero sobre 10 mil millones de tokens del dataset FineWeb-Edu, un corpus de texto web filtrado por calidad educativa. La model card no especifica si hubo fases de RLHF, DPO ni ajuste instruccional; de hecho, el autor indica explicitamente que el checkpoint es un modelo base sin instruir. Tampoco se detalla la composicion exacta del dataset mas alla de su origen, ni el numero de tokens de contexto usados durante el entrenamiento. La innovacion tecnica principal es la combinacion de atencion sub-cuadratica con MLA y MoE en un modelo de escala muy reducida, lo que facilita la experimentacion con estas tecnicas en hardware de consumo.

## Capacidades

- Generacion de texto por continuacion: el modelo completa prompts de forma coherente en dominios educativos y cientificos (biologia, fisica, genetica, informatica), como muestran los ejemplos de la model card.
- Razonamiento basico y conocimiento factual: al estar entrenado sobre FineWeb-Edu, retiene conocimiento enciclopedico y explicaciones de nivel educativo medio.
- Capacidades multilingues: limitadas al ingles segun la model card; no se declaran otros idiomas.
- Tool calling / function calling: no soportado de forma nativa (modelo base sin instruir).
- Agentes y razonamiento multi-paso: no soportado de forma nativa; requeriria ajuste supervisado previo.
- Modo thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Capacidad de servir como base para SFT, DPO y adaptacion de dominio: si, es su proposito declarado.

## Casos de uso

- Generacion de texto educativo asistida: el modelo puede completar explicaciones sobre conceptos cientificos (fotosintesis, ADN, mecanica newtoniana) gracias a su entrenamiento sobre FineWeb-Edu, lo que lo hace util como generador de borradores en plataformas de contenido didactico.
- Punto de partida para ajuste supervisado: equipos que quieran construir un asistente especializado en un dominio concreto pueden partir de este checkpoint y aplicar SFT con un dataset propio, aprovechando su licencia Apache 2.0 y su bajo coste de inferencia (66,5M parametros activos).
- Experimentacion academica con arquitecturas hibridas: investigadores pueden reproducir y modificar el diseno Kilat v2.0 (atencion lineal, MLA, MoE) en una sola GPU de consumo, algo inviable con modelos frontier.
- Prototipado rapido de completado de texto en IDE o editores: integrado como modelo de autocompletado en entornos de desarrollo o documentacion tecnica, con latencia baja gracias a la atencion lineal y al reducido numero de parametros activos.
- Generacion de datasets sinteticos de bajo coste: el modelo puede producir texto de relleno o ejemplos de continuacion para aumentar corpus de entrenamiento en dominios educativos, siempre con revision humana posterior.
- Despliegue en entornos con recursos limitados: su tamano (1,3 GB en safetensors) permite ejecutarlo en CPU o en GPUs de gama baja para tareas de generacion por lotes, como resumenes extractivos o expansion de titulares.
- Base para investigacion en eficiencia de atencion: util para comparar empíricamente el rendimiento de atencion lineal recurrente frente a atencion cuadratica en tareas de lenguaje con presupuestos computacionales reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 170,7M de parametros, en bfloat16 ocupa aproximadamente 0,35 GB de pesos; en fp32, unos 0,7 GB. El cache KV es reducido gracias a MLA y a la atencion lineal, por lo que la VRAM total con contexto moderado se mantiene por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas, aunque las GPU de gama alta estaran infrautilizadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (con `trust_remote_code=True`, requerido por el codigo personalizado del modelo), y previsiblemente vLLM o TGI si el codigo custom se adapta; llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano y la atencion lineal, se espera una latencia muy baja (decenas de milisegundos por token en GPU moderna) y throughput alto en generacion por lotes, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilat SMALL 150M | 170,7M | ~66,5M | No disponible | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | No aplica (denso) | 2.048 tokens (segun model card publica) | Apache 2.0 | Hugging Face |
| Pythia-160M | 160M | No aplica (denso) | 2.048 tokens | Apache 2.0 | Hugging Face |
| MobileLLM-125M | 125M | No aplica (denso) | 2.048 tokens (segun publicacion) | Licencia de investigacion | Hugging Face / Meta |

La comparativa se limita a modelos densos de escala similar porque no se dispone de datos de benchmarks del modelo Kilat que permitan una comparacion cuantitativa de rendimiento. La principal diferencia arquitectonica es el uso de MoE con MLA y atencion lineal, frente a transformers densos convencionales en los modelos alternativos.

## Limitaciones y advertencias

- Es un modelo base sin instruir: no sigue instrucciones ni mantiene formato conversacional; usarlo como chatbot produce resultados pobres.
- Riesgo alto de repeticion y bucles n-gram si no se aplican penalizaciones de repeticion y truncamiento por top-k/top-p; la model card recomienda temperature 0,70-0,75, top_p 0,90-0,92, top_k 50, repetition_penalty 1,15-1,20 y no_repeat_ngram_size 3.
- Alucinacion probable: con solo 10B tokens de entrenamiento y 170M de parametros, el conocimiento factual es limitado y puede inventar datos en dominios especializados.
- Cobertura idiomatica restringida al ingles; no se declaran capacidades en castellano ni en otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana maxima efectiva y el comportamiento mas alla de ella.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo personalizado del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base conviene validar el comportamiento en el dominio concreto antes de desplegarlo.
- Sin datos publicados de benchmarks ni de evaluacion de sesgos; no se puede garantizar un comportamiento alineado ni libre de sesgos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/150M-Kilat-SMALL-10B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DeepSeek-V2 (referencia de MLA): no disponible en la informacion proporcionada
- DeepSeekMoE (referencia de MoE de grano fino): no disponible en la informacion proporcionada
- Paper o blog de la arquitectura Kilat: no disponible en la informacion proporcionada
