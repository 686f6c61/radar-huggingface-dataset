# DreamStarPaint/AetherMind

## Resumen

AetherMind V4 (nombre en clave "息壤 · 双权重演化认知体") es un modelo de lenguaje conversacional de aproximadamente 101 millones de parámetros desarrollado por DreamStarPaint, con sede en Sichuan (China). Se construye sobre la arquitectura de Qwen2.5-0.5B, de la que toma el tokenizador (vocabulario de unos 151.680 tokens), y añade una capa propietaria denominada PGTA (atención por termodinámica de feromonas) junto con un sistema de doble peso (W/τ) que permite actualizar parte de los parámetros durante la inferencia sin retropropagación.

El modelo se presenta como un "cuerpo cognitivo auto-evolutivo": el peso rápido W se entrena por retropropagación convencional y el peso lento τ evoluciona en línea mediante dinámicas de Langevin (depósito, difusión y evaporación de feromonas) y mecanismos de consolidación LTP. La propuesta es relevante porque explora una alternativa al paradigma de pesos congelados tras el despliegue, en el que la memoria se delega en RAG o bases vectoriales externas, trasladando esa función al propio modelo.

El contexto es muy limitado (256 tokens) y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. La licencia declarada en Hugging Face es CC BY 4.0, aunque la model card menciona una posible elección entre MIT y CC BY 4.0 que aún no está cerrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 6 capas con PGTA (atención por termodinámica de feromonas), doble peso W/τ, átomos de conocimiento GMM de doble dominio y osciladores de Langevin con sincronización de fase Kuramoto |
| Parámetros totales | Aproximadamente 101 millones (101M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | No disponible (los pesos se publican en `.pt`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY 4.0 en Hugging Face; la model card indica MIT "pendiente de confirmar" |
| Formato de pesos | PyTorch `.pt` (`v4_checkpoint_100000_phaseG_final.pt`, aproximadamente 1,1 GB) |
| Dimensión del modelo (d_model) | 384 |
| Vocabulario | Aproximadamente 151.680 tokens (tokenizador de Qwen2.5-0.5B) |
| Átomos de conocimiento | 1.024 átomos, d_atom = 64, doble dominio (lenguaje L / físico P), 3 componentes gaussianos por átomo |
| Pasos de entrenamiento | 100.000 pasos, currículo de fases A a G |
| VRAM pico de inferencia | Aproximadamente 1,3 GB (funciona en GPU de 4 GB; retorno automático a CPU sin GPU) |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La arquitectura parte de un decoder transformer de 6 capas con d_model = 384 y el tokenizador de Qwen2.5-0.5B. Sobre esa base incorpora la atención PGTA, en la que los pesos de atención se calculan como `A = softmax(-E_eff / T)`: la energía efectiva E_eff combina trazas de feromonas τ, un término de entropía termodinámica y sesgos aprendibles, mientras que la temperatura T la estima en tiempo real el módulo metacognitivo TriPercept, de modo que el modelo explota cuando tiene certeza y explora cuando no. El campo de feromonas τ sigue dinámicas de Langevin (depósito, difusión y evaporación) y da lugar a memoria de corto plazo (STP) y de largo plazo (LTP).

El doble sistema de pesos separa el peso rápido W, entrenado por retropropagación en la fase A y responsable de la capacidad lingüística "innata", del peso lento τ, que evoluciona en línea mediante reglas físicas en las fases B y C y se fusiona con W mediante un coeficiente de puerta λ. Los átomos de conocimiento son 1.024 representaciones gaussianas de doble dominio con 512 anclas y una pérdida de modularidad que evita el colapso en un único clúster. Cada átomo se modela como un oscilador de fase acoplado cuyo estado converge en K iteraciones de Langevin (K = 0 en la fase A, 2 en la B, 5 en la C; dt = 0,33; temperatura de codificación 0,05) hacia un estado de baja energía libre, y la amplitud y la fase resultantes se proyectan en un vector de inyección cognitiva Z_phys. El bloque decodificador GLUBlockV4 incluye dos enrutadores de estado: TSR (a nivel de token) y PSR (a nivel de fase).

El entrenamiento se organiza en siete fases: A (preentrenamiento solo por retropropagación), B (entrenamiento mixto con entrada progresiva de λ y recompensa dLoss), C (evolución y consolidación con recompensa de energía libre dF, enfriamiento de temperatura hasta 0,2 y activación de LTP, con loss aproximada de 4,20), D (entrenamiento dedicado de consolidación LTP con W congelado, depósito 0,06, evaporación 0,01 y consolidación por cuantiles con intervalo 50 y calentamiento 100; cons_mass pasa de 0 a 792.944 en 39 rondas), E (SFT de organización lingüística descongelando las dos últimas capas, final_norm y lm_head con lr = 1e-5), F (alineación con grafo de conocimiento congelando todo y entrenando solo el mapeador entidad→átomo y las matrices de asociación del dominio lógico) y G (SFT de diálogo puro descongelando las tres últimas capas, lr = 3e-5, 3.000 pasos, corrigiendo la contaminación del system prompt). El entrenamiento usa precisión mixta bf16, acumulación de gradientes, protección frente a NaN/Inf y reanudación exacta por batch, optimizado para GPU de consumo como la RTX 3050 de 4 GB.

## Capacidades

- Generación de texto conversacional en chino e inglés, orientada a chatbot multi-turno.
- Razonamiento de múltiples pasos limitado por la ventana de 256 tokens.
- Aprendizaje en línea durante la inferencia: el campo de feromonas τ se actualiza sin retropropagación y puede consolidarse en pesos a largo plazo mediante LTP.
- RAG-lite integrado: grafo de conocimiento con tripletas extraídas de los conjuntos MOSS y Muice-Dataset, y 3.737 diálogos de referencia; con `/rag` activado, las coincidencias de alta confianza se responden directamente.
- Memoria de agente: compresión, caché y recuperación para conversaciones largas en lugar de truncamiento brusco.
- Doble sistema de memoria: memoria episódica (búfer circular KV de 4.096 posiciones con decaimiento temporal λ_t = 0,01 y máscaras por dominio) y memoria estructural (1.024 ranuras de habilidad aprendibles).
- Filtro de seguridad (SafetyFilter) que intercepta salidas de alto riesgo.
- Comandos interactivos para controlar temperatura, longitud máxima, evolución en línea, consolidación y estado de la memoria.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Chatbot de dominio acotado con memoria persistente: el modelo puede mantener conversaciones multi-turno y consolidar información estable en pesos a largo plazo mediante LTP, de modo que la memoria sobrevive entre sesiones sin depender exclusivamente de un almacén vectorial externo. Es adecuado para asistentes personales con contexto de 256 tokens por turno.
- Asistente de atención al cliente en chino e inglés: el RAG-lite integrado con 3.737 diálogos de referencia y el grafo de conocimiento permiten responder consultas frecuentes por coincidencia de alta confianza, reduciendo la carga del generador y el riesgo de alucinación en preguntas ya cubiertas.
- Investigación sobre plasticidad en redes neuronales: el doble peso W/τ, las dinámicas de Langevin y la consolidación LTP convierten al modelo en una plataforma experimental reproducible para estudiar aprendizaje continuo sin retropropagación, con scripts de entrenamiento por fases incluidos.
- Despliegue en hardware muy limitado: con un pico de aproximadamente 1,3 GB de VRAM y retorno automático a CPU, el modelo cabe en GPU de consumo de 4 GB (por ejemplo, RTX 3050) y en equipos sin GPU, lo que lo hace apto para prototipos locales, entornos educativos o dispositivos embebidos.
- Prototipado de agentes con memoria comprimida: el mecanismo de memoria de agente (compresión, caché y recuperación) permite probar arquitecturas de memoria a largo plazo en conversaciones extensas sin necesidad de infraestructura de servidores de vectores.
- Evaluación comparativa de arquitecturas alternativas al transformer estándar: la atención termodinámica PGTA y los osciladores Kuramoto ofrecen un punto de comparación frente a attention lineal y SSM en tareas de lenguaje de baja escala.
- Generación de diálogo en aplicaciones de nicho con licencia permisiva: al publicarse bajo CC BY 4.0 con atribución, puede integrarse en productos comerciales siempre que se acredite la autoría y la fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar. El único dato cuantitativo de entrenamiento es una loss aproximada de 4,20 al final de la fase C.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en el pico, según la model card.
- GPU recomendadas: funciona en GPU de consumo de 4 GB como la RTX 3050; no se documentan requisitos para A100, H100 ni RTX 4090, aunque por tamaño cabría en cualquiera de ellas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; sin GPU, el modelo retorna automáticamente a CPU.
- Opciones de despliegue: scripts propios de Python (`scripts/inference_v4.py`) y lanzadores `.cmd` para Windows; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y los pesos se distribuyen en formato `.pt`, no en GGUF.
- Latencia y throughput estimados: no disponibles.
- Requisitos de software: PyTorch y las dependencias de `requirements.txt`; el tokenizador de Qwen2.5-0.5B se empaqueta de forma offline, sin necesidad de conexión a red.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherMind V4 | ~101M | 256 tokens | zh, en | CC BY 4.0 (MIT pendiente de confirmar) | Hugging Face, pesos `.pt` |
| Qwen2.5-0.5B (modelo base) | 0,5B | 32.768 tokens | multilingüe | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM2-135M | 135M | 8.192 tokens | inglés principalmente | Apache 2.0 | Hugging Face, GGUF y cuantizaciones |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | inglés | Apache 2.0 | Hugging Face, GGUF y cuantizaciones |

AetherMind V4 se sitúa en la categoría de modelos de menos de 200 millones de parámetros, pero con una ventana de contexto muy inferior (256 tokens frente a 8.192 o 32.768 de sus alternativas) y sin cuantizaciones publicadas. Su diferenciador no es el rendimiento bruto, sino el mecanismo de plasticidad en línea y la consolidación de memoria en pesos. Frente a Qwen2.5-0.5B, del que hereda el tokenizador, reduce el número de parámetros a la quinta parte y añade componentes propietarios, pero no hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens, muy reducida para tareas de razonamiento largo, recuperación de documentos o conversaciones extensas sin el mecanismo de compresión de memoria.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad lingüística, razonamiento o código frente a modelos de tamaño comparable.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026; no hay validación externa de la comunidad.
- Ambigüedad de licencia: Hugging Face declara CC BY 4.0, pero la model card indica que MIT está "pendiente de confirmar". Antes de uso comercial conviene verificar cuál prevalece.
- La model card reconoce una discrepancia de datos sin resolver: el README cita 821 tripletas en el grafo de conocimiento y el informe de arquitectura cita 8.011 tripletas y 9.948 entidades.
- Riesgo de alucinación en un modelo de 101M parámetros entrenado con 100.000 pasos y sin datos publicados de evaluación; la consolidación LTP puede fijar en pesos información incorrecta si el mecanismo de recompensa no está bien calibrado.
- Sesgos potenciales derivados de los conjuntos de datos de diálogo en chino (Muice-Dataset y MOSS) y de la ausencia de documentación sobre filtrado de contenido más allá del SafetyFilter.
- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otras lenguas.
- Los lanzadores `.cmd` requieren Windows y deben mantenerse en ASCII puro por el problema de codificación GBK de cmd.exe; no se documenta despliegue en Linux o contenedores.
- El estado de evolución en línea (feromonas y consolidación) puede hacer que el comportamiento del modelo cambie entre sesiones, lo que complica la reproducibilidad en producción.
- El formato de pesos `.pt` sin cuantizaciones GGUF limita el despliegue en entornos que no dispongan de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DreamStarPaint/AetherMind
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Conjunto de datos Moemuu/Muice-Dataset: https://huggingface.co/datasets/Moemuu/Muice-Dataset
- Conjunto de datos DreamStarPaint/MOSS: https://huggingface.co/datasets/DreamStarPaint/MOSS
- Página de releases (paquete de inferencia): https://huggingface.co/DreamStarPaint/AetherMind/releases
