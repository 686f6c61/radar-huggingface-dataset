# ambitionmagician/drbrentallenjensen-mineralogy

## Resumen
`ambitionmagician/drbrentallenjensen-mineralogy` es un ajuste especializado en mineralogía y geología creado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Parte de `HuggingFaceTB/SmolLM3-3B`, al que se ha fusionado un adaptador experto y después se ha cuantizado en formato GGUF Q4_K_M. El resultado es un modelo de texto conversacional orientado a la identificación de minerales, interpretación de propiedades físicas y química mineral, distribuido como demostración gratuita de su autor.

El modelo está pensado para ejecutarse completamente sin conexión en un PC convencional, con un repositorio de 1,9 GB y una única cuantización Q4_K_M asociada a su librería `gguf` y a Ollama. Su propuesta no es competir con modelos generales en razonamiento abierto, sino cubrir un nicho concreto: consultas cortas y directas sobre minerales, pruebas de dureza, raya, exfoliación, sistema cristalino, densidad específica, fórmula química y hábitat. La licencia Apache-2.0 y la disponibilidad en Hugging Face y Ollama lo hacen fácil de probar sin registro.

Con 3.075.098.624 parámetros (3B) y un contexto heredado de SmolLM3, es un modelo ligero de un solo adaptador, sin datos públicos sobre longitud de contexto real, idiomas adicionales ni benchmarks estándar. Su autor publica una única evidencia interna: evaluación de 150 preguntas retenidas, con F1 por tokens de 0,1660 en la base y 0,7661 en el especialista.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) con adaptador especializado fusionado |
| Parametros totales | 3.075.098.624 (3B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado, ~1,9 GB) |
| Idiomas soportados | Inglés (`en`) según la model card; no se documentan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se construye sobre `HuggingFaceTB/SmolLM3-3B`, un transformer causal de 3B parámetros con licencia Apache-2.0. El autor indica que ha fusionado en el modelo base un adaptador especializado en mineralogía y geología, y que posteriormente ha cuantizado el resultado a GGUF Q4_K_M para ejecución en CPU. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o SFT con preferencias; solo se indica que el adaptador se entrenó para responder preguntas estructuradas de mineralogía.

La única evidencia cuantitativa de entrenamiento es una "evaluación sellada" de 150 preguntas retenidas, con F1 por tokens de 0,1660 para SmolLM3-3B base y 0,7661 para el especialista (ganancia de +0,6002). El propio autor advierte que la evaluación es in-distribution, es decir, del mismo estilo estructurado que el dataset de entrenamiento, por lo que no constituye garantía de generalización en campo.

## Capacidades
- Generación de texto conversacional en inglés con respuestas breves y directas.
- Identificación y clasificación de minerales a partir de propiedades observables.
- Interpretación de pruebas de dureza y raya, exfoliación y fractura.
- Cálculo y verificación de densidad específica.
- Formulación y consulta de fórmulas químicas y grupos minerales.
- Determinación de sistemas cristalinos.
- Diferenciación de minerales visualmente parecidos mediante propiedades diagnósticas.
- Información sobre ocurrencia, yacimientos y usos industriales o de colección.
- Soporte de tool calling y function calling: no documentado; no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo es de respuesta puntual.
- Capacidades multilingües: no documentadas; solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el tag `conversational` sugiere uso de chat simple, sin tubería multimodal.

## Casos de uso
- Identificación guiada de muestras de mano: un estudiante introduce dureza, raya, exfoliación y color, y el modelo propone minerales candidatos y descarta descartes plausibles, útil como primera criba antes de consultar bibliografía.
- Soporte docente en prácticas de cristalografía: generación de preguntas y explicaciones sobre sistemas cristalinos y grupos minerales para preparar ejercicios de aula.
- Cálculo de densidad específica en laboratorio: el modelo puede explicar y comprobar el procedimiento para obtener masa y volumen desplazado, y verificar resultados.
- Asistencia a aficionados y coleccionistas: consultas offline durante salidas de campo o en zonas sin cobertura, ejecutando el GGUF en portátil con Ollama.
- Preparación de fichas de catálogo mineralógico: redacción de descripciones técnicas consistentes para guías de colección o pequeños museos.
- Filtro cualitativo previo en prospección: el modelo distingue combinaciones habituales de propiedades (p. ej., mineral que raya al vidrio, sin exfoliación, raya blanca) antes de enviar muestras a análisis instrumentales.
- Apoyo a técnicos no especialistas: consultas rápidas sobre uso de minerales (abrasivos, refractarios, menas) en contextos logísticos o de compras industriales.
- Herramienta de estudio autónomo para rockhounds: repetición de conceptos y resolución de dudas puntuales en inglés sin coste de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica facilitada es interna y no comparable con benchmarks estándar:

| Evaluación | SmolLM3-3B base | Mineralogy (este modelo) | Diferencia |
|---|---|---|---|
| F1 por tokens, 150 preguntas retenidas de mineralogía | 0,1660 | 0,7661 | +0,6002 |

El propio autor advierte que la evaluación es in-distribution y, por tanto, indica mejora en la tarea pero no puede extrapolarse a preguntas abiertas ni a diagnósticos reales.

## Requisitos de hardware
- VRAM estimada para inferencia: ~2,0–2,4 GB con Q4_K_M en una única GPU; aproximadamente 2,5–3,0 GB contando la caché KV.
- Ejecución en CPU: viable, según el autor, con precisión Q4_K_M y ~1,9 GB de disco; velocidad no especificada.
- GPU recomendadas: no se publican datos oficiales. Por tamaño, cabe en cualquier GPU con ≥4 GB VRAM (GTX 1650 4 GB en adelante, RTX 3060, RTX 4090); en GPU profesional (A100, H100) funciona con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más, y en Apple Silicon mediante llama.cpp/Ollama.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-mineralogy`), llama.cpp, servidores compatibles con GGUF; no se documentan vLLM ni TGI porque el repositorio solo publica GGUF.
- Latencia y throughput estimados: no disponibles; no constan mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-mineralogy` | 3,075 B | No disponible | Mineralogía (ajuste específico) | Apache-2.0 | HF GGUF + Ollama |
| `HuggingFaceTB/SmolLM3-3B` (base) | 3,075 B | Contexto público de SmolLM3 (no incluido en la información) | propósito general | Apache-2.0 | HF |
| Modelos generales de ~3B (familia Qwen, Llama, por ejemplo) | ~3–4 B | Habitualmente ≥8k en sus fichas | razonamiento general | Variables | HF, Ollama |

La diferencia más relevante frente a modelos de propósito general de la misma talla es que este modelo está ajustado y evaluado exclusivamente en mineralogía, con F1 de 0,7661 frente a 0,1660 de su base en la prueba interna del autor. No hay datos comparativos frente a otros especialistas de geología o minería en la información disponible, por lo que esa comparativa no puede establecerse.

## Limitaciones y advertencias
- Tamaño reducido y ajuste de un solo adaptador: el autor advierte explícitamente que el modelo puede ser fluido y estar equivocado, en especial con minerales de aspecto parecido.
- Riesgo de alucinación en fórmulas, propiedades y localidades: cualquier dato debe verificarse con pruebas físicas (dureza, raya, exfoliación, ácido, densidad específica) y referencias externas.
- No sustituye juicio profesional, análisis de laboratorio ni protocolos de sitio; es una ayuda de estudio e identificación.
- Solamente inglés declarado; no hay evidencia de calidad en castellano ni otros idiomas.
- Longitud de contexto y límites de ventana no documentados; conviene usarlo en conversaciones cortas.
- Evaluación única in-distribution: la mejora de F1 no está validada por evaluaciones externas ni por páneles independientes.
- Sin datos de sesgos documentados por el autor; por su herencia de SmolLM3 y su entrenamiento de nicho, no se recomienda para usos fuera de mineralogía.
- APD-2.0 permite uso comercial y modificaciones; conviene conservar los avisos de licencia.
- Origen comercial de kits Pro: este modelo es una demostración; las funcionalidades adicionales del autor se venden por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mineralogy
- Modelo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mineralogy
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit Pro del autor: https://drbrentallenjensen.gumroad.com/l/kyzlcr
- Página del autor: https://drbrentallenjensen.gumroad.com
- Contacto directo con el autor: no disponible.
