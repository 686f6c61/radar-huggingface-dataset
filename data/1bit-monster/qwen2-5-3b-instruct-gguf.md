# 1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF

## Resumen

Qwen2.5-3B-Instruct-GGUF es un espejo (re-host) del archivo cuantizado Q4_K_M que Qwen publicó para su modelo Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.397 millones de parámetros desarrollado por el equipo Qwen de Alibaba Cloud. El repositorio no contiene una cuantización propia: el autor, 1bit-MONSTER, redistribuye los bytes originales de Qwen sin modificarlos, con el objetivo de medir su rendimiento dentro del motor de inferencia 1bit sobre hardware Strix Halo.

La relevancia de esta ficha es doble. Por un lado, documenta un checkpoint pequeño y eficiente (3B parámetros, contexto nativo de 32.768 tokens, capacidad multilingüe y soporte de tool calling) apto para equipos de consumo. Por otro, el propio autor advierte de que la calidad del archivo Q4_K_M queda por debajo de su umbral interno: solo un 88,3 % de coincidencia en top-1 frente al BF16 original, con una divergencia KL media de 0,0549, cuando su criterio para una cuantización publicitada es del 95 %.

Un detalle crítico para producción es la licencia: a diferencia de la mayoría de tamaños de la familia Qwen2.5, el checkpoint de 3B se distribuye bajo la Qwen Research License, no bajo Apache 2.0. Esto restringe el uso a investigación y evaluación, y exige una licencia comercial separada de Alibaba Cloud para cualquier despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (contexto nativo de Qwen2.5-3B-Instruct; no verificado en este repo) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | no disponible (la familia Qwen2.5 es multilingue; la model card de este repo no lo detalla) |
| Licencia | Qwen Research License (qwen-research); uso no comercial |
| Formato de pesos | GGUF |
| Tamano del repo | 2,1 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Revision del espejo | Qwen/Qwen2.5-3B-Instruct-GGUF@7dabda4d13d513e3e842b20f0d435c732f172cbe |
| Descargas / likes | 143 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la generación Qwen2.5, con 3.397 millones de parámetros. La model card de este repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (SFT, RLHF o DPO); esa información corresponde a la documentación oficial de Qwen y no se incluye aquí.

La contribución técnica de este repositorio es la medición de la cuantización, no el entrenamiento. El autor evaluó el archivo Q4_K_M frente al BF16 del modelo base sobre 16 ventanas de 512 tokens de wikitext-2, en CPU, obteniendo un 88,3 % de coincidencia en top-1 y una divergencia KL media de 0,0549. Su conclusión explícita es que, para priorizar calidad, conviene usar un GGUF Q8_0 o superior de este mismo modelo. Adicionalmente, el repositorio documenta cifras de rendimiento del motor 1bit en Strix Halo con backend Vulkan (2995 tok/s en prefill de 512 tokens y 91,7 tok/s en generación de 128 tokens), aunque esas mediciones corresponden a un backend ya retirado y están pendientes de re-medición en la ruta HRX GPU.

## Capacidades

- Generación de texto conversacional multi-turno, con formato instruct.
- Razonamiento y resolución de problemas de complejidad media, acorde a un modelo de 3B parámetros.
- Generación y explicación de código, incluyendo tareas de programación básicas e intermedias.
- Aritmética y problemas matemáticos de varios pasos.
- Soporte de tool calling y function calling, heredado de Qwen2.5-3B-Instruct.
- Capacidad multilingüe (la familia Qwen2.5 cubre decenas de idiomas; el detalle exacto no figura en esta model card).
- Integración con el motor 1bit mediante el comando `1bit serve` con ruta de dispositivo HRX GPU.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- **Prototipado rápido en local**: cargar el GGUF Q4_K_M en un portátil o mini-PC con el motor 1bit permite validar prompts, plantillas de chat y flujos conversacionales antes de escalar a un modelo mayor, con un consumo de disco de solo 2,1 GB.
- **Asistente de documentación técnica**: el modelo puede responder preguntas sobre APIs y guías internas en conversaciones multi-turno, aprovechando su ventana de contexto de 32.768 tokens para incluir fragmentos extensos de documentación.
- **Generación de código en herramientas de desarrollo**: con soporte de tool calling, puede integrarse en asistentes de IDE o scripts de automatización para completar funciones, generar tests unitarios o explicar fragmentos de código.
- **Extracción de datos estructurados**: convertir correos, tickets o textos libres en JSON con campos definidos, una tarea en la que los modelos de 3B bien alineados ofrecen una relación coste/calidad razonable.
- **Clasificación y enrutado de consultas**: usar el modelo como clasificador de intenciones o como router previo a un modelo mayor, reduciendo el coste por petición en pipelines de atención al cliente.
- **Evaluación de cuantizaciones y motores de inferencia**: este repositorio está pensado precisamente para medir la fidelidad de Q4_K_M frente a BF16 y comparar el rendimiento de motores como llama.cpp o el propio motor 1bit sobre hardware de consumo.
- **Investigación académica sobre eficiencia**: al ser un checkpoint pequeño y con licencia de investigación, es adecuado para experimentos de destilación, evaluación de sesgos o estudios de alineación en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización y de velocidad del motor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 88,3 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| Divergencia KL media vs BF16 | 0,0549 | mismas condiciones |
| Umbral interno del autor | 95 % | criterio para una cuantización "publicitada" |
| Prefill (pp512) | 2995 tok/s | Strix Halo, backend Vulkan (retirado) |
| Generación (tg128) | 91,7 tok/s | Strix Halo, backend Vulkan (retirado) |

## Requisitos de hardware

- **VRAM estimada**: el archivo Q4_K_M ocupa 2,1 GB en disco; en inferencia se necesitan aproximadamente 2,5-3,5 GB de memoria considerando la caché KV para contextos moderados. Con contexto completo de 32.768 tokens, la caché KV puede añadir varios GB adicionales.
- **GPU de consumo**: cabe holgadamente en cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070), y también en sistemas con memoria unificada como Strix Halo o Apple Silicon.
- **GPU de datacenter**: funciona en A100, H100 o L40S, pero el modelo está claramente sobredimensionado para ese hardware; su uso típico es en equipos locales.
- **Opciones de despliegue**: llama.cpp, Ollama, el motor 1bit (`1bit serve -m ... --device hrx`) y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors.
- **Latencia y throughput**: las únicas cifras publicadas son las de Strix Halo con backend Vulkan (2995 tok/s de prefill y 91,7 tok/s de generación), ya obsoletas. En una RTX 4090 se espera un rendimiento sustancialmente superior, pero no hay mediciones publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (este repo, Q4_K_M) | 3,4B | 32.768 | Qwen Research (no comercial) | GGUF | Fidelidad top-1 del 88,3 % vs BF16 |
| Qwen2.5-3B-Instruct-GGUF (original de Qwen) | 3,4B | 32.768 | Qwen Research | GGUF (varias cuantizaciones) | Fuente del archivo re-alojado; incluye Q8_0 y superiores |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Contexto mucho mayor; licencia con restricciones de uso |
| Phi-3.5-mini Instruct | 3,8B | 128.000 | MIT | safetensors, GGUF | Licencia permisiva; orientado a razonamiento y código |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de calidad entre estos modelos.

## Limitaciones y advertencias

- **Licencia no comercial**: el checkpoint de 3B usa la Qwen Research License, no Apache 2.0. Cualquier uso comercial requiere una licencia separada de Alibaba Cloud. Es el principal obstáculo para producción.
- **Calidad de cuantización por debajo del umbral**: el propio autor desaconseja Q4_K_M para aplicaciones sensibles a la calidad y recomienda Q8_0 o superior.
- **Riesgo de alucinación**: como todo modelo de 3B parámetros, tiende a inventar datos en preguntas factuales, especialmente con contexto ambiguo o consultas fuera de su distribución de entrenamiento.
- **Capacidad limitada en tareas complejas**: razonamiento matemático avanzado, cadenas largas de agentes y código de gran envergadura superan con frecuencia las capacidades de un modelo de este tamaño.
- **Sesgos**: no se documentan evaluaciones de sesgo en la información disponible; se deben asumir los sesgos presentes en los datos de entrenamiento de Qwen2.5.
- **Información incompleta en el repositorio**: la model card no detalla idiomas, composición del dataset ni resultados de benchmarks de calidad.
- **Métricas de rendimiento obsoletas**: las cifras de velocidad corresponden a un backend Vulkan ya retirado del motor 1bit y están pendientes de re-medición.
- **Contexto no verificado en este repo**: los 32.768 tokens son el contexto nativo del modelo base, pero la model card de este espejo no lo confirma explícitamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
