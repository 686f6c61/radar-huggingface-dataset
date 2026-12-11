# mradermacher/Arkheon-Verdict-0.8B-GGUF

## Resumen

Arkheon-Verdict-0.8B es un modelo de decisión y enrutamiento de agentes (agent-routing) de tipo "verdict slot", desarrollado por Arkheon y cuantizado a GGUF por mradermacher. Su función no es la generación de texto libre, sino emitir veredictos estructurados en un espacio de decisión acotado, pensado para integrarse como componente de control en pipelines de agentes. Emplea una arquitectura no causal (non-causal) basada en Qwen3.5 con capas Gated DeltaNet, según las etiquetas de la model card, y se distribuye como adaptador LoRA sobre el modelo base Arkheon/Arkheon-Verdict-0.8B.

El modelo cuenta con 752.393.024 parámetros reales en safetensors (aproximadamente 0,75B), lo que lo sitúa en la gama ultraligera y permite ejecución en CPU o GPU de consumo con cuantizaciones de 0,5 a 0,9 GB. Está etiquetado para inglés y turco (en, tr) y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en sistemas propietarios.

Su relevancia actual reside en la creciente necesidad de modelos pequeños y especializados que actúen como "árbitros" o enrutadores dentro de arquitecturas multiagente, donde un modelo grande genera y un modelo ligero decide la ruta, valida la salida o selecciona la herramienta. El repositorio GGUF acumula 867 descargas y ofrece un conjunto completo de cuantizaciones estáticas para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no causal (non-causal) basada en Qwen3.5 con Gated DeltaNet |
| Parámetros totales | 752.393.024 (aprox. 0,75B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como non-causal, con referencias a Qwen3.5 y a Gated DeltaNet. Esto sugiere una arquitectura híbrida en la que parte del cómputo de atención se sustituye por capas de estado recurrente con compuertas (DeltaNet), lo que reduce el coste cuadrático de la atención y favorece la eficiencia en secuencias largas. El carácter no causal implica que el modelo puede atender a toda la secuencia de entrada, algo coherente con una tarea de clasificación o veredicto sobre un contexto completo en lugar de generación autorregresiva token a token.

El modelo se distribuye como adaptador LoRA sobre Arkheon/Arkheon-Verdict-0.8B, y las cuantizaciones GGUF se han generado a partir de la conversión del modelo base (convert_type: hf). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. Los cuantizados ponderados o con imatrix no estaban disponibles en el momento de la publicación según el autor de las cuantizaciones.

## Capacidades

- Emisión de veredictos estructurados en un espacio de decisión predefinido (verdict slot), orientado a tareas de clasificación y arbitraje.
- Enrutamiento de agentes (agent-routing): selección de la ruta, herramienta o subagente adecuado ante una consulta.
- Modelo de decisión (decision-model): validación o selección entre opciones candidatas generadas por otro modelo.
- Procesamiento no causal: puede evaluar la totalidad de un contexto de entrada antes de emitir su salida.
- Soporte multilingüe limitado a inglés y turco.
- Compatible con llama.cpp y con el ecosistema GGUF, así como con endpoints compatibles según las etiquetas del repositorio.
- No se documentan capacidades de tool calling genérico, razonamiento multi-step abierto, visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento en arquitecturas multiagente: el modelo recibe la consulta del usuario y emite un veredicto sobre qué subagente o herramienta debe atenderla, aprovechando su naturaleza no causal para evaluar el contexto completo antes de decidir.
- Arbitraje entre respuestas candidatas: dado un conjunto de salidas generadas por un modelo grande, el modelo puntúa o selecciona la más adecuada, actuando como verificador ligero en un pipeline de generación con reranking.
- Clasificación de intenciones en asistentes conversacionales: al ser un modelo de decisión de 0,75B, puede clasificar la intención del turno con latencia baja y desplegarse en CPU junto al modelo generador.
- Filtro de seguridad o política en producción: emite un veredicto binario o categórico sobre si una petición cumple una política antes de pasarla al modelo principal, con un coste computacional mínimo.
- Control de flujo en agentes autónomos: decide si el agente debe continuar, detenerse o derivar a revisión humana, integrado como paso de decisión entre iteraciones.
- Despliegue en entornos con recursos limitados: con cuantizaciones de 0,5 a 0,9 GB, puede ejecutarse en dispositivos de borde, contenedores pequeños o instancias CPU para tareas de enrutamiento de alto volumen.
- Soporte en aplicaciones para mercado turco: al declarar turco entre sus idiomas, puede emplearse en sistemas de enrutamiento y decisión para usuarios turcoparlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0); la versión f16 requiere unos 1,6 GB.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta las cuantizaciones Q4_K_M y Q8_0 con holgura. En entornos de servidor, una A100 o H100 no aporta ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (a partir de los GGUF), y servidores compatibles con endpoints según las etiquetas del repositorio. No se documenta soporte explícito de vLLM o TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkheon-Verdict-0.8B (este) | 0,75B | no disponible | Enrutamiento y veredicto | Apache 2.0 | GGUF en HF |
| Qwen3 0.6B | 0,6B | no disponible en esta ficha | Generación general | Apache 2.0 | HF |
| SmolLM2 360M | 0,36B | no disponible en esta ficha | Generación general | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad; los modelos alternativos citados son de generación general, no especializados en enrutamiento, por lo que la comparación directa de tareas no es posible con los datos disponibles.

## Limitaciones y advertencias

- Modelo especializado en decisión y enrutamiento: no está diseñado para generación de texto libre, por lo que su uso fuera de su dominio puede producir salidas poco útiles.
- Idiomas limitados a inglés y turco; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de alucinación; se recomienda validar el comportamiento en producción antes de confiar en sus veredictos de forma automática.
- Longitud de contexto no documentada: planificar los pipelines sin asumir una ventana concreta y verificar empíricamente el límite.
- Al ser un adaptador LoRA sobre un modelo base, las cuantizaciones GGUF pueden introducir degradación adicional en los formatos de menor bits (Q2_K, Q3_K_S); se recomienda Q4_K_M o superior para producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Arkheon/Arkheon-Verdict-0.8B por si imponen condiciones adicionales.
- No se documentan garantías de calibración de los veredictos; en decisiones críticas, acompañar con umbrales de confianza y revisión humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arkheon-Verdict-0.8B-GGUF
- Modelo base: https://huggingface.co/Arkheon/Arkheon-Verdict-0.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Arkheon-Verdict-0.8B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
