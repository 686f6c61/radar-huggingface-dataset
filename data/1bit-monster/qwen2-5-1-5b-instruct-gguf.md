# 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Este repositorio es un espejo (mirror) del archivo GGUF `qwen2.5-1.5b-instruct-q4_k_m.gguf` publicado originalmente por Qwen en `Qwen/Qwen2.5-1.5B-Instruct-GGUF`. El autor, 1bit-MONSTER, no ha cuantizado, convertido ni modificado los bytes del modelo: se limita a rehostear el binario original en la revisión `91cad51170dc346986eccefdc2dd33a9da36ead9` y a añadir mediciones de rendimiento sobre su propio motor de inferencia. El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.777 millones de parámetros de Qwen (Alibaba), ajustado con instrucciones y orientado a conversación.

La relevancia de esta ficha no está en el modelo en sí, que es bien conocido, sino en la advertencia explícita que el autor incluye: la cuantización Q4_K_M de este archivo queda por debajo de su umbral de calidad, con un 87,1 % de coincidencia top-1 (KLD media de 0,0585) frente al BF16 del modelo base, medido sobre 16 ventanas de 512 tokens de wikitext-2. Para uso en producción, el propio autor recomienda emplear un GGUF Q8_0 o superior.

El interés práctico del repositorio es doble: sirve como espejo verificable del GGUF oficial de Qwen y documenta cifras de throughput concretas en hardware AMD Strix Halo (Ryzen AI Max+ 395), un dato poco habitual en la ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. La model card de este repositorio no aporta detalles sobre el entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF/DPO o innovaciones de atención), por lo que esos datos deben consultarse en la documentación oficial de Qwen. Lo que sí documenta esta ficha es el proceso de cuantización: el archivo Q4_K_M procede de la publicación oficial de Qwen y se rehostea sin alteración.

La contribución técnica del repositorio es la medición de calidad de la cuantización. Sobre 16 ventanas de 512 tokens de wikitext-2, en CPU y con fecha 2026-11-29, el archivo Q4_K_M alcanza un 87,1 % de coincidencia top-1 y una divergencia KL media de 0,0585 respecto al BF16 del modelo base. El autor fija su umbral de aceptación en el 95 % de coincidencia top-1 para una cuantización "anunciada", por lo que marca este archivo como por debajo de su baremo. También se documentan cifras de rendimiento en un AMD Ryzen AI Max+ 395 (Radeon 8060S) con el motor llama.cpp del payload de 1bit OS (build `5776842df`, `--device HRX0 -ngl 99`): pp512 de 7.178 ± 135 tok/s y tg128 de 177 ± 0,2 tok/s, medidas con `llama-bench -p 512 -n 128 -r 3`. En 2026-09, con el backend Vulkan del motor (ya retirado), las cifras eran pp512 de 5.198 tok/s y tg128 de 172 tok/s.

## Capacidades

- Generación de texto conversacional multi-turno, al ser un modelo ajustado con instrucciones.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1,78 B parámetros.
- Generación de código y tareas de programación sencillas, herencia de la familia Qwen2.5.
- Capacidades matemáticas elementales, sin garantías en problemas de varios pasos.
- Soporte multilingüe: no confirmado en la información disponible para este repositorio; debe verificarse en la model card de Qwen.
- Tool calling / function calling: no documentado en esta ficha; el modelo base Qwen2.5-Instruct sí lo soporta según su documentación oficial, pero no se confirma aquí.
- Modo thinking, visión o audio: no disponible en esta variante.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue vía Inference Endpoints, sin más detalle.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el archivo Q4_K_M de 1,1 GB de repo cabe en cualquier máquina y permite validar flujos multi-turno antes de invertir en un modelo mayor.
- Despliegue en hardware de gama baja o embebido: con 1,78 B parámetros y cuantización de 4 bits, es viable en CPU y en GPUs integradas, útil para demos offline o entornos sin acelerador dedicado.
- Tareas de clasificación y extracción de información: fine-tuning ligero o prompting para etiquetado de textos, resúmenes cortos y extracción de entidades en pipelines de datos.
- Generación de código asistida en entornos con recursos limitados: autocompletado y explicación de fragmentos en IDE o scripts, aceptando la merma de calidad del Q4_K_M.
- Benchmarking de motores de inferencia: el repositorio incluye cifras reproducibles en Strix Halo que sirven para comparar backends (llama.cpp, Vulkan retirado, HRX) sobre el mismo archivo.
- Verificación de integridad de cuantizaciones: útil como referencia para medir la deriva top-1 y KLD de otras cuantizaciones del mismo modelo base.
- Educación y experimentación: modelo pequeño y con licencia permisiva para cursos, talleres y pruebas de concepto de agentes simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son de calidad de cuantización y de throughput:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,1 % | 16 × 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0585 | misma medición |
| Umbral de calidad del autor | 95 % top-1 | baremo interno para cuantizaciones "anunciadas" |
| pp512 (HRX, Strix Halo) | 7.178 ± 135 tok/s | llama.cpp build `5776842df`, `-ngl 99` |
| tg128 (HRX, Strix Halo) | 177 ± 0,2 tok/s | misma configuración |
| pp512 (Vulkan, retirado) | 5.198 tok/s | medición 2026-09 |
| tg128 (Vulkan, retirado) | 172 tok/s | medición 2026-09 |

## Requisitos de hardware

- VRAM estimada: en torno a 1,1 GB para el archivo Q4_K_M (tamaño del repo), más overhead del contexto y del runtime; cifra exacta no disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el autor mide sobre AMD Ryzen AI Max+ 395 (Radeon 8060S) con el motor HRX.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso iGPU), y también en CPU.
- Opciones de despliegue: llama.cpp (ruta documentada), el motor 1bit (`1bit serve -m ... --device hrx`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, etc.), aunque estos últimos no están verificados en la model card.
- Latencia y throughput: 177 tok/s de generación y 7.178 tok/s de prefill en Strix Halo con HRX; en CPU u otras GPUs las cifras variarán y no están publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-GGUF (Qwen oficial) | 1,78 B | no disponible | Apache 2.0 | GGUF | Fuente original; este repo es un espejo del mismo archivo Q4_K_M |
| Qwen2.5-1.5B-Instruct (BF16) | 1,78 B | no disponible | Apache 2.0 | safetensors | Referencia de calidad frente a la que se mide la cuantización |
| Otras cuantizaciones del mismo modelo (Q8_0 o superior) | 1,78 B | no disponible | Apache 2.0 | GGUF | Recomendadas por el propio autor para uso con calidad |
| Modelos de ~1-2 B de otras familias | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: 87,1 % de coincidencia top-1 frente al BF16, por debajo de su umbral del 95 %. Para producción recomienda Q8_0 o superior.
- El repositorio es un espejo, no una cuantización propia: cualquier problema de calidad del archivo es atribuible a la cuantización Q4_K_M original de Qwen, no al rehost.
- Tamaño reducido (1,78 B parámetros): capacidad limitada de razonamiento complejo, matemáticas avanzadas y código de larga longitud; riesgo elevado de alucinación en dominios especializados.
- Contexto: la longitud de contexto no se especifica en la información disponible; debe consultarse la model card de Qwen antes de asumir ventanas largas.
- Idiomas: no confirmados en esta ficha; el soporte multilingüe debe verificarse en la documentación del modelo base.
- Licencia Apache 2.0: permisiva para uso comercial, heredada del modelo base; no se añaden restricciones adicionales en este repositorio.
- Métricas de rendimiento medidas en un único hardware (Strix Halo) y en una ventana compartida; no son extrapolables a otros entornos.
- Repositorio con muy poca tracción (420 descargas, 1 like) y fechas de creación/actualización futuras respecto a la fecha habitual de consulta; conviene verificar la integridad de los bytes antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
