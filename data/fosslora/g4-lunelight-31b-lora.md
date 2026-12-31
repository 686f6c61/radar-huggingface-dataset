# fosslora/G4-LuneLight-31B-LoRA

## Resumen

G4-LuneLight-31B-LoRA es un adaptador LoRA extraído de los pesos publicados de G4-LuneLight-31B, un finetune de zerofata sobre scotoma-2 (a su vez un finetune de ReadyArt de google/gemma-4-31B-it). Lo publica el usuario de Hugging Face fosslora y está pensado para aplicar el comportamiento de LuneLight, orientado a roleplay y escritura creativa, sobre el modelo base Gemma 4 31B instruct o directamente sobre scotoma-2.

El repositorio ofrece dos variantes del adaptador: una para el Gemma 4 31B original de Google y otra, más pequeña y precisa, para scotoma-2. Cada variante se distribuye en formato PEFT (safetensors y config) y en GGUF para llama.cpp, en precisión float16 y Q8_0. El tamaño del repositorio es de 7,9 GB y la licencia declarada es Apache 2.0.

Su relevancia es práctica: permite reproducir un finetune de rol y escritura creativa sin descargar ni alojar un modelo completo de 31B adicional, aplicando el adaptador sobre el base ya disponible. La model card documenta métricas de fidelidad del adaptador extraído (LoRA match y Top-1) frente al modelo LuneLight completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 31B (arquitectura del base no detallada) |
| Parametros totales | Adaptador: rank 128-192 (version Gemma original) o rank 64 (version scotoma-2); parametros totales del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base) |
| Tipos de cuantizacion | float16 y Q8_0 (adaptadores GGUF); el base admite las cuantizaciones de su propio GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se trata de un modelo completo, sino de un adaptador LoRA extraído de los pesos de G4-LuneLight-31B. La línea de finetuning es: google/gemma-4-31B-it -> scotoma-2 (ReadyArt) -> G4-LuneLight-31B (zerofata). El adaptador se ofrece en dos versiones según el base sobre el que se aplique: una para el Gemma 4 31B original (rank entre 128 y 192, 2,15 GB en float16) y otra para scotoma-2 (rank 64, 0,98 GB en float16), esta última más pequeña y más fiel a LuneLight.

La model card advierte de que el redondeo de los merges previos de scotoma-2 eliminó aproximadamente el 80 % de sus rondas de entrenamiento anteriores y que lo superviviente no encaja exactamente en un LoRA, por lo que la versión para el Gemma original es aproximada: en una matriz típica se pierde alrededor del 16 % del cambio de pesos de LuneLight. La versión para scotoma-2 no presenta ese problema. No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni innovaciones técnicas del base en la información disponible.

## Capacidades

- Generación de texto orientada a roleplay y escritura creativa, objetivo declarado del finetune.
- Aplicación mediante PEFT/transformers sobre google/gemma-4-31B-it o sobre scotoma-2 (subfolder="for-scotoma-2").
- Uso en llama.cpp como LoRA (`--lora`) junto a un GGUF del base original o de scotoma-2.
- Compatible con la plantilla de chat propia de Gemma 4, con modo de pensamiento activado o desactivado (etiquetas think).
- Ajustes recomendados por zerofata: temperatura 0,8-1,0 y min-p 0,05; presets de SillyTavern en la página de LuneLight.
- Capacidades multilingües, tool calling, agentes y otras funciones del base: no detalladas en la información proporcionada.

## Casos de uso

- Roleplay conversacional en SillyTavern: el adaptador reproduce el estilo y la personalidad de LuneLight sobre el base, usando los presets publicados y la plantilla de Gemma 4 con modo thinking opcional.
- Escritura creativa asistida: generación de narrativa y diálogo con temperatura 0,8-1,0 y min-p 0,05, ajustes recomendados por el autor del finetune original.
- Despliegue ligero en llama.cpp: aplicar el GGUF Q8_0 del adaptador (1,14 GB o 0,52 GB según versión) con `--lora` sobre un GGUF del base, evitando duplicar el modelo completo de 31B.
- Experimentación en investigación con PEFT: cargar el adaptador con transformers para comparar el comportamiento de LuneLight frente al base sin gestionar un checkpoint completo.
- Reutilización sobre scotoma-2: para quien ya usa scotoma-2, la variante de rank 64 (0,98 GB en float16) aporta el comportamiento de LuneLight con mayor fidelidad (99,5 % de LoRA match).
- Integración en pipelines de evaluación de modelos de rol: medir con las métricas Top-1 y LoRA match declaradas cuánto se desvía la versión extraída del modelo LuneLight completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de fidelidad del adaptador extraído:

| Version | Precision | Rank | Tamano | LoRA match | Top-1 |
|---|---|---|---|---|---|
| Gemma original (PEFT/GGUF F16) | float16 | 128-192 | 2,15 GB | 98,8 % | 95,8 % |
| Gemma original (GGUF Q8_0) | Q8_0 | 128-192 | 1,14 GB | 98,6 % | 96,1 % |
| scotoma-2 (PEFT/GGUF F16) | float16 | 64 | 0,98 GB | 99,5 % | 98,5 % |
| scotoma-2 (GGUF Q8_0) | Q8_0 | 64 | 0,52 GB | 99,1 % | 98,5 % |

LoRA match estima la cercanía del adaptador recuperado al entrenado; Top-1 mide la coincidencia del siguiente token frente a LuneLight completo en respuestas de roleplay.

## Requisitos de hardware

- El adaptador no añade VRAM significativa: entre 0,52 GB y 2,15 GB según versión y precisión, sumados al base.
- La VRAM de inferencia la determina google/gemma-4-31B-it o scotoma-2: no se proporcionan cifras en la información disponible; con 31B parámetros, en float16 se necesitan del orden de 62 GB de pesos, y en cuantizaciones GGUF de 4-8 bits el requisito baja aproximadamente a 18-34 GB (estimación general de la categoría, no dato del autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base, encaja en A100/H100 de 80 GB en float16 o en GPUs de 24 GB con cuantización agresiva.
- Despliegue: PEFT/transformers y llama.cpp (con `--lora`), usando GGUF de mradermacher para el base original o scotoma-2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-LuneLight-31B-LoRA (este) | Adaptador LoRA sobre Gemma 4 31B | Rank 64-192 sobre base de 31B | No disponible | Apache 2.0 | Hugging Face (fosslora) |
| G4-LuneLight-31B | Modelo completo finetune de zerofata | 31B | No disponible | No disponible | Hugging Face (zerofata) |
| gemma-4-31B-it-scotoma-2 | Finetune completo de ReadyArt | 31B | No disponible | No disponible | Hugging Face (ReadyArt) |
| google/gemma-4-31B-it | Modelo base instruct | 31B | No disponible | No disponible en esta ficha | Hugging Face (google) |

La ventaja del LoRA frente a los finetunes completos es el tamaño de descarga (0,52-2,15 GB frente a un checkpoint de 31B) y la fidelidad documentada frente a LuneLight; la desventaja es que la versión para Gemma original es aproximada.

## Limitaciones y advertencias

- La versión para el Gemma 4 31B original es aproximada: el redondeo de merges previos de scotoma-2 dejó fuera alrededor del 16 % del cambio de pesos de LuneLight en una matriz típica.
- Top-1 inferior al 100 % (95,8-98,5 %) implica que la extracción no reproduce exactamente el modelo LuneLight completo; parte de la diferencia se debe al redondeo de pesos al fusionar.
- El adaptador está especializado en roleplay y escritura creativa; no hay información sobre su comportamiento en tareas de código, matemáticas o razonamiento general.
- No hay datos publicados de sesgos, alucinación ni rendimiento multilingüe.
- La licencia del adaptador es Apache 2.0, pero las conditions de uso del modelo base (Google Gemma) pueden imponer requisitos adicionales que deben verificarse antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria.
- La versión para scotoma-2 solo funciona con ese base; mezclar variantes no está soportado según la model card.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/fosslora/G4-LuneLight-31B-LoRA
- Modelo G4-LuneLight-31B (zerofata): https://huggingface.co/zerofata/G4-LuneLight-31B
- scotoma-2 (ReadyArt): https://huggingface.co/ReadyArt/gemma-4-31B-it-scotoma-2
- Modelo base google/gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- GGUF del base original (mradermacher): https://huggingface.co/mradermacher/gemma-4-31B-it-GGUF
- GGUF de scotoma-2 (mradermacher): https://huggingface.co/mradermacher/gemma-4-31B-it-scotoma-2-GGUF
