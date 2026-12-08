# amirabakr/madar-dispatch-qlora

## Resumen

madar-dispatch-qlora es un adaptador LoRA (PEFT) publicado por el usuario amirabakr que se aplica sobre el modelo base unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit, una version cuantizada en 4 bits del modelo instructivo Qwen2.5-0.5B de Alibaba. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL sobre el ecosistema Unsloth, y esta pensado para la generacion de texto conversacional en el contexto de un proyecto denominado "madar-dispatch".

Se trata de un artefacto de investigacion o de proyecto interno mas que de un modelo generalista: el repositorio ocupa apenas 0,1 GB (coherente con un adaptador LoRA, no con pesos completos), no registra descargas ni likes, y no aporta informacion sobre datos de entrenamiento, licencia o idiomas. Su relevancia es limitada fuera del proyecto que lo origino, pero resulta util como ejemplo de fine-tuning ligero sobre un modelo de 0,5 mil millones de parametros, apto para entornos con recursos muy restringidos.

La ficha siguiente describe lo que se puede afirmar a partir de la informacion publicada. Cualquier dato no documentado por el autor se marca explicitamente como "no disponible" para no inducir a error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen2.5-0.5B-Instruct); el artefacto publicado es un adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA no declara su numero de parametros entrenables; el modelo base Qwen2.5-0.5B tiene 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens segun la documentacion de Qwen, pero el adaptador no lo especifica |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit (bitsandbytes 4 bits); el adaptador LoRA se publica en safetensors sin cuantizar |
| Idiomas soportados | No disponible (la model card no los declara; el modelo base Qwen2.5 es multilingue) |
| Licencia | No disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT mediante TRL 0.23.1 y PEFT 0.18.1, sobre el modelo base unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit. El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5, en su variante instructiva y cuantizada en 4 bits con bitsandbytes a traves de Unsloth. El adaptador modifica los pesos del modelo base mediante matrices de bajo rango, de modo que para su uso hay que cargar primero el modelo base y despues aplicar el adaptador.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Solo se declaran las versiones de framework (PEFT 0.18.1, TRL 0.23.1, Transformers 5.5.4, PyTorch 2.14.1+cu130, Datasets 4.8.4, Tokenizers 0.22.2) y que el metodo de entrenamiento fue SFT. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional: hereda la capacidad instructiva del modelo base Qwen2.5-0.5B-Instruct, orientada a dialogos de un solo turno o multi-turno cortos.
- Razonamiento basico y respuesta a preguntas: el modelo base esta entrenado para instrucciones, aunque su tamano limita la profundidad del razonamiento.
- Generacion de codigo y matematicas sencillas: capacidad limitada por el tamano del modelo base; no hay evidencia de que el adaptador la mejore.
- Soporte de tool calling / function calling: no disponible en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero el adaptador no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta entrenamiento especifico para ello.
- Capacidades multilingues: no disponibles en la model card; el modelo base Qwen2.5 es multilingue, pero no se especifica el alcance del adaptador.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el modelo base no incluye vision ni audio.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el adaptador se puede cargar sobre el modelo base en una GPU de consumo para validar flujos de dialogo antes de invertir en modelos mayores; su tamano de 0,1 GB y su base de 0,5 mil millones lo hacen muy ligero.
- Fine-tuning de bajo coste en proyectos academicos: sirve como ejemplo reproducible de SFT con TRL y Unsloth sobre un modelo pequeno, util para ensenar el flujo completo de PEFT.
- Despliegue en entornos con VRAM muy limitada: al partir de un base cuantizado en 4 bits, puede ejecutarse en GPUs de gama baja o incluso en CPU con llama.cpp si se convierte el modelo fusionado, aunque esto ultimo no esta documentado.
- Tareas de "dispatch" o enrutamiento dentro del proyecto Madar: el nombre sugiere un uso especifico de clasificacion o enrutamiento de peticiones; el adaptador podria emplearse para decidir la accion o la respuesta en un pipeline interno.
- Generacion de respuestas breves en chatbots de dominio acotado: adecuado para preguntas frecuentes o respuestas de plantilla donde no se requiere razonamiento profundo.
- Experimentacion con cuantizacion y adaptadores: util para comparar el comportamiento del modelo base frente al adaptador en tareas de instruccion, midiendo el efecto del SFT en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 0,3-0,5 GB de pesos; con el adaptador y el overhead de activaciones, cabe en menos de 2 GB de VRAM en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, T4). Para entrenamiento o inferencia con lotes mayores, se recomienda RTX 3090/4090 o A100, aunque el modelo es muy pequeno.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (previa fusion del adaptador), llama.cpp/Ollama (previa conversion del modelo fusionado a GGUF), TGI (previa fusion). La model card solo documenta el uso con transformers pipeline.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| amirabakr/madar-dispatch-qlora | 0,5 mil millones (base) + adaptador LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador especifico de proyecto, sin benchmarks |
| Qwen2.5-0.5B-Instruct | 0,5 mil millones | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado | Modelo base generalista, con benchmarks publicados |
| SmolLM2-360M-Instruct | 360 millones | 8.192 tokens (segun documentacion de Hugging Face) | Apache 2.0 | Hugging Face | Alternativa pequena para entornos muy limitados |
| TinyLlama-1.1B-Chat | 1,1 mil millones | 2.048 tokens | Apache 2.0 | Hugging Face | Algo mayor, contexto mas corto |

La comparativa se basa en datos publicos de los modelos alternativos; los datos del adaptador no estan documentados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Qwen2.5-0.5B, puede reproducir sesgos presentes en sus datos de entrenamiento, pero no hay analisis publicado.
- Riesgo de alucinacion: elevado por el tamano reducido del modelo base (0,5 mil millones de parametros) y la falta de evaluacion del adaptador.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto efectiva tras el fine-tuning ni los idiomas cubiertos; el adaptador podria degradar el comportamiento multilingue del base.
- Restricciones de licencia para uso comercial: la licencia no esta declarada ("license" sin contenido), por lo que no se puede garantizar su uso comercial; hay que contactar con el autor o asumir la licencia del modelo base (Apache 2.0 segun Qwen) con cautela.
- Caveats para produccion: repositorio sin descargas ni validacion externa, sin dataset documentado, sin benchmarks y con un unico commit; no se recomienda su uso en produccion sin una evaluacion propia.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo y su pipeline de ejemplo en la model card contiene un campo "model" con valor "None", lo que indica que la documentacion no esta completa.

## Enlaces

- Hugging Face: https://huggingface.co/amirabakr/madar-dispatch-qlora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Repositorio TRL: https://github.com/huggingface/trl
