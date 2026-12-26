# asm3515/distilbert-base-uncased-imdb-lora

## Resumen

`asm3515/distilbert-base-uncased-imdb-lora` es un adaptador LoRA (rango 8) sobre DistilBERT (`distilbert/distilbert-base-uncased`) afinado para clasificacion binaria de sentimiento en resenas de peliculas en ingles. Lo publica Ajinkya Shekhar More (usuario `asm3515`), autor de un trabajo de tesis en Purdue University y de un articulo en IEEE SoutheastCon 2026 sobre robustez adversarial de tecnicas de ajuste eficiente de parametros.

El modelo recibe una resena completa (truncada a 512 tokens) y devuelve una etiqueta de sentimiento: `LABEL_0` para negativo y `LABEL_1` para positivo. No es un modelo de proposito general: es un adaptador de investigacion que sirve como referencia reproducible para estudiar si el ajuste con LoRA degrada la robustez frente a ataques adversariales en comparacion con el ajuste completo. El hallazgo principal del autor es que LoRA se comporta de forma comparable al ajuste completo: en 54 pruebas cara a cara, el ajuste completo gano 27, LoRA 26 y hubo un empate.

Su relevancia actual es doble: por un lado, ofrece una linea base de 91,12 % de exactitud y F1 macro 0,9112 en el conjunto de test de IMDB (25.000 ejemplos); por otro, documenta tasas de exito de ataque muy altas (TextFooler 99,8 %, TextBugger 97,1 %, BAE 79,4 %), lo que lo convierte en un caso de estudio util sobre los limites de la clasificacion de sentimiento cuando el texto de entrada puede ser manipulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) con adaptador LoRA sobre la base |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base DistilBERT tiene ~66 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en evaluacion); limite nativo de DistilBERT |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); se puede fusionar con `merge_and_unload()` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `distilbert/distilbert-base-uncased`, un transformer encoder destilado de 6 capas y ~66 M de parametros con vocabulario WordPiece en minusculas. La configuracion LoRA es rango 8, alpha 32, dropout 0,1, aplicada a las proyecciones `k_lin`, `q_lin` y `v_lin` de la atencion. La cabeza de clasificacion es de dos clases (`num_labels=2`) entrenada sobre el conjunto `stanfordnlp/imdb`, con resenas de peliculas en ingles.

El entrenamiento usa 5 epocas, learning rate 2e-05, batch size 16, optimizador Adam y semilla 42. Se registran 7.815 pasos totales (1.563 por epoca). La perdida de validacion baja de 0,2534 en la epoca 1 a 0,2232 en la epoca 5, mientras que la perdida de entrenamiento pasa de 0,2749 a 0,2357; el autor advierte de que el modelo guardado puede corresponder a una epoca anterior a la ultima. No se documenta uso de RLHF, DPO ni decodificacion especulativa, al tratarse de un clasificador y no de un generador.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de peliculas en ingles.
- Procesamiento de textos largos hasta 512 tokens, con truncado del resto.
- Inferencia ligera: se carga con `transformers` y `peft` en CPU o GPU de gama baja.
- Fusion de pesos (`merge_and_unload()`) para exportar un modelo autonoma sin dependencia de PEFT.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.
- No tiene capacidades multilingues: solo se entreno y evaluo en ingles.
- Capacidad especial: linea base de investigacion para evaluar robustez adversarial frente a TextFooler, TextBugger y BAE.

## Casos de uso

- Clasificacion de resenas de cine en un corpus o pipeline de analitica de opinion: con 512 tokens de ventana procesa resenas completas y devuelve la etiqueta en una pasada; adecuado para clasificar lotes del conjunto IMDB o resenas con distribucion similar.
- Linea base de investigacion en robustez adversarial: el modelo y sus cifras de ataque (TextFooler 99,8 %, TextBugger 97,1 %, BAE 79,4 %) sirven como referencia para comparar tecnicas de defensa o metodos de ajuste alternativos.
- Estudio comparativo de PEFT frente a fine-tuning completo: el adaptador permite reproducir experimentos de LoRA con rango, alpha y dropout documentados, y contrastarlos con el modelo base completamente ajustado.
- Prototipado de moderacion de comentarios o resenas en entornos controlados donde el texto no es adversarial: la exactitud del 91,12 % en IMDB es suficiente para vistas previas, etiquetado asistido o filtros de baja criticidad.
- Docencia y formacion en NLP: es un ejemplo minimo y reproducible de clasificacion con adaptadores LoRA, con hiperparametros, registro de entrenamiento y codigo de uso incluidos en la model card.
- Extraccion de caracteristicas o logits para analisis: al ser un modelo pequeno, se puede ejecutar en CPU para experimentos de sensibilidad, ablaciones de longitud de texto o comparaciones de truncado a 512 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index sobre el conjunto de test de IMDB (25.000 ejemplos, texto truncado a 512 tokens):

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| IMDB test | 25.000 | 0,9112 | 0,9112 |

Tasas de exito de ataque adversarial (resultados de la tesis del autor; segun la model card no se reejecutaron sobre esta carga exacta):

| Ataque | Tasa de exito (menor es mejor) |
|---|---|
| TextFooler | 99,8 % |
| TextBugger | 97,1 % |
| BAE | 79,4 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base tiene ~66 M de parametros (en float32, unos 255 MB de pesos) mas el adaptador LoRA, despreciable en tamano.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o en instancias pequenas de T4.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU de los ultimos anos y en CPU.
- Opciones de despliegue: `transformers` + `peft` en Python; fusionando con `merge_and_unload()` se puede servir con ONNX Runtime o TorchServe. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (son orientados a generacion).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/distilbert-base-uncased-imdb-lora` | ~66 M (base) + adaptador LoRA rango 8 | 512 tokens | Accuracy 0,9112 / Macro F1 0,9112 (declarado por el autor) | Apache 2.0 | Hugging Face, 2 descargas |
| `distilbert/distilbert-base-uncased` (sin ajustar) | ~66 M | 512 tokens | No disponible (no es clasificador de sentimiento) | Apache 2.0 | Hugging Face |
| Clasificadores DistilBERT afinados en IMDB de la comunidad | ~66 M | 512 tokens | No disponible en la informacion proporcionada | Variable | Hugging Face |

No se dispone de datos comparativos de otros modelos en la informacion facilitada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial muy alta: los ataques evaluados en la tesis logran cambiar respuestas correctas en hasta el 99,8 % de los casos (TextFooler). No debe usarse en entornos donde un usuario pueda manipular el texto sin protecciones adicionales.
- Sesgo de dominio: entrenado solo con resenas de peliculas en ingles; el rendimiento en otros dominios (opiniones de productos, redes sociales) sera previsiblemente inferior y no se ha medido.
- Solo ingles: no hay soporte multilingue documentado.
- No se han realizado auditorias de sesgo; el autor indica que el modelo es de investigacion y no se ha comprobado su sesgo.
- Truncado a 512 tokens: las resenas mas largas pierden informacion.
- El modelo guardado puede proceder de una epoca anterior a la epoca 5, segun la advertencia del propio autor.
- Las cifras de robustez adversarial provienen de la tesis (DistilBERT con LoRA en IMDB) y no se han reejecutado sobre esta carga concreta.
- Uso comercial: la licencia Apache 2.0 lo permitiria, pero su calidad y robustez no estan validadas para produccion de cara al publico.
- No es un modelo generativo: no sirve para instrucciones, chat, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-imdb-lora
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
