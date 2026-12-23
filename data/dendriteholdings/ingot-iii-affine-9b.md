# dendriteholdings/Ingot-III-Affine-9B

## Resumen

Ingot-III-Affine-9B es un modelo de generación de texto en formato GGUF publicado por dendriteholdings como espejo público del ganador de una competición de cuantización dentro de Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia más fiel al original. Los pesos corresponden byte a byte al envío del minero con hotkey `5Fxe3K1EaTb64frEAkYhFSDW8VV7bdQhtTsNHtrdbBbnvfZH` (uid 181), coronado a partir de la submission `d8fce33a-d560-471a-b50e-02bfe0e3177a`.

El modelo deriva de `dendriteholdings/Affine-9B-head` mediante cuantización y cuenta con 8.953.803.264 parámetros según los metadatos del Hub, con un repositorio de 4,1 GB. La métrica que define su calidad es la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del modelo cuantizado: 0,10508 frente a 0,11033 del "king" al que superó en la misma evaluación.

Su relevancia práctica es doble: por un lado, documenta un caso real de cuantización optimizada mediante un mecanismo de incentivos descentralizado; por otro, requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`), ya que el llama.cpp estándar no puede ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de `dendriteholdings/Affine-9B-head`, sin detalles de arquitectura en la información proporcionada) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (esquema de cuantización específico no detallado; el repo ocupa 4,1 GB para ~8,95 B de parámetros) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-III-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna (tipo de transformer, número de capas, atención, etc.) ni sobre el proceso de entrenamiento del modelo base `Affine-9B-head`. Lo que sí está documentado es el proceso de cuantización: el modelo es el resultado de un envío de minero en la subred Ingot de Bittensor, donde los participantes compiten por producir la cuantización que minimiza la divergencia KL respecto al profesor BF16 evaluado sobre los tokens de respuesta de cada dominio, ponderados por su cuota de muestras.

La evaluación ganadora reporta KL(profesor ‖ modelo) = 0,10508, frente a 0,11033 del modelo reinante anterior en la misma evaluación. El layout y el tokenizador coinciden con los de `dendriteholdings/Ingot-genesis-Affine-9B-4GB` (`Ingot-genesis-Affine-9B-4GB.gguf`), mientras que los pesos son los del minero. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución mediante llama.cpp, concretamente el fork de DendriteLabs en el commit `40e2018`, con soporte de `--jinja` para plantillas de chat.
- Capacidades de razonamiento, código, matemáticas, visión, audio, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Evaluación de técnicas de cuantización: el modelo sirve como referencia reproducible para medir cuánto degrada una cuantización concreta respecto a un profesor BF16, usando la KL por token de respuesta como métrica objetiva.
- Investigación sobre incentivos descentralizados: útil para estudiar cómo un mecanismo de validación tipo Bittensor selecciona cuantizaciones de alta fidelidad y qué compromisos de tamaño/calidad emergen.
- Despliegue local de un modelo de ~9 B en 4 GB: adecuado para entornos con VRAM limitada donde se prioriza la fidelidad al profesor sobre la reducción extrema de tamaño.
- Servidor de inferencia ligero con `llama-server`: el comando documentado (`-ngl 99 -fa on --jinja`) permite levantar un endpoint compatible con API de chat en GPU.
- Integración en pipelines de generación de texto conversacional: al ser compatible con endpoints y con plantilla Jinja, puede conectarse a clientes estándar de chat.
- Reproducción de benchmarks de fidelidad: permite replicar la evaluación KL del certamen Ingot para comparar nuevas cuantizaciones contra este ganador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento documentado es la divergencia KL respecto al profesor:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ este modelo), eval ganadora | 0,10508 |
| KL(profesor ‖ king anterior), misma eval | 0,11033 |

Menor es mejor. La métrica se calcula por token de respuesta sobre las distribuciones de siguiente token, ponderando dominios por su cuota de muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa aproximadamente 4,1 GB, por lo que la inferencia completa en GPU requiere del orden de 4-5 GB de VRAM más overhead de contexto KV (no cuantificado en la información disponible).
- GPU recomendadas: no se especifican; el comando documentado usa `-ngl 99` (todas las capas en GPU) con CUDA (`-DGGML_CUDA=ON`), lo que es viable en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM, dado el tamaño del archivo.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018` (`git clone https://github.com/DendriteLabs/llama.cpp`, checkout del commit, build con `-DGGML_CUDA=ON`). El llama.cpp estándar no ejecuta el modelo. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-III-Affine-9B | 8,95 B | no disponible | KL 0,10508 vs profesor | no disponible | GGUF, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | GGUF, mismo layout y tokenizador |
| Affine-9B-head (modelo base) | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face |

No se dispone de datos suficientes para comparar con modelos de propósito general del mismo tamaño (por ejemplo, familias Llama o Qwen de ~9 B), ya que la información proporcionada no incluye benchmarks estándar ni especificaciones de contexto o licencia de este modelo.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados: no hay garantía de cobertura multilingüe.
- Longitud de contexto no disponible: no puede planificarse su uso en tareas de contexto largo sin verificación previa.
- Dependencia de un fork no estándar de llama.cpp: el modelo no funciona con llama.cpp stock, lo que añade riesgo de mantenimiento y de compatibilidad con herramientas del ecosistema.
- Evaluación limitada a la métrica KL del certamen: no hay benchmarks de capacidades (razonamiento, código, matemáticas) que permitan estimar su rendimiento en tareas reales.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser una cuantización de un modelo base, hereda los sesgos y errores del profesor.
- Sesgos conocidos: no disponibles.
- El modelo es un espejo de un envío de minero; el crédito y la responsabilidad sobre los pesos corresponden al minero citado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-III-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
