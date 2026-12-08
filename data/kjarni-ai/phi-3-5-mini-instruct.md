# kjarni-ai/Phi-3.5-mini-instruct

## Resumen

Phi-3.5-mini-instruct es un modelo de lenguaje de 3.800 millones de parametros desarrollado por Microsoft, publicado originalmente en 2024 como una actualizacion de Phi-3 Mini. Se trata de un transformer denso (no MoE) entrenado sobre datos sinteticos y web filtrados, con un enfasis explicito en razonamiento, y posteriormente alineado mediante supervised fine-tuning, PPO y DPO. Su ventana de contexto alcanza los 128.000 tokens, lo que lo situa por encima de la media de su categoria de tamano.

El repositorio analizado, kjarni-ai/Phi-3.5-mini-instruct, no introduce cambios en el modelo: los pesos safetensors, la configuracion y el tokenizer son byte a byte identicos a los de microsoft/Phi-3.5-mini-instruct en la revision 2fe192450127e6a83f7441aef6e3ca586c338b77. Lo que aporta este hosting es empaquetar el modelo para que funcione con Kjarni, una libreria nativa (Rust con bindings para Python, C#, C++, Go y CLI) que ejecuta el modelo localmente sin runtime de Python, servidor ni servicio en la nube. Incluye tambien los pesos completos en safetensors (7,6 GB) y una cuantizacion GGUF Q4_K_M (2,4 GB) procedente de bartowski.

La relevancia de esta ficha radica en que permite evaluar el modelo original de Microsoft y, al mismo tiempo, entender el envoltorio de despliegue alternativo que ofrece kjarni-ai. Es un modelo pequeno, con licencia MIT permisiva y con capacidad de ejecucion en CPU gracias a la cuantizacion de 4 bits, lo que lo hace atractivo para entornos con recursos limitados o para prototipado rapido en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3, tipo decoder-only) |
| Parametros totales | 3.821.079.552 (3,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Pesos completos (safetensors) y GGUF Q4_K_M (4 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card indica que es mas fuerte en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Phi-3.5-mini-instruct es un transformer decoder-only denso de 3.800 millones de parametros. Segun la model card del repositorio, se entreno sobre datos sinteticos y web filtrados con un enfoque en razonamiento, y despues se alineo con supervised fine-tuning, PPO y DPO. La model card remite a la ficha original de Microsoft para el detalle completo del dataset, el numero de tokens y las innovaciones tecnicas, por lo que esos datos concretos no estan disponibles en la informacion proporcionada.

El repositorio kjarni-ai no modifica el modelo: mantiene los pesos, la configuracion y el tokenizer originales sin alteracion. La unica innovacion asociada a este hosting es el runtime Kjarni, una libreria nativa que carga los pesos safetensors o el GGUF y ejecuta la inferencia sin dependencia de Python, con soporte opcional de GPU mediante el flag `--gpu` o el parametro `device="gpu"`. La cuantizacion Q4_K_M incluida es la de bartowski, copiada sin cambios.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general, con calidad notable para su tamano.
- Razonamiento matematico y de sentido comun, area en la que la familia Phi-3 puso enfasis durante el entrenamiento.
- Generacion de codigo basica, aunque no es su especialidad principal.
- Capacidad de manejar contextos largos de hasta 128.000 tokens, util para documentos extensos o conversaciones multi-turno.
- Ejecucion local sin servidor: la libreria Kjarni permite invocar el modelo desde CLI, Python, Rust, C#, C++ y Go.
- Soporte de pesos completos y cuantizados, con seleccion mediante flags (`--gguf`, `quantized`) o preferencia de configuracion (`prefer_gguf`).
- Capacidades multilingues limitadas: la model card original indica que es mas fuerte en ingles; no se detallan idiomas adicionales.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Prototipado local en CPU: con los pesos Q4_K_M de 2,4 GB, el modelo se ejecuta en un portatil sin GPU, lo que permite validar ideas de producto o pipelines de NLP antes de invertir en infraestructura.
- Asistente de documentacion tecnica: su ventana de 128.000 tokens permite cargar manuales o repositorios completos y responder preguntas sobre ellos en una sola pasada.
- Generacion de resumenes de documentos largos: informes, actas o articulos que superan la ventana tipica de modelos pequenos se pueden procesar sin trocear en exceso.
- Educacion y tutoria: respuestas conversacionales con razonamiento paso a paso para explicar conceptos, aprovechando el enfasis del modelo en razonamiento.
- Integracion en aplicaciones de escritorio o embebidas: gracias a los bindings nativos de Kjarni (C++, C#, Rust, Go), se puede incrustar el modelo en una app sin depender de un servicio en la nube ni de un runtime de Python.
- Automatizacion de tareas de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en sectores regulados o en prototipos con datos sensibles.
- Chatbot de soporte de baja latencia en hardware modesto: la cuantizacion de 4 bits acelera la generacion en CPU y reduce el consumo de memoria, adecuado para entornos con recursos acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio remite a la ficha original de Microsoft para los datos de evaluacion, pero no los reproduce.

## Requisitos de hardware

- Pesos completos: 7,6 GB en disco; en inferencia en fp16 se estima un consumo de VRAM/RAM en torno a 8-10 GB, dependiendo del backend y del contexto utilizado.
- Pesos Q4_K_M: 2,4 GB en disco; el consumo de memoria se reduce aproximadamente a 3-4 GB, lo que permite ejecucion en CPU.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo completo cabe en GPUs consumer con 12-16 GB de VRAM (por ejemplo, RTX 4070 Ti o superiores) y en GPUs de datacenter como A100 o H100; la version cuantizada cabe en GPUs con 6-8 GB o incluso en CPU.
- Cabe en GPU consumer: si, tanto la version cuantizada como, con margen, la version completa en GPUs de gama alta consumer.
- Opciones de despliegue: la via documentada es la libreria Kjarni (CLI, Python, Rust, C#, C++, Go), con soporte de CPU y GPU. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI, aunque el formato GGUF es compatible con el ecosistema llama.cpp en general.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica cualitativamente que la cuantizacion de 4 bits genera mas rapido en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-3.5-mini-instruct (este repo) | 3,8 mil millones | 128.000 | MIT | safetensors y GGUF en Hugging Face |
| Microsoft Phi-3-mini (predecesor) | 3,8 mil millones | 128.000 | MIT | Hugging Face |
| Modelos de ~3-4B de otras familias (Qwen, Llama) | ~3-4 mil millones | Variable | Variable segun familia | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia. El predecesor Phi-3-mini comparte tamano y contexto; Phi-3.5-mini se presenta como una actualizacion con alineacion adicional (PPO y DPO). Para alternativas de otras familias, los datos concretos no estan disponibles en esta ficha.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar afirmaciones incorrectas con apariencia de veracidad, especialmente en dominios especializados.
- Sesgos: no se documentan en la informacion proporcionada los sesgos conocidos del modelo; la ficha original de Microsoft es la referencia para ese detalle.
- Idioma: el modelo es mas fuerte en ingles; el rendimiento en castellano y otros idiomas no esta cuantificado en la informacion disponible.
- Contexto: aunque soporta 128.000 tokens, el rendimiento practico en contextos muy largos puede degradarse; no hay datos publicados en esta ficha.
- Licencia: MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright y la licencia. El repositorio incluye LICENSE y NOTICE.md de Microsoft.
- Afiliacion: kjarni-ai no esta afiliado ni respaldado por Microsoft; el hosting es un empaquetado independiente.
- Runtime: la ejecucion depende de la libreria Kjarni; no se documentan en la informacion disponible integraciones con otros motores de inferencia, lo que puede limitar la portabilidad.
- Produccion: al ser un modelo de 3,8B, su calidad en tareas complejas de razonamiento o codigo es inferior a la de modelos mucho mayores; conviene validar con evaluaciones propias antes de desplegarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Phi-3.5-mini-instruct
- Modelo original de Microsoft: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Cuantizacion GGUF de bartowski: https://huggingface.co/bartowski/Phi-3.5-mini-instruct-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni (headers y librerias): https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
