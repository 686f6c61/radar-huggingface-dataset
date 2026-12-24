# individual7-la/preppers-buddy

## Resumen

Prepper's Buddy AI es un ajuste fino (LoRA) de Qwen3-1.7B orientado a asistencia en situaciones de supervivencia y emergencias. Lo publica el usuario individual7-la en Hugging Face y está pensado para funcionar de forma local y sin conexión dentro de la aplicación Prepper's Buddy, disponible para teléfonos y ordenadores. El modelo responde a partir de notas de guía que la propia aplicación le entrega en cada consulta, con instrucciones breves y en lenguaje llano.

El entrenamiento se realizó sobre unas 1.250 preguntas y respuestas verificadas extraídas de fuentes oficiales como Ready.gov, FEMA, el Servicio Meteorológico Nacional de EE. UU., los CDC y la Cruz Roja. La distribución incluye dos artefactos: un GGUF de 4 bits (Q4_K_M) de 1,1 GB para llama.cpp en PC y wllama en móviles, y una versión comprimida con el formato zfq (.zq2, 0,89 GB) para el motor zfq en PC.

Su relevancia actual es acotada pero concreta: demuestra cómo adaptar un modelo pequeño de 1,7 mil millones de parámetros para un dominio vertical sensible, con un diseño que prioriza la fidelidad a las fuentes mediante recuperación de contexto en el prompt y filtrado posterior de las respuestas. Los metadatos del Hub indican 193 descargas y 1 like, por lo que se trata de un proyecto reciente y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-1.7B, ajustado con LoRA); detalles internos del modelo base no disponibles en la información proporcionada |
| Parámetros totales | 1.720.574.976 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (4 bits); formato zfq zq2 (0,89 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y zfq (.zq2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros. Sobre esa base se aplicó un ajuste fino con LoRA usando aproximadamente 1.250 preguntas y respuestas verificadas, elaboradas a partir de guías oficiales de Ready.gov, FEMA, el Servicio Meteorológico Nacional, los CDC, la Cruz Roja y otras fuentes gubernamentales de EE. UU. No se especifican en la información disponible hiperparámetros del ajuste, número de épocas, tokens totales vistos ni si se emplearon técnicas como RLHF o DPO.

La innovación principal no está en el modelo en sí, sino en su integración en el pipeline de la aplicación: el modelo está instruido para responder a partir de las notas de guía que recibe en cada consulta ("Guide notes:" seguido de las notas y "Question:"), en pasos cortos y claros, y sin añadir hechos propios. Además, la aplicación comprueba cada frase de la respuesta contra la guía y descarta lo que no esté respaldado. El prompt esperado es de tipo ChatML.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas y respuestas sobre preparación para emergencias y supervivencia.
- Respuesta condicionada a notas de contexto: el modelo usa la guía proporcionada en el prompt y evita añadir información no respaldada por ella.
- Formato de respuesta en pasos breves y lenguaje sencillo.
- Soporte de conversación multi-turno mediante el formato ChatML esperado.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles (el modelo no las declara).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los tags del modelo.

## Casos de uso

- Asistente offline de preparación para emergencias en móvil: el modelo se ejecuta con wllama y el GGUF Q4_K_M (1,1 GB) en el teléfono, respondiendo a preguntas sobre kits de emergencia, protocolos de evacuación o cortes de suministro a partir de las notas de guía que la app inyecta en cada turno.
- Consulta de procedimientos ante fenómenos meteorológicos: dado que el entrenamiento incluye fuentes del Servicio Meteorológico Nacional, encaja para orientar sobre avisos de tormentas, inundaciones o huracanes, siempre que la app aporte las notas relevantes del contexto.
- Primeros auxilios de baja complejidad: con fuentes CDC y Cruz Roja en el conjunto de entrenamiento, el modelo puede guiar pasos básicos como RCP o vendajes, con la advertencia explícita de que no sustituye a asistencia médica profesional.
- Gestión de suministros y conservación de alimentos: puede responder sobre almacenamiento de agua, raciones, caducidades o conservación sin electricidad, respaldándose en las notas de guía.
- Verificación de listas de equipamiento: el patrón de respuesta en pasos breves permite usarlo para comprobar que un kit de emergencia incluye los elementos recomendados por FEMA o Ready.gov.
- Aplicación de escritorio con presupuesto de recursos muy bajo: para equipos sin GPU, el modelo de 1,7 B en Q4_K_M o en zfq (0,89 GB) puede correr en CPU con llama.cpp o el motor zfq, integrándose en una app local que llama al modelo por API compatible con endpoints.
- Filtrado de contenido peligroso mediante doble control: la combinación de respuestas sujetas a las notas y el filtrado frase a frase de la app lo convierte en un candidato para escenarios donde no se desea que el modelo improvise procedimientos no verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,1 GB en disco y en memoria para el GGUF Q4_K_M; aproximadamente 0,89 GB para la versión zfq zq2. No se dispone de estimaciones oficiales de VRAM en ejecución.
- Cabe sin dificultad en GPU de consumo: modelos como RTX 3060, RTX 4060, RTX 4090 o incluso gráficas integradas pueden alojar el modelo; el diseño está orientado a CPU y a teléfonos mediante wllama.
- GPU de servidor (A100, H100): no son necesarias para un modelo de 1,7 B en 4 bits.
- Opciones de despliegue: llama.cpp (para el GGUF), wllama (en Android/iOS), motor zfq (para el formato .zq2) y, potencialmente, cualquier runtime compatible con GGUF. Los tags indican compatibilidad con endpoints, aunque no se detallan los detalles de despliegue.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Prepper's Buddy AI (este modelo) | 1,72 B | No disponible | Inglés | Apache 2.0 | Supervivencia y emergencias, ajuste LoRA sobre Qwen3-1.7B |
| Qwen3-1.7B (modelo base) | 1,72 B | No disponible en esta ficha | Multilingüe según su model card original | Apache 2.0 | Propósito general |
| Modelos de 1-2 B de propósito general | En torno a 1-2 B | Variable | Variable | Variable | Propósito general |

No se dispone de datos de benchmarks ni de modelos comparables específicos de dominio (asistencia en emergencias) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que las respuestas pueden ser incorrectas y que, ante lesiones graves, debe buscarse ayuda médica real; en caso de emergencia, recomienda llamar al 911.
- El modelo está entrenado para responder solo a partir de las notas de guía que recibe; fuera de ese patrón (sin "Guide notes:" en el prompt) su comportamiento no está garantizado.
- Está entrenado con fuentes estadounidenses (Ready.gov, FEMA, NWS, CDC, Cruz Roja de EE. UU.), por lo que sus recomendaciones pueden no ser aplicables a otros países.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar escenarios con notas extensas.
- Riesgo de alucinación presente como en cualquier modelo de 1,7 B; la app compensa con filtrado frase a frase, pero dicho filtrado no está incluido en el modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-1.7B y las condiciones de atribución.
- El número de descargas (193) y la fecha de creación (diciembre de 2026) indican un proyecto muy reciente, sin validación comunitaria extensa.
- Los tags indican "base_model:quantized:Qwen/Qwen3-1.7B", por lo que el ajuste pudo realizarse sobre una versión cuantizada del base, lo que puede afectar a la precisión final.

## Enlaces

- Hugging Face: https://huggingface.co/individual7-la/preppers-buddy
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Fuentes citadas por el autor en la model card (sin URL explícita): Ready.gov, FEMA, Servicio Meteorológico Nacional de EE. UU., CDC, Cruz Roja
