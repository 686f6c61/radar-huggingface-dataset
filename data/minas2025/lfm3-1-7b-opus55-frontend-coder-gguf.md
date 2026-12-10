# minas2025/LFM3-1.7B-OPUS55-FRONTEND-CODER-GGUF

## Resumen

LFM3-1.7B-OPUS55-FRONTEND-CODER-GGUF es una distribucion en formato GGUF de un ajuste fino (fine-tune) orientado a programacion y desarrollo frontend del modelo base LiquidAI/LFM3-1.7B, publicado por el usuario minas2025. El modelo ha sido procesado con la tecnica denominada Heretic (un procedimiento de ablacion de direcciones de rechazo, ARA) antes de la conversion a GGUF, y se distribuye con un catalogo amplio de cuantizaciones orientadas a llama.cpp.

El modelo resuelve el caso de uso de generacion de codigo frontend (HTML, CSS, Tailwind, componentes de interfaz) en entornos con recursos limitados, ya que sus 1.728.801.600 parametros totales permiten ejecucion en CPU o en GPUs de consumo. Al derivar de LFM3-1.7B, hereda la arquitectura y licencia del modelo original de LiquidAI, si bien esta ficha no dispone de detalles arquitectonicos especificos del ajuste.

Es relevante por su volumen de descargas (4062 en el momento de la consulta) y por ofrecer una via practica de ejecutar un modelo de codigo pequeno con decenas de variantes de cuantizacion, incluyendo tipos ternarios (TQ1_0, TQ2_0) e importance-matrix (IQ). No obstante, el autor advierte explicitamente de que no es un lider en benchmarks y de que puede alucinar APIs y generar codigo invalido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, F32, Q4_0, Q4_1, Q5_0, Q5_1, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, Q1_0, Q2_0, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL, IQ4_XS, TQ1_0, TQ2_0 |
| Idiomas soportados | en (ingles) |
| Licencia | other (sujeta a la licencia del modelo base y a las licencias de los datos de entrenamiento; esta model card no concede derechos adicionales) |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en el GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni sobre la composicion del dataset de ajuste fino. Lo que si se documenta es el proceso de publicacion: se aplico Heretic ARA (ablacion de direcciones de rechazo) sobre el fine-tune antes de la conversion a GGUF, y tanto el checkpoint FP16 como las cuantizaciones se regeneraron a partir del FP16 ya procesado. El autor indica que la ejecucion de Heretic fue de un solo intento (single-trial) en CPU y con el scoring desactivado.

El ajuste esta orientado a codigo y frontend, y el modelo no ha recibido entrenamiento de seguridad (not safety-tuned). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion (incluyendo tipos IQ con importance matrix y ternarios) y de la plantilla de chat embebida.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Generacion de codigo orientada a frontend: el ejemplo de uso de la model card es la construccion de una barra de navegacion responsive en Tailwind.
- Soporte de cuantizaciones muy agresivas (hasta IQ1_S, Q1_0 y ternarias TQ1_0/TQ2_0), lo que facilita su ejecucion en hardware modesto.
- Plantilla de chat incluida en el propio fichero GGUF, lo que simplifica el uso con llama.cpp.
- Capacidades de tool calling / function calling: no disponible (no se mencionan en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de codigo frontend en local: el modelo puede generar componentes HTML/CSS y utilidades Tailwind a partir de una descripcion en lenguaje natural, ejecutandose en un portatil con llama.cpp y una cuantizacion Q4_K_M, lo que permite prototipado rapido sin conexion.
- Autocompletado y generacion de snippets en editores: gracias a su tamano de 1,7B y a las variantes Q4/Q5, puede integrarse en plugins de editor que necesitan baja latencia en CPU o GPU de consumo.
- Generacion de maquetacion y estilos en pipelines de desarrollo: puede producir fragmentos de interfaz que un desarrollador revise antes de integrar, reduciendo el trabajo repetitivo en tareas de maquetacion.
- Entornos con hardware muy limitado: las cuantizaciones IQ1/IQ2 y ternarias permiten desplegar el modelo en dispositivos con poca memoria, util para demos o entornos embebidos donde no cabe un modelo mayor.
- Experimentacion e investigacion sobre ablacion de rechazo: al estar procesado con Heretic ARA, sirve como caso de estudio de como afecta esta tecnica a un fine-tune de codigo, comparandolo con el modelo base sin procesar.
- Educacion y aprendizaje de frontend: puede usarse como generador de ejemplos de componentes y estilos para que estudiantes los analicen y modifiquen, siempre con revision humana dada la posibilidad de codigo invalido.
- Evaluacion comparativa de cuantizaciones: el amplio catalogo (mas de 30 tipos) permite medir el impacto de cada cuantizacion en la calidad del codigo generado sobre una misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa por tamano, un modelo de 1,7B en F16 ocupa aproximadamente 3,5 GB de pesos, y las cuantizaciones Q4_K_M reducen esa cifra a alrededor de 1 GB, aunque no se confirman cifras exactas en la model card.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPUs de consumo, pero la informacion no especifica modelos concretos.
- Cabe en GPU de consumo: si, por el reducido numero de parametros, si bien no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (documentado en la model card con `llama-cli`); otras opciones como Ollama, vLLM o TGI no se mencionan, aunque el formato GGUF es compatible con ellas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-OPUS55-FRONTEND-CODER-GGUF (este) | 1,73B | no disponible | other | GGUF | Fine-tune de codigo/frontend con Heretic ARA, sin safety tuning |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | no disponible en esta ficha | safetensors y otros | Modelo original de LiquidAI; sin el ajuste de frontend ni el procesado Heretic |
| Alternativas de ~1-2B para codigo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo de 1,7B parametros y no es un lider en benchmarks.
- Puede alucinar APIs y producir codigo invalido; requiere revision humana antes de usarlo en produccion.
- No ha recibido entrenamiento de seguridad (not safety-tuned), y el proceso Heretic elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas no filtradas.
- Idioma limitado al ingles segun la metadata; el rendimiento en castellano no esta documentado.
- Licencia "other": se deben respetar la licencia del modelo base LiquidAI/LFM3-1.7B y las licencias de los datos de entrenamiento; esta model card no concede derechos adicionales. El uso comercial debe verificarse contra la licencia del modelo base.
- El proceso Heretic se ejecuto en un solo intento en CPU con scoring desactivado, lo que limita la validacion del procedimiento.
- El repositorio ocupa 73,2 GB por incluir decenas de cuantizaciones; conviene descargar solo el fichero necesario.
- No se documentan la longitud de contexto ni el dataset de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minas2025/LFM3-1.7B-OPUS55-FRONTEND-CODER-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del fine-tune referenciado en la model card: https://huggingface.co/minas2025/LFM3-1.7B-OPUS55-FRONTEND-CODER-heretic-GGUF
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
