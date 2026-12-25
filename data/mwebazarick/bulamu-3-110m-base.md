# mwebazarick/BULaMU-3-110M-Base

## Resumen

BULaMU-3-110M-Base es un modelo de lenguaje de tipo transformer, de arquitectura Llama, entrenado desde cero por el desarrollador independiente mwebazarick. Se trata de la version base (no instruida) de la tercera generacion de la familia BULaMU, que se distribuye en dos tamanos: 42M y 110M de parametros. El modelo cuenta con 109.529.856 parametros y un repositorio de 0,4 GB en formato safetensors.

El objetivo principal del modelo es ofrecer capacidades de procesamiento de lenguaje natural para lenguas de Africa Oriental (suajili, luganda, luo, amharico, somali y kinyarruanda) junto con ingles. Segun la model card, el corpus de entrenamiento consta de 10.000 millones de tokens, de los cuales aproximadamente el 90 % corresponde a lenguas de Africa Oriental. Esta orientacion lo convierte en una propuesta poco habitual dentro del ecosistema open source, donde los modelos multilingues suelen priorizar lenguas europeas y asiaticas.

Su relevancia actual radica en que demuestra que es posible entrenar modelos de lenguaje funcionales en un rango de 100M de parametros con scripts derivados de llama2.c, lo que reduce drasticamente los requisitos de computo y facilita el despliegue en entornos con recursos limitados. No obstante, la informacion publica disponible es muy escasa: no se detallan hiperparametros, composicion exacta del dataset, resultados de evaluacion ni el pipeline asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (scripts modificados de llama2.c) |
| Parametros totales | 109.529.856 (aproximadamente 110M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y 6 lenguas de Africa Oriental: suajili, luganda, luo, amharico, somali y kinyarruanda |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, segun la etiqueta `llama` del Hub y la propia model card, que indica que fue entrenado con scripts modificados del repositorio llama2.c de Andrej Karpathy. No se especifican el numero de capas, dimensiones de atencion, tipo de normalizacion, funcion de activacion ni el esquema de atencion (por ejemplo, si emplea RoPE o atencion agrupada por consultas).

El entrenamiento se realizo desde cero sobre 10.000 millones de tokens. El corpus combina texto en ingles con texto en seis lenguas de Africa Oriental, y estas ultimas representan cerca del 90 % del total. No se detalla la proporcion exacta por idioma, la procedencia de los datos, el proceso de filtrado ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco hay informacion sobre el uso de decodificacion especulativa u otras optimizaciones de inferencia. La model card remite a un white paper en Zenodo para obtener detalles tecnicos adicionales.

## Capacidades

- Generacion de texto autoregresiva en ingles y en seis lenguas de Africa Oriental.
- Modelo base, sin ajuste por instrucciones: no esta optimizado para seguir ordenes ni para mantener un formato conversacional.
- Capacidad multilingue centrada en suajili, luganda, luo, amharico, somali y kinyarruanda, con el ingles como lengua cooficial del corpus.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- No se documenta una ventana de contexto concreta.

## Casos de uso

- Ajuste fino para tareas de clasificacion de texto en lenguas de Africa Oriental: al ser un modelo base de 110M de parametros, puede adaptarse con LoRA o ajuste completo en una unica GPU para tareas como analisis de sentimiento o deteccion de temas en suajili o luganda.
- Generacion de texto en entornos con recursos limitados: su tamano permite ejecutarlo en CPU o en GPU de gama baja, lo que resulta adecuado para prototipos, aplicaciones educativas o despliegues en dispositivos con poca memoria.
- Investigacion sobre modelos de lenguaje de bajo coste: sirve como punto de partida para estudiar el comportamiento de arquitecturas Llama a escala reducida y comparar curvas de aprendizaje con otros modelos de 100M de parametros.
- Desarrollo de asistentes basicos en lenguas africanas: tras un ajuste por instrucciones, podria emplearse en tareas de autocompletado, resumen o reformulacion de textos en contextos donde no existen modelos especializados.
- Traduccion asistida de bajo coste: aunque no se documenta un rendimiento especifico en traduccion, el entrenamiento multilingue lo hace candidato para experimentos de traduccion entre ingles y las lenguas del corpus.
- Base para modelos especializados en dominios locales: su licencia Apache 2.0 y su reducido tamano facilitan el ajuste por parte de desarrolladores que necesiten modelos para dominios concretos (agricultura, sanidad o administracion publica) en lenguas de Africa Oriental.
- Evaluacion comparativa de tecnicas de entrenamiento: los scripts derivados de llama2.c permiten reproducir y modificar el proceso de entrenamiento para investigar sobre tokenizacion, mezcla de datos o inicializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,44 GB solo para pesos, mas el overhead de activaciones y el contexto.
- VRAM estimada en fp16 o bf16: aproximadamente 0,22 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,11 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,06 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o superiores) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe holgadamente en GPU consumer, incluso en equipos con 4 GB de VRAM o en portatiles sin GPU dedicada.
- Opciones de despliegue: al estar en formato safetensors y seguir arquitectura Llama, es compatible con frameworks como Hugging Face Transformers, llama.cpp (previa conversion a GGUF) y Ollama (previa conversion), aunque no se documenta oficialmente ningun pipeline de despliegue.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, se espera una generacion de decenas de tokens por segundo en GPU consumer y de pocos tokens por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BULaMU-3-110M-Base | 109,5M | no disponible | Ingles y 6 lenguas de Africa Oriental | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.100M | 2.048 tokens | Ingles principalmente | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | Ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32.768 tokens | Multilingue (mas de 29 idiomas) | Apache 2.0 | Hugging Face |

La comparativa se basa en modelos de tamano reducido ampliamente conocidos. BULaMU-3-110M-Base destaca por su especializacion en lenguas de Africa Oriental, pero carece de documentacion publica sobre contexto, benchmarks y proceso de ajuste, a diferencia de los modelos de referencia citados.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a ordenes directas ni mantiene conversaciones estructuradas.
- Sesgos conocidos: no se documentan, pero el corpus esta dominado por lenguas de Africa Oriental (cerca del 90 %), lo que puede sesgar las respuestas hacia ese contexto linguistico y cultural.
- Riesgo de alucinacion: como cualquier modelo de 110M de parametros entrenado con 10.000 millones de tokens, la probabilidad de generar contenido incorrecto o incoherente es alta, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el soporte de ingles puede ser inferior al de las lenguas africanas por la distribucion del corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y la atribucion.
- Caveats para produccion: la ausencia de benchmarks, de documentacion sobre tokenizador y de hiperparametros dificulta evaluar su idoneidad en entornos productivos; se recomienda validar el modelo en la tarea concreta antes de desplegarlo.
- El repositorio tiene muy pocas descargas (39) y ningun like, lo que sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.
- No se documenta el pipeline de la tarea en el Hub, lo que puede complicar la carga automatica con Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mwebazarick/BULaMU-3-110M-Base
- White paper en Zenodo: https://zenodo.org/records/17271688
- Repositorio llama2.c de Andrej Karpathy: https://github.com/karpathy/llama2.c
- Cuenta de X del autor: https://x.com/MwebazaRick
