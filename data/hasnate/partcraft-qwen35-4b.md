# hasnate/partcraft-qwen35-4b

## Resumen

PartCraft es un ajuste fino de Qwen3.5-4B especializado en generar programas de CadQuery a partir de peticiones en inglés sobre piezas imprimibles en 3D. Lo desarrolla el usuario independiente hasnate como proyecto de portafolio, y su valor diferencial no está solo en el modelo sino en el método de evaluación: un banco congelado de casos, un juez determinista que ejecuta el código con el kernel OCCT y lo valida con PrusaSlicer, y estadística pareada frente al modelo base.

El modelo recibe una petición corta (por ejemplo, un soporte para un tubo de cobre de 30 mm con ajuste por presión) y devuelve exactamente un bloque Python cuyo valor final es un `Workplane` de CadQuery, o bien una negativa de un párrafo cuando la petición es contradictoria o no construible como un único sólido imprimible. Está entrenado con QLoRA sobre 644 transcripciones curadas y una etapa posterior de DPO con 166 pares de preferencia.

La relevancia práctica es doble: demuestra que un modelo de 4B puede pasar de un 6,0 % a un 62,1 % de ejecución correcta con un ajuste fino pequeño y barato (unas 2,5 horas en una GPU de 16 GB), y documenta de forma inusualmente honesta los errores del propio arnés de evaluación. La longitud de contexto de entrenamiento es de 4096 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptadores LoRA |
| Parametros totales | Aproximadamente 4 mil millones (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | QLoRA nf4 con doble cuantizacion para entrenamiento; pesos publicados en bf16; GGUF no publicado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA y pesos fusionados en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4 mil millones de parámetros, y se ajusta mediante QLoRA con cuantización nf4 de doble cuantización, rango LoRA 32, alpha 64 y aplicación all-linear. El conjunto de entrenamiento consta de 644 filas (3 descartadas por exceder el contexto) que suman 969.725 tokens, de los cuales 467.237 son tokens entrenados (solo turnos del asistente). Se entrenaron 3 épocas y se seleccionó la época 2 sobre un split de desarrollo de 72 casos. La pérdida se calculó con entropía cruzada por chunks mediante una función autograd personalizada, con un pico de 5,27 GiB a longitud 4096. Todo el entrenamiento se hizo en una A16 alquilada de 16 GB en unas 2,5 horas por aproximadamente 1,2 dólares.

Los datos son 647 transcripciones curadas que incluyen la petición, el programa, la ejecución en OCCT, el sólido medido, aserciones geométricas y el veredicto de PrusaSlicer. Se distribuyen en 518 casos `prompt_verified` (la construcción responde a la petición), 101 `spec_correct_unprintable` (la construcción es correcta pero no imprime) y 28 `refused_correctly` (negativa verificada ante una petición imposible). Posteriormente se aplicó una etapa DPO sobre 166 pares de preferencia (elegido: respuesta que satisface el kernel y las comprobaciones; rechazado: la que no) con r=16, alpha=32, beta=0,1, learning rate 5e-6 y 2 épocas.

## Capacidades

- Generación de código CadQuery: produce un único bloque Python ejecutable cuyo valor final es un `Workplane`.
- Interpretación de especificaciones geométricas en lenguaje natural: dimensiones, tolerancias, tipo de ajuste (por ejemplo, press fit) y restricciones de fabricación.
- Negativa razonada: declina peticiones imposibles o contradictorias con una explicación de la contradicción.
- Razonamiento sobre imprimibilidad: tiene en cuenta restricciones de impresión 3D (sin soportes, material PLA/PETG/TPU, volumen de cama 250 x 210 x 210 mm).
- Revisiones en dos turnos: entrenadas, aunque no evaluadas todavía de extremo a extremo.
- Sin modo de razonamiento explícito: el modelo se entrena y sirve con las etiquetas think desactivadas para reducir latencia.
- No soporta tool calling ni function calling de propósito general; su contrato de salida es el bloque de código o la negativa.
- Multilingüe limitado: solo inglés.

## Casos de uso

- Generación automática de piezas paramétricas: un usuario describe un soporte, una brida o un adaptador y el modelo devuelve el programa CadQuery listo para ejecutar, lo que elimina la escritura manual de código CAD para geometrías repetitivas.
- Prototipado rápido en impresión 3D: integrado en un flujo que recibe la petición, ejecuta el programa con OCCT y envía el STL a PrusaSlicer, permite iterar sobre diseños imprimibles sin intervención humana en la fase de modelado.
- Filtrado de peticiones inviables: la capacidad de negativa verificada sirve para descartar solicitudes contradictorias antes de gastar cómputo en CAD, algo útil en un front-end de diseño asistido.
- Asistente educativo de CAD: el modelo explica implícitamente la construcción al devolver código CadQuery legible, lo que sirve como material de aprendizaje de scripting geométrico.
- Automatización de catálogos de piezas: generar variantes de una misma familia de piezas (cambiar diámetro de tubo, tolerancia de ajuste) modificando la petición en lenguaje natural en lugar de reescribir el código.
- Base para investigación en evaluación de código geométrico: el arnés determinista (kernel más slicer, sin juez LLM) es reutilizable para medir otros modelos en tareas de CAD generativo.
- Generación de código en pipelines de fabricación digital: al producir un único bloque ejecutable con contrato estricto, encaja en validaciones automáticas de CI que ejecutan el programa y comprueban aserciones geométricas.

## Benchmarks y rendimiento

Resultados sobre el banco v1 (n=235), comparados de forma pareada con el modelo base:

| Configuración | Ejecuta | Geometría e2e | Listo para imprimir e2e |
|---|---|---|---|
| Qwen3.5-4B base | 6,0 % | 4,2 % | 5,4 % |
| Base + repair@3 | 6,8 % | — | — |
| SFT (época 2) | 62,1 % | 37,7 % | 39,0 % |
| SFT + DPO | 60,9 % | 39,0 % | 40,2 % |

El SFT frente al base da 135 victorias y 3 derrotas, con McNemar exacto p < 1e-35 y un intervalo de confianza bootstrap del 95 % para la ejecución de [+49,4, +63,0] puntos. El bucle de reintento sobre el modelo base apenas mueve la aguja (6,0 % a 6,8 %, 12 victorias y 10 derrotas, p = 0,83). El DPO frente al SFT queda plano: ejecución −1,2 puntos, geometría e2e +1,3 y listo para imprimir +1,2, todo dentro del intervalo.

## Requisitos de hardware

- VRAM estimada: los pesos fusionados en bf16 ocupan aproximadamente 8 GB; el repositorio completo pesa 19,4 GB porque incluye adaptadores y ambas versiones fusionadas.
- GPU recomendadas: A16 de 16 GB (la usada en el entrenamiento y en la evaluación), A100 o H100 para mayor throughput; también cabe en RTX 4090 (24 GB) y en GPUs consumer de 12 GB o más en bf16.
- Cabe en GPU consumer: sí, en RTX 3090, RTX 4090 y tarjetas con al menos 12 GB para bf16; no hay cuantizaciones GGUF publicadas, por lo que no se puede confirmar el comportamiento en 8 GB.
- Opciones de despliegue: vLLM con pesos bf16 es el entorno usado para todas las cifras publicadas; llama.cpp u Ollama requerirían una cuantización propia no publicada.
- Latencia: aproximadamente 35 segundos por pieza en un die de 60 W de una A16, con el modo de razonamiento desactivado. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PartCraft Qwen3.5-4B | ~4B | 4096 | CadQuery / CAD imprimible | Apache 2.0 | Hugging Face (adaptadores y bf16) |
| Qwen3.5-4B base | ~4B | No disponible en la información | Propósito general | No disponible en la información | Hugging Face |
| Otros modelos especializados en CAD generativo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparación cuantitativa con alternativas especializadas en generación de CAD; la única comparación publicada es contra el modelo base, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Un único sólido conexo: ensamblajes, tapas separadas y articulaciones print-in-place quedan fuera de contrato y se rechazan.
- Gradación geométrica gruesa fuera de los 48 casos paramétricos: los casos abiertos se validan con tolerancias de caja envolvente y heurísticas de arquetipo, por lo que una pieza puede pasar y seguir siendo un mal diseño.
- Sin modo de razonamiento: se sirve con las etiquetas think desactivadas por latencia, lo que limita el techo de calidad en geometrías complejas.
- Revisiones en dos turnos entrenadas pero no evaluadas de extremo a extremo.
- Un solo perfil de impresora: PLA/PETG/TPU en cama de 250 x 210 x 210 mm, juzgado con PrusaSlicer y heurísticas DfAM, no imprimiendo la pieza realmente.
- Distribución de peticiones sesgada: la mayoría de los prompts de entrenamiento provienen de una plantilla; 132 de los prompts v2 se reescribieron a voz humana precisamente para probar si eso importa.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación geométrica: los fallos del modelo ajustado se concentran en sólidos inválidos y excepciones del kernel, no en la sintaxis de la API.
- El DPO no aportó mejora medible sobre el SFT en este conjunto de datos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección geométrica de las piezas generadas; conviene validar cada salida con el kernel y el slicer antes de fabricar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hasnate/partcraft-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de CadQuery: https://cadquery.readthedocs.io/
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios o demos en la información disponible.
