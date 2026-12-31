# eborges78/glimmer-ane

## Resumen

Glimmer-ane es una conversión a 3 bits de Muse Glimmer 1.5 30B, un modelo de lenguaje de 30 000 millones de parámetros orientado a tareas de agente de código, desarrollado por Meta como modelo base y empaquetado por el usuario eborges78 para ejecutarse sobre el Apple Neural Engine (ANE). El problema que resuelve es concreto: ejecutar un modelo de 30B en un Mac de 32 GB de memoria unificada con menor consumo energético que las alternativas GGUF de 3 y 4 bits sobre GPU, manteniendo velocidades de generación comparables.

La relevancia radica en que no se trata de un simple reempaquetado: las 52 capas del transformer se compilan como programas del Neural Engine (14 programas `model.mil` con sus pesos), con matrices cuantizadas a 3 bits (y 6 bits en las proyecciones de claves y valores), acompañadas de un modelo draft DFlash2 para decodificación especulativa. El resultado son 9,6 GB de capas neuronales más 1,3 GB de modelo draft, con un consumo del motor de 26-27 W frente a 44-46 W del GGUF de 3 bits en GPU, y 13-14,3 GB de memoria para un contexto de 128K.

El proyecto está en una fase muy temprana (0 descargas, 0 likes, creado el 31 de diciembre de 2026) y requiere un motor propietario (`glimmer-ane`) que no funciona con Core ML, llama.cpp, MLX ni Splash sin modificar. Solo se ha probado en un M6 con 32 GB y macOS 27.3.1, y depende de un framework privado de macOS, por lo que una actualización del sistema puede romperlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (modelo base Muse Glimmer 1.5 30B), cuantizado y compilado como programas del Apple Neural Engine |
| Parámetros totales | 30 000 millones (según nombre del modelo base; el empaquetado ANE ocupa 9,6 GB a 3 bits) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (según referencia al GGUF de 4 bits para contexto de 128K); medido hasta 51 000 tokens en las pruebas de rendimiento |
| Tipos de cuantización | 3 bits por peso en las matrices principales (tablas de 64 pares de valores de 8 bits, índice por cada dos pesos y una escala por fila); 6 bits por peso en las matrices de claves y valores; entradas a 8 bits; modelo draft DFlash2 en Q2_K tuneado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (capas neuronales, heredada de Meta); MIT para el modelo draft (obra derivada de zcomputerwiz sobre el draft de Meta, Apache 2.0) |
| Formato de pesos | Programas `.mil` con `weight.bin` para el Neural Engine; safetensors para el modelo draft; cabezal de salida, normas y tabla de tokens tomados del GGUF `IQ3_XXS` de ISTA-DASLab |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un transformer de 52 capas entrenado por Meta (no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO). Sobre ese base, la conversión de eborges78 recompila cada capa como programas del Apple Neural Engine, con una representación de pesos específica: cada matriz se almacena como una tabla de 64 pares de valores de 8 bits, más un índice por cada dos pesos y una escala por fila; las matrices de claves y valores emplean 6 bits por peso y las entradas se cuantizan a 8 bits. Los valores se ajustaron capa a capa contra el GGUF de 8 bits del modelo, usando código y documentación de código abierto junto con sesiones largas de agente.

Ese ajuste con sesiones de agente es una innovación técnica destacable: según el autor, sin esas sesiones los programas cerraban mal 9 de 190 llamadas a herramientas, y con ellas solo 1 de 194 (frente a 0 de 571 del GGUF de 3 bits en GPU; cifras de un ajuste anterior realizado del mismo modo). Además, el empaquetado incorpora un modelo draft DFlash2 (`dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned` de zcomputerwiz, convertido a safetensors, con normas redondeadas a bf16 y sin cabezal de salida reducido) para decodificación especulativa, lo que permite alcanzar velocidades de generación comparables a las del GGUF de 4 bits en GPU.

## Capacidades

- Generación de texto en inglés con razonamiento explícito (modo *thinking*, con etiquetas think); el autor recomienda dejarlo activado.
- Agente de código (*coding-agent*): escritura y edición de código, con uso de llamadas a herramientas (tool calling).
- Razonamiento matemático y resolución de problemas por pasos (evaluado con GSM8K).
- Instrucciones y seguimiento de formato (evaluado con IFEval).
- Conocimiento multilingüe en chino (evaluado con CMMLU), aunque el único idioma declarado oficialmente es el inglés.
- Decodificación especulativa mediante el modelo draft DFlash2 incluido.
- Entrada de imágenes opcional mediante el flag `--images` del motor; por defecto es solo texto.
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://127.0.0.1:8000`.

## Casos de uso

- Asistente de programación local en Mac: con 128K de contexto y soporte de tool calling, el modelo puede mantener sesiones largas de agente de código en un MacBook Pro de 32 GB sin depender de la nube, con 42 tokens/s en generación y 585-643 tokens/s leyendo contexto largo.
- Agentes multi-paso autónomos: las pruebas con sesiones largas de agente demuestran que el ajuste capa a capa reduce los errores en llamadas a herramientas (1 de 194 mal cerradas frente a 9 de 190 sin ajustar con sesiones), lo que lo hace adecuado para bucles de agente con múltiples invocaciones.
- Automatización de tareas de desarrollo en CI/local: el motor expone endpoints compatibles con OpenAI y Anthropic, por lo que se puede integrar en scripts o pipelines locales que consuman la API en `127.0.0.1:8000`.
- Procesamiento de documentos e historiales largos (hasta 51 000 tokens medidos, con 34 tokens/s de escritura tras 50 000 tokens), con 13-14,3 GB de memoria en lugar de los 17,4 GB mínimos del GGUF de 4 bits.
- Desarrollo en portátil con eficiencia energética: 26-27 W de consumo añadido sobre un Mac inactivo y 0,70-0,83 J por token (incluida la lectura), útil en entornos sin acceso a corriente o con restricciones térmicas.
- Evaluación y experimentación con cuantización en ANE: investigadores interesados en ejecución de modelos de 30B sobre Apple Silicon pueden usar el proyecto para estudiar el equilibrio entre cuantización a 3 bits, calidad (331-335 de 380 respuestas correctas; 994 de 1130, 88,0%) y consumo.
- Tareas de razonamiento y matemáticas con intervención de herramientas: con el modo de razonamiento activado, el modelo resuelve problemas de tipo GSM8K y sigue instrucciones con formato (IFEval), siempre que se permita la decodificación especulativa del draft incluido.

## Benchmarks y rendimiento

El autor publica comparativas de rendimiento medido en un MacBook Pro con M6 (12 núcleos GPU) y 32 GB, aunque no detalla puntuaciones por benchmark individual, sino tasas de acierto agregadas sobre conjuntos de 380 y 1 130 preguntas provenientes de GSM8K, CMMLU, HumanEval e IFEval, con el razonamiento configurado en `low`.

| Métrica | 4 bits (GGUF, GPU) | 3 bits (GGUF, GPU) | 3 bits (Neural Engine) |
|---|---|---|---|
| Tokens/s, prompts cortos | 41 | 43 | 42 |
| Tokens/s, prompts medios | 37 | 48 | 38 |
| Potencia añadida sobre Mac inactivo | 35-36 W | 44-46 W | 26-27 W |
| Energía por token (lectura incluida) | 0,91-1,11 J | 1,09-1,20 J | 0,70-0,83 J |
| Aciertos sobre 380 preguntas | 334 (87,9%) | 339-341 | 331-335 |
| Aciertos sobre 1 130 preguntas | no ejecutado | 1 006 (89,0%) | 994 (88,0%) |

Rendimiento en contexto largo (energía del motor):

| Operación | 4 bits (GPU) | 3 bits (GPU) | 3 bits (ANE) |
|---|---|---|---|
| Lectura de 1 600 tokens nuevos | 471 tok/s, 0,065 J | 650 tok/s, 0,060 J | 585 tok/s, 0,053 J |
| Lectura de 12 600 tokens | 599 tok/s, 0,070 J | 750 tok/s, 0,065 J | 643 tok/s, 0,044 J |
| Lectura de 51 000 tokens | 516 tok/s, 0,081 J | 446 tok/s, 0,094 J | 603 tok/s, 0,051 J |
| Escritura tras 13 700 tokens | 34 tok/s, 0,95 J | 38 tok/s, 1,17 J | 42 tok/s, 0,71 J |
| Escritura tras 50 000 tokens | 30 tok/s, 0,87 J | 36 tok/s, 1,33 J | 34 tok/s, 0,83 J |

La diferencia de 1,1 puntos en las 1 130 preguntas (994 frente a 1 006) está dentro del ruido del test (intervalo de confianza al 95%: -2,4 a +0,3 puntos). Con 380 preguntas no se puede detectar una diferencia inferior a unos 4 puntos frente al GGUF de 4 bits. El GGUF de 8 bits (29,6 GB) no se ejecutó por falta de memoria en el Mac de 32 GB.

## Requisitos de hardware

- GPU recomendada: Apple Silicon M6 con 12 núcleos GPU y 32 GB de memoria unificada (único hardware probado). Un Mac de 24 GB debería poder ejecutarlo con un contexto más corto, según el autor.
- Cabe en GPU de consumo: no aplica; no funciona con GPUs NVIDIA/AMD porque depende del Apple Neural Engine. Los archivos no se ejecutan en Core ML, llama.cpp, MLX ni Splash sin modificar.
- VRAM/memoria estimada: 13 a 14,3 GB para contexto de 128K (frente a 17,4 GB mínimos del GGUF de 4 bits); 9,6 GB de capas neuronales más 1,3 GB de modelo draft en disco.
- Software necesario: macOS 26.4 o superior (solo se probó 27.3.1), Xcode 26 o posterior con toolchain de Metal posterior a 26.2, Python 3.12 a 3.14.
- Opciones de despliegue: únicamente el motor propietario `glimmer-ane` (repositorio en GitHub), que compila el motor, descarga los archivos y el GGUF de 3 bits, y sirve las APIs de OpenAI y Anthropic. Requiere 35 GB de disco y aproximadamente 1 300 segundos (unos 22 minutos) de descarga/compilación según las instrucciones.
- Latencia y throughput estimados: 42 tokens/s en prompts cortos, 38 tokens/s en mediados, 34-42 tokens/s escribiendo tras contextos largos, y 585-643 tokens/s leyendo contexto.

## Comparativa con modelos similares

| Modelo | Cuantización | Parámetros | Contexto | Tokens/s (prompts cortos) | Energía por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Glimmer-ane (eborges78) | 3 bits + ANE | 30B | 128K | 42 | 0,70-0,83 J | Apache 2.0 (draft MIT) | Hugging Face (0 descargas) |
| Muse-Glimmer-1.5-30B-GGUF (Meta) | 4 bits | 30B | 128K | 41 | 0,91-1,11 J | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (ISTA-DASLab) | 3 bits (`IQ3_XXS`) | 30B | 128K | 43 (hasta 48 en prompts medios) | 1,09-1,20 J | Apache 2.0 (según base) | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF | 8 bits | 30B | 128K | no disponible (no ejecutado) | no disponible | Apache 2.0 | Hugging Face |

Las tres alternativas son versiones cuantizadas del mismo modelo base, no modelos distintos. La ventaja diferencial de Glimmer-ane es energética: 26-27 W añadidos frente a 35-36 W (4 bits) y 44-46 W (3 bits), con una calidad estadísticamente equivalente al GGUF de 3 bits y a menos de 4 puntos de diferencia detectable frente al de 4 bits. La desventaja es de despliegue: requiere un motor propietario y un Mac con M6, mientras los GGUF funcionan en llama.cpp/MLX de forma generalizada.

## Limitaciones y advertencias

- Solo se ha probado en un M6 con 32 GB y macOS 27.3.1; otros chips Apple Silicon y versiones de macOS no están verificados.
- Dependencia de un framework privado de macOS: una actualización del sistema puede romper el motor sin previo aviso.
- Incompatibilidad total con Core ML, llama.cpp, MLX y Splash sin modificar; no es un formato portátil.
- El modo de razonamiento debe dejarse activado: sin él, el modelo tiende a omitir llamadas a herramientas e inventar sus resultados.
- Hereda los sesgos y limitaciones de Muse Glimmer 1.5 30B, además de su política de uso (`USAGE_POLICY.md`).
- El idioma declarado es únicamente inglés; el rendimiento en castellano u otros idiomas no está evaluado (CMMLU solo aporta indicios sobre chino).
- Riesgo de alucinación inherente a un modelo de 30B en modo agente; la calidad se redujo ligeramente frente a las alternativas (331-335 aciertos de 380 frente a 334 del 4 bits y 339-341 del 3 bits en GPU), dentro del margen estadístico.
- La licencia Apache 2.0 de las capas neuronales exige respetar también la política de uso del modelo base de Meta; el modelo draft tiene licencia MIT independiente.
- Proyecto recién publicado (31 de diciembre de 2026, 0 descargas y 0 likes): no hay evidencia comunitaria de estabilidad ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eborges78/glimmer-ane
- Repositorio del motor: https://github.com/eborges78/glimmer-ane
- Documentación interna del diseño ANE: https://github.com/eborges78/glimmer-ane/blob/main/docs/internals.md
- Metodología de medición: https://github.com/eborges78/glimmer-ane#how-it-was-measured
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- GGUF de 4 bits: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- GGUF de 3 bits (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo draft DFlash2: https://huggingface.co/zcomputerwiz/dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned
