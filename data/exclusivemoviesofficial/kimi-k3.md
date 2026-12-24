# ExclusiveMoviesOfficial/Kimi-K3

## Resumen

Kimi K3 es un modelo de lenguaje multimodal nativo de tipo agente, publicado con pesos abiertos por Moonshot AI. Con 2,8 billones de parámetros totales y 104.000 millones activos, se presenta como el primer modelo abierto de la clase de 3 billones de parámetros. Su arquitectura se apoya en Kimi Delta Attention (KDA) y Attention Residuals (AttnRes), con un esquema MoE de alta dispersión (Stable LatentMoE) que activa 16 de 896 expertos por token.

El modelo incorpora visión nativa y una ventana de contexto de un millón de tokens, lo que le permite operar sobre repositorios extensos, sesiones largas de ingeniería y flujos de trabajo agénticos con supervisión humana mínima. Según la model card, logra una mejora aproximada de 2,5 veces en eficiencia de escalado respecto a Kimi K2.

Esta ficha corresponde a la réplica publicada por el usuario ExclusiveMoviesOfficial en Hugging Face (ID `ExclusiveMoviesOfficial/Kimi-K3`), no al repositorio oficial de Moonshot AI. Es relevante ahora por su condición de modelo frontera con pesos abiertos bajo la licencia Kimi K3, aunque la réplica presenta señales de riesgo que conviene evaluar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Kimi Delta Attention (KDA) y Attention Residuals (AttnRes); 93 capas, 1 capa densa, composicion de atencion 69 KDA + 24 Gated MLA |
| Parametros totales | 2,8 T |
| Parametros activos | 104 B (16 de 896 expertos por token) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`), `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3-license (etiqueta `license:other`) |
| Formato de pesos | safetensors (repo de 1561,0 GB) |

Otros datos de arquitectura recogidos en la model card: dimension oculta de atencion 7168, 96 cabezas de atencion, dimension latente MoE 3584 y dimension oculta por experto 3072.

## Arquitectura y entrenamiento

Kimi K3 es un transformer de tipo MoE con dos innovaciones principales declaradas por el autor: Kimi Delta Attention (KDA), un mecanismo de atencion lineal que sustituye a la atencion clasica en 69 de las 93 capas, y Attention Residuals (AttnRes), un esquema de conexiones residuales sobre la atencion. Las 24 capas restantes emplean Gated MLA. El enrutado de expertos sigue el marco Stable LatentMoE, que activa 16 de los 896 expertos por token y trabaja sobre una dimension latente de 3584, lo que reduce el coste computacional frente a un MoE denso equivalente.

El modelo es multimodal nativo: procesa texto, imagen y video dentro del mismo modelo, con pipeline `image-text-to-text`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan en la informacion disponible innovaciones como decodificacion especulativa. Si figura un informe tecnico enlazado (`k3_tech_report.pdf`) que podria contener esos detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de largo alcance, orientado a tareas de codigo, trabajo de conocimiento e investigacion.
- Codificacion de largo horizonte: sesiones de ingenieria prolongadas, navegacion de repositorios masivos y orquestacion de herramientas de terminal, segun la model card.
- Multimodalidad nativa: comprension conjunta de texto, imagenes y video en el mismo modelo.
- Contexto de 1.000.000 tokens, adecuado para documentos y codigo de gran extension.
- Flujos agénticos y razonamiento multi-paso, con capacidad declarada de operar con supervision humana minima.
- Produccion de artefactos interactivos: visualizaciones, widgets, dashboards, diseno de movimiento y edicion de video.
- Aplicaciones declaradas en desarrollo de kernels de GPU, compiladores, desarrollo de videojuegos con vision en el bucle, CAD y diseno de chips.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Ingenieria de software sobre repositorios grandes: el modelo puede sostener sesiones largas de refactorizacion o depuracion navegando un repositorio completo gracias a su ventana de un millon de tokens y a su capacidad de orquestar herramientas de terminal.
- Desarrollo de kernels de GPU y compiladores: la model card cita explicitamente la optimizacion de kernels y el desarrollo de compiladores como tareas donde el modelo mantiene sesiones de ingenieria prolongadas con poca supervision.
- Investigacion automatizada con entregables visuales: a partir de documentos e imagenes, el modelo puede generar informes con visualizaciones interactivas, widgets y dashboards, aprovechando su multimodalidad nativa.
- Analisis de video y edicion asistida: al comprender video dentro del mismo modelo, resulta adecuado para tareas de edicion, descripcion y diseno de movimiento sobre material audiovisual.
- Asistentes agénticos de trabajo de conocimiento: tareas end-to-end que combinan busqueda, sintesis y generacion de artefactos, con razonamiento multi-paso sobre contexto muy largo.
- Diseno asistido (CAD y diseno de chips): la model card menciona estos dominios como aplicaciones del modelo en entornos de ingenieria con vision en el bucle.
- Evaluacion de modelos frontera en investigacion: al publicarse pesos abiertos bajo la licencia Kimi K3, sirve como base para experimentacion academica y comparativas de arquitecturas KDA/AttnRes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta `eval-results` y enlaza un informe tecnico, pero no se han proporcionado cifras concretas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explicitamente de que el recuento de parametros no esta verificado y de que no debe inferirse el tamano de los pesos ni la VRAM a partir de el. El repositorio ocupa 1561,0 GB, dato que refleja el almacenamiento en disco, no la VRAM necesaria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; con 2,8 T de parametros totales y pesos almacenados en 8 bits, no es esperable que quepa en GPU de consumo, pero no se han publicado cifras verificadas.
- Opciones de despliegue: la model card indica `transformers` con `custom_code` y pesos en `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 | 2,8 T | 104 B | 1.000.000 tokens | kimi-k3-license | Pesos abiertos (repo oficial de Moonshot AI y replica analizada) |
| Kimi K2 | no disponible | no disponible | no disponible | no disponible | Mencionado en la model card como referencia de eficiencia de escalado |
| Alternativas de la misma clase (3T abiertos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es la mejora aproximada de 2,5 veces en eficiencia de escalado frente a Kimi K2, sin cifras de benchmarks asociadas. No hay datos suficientes en la informacion proporcionada para comparar rendimiento con otros modelos.

## Limitaciones y advertencias

- Replica no oficial: el repositorio analizado pertenece a `ExclusiveMoviesOfficial`, no a Moonshot AI. La model card y las etiquetas remiten a los enlaces oficiales de Moonshot AI, pero no hay verificacion de que los pesos sean identicos a los originales. Para produccion debe usarse el repositorio oficial.
- Recuento de parametros sin verificar: el propio autor advierte de que no debe inferirse el tamano de los pesos ni la VRAM a partir de la cifra de parametros.
- Riesgo de alucinacion: no cuantificado; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, por lo que no puede confirmarse el comportamiento en castellano.
- Restricciones de licencia: la licencia `kimi-k3-license` (etiqueta `license:other`) no se ha incluido en la informacion proporcionada; deben revisarse sus terminos antes de cualquier uso comercial.
- Detalles de entrenamiento ausentes: sin datos de tokens, composicion del dataset ni etapas de alineacion, la evaluacion de riesgos de datos queda abierta.
- Requisitos de hardware no confirmados: sin cifras verificadas de VRAM, el despliegue en produccion exige una validacion propia del entorno.
- Multimodalidad declarada pero sin evaluaciones publicadas de calidad en vision o video.

## Enlaces

- Hugging Face (replica analizada): https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K3
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Repositorio oficial en Hugging Face: https://huggingface.co/moonshotai/Kimi-K3
- Licencia oficial: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Blog tecnico: https://www.kimi.com/blog/kimi-k3
- Informe tecnico: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Chat: https://www.kimi.com
- Pagina principal de Moonshot AI: https://www.moonshot.ai
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
