# goodmai/LFM2.5-8B-A1B-MLX-4bit

## Resumen

LFM2.5-8B-A1B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Liquid AI, disenado especificamente para despliegue en dispositivos de borde ("edge"), incluidos portatiles con Apple Silicon. El modelo combina una arquitectura MoE con un total de 8.467.856.832 parametros, de los cuales solo una fraccion se activa por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Esta ficha concreta documenta la version cuantizada a 4 bits en formato MLX, publicada por el usuario goodmai, que la convierte desde el modelo base oficial de Liquid AI.

La relevancia de este modelo radica en su enfoque hacia la inferencia local: al estar disponible en formato MLX con cuantizacion de 4 bits (group size 64, modo affine) y un tamano de repositorio de 4,9 GB, puede ejecutarse en hardware de consumo como Macs con chip Apple Silicon sin necesidad de GPUs dedicadas de datacenter. Ademas, es un modelo de razonamiento que genera cadenas de pensamiento explicitas antes de la respuesta final, e incluye soporte nativo de function calling.

El modelo soporta nueve idiomas (ingles, arabe, chino, frances, aleman, japones, coreano, espanol y portugues) y se distribuye bajo la licencia LFM Open License v1.0. Su publicacion se acompana de un articulo tecnico (arXiv:2511.23404) y de una entrada de blog de Liquid AI que lo presenta como "asistente personal en tu portatil".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia LFM2.5 (lfm2_moe), transformer con enrutamiento disperso |
| Parametros totales | 8.467.856.832 (8,47 mil millones) |
| Parametros activos | no disponible (el nombre A1B sugiere ~1B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (group size 64, modo affine); puertas de enrutamiento MoE retenidas a 8 bits |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B emplea una arquitectura Mixture of Experts (etiqueta `lfm2_moe`) de la familia LFM2.5 de Liquid AI. La naturaleza MoE implica que, aunque el modelo contiene 8,47 mil millones de parametros totales, solo un subconjunto de expertos se activa por token, lo que reduce el coste computacional de la inferencia en comparacion con un modelo denso del mismo tamano. El nombre "A1B" del modelo base sugiere del orden de 1.000 millones de parametros activos, aunque este dato no se confirma explicitamente en la informacion proporcionada.

Esta version concreta es una conversion a formato MLX realizada con mlx-lm version 0.31.3 a partir del modelo base oficial, cuantizada a 4 bits por peso con group size 64 en modo affine, manteniendo las puertas de enrutamiento MoE a 8 bits para preservar la calidad del enrutamiento. No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo es de tipo razonamiento, por lo que genera cadenas de pensamiento explicitas antes de la respuesta final.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento explicito: al ser un modelo de razonamiento, produce cadenas de pensamiento antes de la respuesta final.
- Soporte de function calling / tool use: permite pasar herramientas a `tokenizer.apply_chat_template(..., tools=...)`.
- Soporte multilingue en nueve idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, espanol y portugues.
- Formato de chat estilo ChatML (con tokens de inicio y fin de turno y de sistema).
- Optimizado para despliegue en dispositivos de borde (edge) y Apple Silicon mediante MLX.
- Capacidades de agentes y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible, aunque el soporte de tool calling y el modo de razonamiento lo hacen viable.

## Casos de uso

- Asistente personal local en portatil: el modelo esta disenado para ejecutarse en un Mac con Apple Silicon mediante MLX, con un peso de 4,9 GB en disco, lo que permite tener un asistente conversacional privado sin conexion a servicios en la nube.
- Generacion de codigo y asistencia en el IDE: el soporte de function calling y el modo de razonamiento permiten integrarlo en herramientas de desarrollo que requieran llamadas a herramientas externas y explicaciones paso a paso.
- Automatizacion de flujos con herramientas: gracias al tool use, puede orquestar llamadas a APIs (calendario, correo, busqueda) en un asistente de escritorio.
- Atencion al cliente multilingue: al cubrir nueve idiomas, puede gestionar conversaciones en espanol, ingles, frances, aleman, portugues, arabe, chino, japones y coreano desde un unico modelo desplegado en local.
- Prototipado e investigacion en entornos sin GPU: la version MLX 4-bit permite experimentar con un MoE de 8,47 mil millones de parametros en hardware de consumo, sin necesidad de infraestructura de datacenter.
- Procesamiento de documentos y resumenes en local: util para flujos que requieran privacidad de datos y no puedan enviar contenido a APIs externas.
- Educacion y tutoria interactiva: el modo de razonamiento explicito hace visible el proceso de pensamiento, lo que resulta util en contextos de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,9 GB de pesos en disco (cuantizacion 4-bit), mas overhead de ejecucion; se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y posteriores) por el uso de MLX; no se especifican GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se confirma compatibilidad con GPUs NVIDIA de consumo en esta version MLX.
- Opciones de despliegue: mlx-lm (Python), Basalt v0.11.0 (aplicacion macOS y CLI en Swift, sin Python), y el espacio de Hugging Face "Run with Basalt".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-MLX-4bit (esta ficha) | 8,47 mil millones (MoE) | no disponible | LFM Open License v1.0 | MLX safetensors 4-bit | Conversion comunitaria de goodmai; orientado a edge |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47 mil millones (MoE) | no disponible | LFM Open License v1.0 | safetensors | Modelo oficial sin cuantizar de Liquid AI |
| LiquidAI/LFM2.5-8B-A1B-MLX-4bit | 8,47 mil millones (MoE) | no disponible | LFM Open License v1.0 | MLX safetensors 4-bit | Conversion oficial de Liquid AI; fuente upstream de esta ficha |

No se dispone en la informacion proporcionada de datos de rendimiento ni de otros modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web, puede reflejar sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; los modelos de razonamiento pueden generar cadenas de pensamiento plausibles pero incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte multilingue se limita a los nueve idiomas listados.
- Restricciones de licencia: la LFM Open License v1.0 es una licencia "other"; deben revisarse los terminos del archivo LICENSE antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Esta es una conversion comunitaria (goodmai) y no la version oficial de Liquid AI; para produccion conviene evaluar la version oficial upstream.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad respecto al modelo base en tareas sensibles.
- El formato MLX limita el despliegue a ecosistema Apple; no es directamente compatible con vLLM, TGI o llama.cpp.
- No se dispone de datos de benchmarks que permitan validar el rendimiento real de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/LFM2.5-8B-A1B-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Conversion oficial MLX upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-MLX-4bit
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-8b-a1b
- Articulo tecnico LFM2: https://arxiv.org/abs/2511.23404
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Documentacion de chat template: https://docs.liquid.ai/lfm/key-concepts/chat-template
- Documentacion de tool use: https://docs.liquid.ai/lfm/key-concepts/tool-use
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Basalt (repositorio): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (web): https://bas-alt.vercel.app
- Espacio Run with Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FLFM2.5-8B-A1B-MLX-4bit&role=chat
