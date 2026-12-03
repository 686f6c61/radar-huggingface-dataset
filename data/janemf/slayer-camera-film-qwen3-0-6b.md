# janemf/slayer-camera-film-qwen3-0.6b

## Resumen

Slayer Camera Film Qwen3-0.6B es un ajuste fino (fine-tuning) de Qwen3-0.6B en su variante de 4 bits para MLX, desarrollado por el usuario janemf. No es un modelo conversacional de propósito general, sino un componente especializado que propone un único ajuste firmado sobre el estado de "película" de una cámara virtual del proyecto Slayer. Recibe el estado actual de la película y una petición en inglés, y emite una acción JSON (por ejemplo, `{"field":"wide","op":"add","value":7}`) o un objeto vacío, que Slayer valida contra un contrato de edición antes de que un operador la apruebe.

El modelo parte de `mlx-community/Qwen3-0.6B-4bit` y se ha continuado entrenando sobre un adaptador LoRA histórico de Slayer durante 96 actualizaciones sobre 96 filas de entrenamiento seleccionadas. Los pesos finales se han fusionado en una distribución MLX autónoma con pesos empaquetados en 4 bits y tensores auxiliares en BF16. Con solo 0,6 mil millones de parámetros y un repositorio de 0,3 GB, está pensado para ejecutarse en Apple Silicon mediante el runtime MLX y el wrapper Go de Slayer.

Su relevancia es acotada: demuestra un patrón de modelo pequeño, especializado y con contrato estricto para tareas de edición estructurada dentro de un pipeline mayor. No sustituye a un modelo generalista ni está pensado para uso autónomo; su utilidad depende del sistema Slayer que lo rodea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado; pesos empaquetados en 4 bits para MLX |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pesos empaquetados) con tensores auxiliares en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (distribucion MLX fusionada, `weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3-0.6B, tomado en su versión cuantizada a 4 bits de `mlx-community/Qwen3-0.6B-4bit` (commit `73e3e38d981303bc594367cd910ea6eb48349da8`). Sobre ese base se continuó un adaptador LoRA histórico de Slayer durante 96 actualizaciones de optimizador con Adam, learning rate 0.00001, rango 8, escala 10, sobre ocho capas, batch size uno, pérdida sobre tokens del asistente, semilla de sampler 229234 y límite de caché de 1024 MB. El corpus de continuación son estados de película estructurados de Slayer y objetivos de edición firmados. La pérdida de validación final medida fue 0,004828 sobre 8 batches (partiendo de 0,005731). El adaptador se fusionó en los pesos MLX para esta distribución.

La innovación no está en la arquitectura, sino en el contrato de salida: el modelo emite una única acción JSON sobre un campo de película (ancho y alto en píxeles, rayos por lado de píxel, campo de visión en grados `wide`, y multiplicador de exposición), con operaciones `set`, `add` y `multiply`. Quedan fuera del contrato la pose de cámara, la iluminación, la geometría de escena y la autoría de conjunto completo. El sistema Slayer valida la propuesta y evalúa la escena resultante antes de que un operador la conserve. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset, solo los recuentos resumidos y los hashes de los ficheros internos de entrenamiento y validación.

## Capacidades

- Generación de una única acción JSON de edición de película a partir del estado actual y una petición en inglés.
- Emisión de objeto vacío cuando no procede ninguna acción.
- Operaciones estructuradas `set`, `add` y `multiply` sobre los campos de película definidos en el contrato.
- Soporte de tool calling / function calling: no disponible como capacidad general; la salida es una acción estructurada validada por Slayer.
- Soporte de agentes y razonamiento multi-paso: limitado; el modelo propone un ajuste directo por turno, y las secuencias condicionales y la colocación autónoma de cámara están declaradas como no cualificadas.
- Capacidades multilingües: solo inglés.
- Capacidad especial: salida estrictamente estructurada sujeta a un contrato de edición y validación externa; no dispone de modo thinking documentado en esta ficha.

## Casos de uso

- Edición asistida de campo de visión en un editor de cámara virtual: el modelo recibe el estado de película y una petición como "increase the field of view by seven degrees" y devuelve `{"field":"wide","op":"add","value":7}`, que Slayer valida antes de aplicarlo.
- Ajuste de resolución de película: para peticiones de cambio de ancho o alto en píxeles, el modelo propone la operación `set` o `add` correspondiente sobre el campo adecuado, con revisión manual del operador.
- Corrección de exposición: el modelo puede proponer un multiplicador de exposición mediante `multiply` o `set`, aunque la evaluación reportada muestra un fallo al intentar reducir la exposición a la mitad (la incrementó), por lo que requiere validación.
- Ajuste de rayos por lado de píxel: el wrapper Go de Slayer probó un smoke de dos turnos con una edición de rayos y otra de campo de visión; el modelo es adecuado para proponer este tipo de ajuste dentro del flujo validado.
- Integración en pipelines de autoría de escenas: como componente de un sistema mayor que mantiene el estado de la película entre turnos, el modelo aporta propuestas directas que el operador aprueba o rechaza.
- Prototipado en Apple Silicon: con 0,3 GB de repositorio y runtime MLX, sirve para experimentar con flujos de edición estructurada en un portátil o equipo de sobremesa con Apple Silicon sin infraestructura GPU dedicada.
- Evaluación de contratos de edición: útil como banco de pruebas para validar que un contrato JSON estricto se respeta y que las propuestas inválidas se detectan antes de aplicarse.

## Benchmarks y rendimiento

Los datos de evaluación disponibles son internos y de alcance reducido, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual los reporta el autor:

| Evaluacion | Resultado |
|---|---|
| Replay de estado fijo, 28 turnos de 14 escenas archivadas retenidas (modelo base padre) | 26 de 28 exactos |
| Replay de estado fijo, 28 turnos (adaptador continuado) | 27 de 28 exactos |
| Replay de estado fijo, 28 turnos (export fusionado) | 27 de 28 exactos |
| Evaluacion fresca de tres familias con estado real arrastrado entre turnos (modelo fusionado 4 bits) | 5 de 6 turnos y 2 de 3 secuencias completas de dos turnos; los tres primeros turnos directos pasaron; el fallo fue una rama de exposicion tras cruzar un umbral un cambio de campo de vision |
| Test directo sobre los cinco campos de pelicula (modelo 4 bits) | 5 de 6 turnos exactos; fallo al pedirle reducir la exposicion a la mitad (la incremento) |
| Smoke del wrapper Go de dos turnos | una edicion de rayos y una de campo de vision aceptadas; detecto un objetivo absoluto erroneo anterior antes de aplicarlo |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta pensado para el runtime MLX en Apple Silicon con memoria unificada. El repositorio ocupa 0,3 GB, por lo que la huella de pesos es del orden de cientos de MB.
- GPU recomendadas: Apple Silicon (series M) con runtime MLX; no se documentan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPU de consumo NVIDIA.
- Opciones de despliegue: runtime MLX de Apple Silicon, directorio de modelo fijado y wrapper Go de Slayer; el instalador de Slayer registra este pack para la ruta `camera-film` verificada. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slayer Camera Film Qwen3-0.6B | 0,6 mil millones (4 bits) | no disponible | Ajuste especializado en edicion de pelicula con contrato JSON | Apache 2.0 | Hugging Face, runtime MLX |
| Qwen3-0.6B (base) | 0,6 mil millones | no disponible en esta ficha | Modelo generalista de texto | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-0.6B-4bit | 0,6 mil millones (4 bits) | no disponible en esta ficha | Version cuantizada para MLX del base | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos especializados en edicion estructurada) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo emite una accion de edicion de pelicula segun el contrato de Slayer; no es un modelo conversacional de proposito general.
- Solo ingles: las peticiones deben formularse en ingles.
- Ambito restringido: la pose de camara, la iluminacion, la geometria de escena y la autoria de conjunto completo quedan fuera del contrato.
- Secuencias condicionales y colocacion autonoma de camara declaradas como no cualificadas; el uso previsto es una propuesta directa con revision manual.
- Fallos documentados: incremento de exposicion cuando se le pidio reducirla a la mitad, y fallo en una rama de exposicion tras cruzar un umbral un cambio de campo de vision.
- Riesgo de alucinacion: el autor mitiga con validacion externa en Slayer y revision del operador; no debe aplicarse la salida sin validar.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del ecosistema Slayer y de su contrato de edicion; el estado del manifiesto se reporta como `unqualified`.
- Dependencia de infraestructura: requiere runtime MLX en Apple Silicon y el wrapper Go de Slayer; no hay soporte documentado para otras plataformas.
- El modelo base esta cuantizado a 4 bits, lo que puede degradar la precision en comparacion con el base en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janemf/slayer-camera-film-qwen3-0.6b
- Modelo base: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit/tree/73e3e38d981303bc594367cd910ea6eb48349da8
- Codigo fuente de Slayer: https://github.com/janearc/slayer
- Instalacion local y peticion sintetica: INSTALL.md (en el repositorio del modelo)
- Receta de ajuste fino y datos sinteticos: native-runtime/fine-tune/README.md (en el repositorio del modelo)
- Licencia y atribucion: NOTICE (en el repositorio del modelo)
