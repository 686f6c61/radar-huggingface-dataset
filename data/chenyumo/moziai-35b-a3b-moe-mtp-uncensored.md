# chenyumo/moziAI-35B-A3B-MOE-MTP-Uncensored

## Resumen

MoziAI-35B-A3B-MOE-MTP-Uncensored es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) publicado por el usuario chenyumo en Hugging Face, distribuido principalmente en formato GGUF para su uso con llama.cpp. Con 34.660.610.688 parámetros totales (aproximadamente 35B), se presenta como un derivado afinado del modelo base ornith-ai/Ornith-1.5-35B-A3B, que a su vez se apoya en la arquitectura Qwen3.6-35B-A3B. La model card del autor lo identifica como MoziAier-35B-V3.9, una iteración orientada a tareas financieras, tareas de horizonte largo (long-horizon), visión y tool calling, con despliegue local en GPUs de consumo.

El modelo resuelve el problema de ejecutar cargas de trabajo agénticas prolongadas (decenas de llamadas a herramientas, análisis de documentos extensos, trabajo de ingeniería multiarchivo) dentro de una ventana de contexto de clase 256K, manteniendo un tamaño en disco reducido gracias a una cuantización híbrida propietaria denominada MoziSmartBit. Según el autor, el archivo principal IQ3_XXS ocupa 13,95 GB, frente a los 21-22 GB habituales de un Q4_K_M, lo que rebaja el suelo de VRAM hasta 8 GB con offload a RAM del sistema.

Es relevante ahora porque combina tres tendencias: modelos MoE de ~35B con activación dispersa, contextos de 250K tokens viables en hardware de consumo y un enfoque explícito en tareas agénticas de largo recorrido. La etiqueta "uncensored" y la licencia "other" con uso comercial libre (según la model card) lo sitúan en un nicho de despliegue privado sin moderación integrada, lo que exige evaluación de riesgos por parte del integrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen3.6-35B-A3B, base Occamy-1.0-35B-A3B / ornith-ai/Ornith-1.5-35B-A3B) |
| Parámetros totales | 34.660.610.688 (~35B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K (262.144 tokens); presets recomendados de 16K a 256K según VRAM |
| Tipos de cuantización | MoziSmartBit híbrida (capas de expertos IQ3_XXS + imatrix occamy); mmproj Q8_0 para visión; KV cache q4_0 |
| Idiomas soportados | zh, en (la model card declara herencia de 201 idiomas y dialectos de la base Qwen3.6) |
| Licencia | other (la model card indica "free for commercial use") |
| Formato de pesos | GGUF (librería llama-cpp); repo de 76,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 35B parámetros totales, construido sobre la arquitectura Qwen3.6-35B-A3B a través del modelo base ornith-ai/Ornith-1.5-35B-A3B (referido en la model card como Occamy-1.0-35B-A3B). El autor declara una metodología de entrenamiento propia, un "marco de razonamiento de siete dimensiones" y un mecanismo de agente denominado LOOP orientado a la autocomprobación en tareas complejas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica más destacable es la cuantización híbrida MoziSmartBit, que combina capas de expertos en IQ3_XXS con una imatrix propia (occamy) para reducir el archivo a 13,95 GB manteniendo, según el autor, una perplejidad de 8,3044 (+0,47% respecto a BF16). El modelo incluye un proyector multimodal mmproj en Q8_0 (0,61 GB) para visión. La model card advierte explícitamente que la decodificación especulativa no está soportada por ausencia de cabeza MTP y debe permanecer desactivada, pese a que el nombre del repositorio incluya "MTP".

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento estructurado mediante el marco de siete dimensiones y el mecanismo LOOP de autocomprobación.
- Ejecución de tareas de horizonte largo: cadenas de decenas de llamadas a herramientas sin pérdida de hilo.
- Tool calling / function calling, con formato dependiente de la plantilla de chat incluida.
- Capacidades de agente y razonamiento multi-paso.
- Visión: lectura de capturas de pantalla locales y gráficos mediante el proyector mmproj Q8_0.
- Dominio financiero: preguntas y respuestas financieras y codificación de estrategias cuantitativas.
- Multilingüe según la base (201 idiomas declarados), con comprensión excelente en chino e inglés según el autor.
- Modo "uncensored": sin moderación integrada en los pesos publicados.

## Casos de uso

- Análisis de documentos financieros extensos: con 192K-256K tokens de contexto puede ingerir informes anuales, transcripciones de resultados y estados financieros en una sola pasada y responder preguntas cruzadas entre secciones sin trocear el documento.
- Agentes de investigación multi-paso: el mecanismo LOOP y la ventana de 250K permiten encadenar decenas de llamadas a herramientas (búsqueda, cálculo, consulta a bases de datos) manteniendo el estado intermedio en contexto.
- Generación y revisión de código en pipelines: el soporte de tool calling permite integrarlo en flujos de CI/CD para revisión automatizada, generación de tests o refactorización multiarchivo con contexto de repositorio completo.
- Asistencia en estrategias cuantitativas: el ajuste declarado en finanzas y la capacidad de generar código permiten prototipar backtests y expresiones de señales en Python a partir de especificaciones en lenguaje natural.
- Atención al cliente especializada: conversaciones multi-turno con contexto largo para consultas de productos financieros, con la advertencia de que al ser "uncensored" requiere capas de moderación externas.
- Análisis de gráficos y capturas: el proyector de visión permite extraer datos de charts y paneles de mercado a partir de imágenes, útil en herramientas de escritorio.
- Despliegue local con privacidad: al caber en 8-16 GB de VRAM, permite ejecutar un modelo de 35B MoE en estaciones de trabajo sin enviar datos a la nube, relevante para datos financieros sensibles.

## Benchmarks y rendimiento

La model card menciona una evaluación siguiendo la línea base de Occamy-1.0 con pruebas MMLU, GSM8K y HumanEval, pero los resultados numéricos no están incluidos en la información proporcionada. El único dato cuantitativo disponible es la perplejidad de la cuantización:

| Métrica | Resultado |
|---|---|
| Perplejidad (IQ3_XXS híbrida) | 8,3044 (+0,47% vs BF16) |
| MMLU | no disponible |
| GSM8K | no disponible |
| HumanEval | no disponible |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB con offload de capas a RAM del sistema (contexto 16K-32K, KV cache q4_0); rendimiento degradado.
- VRAM recomendada: 12 GB para 64K-128K de contexto; 16 GB para 192K con ~0,4 GB de margen; 24 GB o más para 256K con visión.
- El autor reporta que un contexto completo de 250K en una tarjeta de 16 GB ocupa aproximadamente 15,5 GB de VRAM, en el límite.
- La KV cache debe ser q4_0: con q8_0 no cabe en 16 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan. No se menciona soporte de vLLM ni TGI para este formato GGUF.
- Es obligatorio configurar explícitamente la plantilla de chat mediante el archivo .jinja incluido; los clientes principales no leen de forma fiable la plantilla embebida en el GGUF.
- La decodificación especulativa debe estar desactivada (sin cabeza MTP).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MoziAI-35B-A3B-MOE-MTP-Uncensored | ~35B MoE | 256K | other (uso comercial según model card) | GGUF | Cuantización híbrida de 13,95 GB, visión, uncensored |
| Qwen3.6-35B-A3B (base arquitectónica) | ~35B MoE | no disponible | no disponible | no disponible | Arquitectura de referencia; sin ajuste financiero ni uncensored |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base) | ~35B MoE | no disponible | no disponible | no disponible | Base directa del ajuste; sin cuantización MoziSmartBit |
| Un MoE de ~30-35B en Q4_K_M típico | ~35B MoE | variable | variable | GGUF | Referencia de tamaño: 21-22 GB frente a 13,95 GB |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora moderación en los pesos, por lo que puede generar contenido inapropiado o dañino; requiere filtros externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta evaluaciones de factualidad.
- La licencia es "other": aunque la model card afirma uso comercial libre, conviene revisar los términos exactos antes de desplegar en producción, ya que la etiqueta de Hugging Face no es una licencia estándar.
- Idiomas declarados oficialmente: chino e inglés; el resto de los 201 idiomas heredados de la base no están validados para este ajuste.
- La plantilla de chat debe configurarse manualmente en LM Studio, Ollama y Jan; de lo contrario los marcadores de rol y el formato de tool calling pueden ser incorrectos.
- La decodificación especulativa no funciona (sin cabeza MTP), lo que limita las optimizaciones de latencia.
- El contexto de 250K en 16 GB de VRAM está en el límite y puede provocar OOM según el backend y el sistema operativo.
- El rendimiento con 8 GB de VRAM implica offload a RAM y una velocidad notablemente inferior.
- No se han publicado benchmarks completos, por lo que las afirmaciones de capacidad en tareas agénticas y financieras no están verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-A3B-MOE-MTP-Uncensored
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- README en chino simplificado: README.zh.md (referenciado en la model card)
- README en chino tradicional: V3.9/README.zh-hant.md
- README en japonés: V3.9/README.ja.md
- README en coreano: V3.9/README.ko.md
- README en hindi: V3.9/README.hi.md
- README en alemán: V3.9/README.de.md
- README en francés: V3.9/README.fr.md
- README en neerlandés: V3.9/README.nl.md
- README en italiano: V3.9/README.it.md
- README en ruso: V3.9/README.ru.md
- Plantilla de chat: MoziAier-35B-V3.9-chat-template.jinja (incluida en el repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
