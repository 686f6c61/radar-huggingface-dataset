# mabmite/mabmite_2B

## Resumen

mabmite_2B es un proyecto experimental de código abierto desarrollado por el usuario mabmite, implementado en Python con PyTorch, que define un transformer de arquitectura causal entrenado a nivel de carácter (character-level) sobre un vocabulario de 73 símbolos. El modelo, denominado `Mabmite2B`, se dimensiona exactamente en 2.000.000.000 de parámetros y está orientado al idioma ruso según los metadatos de su model card.

Su relevancia no reside en un rendimiento demostrado, sino en su valor didáctico y de ingeniería: sirve como referencia para estudiar el dimensionamiento de un transformer grande (2B parámetros) en PyTorch, validar formas de tensores, estimar consumo de memoria y experimentar con entrenamiento a nivel de carácter en ruso. La model card advierte explícitamente de que, por defecto, los pesos se inicializan de forma aleatoria y no entrenada, y que las operaciones aritméticas exactas y comparaciones las resuelve un analizador `ast` integrado, no los pesos de la red.

Se publica bajo licencia MIT, con pesos no incluidos en el repositorio (el checkpoint `mabmite_2b.pt`, de ~7,45 GB en float32, se genera solo con el flag `--save`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (character-level), máscara causal (`is_causal=True`) |
| Parametros totales | 2.000.000.000 (con vocabulario de 73 símbolos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 578 tokens (BLOCK_SIZE) |
| Tipos de cuantizacion | no disponible (solo float32 y float16 documentados) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`mabmite_2b.pt`), no incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo `Mabmite2B` es un transformer causal con atención de máscara causal (`is_causal=True`), dimensión de embedding de 2048, 16 cabezas de atención, 40 capas de transformer y dimensión de capa FFN de 7941. El vocabulario es de 73 símbolos, definido en `web_data.txt`, lo que implica una tokenización a nivel de carácter. Un detalle de implementación destacable es el ajuste `pad_param` de 793 parámetros para alcanzar exactamente el valor redondo de 2.000.000.000 de parámetros.

No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión. La model card indica que, por defecto, el modelo se inicializa con pesos aleatorios no entrenados, y que la opción `--train-steps N` permite ejecutar N pasos de entrenamiento sobre el texto de `web_data.txt` (por defecto 0). La única innovación funcional mencionada es un analizador `ast` integrado en el modo chat para resolver aritmética y comparaciones, junto con un comando `bold`.

## Capacidades

- Generación de texto a nivel de carácter en ruso (arquitectura causal).
- Modo chat interactivo (`--chat`) con comandos integrados.
- Resolución de expresiones aritméticas y comparaciones exactas mediante el analizador `ast` incorporado (no por los pesos del modelo).
- Evaluación de aritmética como `(12 + 8) * 3` y comparaciones como `5 * 4 > 19` vía parser externo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo ruso documentado.
- Capacidad especial: modo de entrenamiento configurable (`--train-steps`) y guardado de checkpoint (`--save`).

## Casos de uso

- Estudio y enseñanza de arquitecturas transformer: el modelo permite inspeccionar formas de tensores, número de parámetros por capa y flujo de atención causal en un modelo de 2B parámetros, útil en cursos y laboratorios de ingeniería de ML.
- Estimación de requisitos de memoria: al documentarse el tamaño de pesos (~7,45 GB en float32 y ~3,73 GB en float16), sirve para planificar despliegues y comparar el impacto de la precisión en el consumo de VRAM.
- Validación de pipelines de entrenamiento en PyTorch: el flag `--train-steps` permite verificar el bucle de entrenamiento sobre datos de texto (`web_data.txt`) antes de escalar a corpus mayores.
- Prototipado de modelos character-level en ruso: útil para experimentar con generación de texto a nivel de carácter en ruso y medir el efecto del tamaño del vocabulario (73 símbolos).
- Pruebas de infraestructura de inferencia: el checkpoint `mabmite_2b.pt` (generado con `--save`) puede usarse para probar sistemas de carga de modelos de 2B parámetros en entornos de desarrollo.
- Integración de calculadora simbólica: el parser `ast` del modo chat puede reutilizarse en aplicaciones que requieran evaluación de expresiones aritméticas y comparaciones sin depender de los pesos neuronales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,45 GB en float32; ~3,73 GB en float16, según el tamaño de pesos documentado. No se especifica overhead de activaciones ni KV-cache.
- GPU recomendadas: no disponible (no se documentan pruebas de despliegue).
- Compatibilidad con GPU de consumo: los ~7,45 GB en float32 encajan en GPUs con 8 GB o más; los ~3,73 GB en float16 encajan en GPUs con 4 GB o más.
- Opciones de despliegue: el proyecto se ejecuta mediante `python mabmite.py --chat`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mabmite_2B | 2.000.000.000 | 578 | MIT | Hugging Face (pesos no incluidos, se generan localmente) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos por defecto son aleatorios y no entrenados; el modelo no produce generaciones útiles sin entrenamiento previo.
- La resolución de aritmética y comparaciones en el modo chat proviene de un parser `ast`, no de los pesos de la red; no debe interpretarse como capacidad emergente del modelo.
- Ventana de contexto muy corta (578 tokens), insuficiente para tareas de contexto largo.
- Soporte exclusivo de ruso a nivel de carácter; no hay soporte multilingüe documentado.
- La model card no documenta datos de entrenamiento ni evaluaciones de sesgo o alucinación.
- El checkpoint de pesos no está incluido en el repositorio; es necesario generarlo con `--save`.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mabmite/mabmite_2B
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
