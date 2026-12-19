# AlienHu/nav2-turn7-no-history-20261219-6a16a2f-step600

## Resumen

`AlienHu/nav2-turn7-no-history-20261219-6a16a2f-step600` es un checkpoint intermedio de un adaptador LoRA de navegación visual-lenguaje (visual-language navigation) entrenado sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario AlienHu y corresponde al paso 600 de un total previsto de 2268 actualizaciones, tras 192.000 muestras reales consumidas de un plan de 725.466. El adaptador está especializado en decidir movimientos discretos (26 movimientos, 7 rutas y STOP) a partir de una imagen RGB de 640×480 y una instrucción en inglés.

El interés de esta ficha es doble: por un lado, documenta un adaptador de investigación en una tarea concreta de robótica y navegación en simulador; por otro, sirve como ejemplo de snapshot intermedio que no debe confundirse con un modelo final. El autor indica explícitamente que los resultados definitivos se publicarán en un repositorio separado y que no se ha medido tasa de éxito (SR) ni SPL en bucle cerrado ni sobre conjuntos de validación.

El modelo entrena con LoRA sobre pesos congelados de Qwen3.5-4B, añade una proyección de entrada y una cabeza de decisión, y suma 170.241.033 parámetros entrenables. Requiere descargar por separado los pesos base de Qwen3.5-4B en una revisión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.5-4B con proyección de entrada y cabeza de decisión (26 movimientos / 7 rutas / STOP) |
| Parametros totales | 170.241.033 parámetros entrenables (adaptador); pesos base Qwen3.5-4B congelados aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch `update-600.pt` con formato nativo `{model, update, config, seen}`; requiere pesos base Qwen3.5-4B en safetensors |
| Entrada | imagen RGB 640×480 e instrucción en inglés |
| Salida | decisión discreta entre 26 movimientos, 7 rutas y STOP |
| Repositorio | 0,7 GB |
| Paso del entrenamiento | update 600 / 2268 |
| Muestras vistas | 192.000 reales de un plan de 725.466 |
| Revisión base | Qwen3.5-4B `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-4B como modelo de lenguaje-visión congelado. Sobre ese backbone se aplican módulos LoRA en las capas de lenguaje, una proyección de entrada que adapta la representación visual y una cabeza de decisión que emite una de las 26 acciones de movimiento, 7 rutas o la acción STOP. El checkpoint `update-600.pt` contiene los parámetros entrenables y el estado de inferencia en formato `{model, update, config, seen}`; el estado del optimizador para reanudar el entrenamiento se guarda localmente y no se ha subido.

El entrenamiento usa un plan de una pasada de 725.466 muestras reales con batch global 320 sobre cuatro GPUs RTX 5880 Ada. En el paso 600 se habían consumido 192.000 muestras. La configuración original conserva el umbral 0,5 del código fuente y un guard del simulador contra giros puros consecutivos. El dataset proviene de `WaltzZ105/nav2-turn7-no-history` y el código de `WaltzZ105/nav2-turn7-no-history` en el commit `6a16a2f`. La pérdida total media de las primeras 100 actualizaciones es 1,80948 y la de las últimas 100 es 1,56731; son métricas de entrenamiento, no de validación.

## Capacidades

- Decisión de navegación visual: dado un frame RGB de 640×480 y una instrucción en inglés, emite una acción entre 26 movimientos, 7 rutas o STOP.
- Navegación instruccional en simulador (turn-based): el diseño "no-action-history" indica que la decisión no depende del historial de acciones previas, solo de la observación actual y la instrucción.
- Procesamiento de imágenes: entrada visual RGB con resolución fija 640×480.
- Comprensión de instrucciones en inglés para tareas de seguimiento de ruta y parada.
- No dispone de tool calling, function calling, modo de razonamiento explícito ni capacidades de audio.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Navegación visual en simulador: integrar el adaptador en un entorno de simulación de robótica para que un agente reciba un frame 640×480 y una instrucción en inglés y devuelva la siguiente acción discreta. Es el uso previsto por el autor.
- Investigación en navegación visual-lenguaje: usar el checkpoint como línea base intermedia para comparar variantes de LoRA, proyecciones de entrada o cabezas de decisión en la misma tarea.
- Evaluación de checkpoints intermedios: analizar la evolución de la pérdida de entrenamiento entre el paso 600 y pasos posteriores para estudiar curvas de aprendizaje en tareas de decisión discreta.
- Prototipado de pipelines de seguimiento de instrucciones: servir el adaptador con la función `decide` del código fuente para probar instrucciones como "Walk to the door and stop." sobre observaciones guardadas.
- Estudio de dependencia del historial de acciones: la variante "no-action-history" permite comparar el rendimiento de políticas sin memoria frente a políticas con historial en la misma tarea.
- Reproducción de experimentos: el repositorio incluye `source/`, `metrics.jsonl`, `TRAINING_SUMMARY.json` y `SHA256SUMS`, lo que facilita reproducir la inferencia y auditar el snapshot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha medido SR ni SPL en bucle cerrado ni sobre conjuntos de validación, y que la evaluación queda a cargo del receptor. Las únicas métricas publicadas son de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida total media, primeras 100 actualizaciones | 1,80948 |
| Perdida total media, ultimas 100 actualizaciones | 1,56731 |
| Muestras vistas en el paso 600 | 192.000 de 725.466 |
| Actualizacion | 600 / 2268 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende de los pesos base Qwen3.5-4B (4B parámetros) más el adaptador de 170 millones de parámetros; en bfloat16 los pesos base rondan los 8 GB, aunque el dato exacto no está publicado.
- GPU recomendadas: el entrenamiento se realizó en cuatro RTX 5880 Ada; para inferencia se requiere una GPU con suficiente VRAM para Qwen3.5-4B en bfloat16.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 12-16 GB o más, pero no hay medición publicada.
- Opciones de despliegue: el código de ejemplo usa PyTorch con `transformers` (`AutoModel`, `AutoProcessor`) y carga el checkpoint con `torch.load(..., mmap=True, weights_only=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de navegación visual-lenguaje con las mismas características (LoRA sobre Qwen3.5-4B, salida de 26 movimientos / 7 rutas / STOP, sin historial de acciones). Como referencia del backbone, el modelo base es Qwen/Qwen3.5-4B, pero no se dispone de datos de rendimiento de este adaptador frente a alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 600 de 2268): no representa el modelo final y su rendimiento puede ser inferior al de versiones posteriores.
- No se ha medido SR ni SPL en bucle cerrado ni en validación; el autor delega la evaluación en el receptor.
- Requiere descargar por separado los pesos base Qwen/Qwen3.5-4B en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; el repositorio solo contiene el adaptador y el código.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Solo soporta inglés como idioma de instrucción.
- La resolución de entrada está fijada en 640×480 RGB.
- El estado del optimizador no se incluye en el snapshot, lo que impide reanudar el entrenamiento desde este repositorio.
- No se incluyen imágenes de entrenamiento ni mallas de escena; la inferencia debe aportar sus propias observaciones.
- El diseño "no-action-history" implica que la política no usa el historial de acciones, lo que puede limitar tareas que requieran memoria de trayectoria.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AlienHu/nav2-turn7-no-history-20261219-6a16a2f-step600
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/WaltzZ105/nav2-turn7-no-history/tree/27221c859d9232c81aae3ad4136c1129076c1be5
- Código fuente (commit 6a16a2f): https://github.com/WaltzZ105/nav2-turn7-no-history/tree/6a16a2f6de3cb8ff480d93b96b7383dfeb01e090
