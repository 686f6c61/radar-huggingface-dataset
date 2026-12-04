# fulkast/realpolicies

## Resumen

`fulkast/realpolicies` es un checkpoint de ejemplo publicado en Hugging Face con el pipeline de robótica. No se trata de un modelo de lenguaje ni de un modelo fundacional: según su propia model card, son pesos de ejemplo generados por el script `scripts/make_example_weights.py` del proyecto Reality Check, y se cargan mediante `policy.example:ExamplePolicy` del repositorio de GitHub asociado. El autor lo describe explícitamente como "not a scoring baseline", es decir, no debe usarse como referencia de rendimiento ni como base de comparación.

El repositorio contiene un único tensor safetensors con 49 parámetros totales y un tamaño de 0,0 GB, lo que corresponde a una capa lineal minúscula. Su función es servir como artefacto de prueba para validar el flujo de carga de políticas dentro del ecosistema Reality Check, no para resolver tareas reales de robótica ni de generación de texto.

Por su naturaleza, esta ficha es necesariamente limitada: no hay información sobre arquitectura de red profunda, datos de entrenamiento, benchmarks ni capacidades funcionales. Cualquier uso en producción sería inadecuado; su relevancia es exclusivamente como pieza de infraestructura de pruebas para desarrolladores que integran el repositorio `realityteampluto/realpolicies`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lineal (capa única de ejemplo; sin transformer ni MoE) |
| Parametros totales | 49 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay información sobre una arquitectura de red neuronal compleja. La model card indica que se trata de un "tiny linear example checkpoint" generado por un script del proyecto Reality Check. No se documentan capas, dimensiones ocultas, funciones de activación ni mecanismos de atención. El número de parámetros (49) es coherente con una transformación lineal de pequeñas dimensiones, probablemente usada para verificar que el pipeline de carga de políticas funciona correctamente.

No se dispone de datos sobre el conjunto de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El checkpoint no ha sido entrenado para ninguna tarea de puntuación; su propósito es puramente demostrativo dentro del repositorio de código.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas.
- No hay soporte declarado de tool calling ni function calling.
- No hay soporte declarado de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües.
- No se declaran capacidades de visión, audio ni modo thinking.
- Su única función conocida es cargarse mediante `policy.example:ExamplePolicy` como ejemplo de integración en el proyecto Reality Check.

## Casos de uso

- Validación del pipeline de carga: sirve para comprobar que el código de `realityteampluto/realpolicies` es capaz de leer un checkpoint safetensors y construir una política de ejemplo antes de sustituirla por pesos reales.
- Pruebas de integración continua: puede usarse en tests automatizados que verifiquen que la API de carga de políticas no se rompe entre versiones, dado su tamaño despreciable y su licencia permisiva.
- Desarrollo de herramientas de inspección: útil para probar utilidades que leen metadatos de safetensors, cuentan parámetros o validan formas de tensores sin necesidad de descargar modelos grandes.
- Docencia y tutoriales: adecuado para demostrar el flujo mínimo de publicación y consumo de un checkpoint en Hugging Face sin incurrir en costes de almacenamiento ni de cómputo.
- Reproducción del script generador: permite verificar que `scripts/make_example_weights.py` produce un artefacto idéntico o equivalente al publicado, como prueba de reproducibilidad del proyecto.
- Punto de partida para experimentos controlados: investigadores que quieran comparar el comportamiento de su propio pipeline de carga frente a un caso trivial pueden usar este checkpoint como referencia nula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no es un "scoring baseline", por lo que no existen métricas de MMLU, HumanEval, GSM8K ni de tareas robóticas asociadas a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB, dado que el checkpoint ocupa 0,0 GB y contiene 49 parámetros.
- GPU recomendadas: cualquiera, incluida CPU; no requiere aceleración por hardware.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con `safetensors` en Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; no aplica al no ser un modelo generativo.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la misma categoría (checkpoints de ejemplo de 49 parámetros para validación de pipelines de robótica). Las alternativas habituales serían otros artefactos de prueba dentro del mismo repositorio o checkpoints triviales generados ad hoc, pero no se dispone de datos públicos para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo funcional: no puede realizar inferencia útil sobre tareas de robótica, texto, visión ni ninguna otra modalidad.
- El autor declara explícitamente que no es un "scoring baseline"; usarlo como referencia de rendimiento invalidaría cualquier evaluación.
- No hay información sobre sesgos, alucinación o limitaciones de contexto porque no existe un modelo entrenado que los pueda presentar.
- La licencia MIT permite uso comercial y modificación, pero el artefacto en sí carece de valor funcional más allá de pruebas de infraestructura.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan idiomas soportados; no debe asumirse ningún soporte multilingüe.
- Cualquier integración en producción debe sustituir este checkpoint por pesos reales entrenados para la tarea objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/fulkast/realpolicies
- Repositorio del proyecto: https://github.com/realityteampluto/realpolicies
- Script generador mencionado en la model card: `scripts/make_example_weights.py` (dentro del repositorio anterior)
- Clase de carga mencionada: `policy.example:ExamplePolicy` (dentro del repositorio anterior)
