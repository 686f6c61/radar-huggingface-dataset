# asm3515/gptneo-imdb-full

## Resumen

`asm3515/gptneo-imdb-full` es un adaptador LoRA de rango 8 sobre el modelo base `EleutherAI/gpt-neo-125m`, ajustado para clasificación binaria de sentimiento en resenas de peliculas del dataset IMDB. Lo publica el investigador Ajinkya Shekhar More (usuario `asm3515`) como material asociado a su tesis de master en Purdue University y a un articulo en IEEE SoutheastCon 2026 sobre robustez adversarial de tecnicas de ajuste eficiente de parametros.

El modelo resuelve una tarea concreta: dado el texto completo de una resena (truncado a 512 tokens), devuelve `LABEL_0` (negativo) o `LABEL_1` (positivo). Su interes no es tanto el rendimiento absoluto como su papel como caso de estudio reproducible: permite comparar la vulnerabilidad adversarial de un adaptador LoRA frente a un ajuste completo sobre la misma arquitectura y tarea.

Arquitectonicamente hereda el transformer autoregresivo GPT-Neo de 125 millones de parametros de EleutherAI, adaptado a clasificacion de secuencias con una cabeza de dos clases. El repositorio contiene unicamente los pesos del adaptador en formato PEFT/safetensors; el modelo base debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo GPT-Neo (base `EleutherAI/gpt-neo-125m`) con cabeza de clasificacion de 2 clases; adaptador LoRA de rango 8 |
| Parametros totales | 125 M en el modelo base (los parametros del adaptador no se declaran; el tamano del repo se indica como 0.0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens en el modelo base; el autor evalua truncando el texto a 512 tokens |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, las opciones de cuantizacion dependen del modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PEFT (adaptador LoRA) en safetensors; requiere el modelo base `EleutherAI/gpt-neo-125m` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj` de cada capa de atencion del transformer GPT-Neo 125M, con rango 8, alpha 32 y dropout 0.1. La cabeza de clasificacion usa `AutoModelForSequenceClassification` con `num_labels=2`. Para obtener un modelo autonomo se puede fusionar con `merge_and_unload()`.

El entrenamiento se realizo sobre el split de entrenamiento del dataset `stanfordnlp/imdb`. La model card indica que los hiperparametros concretos de esta ejecucion no se guardaron con el modelo; las configuraciones compartidas de la tesis fueron 3 epocas, learning rate 3e-5, batch size 32, optimizador AdamW y weight decay 0.01, aunque cada ejecucion individual puede diferir. No se documenta uso de RLHF, DPO ni datos adicionales fuera de IMDB. El etiquetado de robustez adversarial indica que el modelo se evaluo frente a ataques de perturbacion de texto en el marco de la investigacion citada.

## Capacidades

- Clasificacion binaria de sentimiento en resenas de peliculas en ingles (negativo/positivo).
- Procesamiento de resenas completas, con truncado a 512 tokens (el modelo base admite hasta 2048).
- Inferencia ligera: 125 M de parametros en el backbone, ejecutable en CPU.
- Uso como adaptador PEFT intercambiable o fusionable en un modelo estandar de Hugging Face.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso; la tarea es exclusivamente de clasificacion.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento de resenas de cine: clasificar resenas de usuarios en plataformas como IMDb o Letterboxd; el modelo esta ajustado especificamente sobre ese dominio y formato.
- Investigacion sobre robustez adversarial: servir como linea base LoRA para comparar con ajuste completo y con otros metodos PEFT bajo ataques de sustitucion de palabras o caracteres.
- Filtrado de opiniones en pipelines de moderacion: preetiquetar comentarios como positivos o negativos antes de una revision humana, con el aviso de que el modelo es vulnerable a perturbaciones.
- Docencia y experimentacion con PEFT: ejemplo minimo (rango 8, cuatro proyecciones) para ensenar ajuste eficiente de parametros en transformers pequenos.
- Clasificacion de textos largos en entornos con recursos muy limitados: al caber en CPU, permite prototipado rapido en portatiles sin GPU.
- Benchmark interno de adaptadores: comparar adaptadores LoRA de distinto rango sobre el mismo dataset y modelo base para seleccionar configuracion.
- Evaluacion de sensibilidad al truncado: medir cuanto cae la precision al pasar de 512 tokens al maximo de 2048 del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb (25.000 ejemplos) | test | Accuracy | 0.8988 (89,9 %) |
| stanfordnlp/imdb (25.000 ejemplos) | test | Macro F1 | 0.8988 (0,899) |

La medicion se realizo sobre el conjunto de test completo con el texto truncado a 512 tokens, segun indica el autor en diciembre de 2026. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 125 M en FP32 ocupa aproximadamente 0,5 GB; en FP16, alrededor de 0,25 GB. El adaptador LoRA anade una cantidad despreciable. Con batch pequeno cabe holgadamente en cualquier GPU de 2 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). En la practica el modelo funciona tambien en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en portatiles integrados con suficiente RAM.
- Opciones de despliegue: `transformers` con `peft` (flujo recomendado en la model card), fusion con `merge_and_unload()` para usar como modelo de clasificacion estandar; exportacion a ONNX o llama.cpp no esta documentada para este adaptador.
- Latencia y throughput estimados: no disponibles (no publicados por el autor). Con 125 M de parametros y secuencias de hasta 512 tokens, la inferencia en CPU es del orden de decenas de milisegundos por ejemplo, pero es una estimacion, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/gptneo-imdb-full` | 125 M (base) + LoRA rango 8 | 2048 (evaluado a 512) | Accuracy 0,8988 | MIT | Hugging Face (adaptador PEFT) |
| `EleutherAI/gpt-neo-125m` | 125 M | 2048 | No disponible (sin ajuste en IMDB) | MIT | Hugging Face |
| DistilBERT-base ajustado en IMDB (familia comun en la literatura) | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Hugging Face |
| RoBERTa-base ajustado en IMDB (familia comun en la literatura) | 125 M | 512 | No disponible en la informacion proporcionada | MIT | Hugging Face |

La model card no incluye comparaciones cuantitativas con otros modelos; las filas de DistilBERT y RoBERTa se listan solo como referencias de categoria y sus cifras de IMDB no estan en la informacion disponible.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: el autor advierte explicitamente de que el modelo puede ser enganado con cambios pequenos en la redaccion; no debe usarse en escenarios donde un adversario pueda intentar manipular la entrada sin proteccion adicional.
- Dominio e idioma: entrenado solo con resenas completas de peliculas en ingles; el rendimiento previsiblemente cae en otros dominios o idiomas.
- Riesgo de alucinacion: no aplica directamente al no generar texto, pero si existe riesgo de clasificaciones erroneas en entradas fuera de distribucion.
- Sesgos: el autor indica que el modelo se construyo para investigacion y no se ha auditado por sesgo.
- Reproducibilidad: los hiperparametros de esta ejecucion concreta no se guardaron; los valores de la tesis son configuraciones compartidas y las ejecuciones individuales pueden variar.
- Normalizacion de etiquetas: `LABEL_0` significa negativo y `LABEL_1` positivo; es imprescindible respetar ese mapeo al integrar el modelo.
- Licencia MIT: permite uso comercial, pero las limitaciones anteriores siguen aplicando en produccion.
- Truncado: la evaluacion usa 512 tokens; resenas mas largas pierden informacion aunque el modelo base admita hasta 2048.
- El nombre del repo contiene "full", pero el contenido es un adaptador LoRA, no un modelo de ajuste completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/gptneo-imdb-full
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-125m
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis de master (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor en GitHub: https://github.com/Asm3515
- Web personal del autor: https://www.theasmtheory.com
- Perfil de LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
