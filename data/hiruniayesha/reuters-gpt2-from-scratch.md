# HiruniAyesha/reuters-gpt2-from-scratch

## Resumen

Reuters GPT-2 (from scratch) es un modelo de lenguaje causal de pequeno tamano (16,6 millones de parametros) desarrollado por el usuario HiruniAyesha y publicado en Hugging Face. A diferencia de los GPT-2 oficiales de OpenAI, este modelo se ha entrenado desde pesos aleatorios (no es un fine-tuning) sobre el conjunto de datos `ingeniumacademy/reuters_articles`, un corpus de articulos periodisticos de Reuters en ingles. El objetivo declarado es generar texto con el estilo redaccional de Reuters, no proporcionar informacion factual.

El modelo emplea la arquitectura transformer decoder-only propia de la familia GPT-2, con un tokenizer especifico entrenado para el corpus (`ingeniumacademy/gpt2-reuters-tokenizer`). El entrenamiento consistio en 5 epocas con una tasa de aprendizaje de 5e-4 y un tamano de lote de 8, alcanzando una perplejidad de 62,1 en el conjunto de test. El repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato safetensors.

Su relevancia es principalmente didactica y experimental: sirve como ejemplo de entrenamiento desde cero de un modelo GPT-2 a pequena escala sobre un dominio concreto (noticias en ingles), con un coste computacional muy bajo y posibilidad de ejecucion en hardware de consumo. No esta pensado para uso en produccion ni para tareas que requieran precision factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 16.602.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: un transformer decoder-only con atencion causal, entrenado desde inicializacion aleatoria. Con 16,6 millones de parametros, se situa muy por debajo del GPT-2 small oficial (124 millones), lo que lo convierte en un modelo de escala muy reducida, adecuado para experimentacion y prototipado rapido. El tokenizer utilizado es `ingeniumacademy/gpt2-reuters-tokenizer`, entrenado especificamente para el corpus de Reuters, lo que adapta el vocabulario al dominio periodistico en ingles.

El entrenamiento se realizo sobre el dataset `ingeniumacademy/reuters_articles` durante 5 epocas, con tasa de aprendizaje 5e-4 y tamano de lote 8. No se menciona en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La metrica reportada es una perplejidad de 62,1 en test, un valor relativamente alto que refleja tanto la escala reducida del modelo como la dificultad del dominio. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto causal en ingles con estilo periodistico similar al de Reuters.
- Modelado de lenguaje autoregresivo basico: continuacion de texto y prediccion del siguiente token.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Monolingue: unicamente ingles.
- No dispone de modo thinking, vision, audio ni otras capacidades multimodales.
- Adecuado para experimentacion con generacion de texto y fine-tuning posterior, no para tareas de razonamiento complejo.

## Casos de uso

- Experimentacion academica con entrenamiento desde cero: sirve como referencia para comparar tecnicas de preentrenamiento de modelos GPT-2 a pequena escala sobre dominios especializados.
- Generacion de texto sintetico con estilo periodistico: util para crear datos de aumento (data augmentation) en ingles con registro de noticias, siempre que no se requiera veracidad factual.
- Prototipado de pipelines de generacion de texto: al ser muy ligero (0,1 GB), permite iterar rapidamente en entornos con recursos limitados antes de escalar a modelos mayores.
- Pruebas de integracion con transformers y text-generation-inference: el modelo es compatible con la libreria transformers y con endpoints compatibles, lo que facilita validar infraestructura de despliegue.
- Fine-tuning sobre dominios especificos: al partir de un modelo pequeno entrenado en noticias, puede servir de base para ajustes posteriores en tareas de clasificacion o generacion de texto periodistico.
- Educacion y demostraciones: permite ilustrar el funcionamiento interno de un transformer causal y el efecto de la perplejidad en la calidad del texto generado sin necesidad de GPU de gama alta.
- Generacion de borradores de texto no factual: para ejercicios de estilo o pruebas de interfaz donde el contenido generado se revisa o descarta posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perplejidad en test:

| Metrica | Valor |
|---|---|
| Perplejidad (test) | 62,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16,6 M de parametros, ~66 MB en fp32); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100). El modelo es tan pequeno que la GPU no es un cuello de botella.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; tambien es posible convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano, la latencia deberia ser de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Reuters GPT-2 (from scratch) | 16,6 M | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face / OpenAI |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | MIT | Hugging Face / OpenAI |

La comparativa se limita a modelos de la familia GPT-2 de escala reducida, ya que no se dispone de datos de benchmarks del modelo evaluado que permitan una comparacion cuantitativa de rendimiento. El modelo destaca por su menor tamano y su especializacion en el dominio de noticias en ingles, pero carece de licencia declarada y de documentacion sobre contexto, lo que limita su comparabilidad frente a alternativas con licencias permisivas y especificaciones completas.

## Limitaciones y advertencias

- El propio autor advierte que el modelo inventa hechos: no debe usarse para informacion real ni como fuente de datos.
- Perplejidad de test elevada (62,1), lo que indica una calidad de generacion limitada y propensa a incoherencias.
- Entrenado unicamente en ingles; no soporta otros idiomas.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier uso en produccion.
- No se documenta la longitud de contexto soportada, lo que dificulta su integracion en aplicaciones que requieran ventanas largas.
- Riesgo de sesgos heredados del corpus de Reuters (sesgo editorial, geografico y temporal del dataset).
- Escala muy reducida (16,6 M de parametros): no es adecuado para razonamiento complejo, codigo, matematicas ni tareas de agente.
- Sin soporte documentado de tool calling, function calling ni modos de razonamiento.
- No se han publicado evaluaciones de sesgo, toxicidad o robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HiruniAyesha/reuters-gpt2-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizer: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
