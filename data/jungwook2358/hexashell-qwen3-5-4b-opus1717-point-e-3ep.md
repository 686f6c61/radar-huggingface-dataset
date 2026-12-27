# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-E-3ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face, orientado a la manipulacion robotica mediante LIBERO. La variante "Point-E" constituye una de las dos cabezas especializadas del sistema HexaShell: su funcion es emitir un escalar espacial seguido del token especial `<NUM>` para cada slot de un plan de accion previamente enmascarado y anotado con etiquetas semanticas.

El modelo parte de Qwen/Qwen3.5-4B (con codificador de vision y merger congelados) y se entrena sobre 1.717 pares de tarea y semilla de LIBERO, con 11.268 ejemplos por epoca y 1.059 actualizaciones de optimizador repartidas en 3 epocas (batch global de 32). Su relevancia practica reside en la descomposicion simbólica de acciones roboticas: el modelo no genera codigo completo, sino los valores numericos de los slots que despues se sustituyen en un prefijo Python forzado, lo que permite validar cada accion en simulador antes de ejecutarla en hardware.

Se publica bajo licencia Apache 2.0 en formato safetensors BF16 (4.539.265.536 parametros, repositorio de 9,1 GB) y esta pensado para emparejarse con la variante Code-E (jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep) dentro de un prototipo concreto de inferencia en dos fases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), ajuste fino supervisado sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B en su variante image-text-to-text, con codificador de vision y merger congelados durante el ajuste. Sobre esa base se aplica un fine-tuning supervisado especifico para una "role instruction" del sistema HexaShell: leer una llamada a herramienta enmascarada con etiquetas `<PLAN>` y `<SEM>`, resolver referencias a partir de observaciones y acciones previas, respetar restricciones laterales y verticales independientes y, dado un prefijo Python forzado que contiene los valores ya generados, emitir el siguiente escalar espacial seguido de `<NUM>`.

El corpus de entrenamiento procede de 1.717 pares exitosos de tarea y semilla de la coleccion original LIBERO. Cada epoca procesa 11.268 ejemplos y el entrenamiento completo supone 1.059 actualizaciones de optimizador (3 epocas, batch global de 32 con ultimo lote parcial). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; el protocolo de generacion depende de instrucciones de rol y prefijos forzados especificos de HexaShell, por lo que no es un generador de texto libre.

## Capacidades

- Generacion de texto condicionada para resolver slots numericos de un plan de accion robotico.
- Razonamiento sobre observaciones visuales y acciones previas para resolver referencias dentro de las etiquetas semanticas `<SEM>` y `<PLAN>`.
- Interpretacion de restricciones espaciales separadas (laterales y verticales) indicadas en el prompt.
- Emision de escalares seguidos del token especial `<NUM>`, pensada para sustituirse en un prefijo Python forzado.
- Uso combinado con modelos de vision-lenguaje y el modelo hermano Opus1717-Code-E para construir un pipeline de dos fases (generacion de codigo y resolucion de puntos).
- Capacidades multilingues y de tool calling generico: no disponibles fuera del protocolo HexaShell.
- No se documenta modo "thinking", audio ni otras capacidades especiales.

## Casos de uso

- Planificacion de manipulacion robotica en simulador LIBERO: el modelo emite el siguiente escalar espacial de una trayectoria mientras el pipeline de codigo mantiene el prefijo Python y las etiquetas antiguas se eliminan antes de validar el codigo completo.
- Imitacion de politicas exitosas: entrenado sobre los 1.717 pares exitosos de LIBERO, sirve para reproducir trayectorias de tareas conocidas y medir la generalizacion a semillas nuevas.
- Prototipado de un agente robotico modular: emparejado con Opus1717-Code-E, permite separar la sintesis de codigo de la estimacion de parametros numericos, algo util para depurar errores por fase.
- Evaluacion de restricciones espaciales: los prompts con restricciones laterales y verticales separadas permiten estudiar como un VLM de ~4,5B interpreta referencias ambiguas (marcas de interrogacion como valores sin especificar).
- Benchmarks internos de generalizacion: el autor documenta 66 episodios con indices de estado inicial 25 o 26, utiles para analizar su sensibilidad a condiciones iniciales concretas antes de extrapolar.
- Validacion previa a hardware: el protocolo exige sustituir valores en el Python completo y ejecutarlo en simulador antes de activar el robot, lo que convierte al modelo en pieza de un bucle de validacion segura en laboratorio.
- Investigacion sobre descomposicion simbolica de acciones: util como referencia para comparar enfoques de "action as code" frente a politicas end-to-end.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 9-10 GB solo para pesos, mas estado de KV y overhead del procesador de vision; con cuantizacion de 8 bits el peso se reduce aproximadamente a 4,5-5 GB (estimacion basada en el numero de parametros, no verificada por el autor).
- GPUs de centro de datos compatibles: A100 40/80 GB, H100, L40S; no requiere tensor parallelism por tamano, pero la infraestructura debe soportar Qwen3.5 en la version de transformers correspondiente.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 y en tarjetas de 16 GB con cuantizacion de 8 bits; en 12 GB probablemente solo con cuantizacion de 4 bits, extremo no documentado por el autor.
- Opciones de despliegue: transformers (biblioteca declarada en la model card); vLLM, llama.cpp, Ollama o TGI no estan verificados para esta variante.
- Latencia y throughput: no disponibles. El protocolo exige coincidencia exacta entre la revision del modelo y la del processor, lo que condiciona el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-E-3ep | 4.539.265.536 | no disponible | VLM ajustado para slots de accion LIBERO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep | no disponible | no disponible | Variante hermana para codigo de accion | Apache 2.0 | Hugging Face |

No se dispone de resultados de rendimiento comparativos; la ventaja de Point-E frente a la base es la especializacion en el protocolo HexaShell, a costa de perder utilidad como modelo conversacional general.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del protocolo HexaShell con prefijos Python forzados y etiquetas `<PLAN>`/`<SEM>` no hay evidencia de comportamiento fiable.
- Riesgo de alucinacion numerica: el modelo emite escalares espaciales; el propio autor exige validar el Python completo en simulador antes de usarlo en hardware.
- Sesgo de distribucion: entrenado solo con 1.717 pares de LIBERO, incluyendo 66 episodios con indices de estado inicial 25 o 26; las comparativas deben interpretarse en el contexto de esas tareas y entornos.
- Idiomas: no se documentan, por lo que se asume que no hay garantias multilingues.
- Requisito de acoplamiento: hay que usar la misma revision para modelo y processor, junto con las instrucciones de rol y el protocolo de generacion de HexaShell.
- Sin benchmarks publicados ni metricas de descargas o likes (0/0) en el momento de la consulta: no hay evidencia independiente de calidad.
- Uso comercial permitido por Apache 2.0, pero sin garantias de seguridad para sistemas fisicos.
- Repositorio de 9,1 GB en BF16; la cuantizacion a formatos ligeros no esta documentada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-3ep
- Modelo hermano (Code-E): https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
