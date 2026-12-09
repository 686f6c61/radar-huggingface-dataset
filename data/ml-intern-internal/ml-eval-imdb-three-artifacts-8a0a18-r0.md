# ml-intern-internal/ml-eval-imdb-three-artifacts-8a0a18-r0

## Resumen

El modelo `ml-intern-internal/ml-eval-imdb-three-artifacts-8a0a18-r0` es un clasificador binario de sentimiento obtenido mediante ajuste fino completo de DistilBERT (`distilbert/distilbert-base-uncased`) sobre el split de entrenamiento completo (25 000 resenas) del dataset `stanfordnlp/imdb`. Lo publica la organizacion `ml-intern-internal`, que lo emplea como artefacto de evaluacion interno dentro de la plataforma ML Intern de Hugging Face. Su funcion es asignar a un texto en ingles una probabilidad para las etiquetas `NEGATIVE` y `POSITIVE`.

Se trata de un modelo encoder-only de tipo transformer, derivado de BERT mediante destilacion (DistilBERT), con aproximadamente 66 millones de parametros y una ventana de contexto fija de 512 tokens wordpiece. No es un modelo generativo ni soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador discriminativo de una sola pasada.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de clasificacion de sentimiento estandar (receta de la documentacion de Transformers, 2 epocas, lr 2e-5, fp16) y como banco de pruebas para evaluar modelos y destilarlos a estudiantes mas pequenos dentro de ML Intern. No aporta innovaciones arquitectonicas ni de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT-base) |
| Parametros totales | ~66 millones (DistilBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens wordpiece (truncacion) |
| Tipos de cuantizacion | no disponible (no se documentan pesos cuantizados; al ser un modelo pequeno, la cuantizacion es opcional) |
| Idiomas soportados | ingles (entrenado sobre resenas de cine en ingles; el resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de Transformers; no se documentan otros) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder-only de 6 capas obtenido por destilacion de BERT-base (12 capas), con aproximadamente la mitad de parametros y una retencion declarada de entorno al 97 % del rendimiento de BERT en tareas de comprension del lenguaje. Sobre esta base se anade una cabeza de clasificacion de secuencia con dos etiquetas (`NEGATIVE`, `POSITIVE`).

El ajuste fino se realizo con el `Trainer` de Hugging Face siguiendo la guia oficial de clasificacion de secuencias: 2 epocas, learning rate 2e-5, batch de 16 (32 en evaluacion), weight decay 0.01, precision fp16, truncacion a 512 tokens y padding dinamico. Se restauro el mejor checkpoint segun accuracy de evaluacion antes de la evaluacion final. El dataset es el split completo de entrenamiento de `stanfordnlp/imdb` (25 000 resenas) y la evaluacion se hace sobre el split de test (25 000 resenas). No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un clasificador discriminativo.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, con salida de probabilidades por clase.
- Procesamiento de entradas de hasta 512 tokens wordpiece; las resenas mas largas se truncan y domina el veredicto la parte inicial del texto.
- Apropiado para prosa en ingles similar a resenas de cine (opiniones de producto, comentarios de usuarios).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue no disponible: el entrenamiento es exclusivamente en ingles.

## Casos de uso

- Moderacion y triaje de resenas de cine o series: el modelo asigna probabilidad de sentimiento a cada resena y permite enrutar automaticamente las negativas a un equipo de atencion al cliente, gracias a su bajo coste de inferencia (66 M de parametros).
- Analisis de opinion en encuestas abiertas en ingles: clasificar respuestas de texto libre como positivas o negativas para agregar metricas de satisfaccion sin anotacion manual.
- Filtrado previo en pipelines de datos: descartar o etiquetar resenas de productos en ingles antes de un analisis mas costoso con un LLM generativo, usando este modelo como primera etapa barata.
- Monitorizacion de reputacion de marca: procesar en lote comentarios publicos en ingles y calcular la proporcion de sentimiento negativo por periodo o por producto.
- Baseline reproducible para experimentos: sirve como referencia fija en comparaciones de tecnicas de ajuste fino, cuantizacion o destilacion dentro de un equipo de investigacion, dado que su receta esta documentada y es replicable.
- Etiquetado asistido para construir datasets: preanotar grandes volumenes de resenas en ingles y reservar la revision humana para los casos de baja confianza.
- Destilacion a modelos mas pequenos: el propio espacio de ML Intern ofrece la opcion de destilar este modelo en un estudiante menor, util para despliegues en dispositivos con recursos muy limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se evalua con la metrica `accuracy` sobre el split de test de `stanfordnlp/imdb` y que se restaura el mejor checkpoint por accuracy de evaluacion, pero no se incluye el valor numerico obtenido. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 250-300 MB para los pesos (66 M de parametros), mas overhead de activaciones y tokenizador; en fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en una T4, L4, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso puede ejecutarse en CPU con latencias aceptables para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` no aplica (es clasificacion), `vLLM` no aplica (no es generativo), `llama.cpp`/`Ollama` no aplican al no haber pesos GGUF documentados; si es viable exportar a ONNX o TorchScript para servir con `optimum` o `Triton`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT IMDB) | ~66 M | 512 tokens | Clasificacion binaria de sentimiento | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~67 M | 512 tokens | Clasificacion binaria de sentimiento | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-imdb` | ~110 M | 512 tokens | Clasificacion binaria de sentimiento en IMDB | Apache 2.0 | Hugging Face |
| `roberta-base` ajustado a IMDB | ~125 M | 512 tokens | Clasificacion binaria de sentimiento | MIT | Hugging Face |

La comparacion de rendimiento numerico entre estos modelos no esta disponible en la informacion proporcionada. La diferencia principal frente a las alternativas es que este modelo se entrena especificamente sobre el split completo de IMDB y se publica como artefacto de evaluacion interno, mientras que las alternativas son checkpoints de referencia mas ampliamente utilizados.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con resenas de cine en ingles, puede heredar sesgos del dataset IMDB (vocabulario, estilos y opiniones de una poblacion concreta de usuarios) y no se han documentado analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en dominios distintos al de resenas de cine en ingles.
- Limitacion de contexto: entradas superiores a 512 tokens wordpiece se truncan, por lo que la parte final del texto no influye en la prediccion; esto puede sesgar el veredicto en documentos largos.
- Limitacion de idioma: el modelo esta entrenado en ingles y no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se recomienda conservar el aviso de licencia y verificar las condiciones del dataset IMDB para usos derivados.
- Caveat de produccion: es un artefacto de evaluacion interno de `ml-intern-internal` con 0 descargas y 0 likes; no hay evidencia de validacion externa ni de mantenimiento, por lo que debe tratarse como un modelo de referencia y no como un componente listo para produccion sin una evaluacion propia.
- No dispone de pesos cuantizados publicados ni de formatos alternativos documentados, lo que limita su uso directo en runtimes que no sean Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-8a0a18-r0
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Guia de clasificacion de secuencias de Transformers: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Demo: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-8a0a18-r0-demo
- Panel de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/imdb-distilbert-sentiment-trackio
- Paper de DistilBERT (arXiv:1706.03762): https://arxiv.org/abs/1706.03762
- Paper del dataset IMDB (arXiv:1105.4419): https://arxiv.org/abs/1105.4419
