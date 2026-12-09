# AbstractPhil/mini-beatrix-3

## Resumen

mini-beatrix-3 es un modelo de lenguaje de 376 millones de parámetros desarrollado por AbstractPhil, publicado en Hugging Face bajo licencia CC BY-NC-SA 4.0. Se trata del escalón de 32 bloques de la familia "mini-beatrix", una línea de modelos experimentales que abandonan por completo la atención softmax sobre posiciones en favor de mecanismos de atención lineal basados en direcciones firmadas sobre "pizarras" (blackboards) de códigos aprendidos, denominados CausalSplatHUB.

El modelo opera a nivel de byte: no utiliza tokenizador, sino que lee directamente bytes UTF-8 en crudo (vocabulario de 256 valores), lo que elimina cualquier dependencia de un vocabulario preentrenado. Fue entrenado sobre 64.400 millones de bytes durante 245.674 pasos, aproximadamente 295 horas en dos RTX 5090, con un currículo por etapas completado en octubre de 2026.

Su rasgo más distintivo es el sistema de "brazos" (arms): adaptadores desmontables entrenados sobre el núcleo congelado que restauran capacidades de etapas concretas del currículo (perspectiva, conceptos, reglas, aritmética) sin modificar los pesos del núcleo. El paquete incluye tanto el modelo desnudo como el modelo con los brazos montados, y el desmontaje restaura el estado original bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 32 bloques con atención lineal CausalSplatHUB (4 constelaciones x 64 anclas @ D=128 por bloque), sin softmax sobre posiciones; bancos de expertos anclados (3 expertos por bloque) |
| Parametros totales | 377.229.665 |
| Parametros activos | No aplica (no es MoE en el sentido convencional; los bancos anclados despachan 3 expertos por bloque con dispatch firmado) |
| Longitud de contexto | 4096 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors, con custom_code (requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura prescinde de la atención softmax sobre posiciones. Cada uno de los 32 bloques contiene un hub CausalSplatHUB con 4 constelaciones de 64 anclas de dimensión 128, leídas mediante un escaneo por chunks exacto (tamaño 256) y compuestas por presupuesto: los numeradores y las masas de acuerdo se suman antes de una única división, de modo que la operación es reconstructiva y nunca comparativa (sin argmax ni top-k). El estado de prefijo es de tamaño constante: cada capa codifica la secuencia sobre una pizarra direccionada de ancho fijo en lugar de cachearla.

Cada bloque incorpora además un banco de 3 expertos de ancho completo (ff 1024) con dispatch firmado y salidas de experto que nacen en cero. La cabeza es dual: una lectura lineal más una lectura "aleph" firmada (256 anclas @ 256), ajustada al primer lote en el paso 0 para que funcione desde el inicio (mejora de 8,26 a 5,45 bpb en ese lote). El embedding es de trigramas de bytes sobre UTF-8 crudo.

El entrenamiento cubrió 64.400 millones de bytes en 245.674 pasos (unas 295 horas en dos RTX 5090) mediante un currículo por etapas de nueve tipos de texto. El modelo card documenta un "toggle ledger" con el coste en bpb de desactivar cada mecanismo: los hubs aportan +5,86 y +6,41 bpb, la cabeza +1,94 y +1,90, y los bancos +3,40 en la frontera anterior al final. Los brazos de etapa se entrenaron sobre el núcleo congelado como grupos siempre activos, con 4.000 pasos por brazo y silenciamiento sobre el texto de las demás etapas.

## Capacidades

- Generación de texto a nivel de byte sobre UTF-8 crudo, sin tokenizador.
- Razonamiento secuencial sobre reglas if-then con palabras inventadas (etapa 3 del currículo).
- Aritmética pequeña expresada en texto (etapa 4).
- Razonamiento conceptual: categorías, propiedades y diferencias entre objetos (etapa 2).
- Reexpresión de eventos desde distintas perspectivas (etapa 1).
- Brazos de etapa montables y desmontables en caliente, con restauración bit a bit del núcleo.
- Brazo experimental para pies de foto de imágenes (noveno brazo, prototipo no predeterminado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en mecanismos de atención alternativos: el modelo sirve como banco de pruebas reproducible para estudiar atención lineal direccionada frente a softmax, con un toggle ledger que cuantifica la contribución de cada mecanismo en bpb.
- Estudio de currículos por etapas: los brazos permiten aislar y reactivar el conocimiento de una etapa concreta sin reentrenar, útil para analizar olvido catastrófico y transferencia entre dominios.
- Procesamiento de texto sin tokenizador: al leer bytes UTF-8 directamente, resulta adecuado para experimentos con alfabetos, codificaciones o ruido binario que romperían un vocabulario BPE convencional.
- Evaluación de adaptadores desmontables: el patrón de montaje y desmontaje con verificación bit a bit es un caso de estudio para arquitecturas de adaptadores en producción con requisitos de reversibilidad.
- Prototipado de tareas de razonamiento simbólico: las etapas de reglas y aritmética permiten probar si un modelo de 376M puede seguir cadenas if-then y operaciones numéricas simples en texto.
- Docencia y divulgación: el tamaño contenido (377M) y la ausencia de tokenizador facilitan explicar atención, currículos y adaptadores en un entorno de dos GPU de consumo.
- Generación de pies de foto (experimental): el noveno brazo permite explorar la transferencia de un núcleo de texto a descripción de imágenes, aunque es un prototipo no predeterminado.

## Benchmarks y rendimiento

El modelo card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas internas en bits por byte (bpb) sobre textos de etapa y texto web retenido:

| Medición | Brazos desactivados | Grupo stages-1-4 activado |
|---|---|---|
| Texto etapa 1 (perspectiva) | 0,554 bpb | 0,048 bpb |
| Texto etapa 2 (concepto) | 0,721 bpb | 0,112 bpb |
| Texto etapa 3 (reglas) | 0,930 bpb | 0,224 bpb |
| Texto etapa 4 (aritmética) | 1,234 bpb | 0,338 bpb |
| Texto web retenido | 0,951 bpb | +0,0017 bpb de degradación |
| Media de sonda de nueve suites | 0,411 | 0,419 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, unos 0,75 GB de pesos (377M parámetros) más el estado de prefijo de tamaño constante y las activaciones; en la práctica, por debajo de 2 GB para el modelo desnudo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en dos RTX 5090, lo que indica que la inferencia cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al requerir custom_code y trust_remote_code, la vía natural es transformers con AutoModelForCausalLM; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de tokenizador complica su integración en esos servidores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia o con mecanismos de atención lineal direccionada a nivel de byte y tamaño similar.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Solo entrenado y evaluado en inglés; el soporte de otros idiomas no está documentado.
- Contexto limitado a 4096 posiciones.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de veracidad.
- Requiere trust_remote_code, lo que implica ejecutar código del autor en el entorno de inferencia.
- El brazo de pies de foto es un prototipo experimental y no el comportamiento predeterminado.
- La lectura de los bancos al final del entrenamiento (+6,13 bpb) casi duplica las anteriores y el autor indica que está siendo replicada antes de confiar en ella.
- El modelo es de investigación y escala pequeña (377M); su rendimiento en tareas abiertas no está validado con benchmarks estándar.
- Sin tokenizador, la integración en stacks convencionales (pipelines, servidores de inferencia) requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/mini-beatrix-3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
