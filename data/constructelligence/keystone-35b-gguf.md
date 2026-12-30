# constructelligence/Keystone-35B-GGUF

## Resumen
Keystone AEC 35B (GGUF) es una adaptación de dominio del modelo Qwen3.6-35B-A3B de Alibaba, publicada por constructelligence con el objetivo de cubrir tareas de arquitectura, ingeniería y construcción (AEC). El modelo pesa 34.660.610.688 parámetros y se distribuye en formato GGUF para ejecutarse en local con llama.cpp, Ollama o cualquier runtime compatible, lo que permite mantener planos, contratos y presupuestos dentro de la máquina del usuario.

Su propuesta técnica combina un LLM de texto con capacidades de visión (pipeline `image-text-to-text`) y un conjunto de herramientas MCP para leer ficheros PDF, Excel, IFC y DXF. El autor insiste en que la aritmética debe delegarse a Python generado por el modelo y ejecutado en un sandbox de código, en lugar de dejar que el modelo calcule "de memoria".

Es relevante porque hasta ahora las herramientas de IA para estimación de costes, mediciones y control de obra estaban dominadas por servicios en la nube; Keystone ofrece pesos abiertos (Apache 2.0) que caben en unos 20 GB de VRAM o memoria unificada y permiten inferencia on-premise con trazabilidad de cálculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B; el autor no detalla la configuración exacta) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (el tag del base model sugiere ~3B activos, sin cifra oficial en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones típicas de llama.cpp, con imatrix; niveles concretos no listados) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no publicado en este repo) |

## Arquitectura y entrenamiento
Keystone AEC 35B es una cuantización GGUF del modelo base Qwen/Qwen3.6-35B-A3B. La ficha del modelo indica que las mejoras sobre la tarea de dominio no provienen solo de ajustar pesos, sino de una pila completa: runtime propio, servidor MCP con herramientas de fichero (IFC, DXF, Excel, PDF) y un benchmark propio llamado ConstructBench. Según el autor, el mismo conjunto de pesos pasa de 68/84 a 80/84 tareas resueltas cuando se ejecuta con el runtime de Keystone en lugar de un bucle de herramientas genérico.

El autor no publica detalles sobre número de tokens de entrenamiento, composición del dataset de afino, ni sobre si hubo fases de RLHF o DPO. La cuantización usa `imatrix` (matriz de importancia) para preservar calidad en el paso a GGUF. No se documentan innovaciones como atención lineal ni decodificación especulativa específicas de esta variante.

## Capacidades
- Generación de texto en inglés para tareas profesionales de construcción, arquitectura e ingeniería.
- Razonamiento técnico sobre mediciones, presupuestos, cronogramas, control de costes y contratos.
- Visión: lectura de planos de planta e imágenes de dibujos arquitectónicos (pipeline `image-text-to-text`).
- Procesamiento de ficheros de proyecto: PDF, Excel, IFC y DXF mediante el servidor MCP `keystone-aec-mcp`.
- Uso de herramientas (tool calling) y soporte MCP para clientes como Claude Desktop o Cursor.
- Escritura y ejecución de Python para cálculos verificables (estructuras, movimiento de tierras, ruta crítica de un cronograma).
- Capacidades específicas de dominio: gestión de obra, medición y valoración de partidas, ingeniería estructural, ingeniería mecánica y eléctrica (MEP), ingeniería civil y gestión de contratos y órdenes de cambio.
- Flujo conversacional multi-turno orientado a tareas expertas.
- No se documentan modo "thinking" explícito, audio u otras modalidades adicionales.

## Casos de uso
- Estimación de costes y medición de partidas: el modelo lee planos en PDF o DXF y schedules en IFC, y genera scripts Python que calculan cantidades y las cruzan con precios unitarios antes de emitir un presupuesto.
- Revisión de contratos y órdenes de cambio: analiza cláusulas de un contrato en PDF, comprueba que una orden de cambio incluya justificación, alcance y repercusión económica antes de que el propietario la apruebe.
- Certificación de pagos a subcontratistas con retención: el modelo revisa una aplicación de pago en Excel, comprueba las retenciones aplicadas y lista las verificaciones que un jefe de obra debería ejecutar antes de firmar.
- Planificación de obra y ruta crítica: a partir de una lista de actividades con duraciones, genera el grafo de dependencias y calcula la ruta crítica y el margen total en Python, de forma que cualquier revisor puede auditar el cálculo.
- Cálculos estructurales preliminares: dimensionado de vigas de madera o acero indicando los inputs necesarios y realizando los chequeos normativos en Python en lugar de parsear el texto directamente.
- Movimiento de tierras y explanaciones: cálculo de volúmenes de corte y relleno a partir de una malla de cotas, con el resultado generado por código y no por estimación del modelo.
- Ingeniería MEP y coordinación de especialidades: consulta de espacios y conflictos sobre ficheros IFC y comprobaciones básicas de instalaciones mecánicas y eléctricas.
- Despliegue on-premise para estudios de arquitectura o constructoras: la cuantización cabe en una máquina con ~20 GB de memoria, permitiendo que los planos y presupuestos no salgan de la infraestructura propia.
- Asistente integrado en clientes MCP: servidor `keystone-aec-mcp` permite que Claude Desktop o Cursor lean directamente ficheros IFC, DXF, Excel y PDF y los pasen al modelo de manera consistente.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados por terceros; una ejecución por configuración, tareas sintéticas propias):

| Benchmark | Dataset | Métrica | Resultado |
|---|---|---|---|
| Tareas expertas de construcción (ConstructBench expert, 84 tareas frescas, con runtime de Keystone) | `constructelligence/ConstructBench` | Accuracy (tareas resueltas) | 95,2 % (80 de 84) |
| Tareas de ficheros PDF, Excel, IFC y DXF (ConstructBench files, 48 tareas frescas, con runtime de Keystone) | `constructelligence/ConstructBench` | Accuracy (tareas resueltas) | 93,8 % (45 de 48) |

Comparaciones mencionadas en la model card, en el mismo conjunto de 84 tareas:

| Modelo | Tareas resueltas | Entorno |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | Runtime de Keystone |
| Flywheel (modelo abierto de construcción 35B) | 69 / 84 | Runtime de Keystone |
| Keystone AEC 35B (con bucle de herramientas genérico) | 68 / 84 | Bucle de herramientas estándar |

En un conjunto de tareas más antiguo, el autor reporta 78/84 para Keystone frente a 82 de DeepSeek Flash y 84 de Claude Haiku 5.5. No hay validación externa publicada.

## Requisitos de hardware
- VRAM estimada: alrededor de 20 GB de memoria de GPU o memoria unificada para ejecutar la cuantización principal, según la model card. Las cuantizaciones más agresivas pueden reducir esa cifra, pero no se publican tablas concretas.
- GPU recomendadas: GPU profesional de 24 GB o más (A100, H100, L40S, RTX 6000 Ada) para mayor margen; GPUs de 24 GB de consumidor (RTX 3090, RTX 4090) son el mínimo cómodo para la cuantización principal.
- ¿Cabe en GPU de consumidor? Sí, según el autor, en tarjetas con ~20–24 GB de VRAM. En tarjetas de 12–16 GB sería necesario recurrir a cuantizaciones más agresivas (no documentadas en la ficha).
- Opciones de despliegue: llama.cpp, Ollama (etiquetado explícitamente en los tags), y servidores compatibles con OpenAI API. Además, el repositorio `keystone-aec-mcp` añade acceso a ficheros IFC, DXF, Excel y PDF desde clientes MCP.
- Latencia y throughput: no se publican medidas de tokens por segundo ni latencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (84 tareas ConstructBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B (GGUF) | 34,66B totales (MoE, base Qwen3.6-35B-A3B) | no disponible | 80 / 84 (95,2 %) con runtime de Keystone | apache-2.0 | Repo HF `constructelligence/Keystone-35B-GGUF` |
| Flywheel construction 35B | ~35B (no detallado) | no disponible | 69 / 84 con el mismo runtime | no disponible en la ficha | No disponible en la ficha |
| Qwen/Qwen3.6-35B-A3B (base) | 35B MoE | no disponible en esta ficha | No evaluado en ConstructBench | Apache 2.0 (según base model) | Repo HF de Qwen |
| Keystone AEC 27B (variante más pequeña del mismo autor) | 27B (aprox.) | no disponible | No reportado en esta ficha | apache-2.0 | `constructelligence/Keystone-AEC-27B-GGUF` |

## Limitaciones y advertencias
- Los benchmarks son internos y sintéticos, con una sola ejecución por configuración y sin validación independiente; el autor lo reconoce explícitamente en la sección "Limits".
- Modelo base Qwen: arrastra los sesgos y errores propios del modelo original, especialmente en inglés técnico y en dominios no cubiertos.
- Riesgo de alucinación en cifras si el runtime de código no está habilitado; la model card subraya que la aritmética debe delegarse a Python ejecutado en sandbox.
- Solo inglés: las tareas en castellano u otros idiomas no están soportadas oficialmente.
- Cobertura limitada en calidad de diseño arquitectónico y cumplimiento normativo: el autor indica que solo se han probado tareas de ficheros IFC y DXF en arquitectura.
- Licencia Apache 2.0 permite uso comercial, pero la cuantización GGUF pierde precisión frente a los pesos originales en BF16/FP8; conviene validar métricas antes de desplegar en producción.
- Los tags incluyen construcción, BIM y MCP; el despliegue requiere infraestructura adicional (servidor MCP, sandbox de código) para reproducir las cifras del autor.
- Estado "v0.1 preview": la API, el runtime y el benchmark pueden cambiar sin garantías de compatibilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-35B-GGUF
- Resultados y transcripciones: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Benchmark ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Servidor MCP de ficheros AEC: https://github.com/constructelligence-lab/keystone-aec-mcp
- Variante 27B: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Web del proyecto: https://constructelligence.co/keystone/
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
