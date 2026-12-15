# mattbucci/North-Mini-Code-1.0-AWQ

## Resumen

North-Mini-Code-1.0-AWQ es una cuantización INT4 (AWQ, W4A16, group size 128) del modelo CohereLabs/North-Mini-Code-1.0, un modelo MoE de 30.000 millones de parámetros totales y 3.000 millones activos orientado a generación de código y uso agéntico, desarrollado por Cohere Labs. La cuantización la firma mattbucci y reduce el peso en disco de 57 GB (BF16) a 16 GB, lo que permite servir el modelo con contexto completo de 256K en dos RTX 3090 con tensor parallelism 2.

El modelo base emplea la arquitectura Cohere2MoeForCausalLM: 49 capas, 128 expertos con top-8, atención con ventana deslizante de 4096 en tres de cada cuatro capas y una ventana efectiva de 262.144 tokens. Incorpora modo de razonamiento (etiquetas think) y tool calling, dos capacidades relevantes para pipelines de agentes de código.

Esta build AWQ está pensada para despliegues con recursos limitados: mantiene routers y `lm_head` en BF16 mientras cuantiza las 18.631 capas lineales, y se distribuye bajo licencia Apache 2.0. Es relevante porque demuestra que un modelo de código de 30B con contexto de 256K puede ejecutarse en hardware consumer de gama alta sin degradar de forma apreciable las métricas medidas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cohere2MoeForCausalLM (transformer MoE, 49 capas, 128 expertos top-8, ventana deslizante 4096 en 3 de cada 4 capas) |
| Parámetros totales | ~30B |
| Parámetros activos | ~3B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | INT4 AWQ (W4A16, group size 128, layout AWQ-Marlin); base BF16 disponible por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportado vía compressed-tensors y convertido a AWQ nativo) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 49 capas y 128 expertos por capa, de los cuales se activan los 8 mejores (top-8). Tres de cada cuatro capas usan atención de ventana deslizante de 4096 tokens, lo que reduce el coste computacional en contextos largos manteniendo una ventana total de 262.144 tokens. El modelo incorpora modo de razonamiento con etiquetas think y soporte de tool calling, lo que lo sitúa en la categoría de modelos de código agénticos.

La cuantización AWQ se calibró desde el modelo base BF16 con GPTQ sobre 1.024 filas de hasta 4.096 tokens (1,09 millones de tokens) renderizadas con la plantilla de chat del propio modelo. La composición aproximada por número de tokens es: un cuarto de código, un tercio de trazas de razonamiento, un cuarto de llamadas a herramientas con resultados y el resto de matemáticas y conversación. Todos los expertos ven todos los tokens de calibración. Se cuantizan las 18.631 capas lineales; `lm_head` (atado al embedding) y los routers permanecen en BF16. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de código en múltiples lenguajes (según la composición de calibración, con especial énfasis en código).
- Razonamiento con modo de pensamiento explícito (etiquetas think separadas limpiamente en la evaluación del autor).
- Tool calling y seguimiento de resultados de herramientas en turnos multi-paso.
- Uso agéntico con contexto largo: el autor valida una escalera de tool-use agéntico de 256K con 21 niveles y tres semillas, hasta 245.172 tokens reales de prompt.
- Razonamiento matemático y conversación general (presentes en el conjunto de calibración).
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).

## Casos de uso

- **Asistente de código en IDE o CLI**: el modelo puede generar y completar código con contexto de hasta 262K tokens, lo que permite incluir repositorios completos o múltiples ficheros en el prompt. La cuantización AWQ lo hace viable en dos RTX 3090.
- **Agentes de código multi-paso**: con tool calling y modo de razonamiento, puede planificar ediciones, invocar herramientas (ejecución de tests, búsqueda en el repositorio) y procesar sus resultados. El autor valida cadenas agénticas de hasta 245K tokens de prompt.
- **Revisión y refactorización de repositorios grandes**: la ventana de 256K permite cargar ficheros extensos o varios módulos y detectar inconsistencias entre ellos, algo inviable con modelos de contexto corto.
- **Generación de tests y documentación**: el modelo puede producir tests unitarios y documentación a partir del código fuente incluido en el contexto, con la ventaja de mantener coherencia entre ficheros relacionados.
- **Atención al desarrollador en pipelines de CI/CD**: integrado vía SGLang con tool calling, puede analizar fallos de build, proponer parches y verificar resultados de tests dentro de un flujo automatizado.
- **Migración y traducción entre lenguajes de programación**: con el código origen y las convenciones del destino en el prompt, el modelo puede traducir módulos completos manteniendo el contexto de dependencias.
- **Análisis de logs y trazas de error**: la ventana de 262K permite incluir trazas largas o miles de líneas de log; conviene usar la temperatura recomendada (1.0, top-p 0.95) para evitar bucles en contextos de baja entropía.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el stack de referencia (SGLang v1.0.0 con parches, 2x RTX 3090, TP=2):

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 30/30 | Subconjunto de la evaluación fleet del repositorio |
| HumanEval | 20/20 | Subconjunto de la evaluación fleet del repositorio |
| Escalera agéntica 256K | 21/21 niveles, 3 semillas | Hasta 245.172 tokens reales de prompt; misma sonda y ajustes que la build FP8 de referencia |
| Auditoría de escala | 18.631 tensores, 0 marcados | — |

Rendimiento de decodificación (un usuario, según el autor):

| Longitud de entrada | Tokens/s |
|---|---|
| 1K | 284 |
| 32K | 171 |
| 65K | 125 |
| 131K | 81 |
| 262K | 47 |

No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: ~16 GB de pesos en disco en INT4 AWQ; en inferencia con KV cache para contexto largo se necesita bastante más. El autor lo sirve con 2x RTX 3090 (24 GB cada una) a TP=2 con contexto completo de 262K.
- **GPU recomendadas**: 2x RTX 3090 (configuración validada por el autor); una sola GPU de 24 GB podría alojar los pesos pero no el contexto completo de 256K. GPUs de datacenter (A100, H100) son compatibles en principio, aunque no se han medido en la documentación.
- **Consumer GPU**: sí, en dos RTX 3090; en una sola GPU consumer de 24 GB caben los pesos pero con contexto reducido.
- **Opciones de despliegue**: SGLang v1.0.0 con la serie de parches del repositorio del autor (el parche 106 es obligatorio: sin la selección de RMSNorm y el arreglo de ventana deslizante el modelo falla en profundidad). El formato AWQ-Marlin es compatible con vLLM; no se documentan otras opciones.
- **Latencia y throughput**: 284 tok/s a 1K, 171 a 32K, 125 a 65K, 81 a 131K y 47 a 262K tokens de entrada, con un solo usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| North-Mini-Code-1.0-AWQ | 30B totales / 3B activos | 256K | Apache 2.0 | Hugging Face (esta build) | INT4 AWQ, 16 GB en disco |
| CohereLabs/North-Mini-Code-1.0 (BF16) | 30B totales / 3B activos | 256K | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, 57 GB en disco |
| Build FP8 de referencia | 30B totales / 3B activos | 256K | no disponible | no disponible | Usada por el autor como referencia en la escalera agéntica 256K |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Muestreo recomendado obligatorio**: usar temperatura 1.0 y top-p 0.95. Con temperatura 0 en contextos de baja entropía (una frase repetida o miles de registros casi idénticos), el modelo rechaza, entra en bucles en su razonamiento o devuelve el registro equivocado a partir de ~65K tokens. No se midió si el modelo base BF16 se comporta igual.
- **Dependencia de parches de SGLang**: el parche 106 del repositorio del autor es imprescindible; sin él, el modelo responde a prompts cortos pero falla en profundidad.
- **Experto degenerado**: el experto 6 de la capa 10 tiene 559 de sus 768 neuronas a ~1e-16 en el modelo base; esos bloques llevan escalas cero en la cuantización por diseño.
- **Inconsistencia de configuración**: `config.json` conserva `first_k_dense_replace` del modelo base junto al campo más reciente `mlp_layer_types`; SGLang lee el primero.
- **Riesgo de alucinación**: no se han publicado evaluaciones específicas de alucinación; como modelo de código, puede generar APIs o funciones inexistentes.
- **Idiomas**: no se especifican los idiomas soportados; la evaluación se centra en código y trazas en inglés presumiblemente, pero no está confirmado.
- **Licencia**: Apache 2.0, permite uso comercial con atribución; verificar los términos del modelo base CohereLabs/North-Mini-Code-1.0.
- **Cuantización**: la pérdida de precisión INT4 puede afectar tareas sensibles; no hay comparativa publicada frente al BF16 en benchmarks completos.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/mattbucci/North-Mini-Code-1.0-AWQ
- Modelo base: https://huggingface.co/CohereLabs/North-Mini-Code-1.0
- Repositorio de receta y stack de serving: https://github.com/mattbucci/2x-3090-GA102-300-A1-sglang-inference
