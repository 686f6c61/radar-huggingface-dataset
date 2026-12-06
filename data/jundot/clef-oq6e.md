# Jundot/clef-oQ6e

## Resumen

clef-oQ6e es una cuantizacion de precision mixta en formato MLX del modelo Cloudflare/clef, un modelo de decision de 27B de parametros post-entrenado a partir de Qwen/Qwen3.8-27B. Su funcion no es la generacion de texto libre, sino convertir un estado y un esquema de preguntas tipadas en decisiones, devolviendo una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass. Esto lo situa en la categoria de modelos de decision estructurada, no de asistentes conversacionales al uso.

La cuantizacion la firma Jundot mediante la herramienta oQ (oMLX v0.8.0), con un esquema de precision mixta que asigna bits segun la sensibilidad medida de cada capa y aplica un redondeo con matriz de importancia y un refit de escala y sesgo por minimos cuadrados ponderados. El checkpoint resultante ocupa 23,7 GB, con una media efectiva de 6,899 bits por peso en el conjunto completo y 6,700 bits por peso en el backbone de lenguaje.

El modelo conserva el backbone de lenguaje Qwen3.8-27B, el codificador de vision y la cabeza de esquema conjunta (`joint_head.safetensors`), copiada sin cambios del original. Es relevante para quienes necesitan ejecutar localmente en Apple Silicon un modelo de decision multimodal con requisitos de memoria moderados, ya que la cuantizacion reduce el peso del backbone sin tocar la cabeza de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.8-27B + codificador de vision + cabeza de esquema conjunta) |
| Parametros totales | 27.356.728.560 (27,36B en safetensors; 27,485B de pesos logicos segun la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ6e: affine 6-bit grupo 64 (88,097%), affine 8-bit grupo 64 (9,751%), BF16 (2,152%) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `joint_head.safetensors` y `joint_head_config.json` |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decision post-entrenado desde Qwen/Qwen3.8-27B. Mantiene el backbone de lenguaje del modelo original (26,896B de pesos logicos), anade un codificador de vision (0,461B) y una cabeza de esquema conjunta (0,128B) que recibe un estado y un esquema de preguntas tipadas y emite, en un solo forward pass, una distribucion de probabilidad sobre las opciones permitidas de cada pregunta. La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

La innovacion de esta ficha concreta es la cuantizacion. oQ6e mide la sensibilidad de cada capa y reparte bits de forma no uniforme: el 88,1% de los pesos logicos quedan en 6 bits, un 9,75% se preserva en 8 bits y un 2,15% se mantiene en BF16. El redondeo de cada grupo usa una matriz de importancia calculada con 128 muestras de 512 tokens y un refit de escala y sesgo por minimos cuadrados ponderados. La version actual (2026-11-19) se re-cuantizo con el redondeo oQe refinado de oMLX 0.8.0, que reduce el error de cuantizacion al mismo tamano y velocidad. La cabeza de esquema conjunta no se cuantiza: se copia intacta del modelo fuente.

## Capacidades

- Decision estructurada: dado un estado y un esquema de preguntas tipadas, devuelve una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y el checkpoint incluye codificador de vision.
- Razonamiento sobre esquemas tipados: la cabeza conjunta modela las preguntas de forma simultanea, no secuencial.
- Servicio mediante endpoint dedicado: oMLX expone el checkpoint a traves de `POST /v1/systemone`.
- Generacion de texto: heredada del backbone Qwen3.8-27B, aunque la model card no la presenta como capacidad principal.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Clasificacion y enrutamiento de tickets: se define un esquema de preguntas (categoria, urgencia, equipo responsable) y el modelo devuelve la probabilidad de cada opcion en una sola pasada, lo que permite umbrales de confianza y derivacion a revision humana cuando la probabilidad maxima es baja.
- Triage de imagenes en flujos de soporte: al aceptar imagen y texto, puede recibir una captura o foto junto con el estado textual y decidir entre las opciones de un esquema de diagnostico predefinido.
- Extraccion de campos con incertidumbre calibrada: en lugar de generar texto libre, devuelve distribuciones por campo, lo que facilita validacion automatica y deteccion de ambiguedad en documentos.
- Control de calidad en pipelines de anotacion: se usa como segundo anotador probabilístico sobre esquemas fijos y se comparan sus distribuciones con las etiquetas humanas para detectar desacuerdos.
- Decisiones de moderacion con esquema fijo: las politicas se codifican como preguntas tipadas (categoria de infraccion, gravedad, accion) y el modelo emite probabilidades por opcion, auditables y consistentes entre ejecuciones.
- Ejecucion local en Apple Silicon para prototipado: con 23,7 GB en formato MLX y cuantizacion de 6,899 bits por peso, es viable en equipos con memoria unificada amplia, lo que permite iterar sobre esquemas sin depender de infraestructura GPU en la nube.
- Evaluacion de agentes con estado estructurado: se integra como modulo de decision dentro de un bucle de agente, donde el estado se serializa y el esquema define las acciones posibles con sus probabilidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 23,7 GB de almacenamiento en disco y aproximadamente 22,1 GiB de pesos; para inferencia hay que sumar memoria para activaciones y cache, por lo que se recomienda disponer de al menos 32 GB de memoria unificada.
- Al ser un checkpoint MLX, el destino natural es Apple Silicon (serie M). No hay indicacion de soporte para CUDA en la informacion proporcionada.
- GPU dedicadas tipo A100, H100 o RTX 4090: no disponible; el formato MLX no esta pensado para ellas.
- Cabe en equipos consumer Apple con memoria unificada de 32 GB o superior; en configuraciones de 24 GB el margen es muy ajustado.
- Despliegue: oMLX (v0.8.0 o superior), con el endpoint `POST /v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jundot/clef-oQ6e | 27,36B (27,485B logicos) | no disponible | MLX safetensors, 6,899 bits/peso | Apache-2.0 | Cuantizacion de Cloudflare/clef; decision estructurada multimodal |
| Cloudflare/clef | 27B (aprox.) | no disponible | safetensors originales | Apache-2.0 | Modelo fuente sin cuantizar; mayor huella de memoria |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | safetensors | no disponible | Backbone de lenguaje del que deriva clef; no incluye cabeza de decision |

La comparacion con otros modelos de decision estructurada de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para devolver probabilidades sobre un esquema predefinido; no es un asistente general ni debe usarse como tal sin validacion.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez; el riesgo de alucinacion en la generacion de texto heredada del backbone no esta cuantificado.
- La cabeza de esquema conjunta se copia sin cuantizar, pero el backbone si esta cuantizado: la calibracion de las probabilidades puede diferir de la del modelo original y conviene validarla contra Cloudflare/clef antes de produccion.
- La version actual sustituye a cuantizaciones anteriores con redondeo oQe menos refinado; si se dispone de una copia previa, hay que volver a descargarla.
- El formato MLX limita el despliegue a entornos Apple Silicon y a oMLX; no hay ruta documentada para CUDA.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar comportamiento en contextos largos o en castellano.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del modelo base Cloudflare/clef y de Qwen3.8-27B por si imponen condiciones adicionales al uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/clef-oQ6e
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Pull request de mejora de oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento del redondeo oQe: https://github.com/jundot/omlx/pull/5292
