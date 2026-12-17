# ExclusiveMoviesOfficial/Yi-34B-Chat

## Resumen

Yi-34B-Chat es un modelo de lenguaje conversacional de 34.388.917.248 parametros desarrollado originalmente por 01.AI y entrenado desde cero como un LLM bilingue (ingles y chino) sobre un corpus multilingue de 3 billones (3T) de tokens. Esta ficha corresponde a una copia de los pesos de `01-ai/Yi-34B-Chat` en la revision `cf02cb50f2a03dead2fe205766a1c5598a90bf80`, republicada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD.) bajo licencia Apache 2.0; el repositorio no ha sido entrenado, ajustado ni evaluado por este publicador, y sus 23 archivos son identicos byte a byte a los del repositorio original.

El modelo emplea una arquitectura transformer densa con 34.4B de parametros y una ventana de contexto de 4K tokens en la version estandar (con extension a 200K disponible en variantes posteriores de la familia). Su relevancia radica en que fue, en el momento de su publicacion, uno de los modelos abiertos de mayor rendimiento en tareas de razonamiento, comprension lectora y conversacion: la model card original reporta que Yi-34B-Chat alcanzo el segundo puesto en el leaderboard de AlpacaEval, solo por detras de GPT-4 Turbo.

Al tratarse de una republicacion no modificada, esta ficha describe las capacidades y limitaciones del modelo original de 01.AI, no las de un modelo derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), familia Llama |
| Parametros totales | 34.388.917.248 (34,4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en la version estandar (la familia Yi soporta extension hasta 200K en variantes posteriores) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (la model card enlaza a una seccion de cuantizacion del proyecto Yi) |
| Idiomas soportados | Bilingue: ingles y chino (segun la model card original) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (68,8 GB en el repositorio) |

## Arquitectura y entrenamiento

Yi-34B-Chat es un transformer decoder-only denso de 34.4B de parametros, compatible con la arquitectura Llama (tag `llama` en el Hub). Fue entrenado desde cero por 01.AI sobre un corpus multilingue de 3 billones de tokens, con enfasis en ingles y chino. La model card original lo describe como un modelo bilingue orientado a comprension del lenguaje, razonamiento de sentido comun y comprension lectora.

La version Chat incorpora un ajuste posterior al preentrenamiento para alineacion conversacional; la model card no detalla en la informacion disponible la composicion exacta del dataset de instrucciones ni si se emplearon tecnicas concretas de RLHF o DPO. El informe tecnico de la familia Yi esta disponible en arXiv (2403.04652). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino con formato conversacional (multi-turno).
- Razonamiento y comprension lectora, con buen rendimiento reportado en benchmarks de la familia Yi.
- Generacion de codigo y matematicas (capacidades estandar de un LLM de 34B; sin datos especificos en la informacion disponible).
- Soporte de conversacion multi-turno mediante plantilla de chat propia del modelo.
- Capacidades bilingues ingles-chino; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional bilingue ingles-chino: el modelo puede gestionar dialogos multi-turno con hasta 4.096 tokens de contexto, adecuado para atencion al cliente o soporte en entornos donde se mezclan ambos idiomas.
- Generacion y resumen de documentos en chino e ingles: su entrenamiento sobre 3T tokens multilingues lo hace util para resumir informes, articulos o correos en ambos idiomas.
- Razonamiento de sentido comun y comprension lectora: tareas de question answering sobre textos largos dentro de la ventana de 4K tokens, como extraccion de informacion de contratos o documentacion tecnica.
- Chatbot de proposito general autoalojado: al publicarse bajo Apache 2.0, puede desplegarse en infraestructura propia sin coste de licencia para productos comerciales.
- Generacion de texto creativo y redaccion asistida: la model card incluye ejemplos de continuacion narrativa, lo que indica capacidad para tareas de escritura creativa.
- Base para fine-tuning especifico de dominio: al ser un modelo denso de 34B con pesos safetensors y licencia permisiva, es candidato para ajuste fino en tareas verticales (legal, sanitario, financiero) en ingles o chino.
- Evaluacion comparativa de modelos: util como referencia de la familia Yi en experimentos academicos de evaluacion de LLM abiertos.

## Benchmarks y rendimiento

La model card original menciona que Yi-34B-Chat alcanzo el segundo puesto en el leaderboard de AlpacaEval, por detras de GPT-4 Turbo y por delante de GPT-4, Mixtral y Claude. No se han proporcionado en la informacion disponible las cifras concretas de MMLU, HumanEval, GSM8K u otros benchmarks de la tabla de resultados del proyecto Yi.

| Benchmark | Resultado | Notas |
|---|---|---|
| AlpacaEval | 2.o puesto (fecha no especificada) | Segun la model card original de 01.AI; por detras de GPT-4 Turbo |
| MMLU | No disponible | |
| HumanEval | No disponible | |
| GSM8K | No disponible | |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 68-70 GB, por lo que requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o reparto en varias GPU.
- En cuantizacion de 8 bits: aproximadamente 34-36 GB de VRAM; cabe en una A100 40GB o en dos RTX 4090 de 24 GB.
- En cuantizacion de 4 bits: aproximadamente 18-20 GB de VRAM; cabe en una RTX 4090 de 24 GB.
- GPU recomendadas: A100 80GB, H100 80GB para precision completa; A100 40GB o configuraciones multi-GPU para 8 bits; RTX 4090 para 4 bits.
- Opciones de despliegue mencionadas en la model card original: pip, Docker, llama.cpp, conda-lock y demo web; el ecosistema Yi enlaza ademas con soluciones de serving, cuantizacion y fine-tuning de terceros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat (01.AI) | 34,4B | 4K (estandar) | Apache 2.0 | Hugging Face, ModelScope, WiseModel | Bilingue ingles-chino; 2.o en AlpacaEval segun su model card |
| Yi-34B-Chat (esta copia) | 34,4B | 4K (estandar) | Apache 2.0 | Hugging Face (ExclusiveMoviesOfficial) | Copia byte a byte del original; 89 descargas, 0 likes |
| Mixtral 8x7B Instruct | 46,7B (12,9B activos) | 32K | Apache 2.0 | Hugging Face | MoE; comparado en la model card original como superado por Yi-34B-Chat en AlpacaEval |
| Llama 2 34B / 70B Chat | 34B / 70B | 4K | Llama 2 Community License | Hugging Face | Alternativa de tamano similar con licencia mas restrictiva |

No se dispone de datos de benchmarks detallados para una comparativa numerica rigurosa en la informacion proporcionada.

## Limitaciones y advertencias

- Esta ficha describe una republicacion no oficial: el publicador no ha entrenado, ajustado ni evaluado el modelo, y no respalda las afirmaciones de la model card original.
- La ventana de contexto estandar es de solo 4.096 tokens, insuficiente para tareas que requieran documentos largos sin tecnicas de extension.
- El soporte de idiomas se limita a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion inherente a los LLM de esta generacion; no se documentan mecanismos de mitigacion especificos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se recomienda evaluar sesgos antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una copia de terceros conviene verificar la procedencia de los pesos frente al repositorio original `01-ai/Yi-34B-Chat`.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene un numero muy bajo de descargas (89) y 0 likes, lo que sugiere escasa validacion por parte de la comunidad; se recomienda usar el repositorio original de 01.AI como fuente preferente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat
- Repositorio original: https://huggingface.co/01-ai/Yi-34B-Chat
- Organizacion 01.AI en Hugging Face: https://huggingface.co/01-ai
- Repositorio GitHub del proyecto Yi: https://github.com/01-ai/Yi
- Informe tecnico Yi (arXiv 2403.04652): https://arxiv.org/abs/2403.04652
- Referencias arXiv adicionales de la model card: https://arxiv.org/abs/2311.16502 y https://arxiv.org/abs/2401.11944
- ModelScope: https://www.modelscope.cn/organization/01ai/
- WiseModel: https://wisemodel.cn/organization/01.AI
- Discord del proyecto: https://discord.gg/hYUwWddeAu
