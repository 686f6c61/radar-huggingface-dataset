# fungamer2/SmolLM2-360M-Human3

## Resumen

SmolLM2-360M-Human3 es un ajuste fino (fine-tune) del modelo SmolLM2-360M-Instruct desarrollado por HuggingFaceTB, publicado por el usuario fungamer2 en Hugging Face. Se trata de un modelo de generacion de texto de tipo decoder-only transformer con 361.821.120 parametros, entrenado mediante AutoTrain sobre la base instruct de SmolLM2, lo que sugiere un proceso de ajuste supervisado orientado a conversacion. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

La relevancia de este modelo es limitada: se trata de un fine-tune comunitario sin documentacion tecnica publicada, sin resultados de benchmarks y con cero descargas en el momento de la consulta. Su interes radica en ser un ejemplo de ajuste de un modelo pequeno (360M) para tareas conversacionales, lo que permite inferencia en hardware muy modesto, incluso en CPU. No obstante, la ausencia de model card detallada, de especificacion de idiomas y de datos de entrenamiento hace que su evaluacion rigurosa sea practicamente imposible sin pruebas empiricas por parte del usuario.

El acceso al modelo esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargarlo. La licencia se declara como "other", heredando presumiblemente las condiciones del modelo base SmolLM2, pero sin que el autor haya especificado terminos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-360M-Instruct soporta 8.192 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only denso de aproximadamente 360 millones de parametros disenado por Hugging Face para ejecucion en dispositivos de recursos limitados. SmolLM2 se entreno sobre un corpus de billones de tokens (el modelo base completo de la familia se entreno con 11 billones de tokens, aunque la porcion correspondiente al modelo de 360M no se detalla en la informacion disponible), con un proceso posterior de instruccion y alineacion (SFT y DPO en la version Instruct original).

En el caso de este fine-tune concreto, la informacion proporcionada indica unicamente que se utilizo AutoTrain (la herramienta de entrenamiento automatico de Hugging Face) y que el modelo resultante mantiene la etiqueta "conversational". No se especifican el numero de tokens de ajuste, la composicion del dataset, la existencia de RLHF/DPO adicional ni hiperparametros de entrenamiento. El nombre "Human3" sugiere un dataset de conversacion o preferencias humanas, pero no hay confirmacion documental. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento basico y respuesta a instrucciones simples, limitado por el tamano de 360M parametros.
- Generacion de codigo y matematicas a nivel elemental (el modelo base SmolLM2-360M-Instruct muestra capacidades limitadas en estas areas).
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base SmolLM2 no esta disenado especificamente para ello.
- Soporte de agentes y razonamiento multi-paso: no confirmado; improbable a este tamano.
- Capacidades multilingues: no disponibles; el modelo base esta predominantemente en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots conversacionales en local: el modelo cabe en cualquier GPU consumer e incluso en CPU, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Educacion y experimentacion con fine-tuning: sirve como ejemplo de ajuste de un modelo pequeno con AutoTrain, util para aprender el pipeline completo de entrenamiento y despliegue.
- Clasificacion y etiquetado de texto ligero: con prompts adecuados puede usarse para tareas de extraccion o categorizacion simple en entornos con recursos minimos.
- Generacion de respuestas en asistentes embebidos: su tamano permite desplegarlo en dispositivos de borde (Raspberry Pi, moviles de gama alta) para tareas de conversacion acotadas.
- Filtrado y preprocesado de datos: puede generar resumenes cortos o reformulaciones en pipelines de datos donde la calidad no sea critica.
- Base para experimentos de alineacion: al ser un fine-tune de un modelo instruct, permite comparar el efecto de distintos datasets de ajuste sobre el comportamiento conversacional.
- Demos y pruebas de concepto en entornos con acceso restringido: requiere aceptar la licencia, pero una vez descargado puede ejecutarse offline sin dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7 GB para los pesos, mas overhead de activaciones y cache KV (estimacion tipica de 1-2 GB en total para contextos moderados).
- En cuantizacion de 8 bits: entorno a 0,4 GB de pesos; en 4 bits, alrededor de 0,2 GB (aunque no se distribuyen versiones cuantizadas oficiales, es posible cuantizar con herramientas externas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU con razonable latencia para este tamano.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta presente en el repo), llama.cpp/Ollama si se convierte a GGUF manualmente, vLLM (compatible con arquitectura Llama-like).
- Latencia y throughput estimados: no disponibles; para un modelo de 360M en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo, pero no hay mediciones publicadas para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Human3 (este) | 361M | no disponible | other (gated) | Hugging Face, acceso restringido | Fine-tune comunitario sin benchmarks |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Apache 2.0 (modelo base) | Hugging Face, abierto | Modelo oficial con model card completa y evaluaciones publicadas |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, abierto | Mayor contexto y tamano, buenas capacidades multilingues |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 tokens | Apache 2.0 | Hugging Face, abierto | Mayor capacidad pero mas recursos; contexto mas corto |

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, idiomas, hiperparametros ni evaluaciones, lo que impide validar su calidad de forma rigurosa.
- Riesgo elevado de alucinacion: los modelos de 360M parametros tienen una capacidad limitada de razonamiento y factualidad, especialmente en dominios especializados.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos de genero, raza, idioma o ideologia.
- Limitaciones de contexto e idioma: no se confirma la ventana de contexto efectiva ni los idiomas soportados; el modelo base esta orientado al ingles.
- Licencia "other" con acceso restringido: es imprescindible revisar los terminos en Hugging Face antes de cualquier uso comercial; la licencia del modelo base (SmolLM2) debe respetarse adicionalmente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion por terceros.
- No apto para produccion sin evaluacion previa: la falta de benchmarks y de documentacion desaconseja su uso en entornos criticos sin pruebas exhaustivas.
- Riesgo de sobreajuste al dataset "Human3": sin informacion sobre el mismo, no se puede descartar un comportamiento degenerado o excesivamente especializado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fungamer2/SmolLM2-360M-Human3
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio SmolLM2 (Hugging Face): https://github.com/huggingface/smollm
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Herramienta AutoTrain: https://github.com/huggingface/autotrain-advanced
- Documentacion de text-generation-inference: https://github.com/huggingface/text-generation-inference
