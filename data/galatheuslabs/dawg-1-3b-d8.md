# galatheuslabs/dawg-1.3b-d8

## Resumen

DAWG-1.3B-d8 es un modelo de lenguaje base en inglés desarrollado por Galatheus Labs, orientado a la generación de texto por completado y a la investigación sobre arquitecturas con pesos generados. Aunque la denominación "1.3B" alude al tamaño de un transformer denso equivalente (1.313.626.112 parámetros con las mismas dimensiones), el checkpoint almacena únicamente 73.053.536 parámetros: los pesos de cada bloque se generan dinámicamente a partir de un código compacto, lo que reduce el almacenamiento de pesos en un factor de 17,98× respecto al modelo denso de igual forma.

El modelo se entrenó sobre la muestra FineWeb-Edu 10BT con tokenización GPT-2 y una ventana de contexto de 1.024 tokens. Es un checkpoint intermedio seleccionado por pérdida de validación en el paso 28.750, tras 1.884.160.000 objetivos de predicción de siguiente token. No tiene ajuste por instrucciones ni interfaz de chat: está pensado para completar texto y para inspeccionar probabilidades del siguiente token.

Su relevancia actual reside en dos aspectos: propone una arquitectura de pesos generados (tiles con MLP local, matrices decodificadoras compartidas y un generador recurrente) y ofrece un runtime de navegador con WebGPU y WebAssembly que permite ejecutar inferencia local sin enviar datos a un servidor. El modelo se distribuye como un array FP16 empaquetado de 146 MB con un manifiesto que incluye forma, tamaño y digest SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas con pesos generados por tiles (MLP local + matrices decodificadoras compartidas + generador recurrente) |
| Parámetros totales | 73.053.536 almacenados; 1.313.626.112 equivalentes en un denso de la misma forma |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; 256 tokens en navegador (incluyendo el prompt) |
| Tipos de cuantización | FP16 (pesos); aritmética FP32 en navegador; códigos de matriz cacheados en FP16 con WebGPU |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Array FP16 empaquetado little-endian (`model.f16`) con manifiesto; runtime propio de navegador (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 24 capas con anchura oculta de 2.048, 16 cabezas de atención y anchura feed-forward de 8.192. La innovación principal está en la representación de pesos: cada tile emplea un MLP local y una de ocho matrices decodificadoras compartidas; un generador recurrente actualiza los códigos de tile a lo largo de las capas. Cada proyección incorpora además una corrección específica de capa de rango 16. El embedding de tokens y la salida comparten una factorización de rango 1.024, y cada posición utiliza 512 valores aprendidos. El sufijo "d8" indica que cada grupo de 64 pesos generados parte de ocho valores aprendidos.

El entrenamiento utilizó la muestra FineWeb-Edu 10BT con tokenización GPT-2. Se realizaron actualizaciones con 64 secuencias de 1.024 objetivos cada una, acumulando 1.884.160.000 objetivos de predicción de siguiente token hasta el paso 28.750, punto en el que se seleccionó el checkpoint por pérdida de validación muestreada. No se menciona RLHF, DPO ni ajuste por instrucciones. En validación, sobre 999.424 objetivos retenidos en 976 ventanas no solapadas de 1.024 tokens, el checkpoint obtuvo 3,5578 nats por token y una perplejidad de 35,08, evaluado con autocast BF16 de PyTorch antes de la conversión al formato de navegador.

## Capacidades

- Generación de texto por completado de siguiente token; el modelo está diseñado para iniciar una frase e inspeccionar las probabilidades del siguiente token.
- Modelo base sin ajuste por instrucciones: no mantiene un formato de chat ni sigue instrucciones de sistema.
- Capacidad multilingüe limitada al inglés.
- Inferencia local en navegador mediante WebGPU y WebAssembly, con prompts y completados que permanecen en el dispositivo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre pesos generados: el modelo permite estudiar el compromiso entre almacenamiento de parámetros y calidad, comparando su perplejidad (35,08) con la de un denso de igual forma y con el modelo previo DAWG-355M-d4 (3,8486 nats por token).
- Demostraciones educativas en navegador: el tutorial interactivo y la demo WebGPU permiten mostrar generación de texto y probabilidades del siguiente token sin infraestructura de servidor, útil en docencia y divulgación.
- Evaluación de arquitecturas compactas: con 146 MB de pesos FP16 frente a 2.627 MB de un denso equivalente, es adecuado para experimentos sobre compresión y representación de pesos en entornos con almacenamiento restringido.
- Prototipado de completado de texto en inglés: para tareas de autocompletado simple donde no se requiere seguir instrucciones ni mantener conversaciones multi-turno.
- Pruebas de runtime de navegador: sirve como banco de pruebas para validar el runtime DAWG (WebGPU/WebAssembly), el manifiesto con SHA-256 y la carga de pesos empaquetados.
- Análisis de fiabilidad factual: la model card documenta fallos concretos (por ejemplo, describir una capa de hielo en la superficie de la Luna), lo que lo convierte en un caso de estudio sobre la relación entre pérdida de validación y corrección factual.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| Pérdida de validación | 3,5578 nats/token | 999.424 objetivos retenidos, 976 ventanas de 1.024 tokens |
| Perplejidad | 35,08 | Mismo conjunto; evaluación con autocast BF16 en PyTorch |
| Objetivos de entrenamiento | 1.884.160.000 | Checkpoint en el paso 28.750 |
| Comparación interna | DAWG-355M-d4: 3,8486 nats/token | Mismo split, tras 1.000.013.824 objetivos; dimensiones y presupuesto distintos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos FP16 ocupa 146.107.072 bytes (unos 139 MiB); el path WebAssembly en CPU necesita aproximadamente 978 MiB solo para la memoria del modelo, más memoria para la descarga, workers y navegador.
- GPU recomendadas: no se especifican modelos concretos; el runtime de navegador requiere WebGPU para aceleración y se recomiendan navegadores de escritorio.
- GPU de consumo: no hay datos publicados sobre compatibilidad con GPUs concretas (RTX 4090, etc.); la ruta documentada es el navegador con WebGPU o WebAssembly.
- Opciones de despliegue: runtime DAWG de navegador (WebGPU y WebAssembly), con demo CPU en `?cpu`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la primera ejecución puede tardar más que las predicciones posteriores.

## Comparativa con modelos similares

| Modelo | Parámetros almacenados | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAWG-1.3B-d8 | 73.053.536 (1,3B equivalentes) | 1.024 (256 en navegador) | 3,5578 nats/token; ppl 35,08 | No disponible | Hugging Face + demo de navegador |
| DAWG-355M-d4 | No disponible | No disponible | 3,8486 nats/token (mismo split) | No disponible | Hugging Face |
| Transformer denso de igual forma | 1.313.626.112 | No disponible | No disponible | No aplica | Referencia arquitectónica |

La comparación con modelos de terceros de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni interfaz de chat: no debe usarse como asistente conversacional sin un ajuste posterior.
- Riesgo de repetición, respuestas incorrectas y texto sesgado u ofensivo, según advierte la propia model card.
- Una menor pérdida de validación no garantiza respuestas factuales; se documenta un fallo factual en una completación sobre la superficie de la Luna.
- Contexto limitado a 1.024 tokens en entrenamiento y 256 tokens en el navegador (incluyendo el prompt), lo que restringe tareas de contexto largo.
- Soporte exclusivo de inglés.
- Licencia no disponible: no puede confirmarse la permisibilidad de uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Formato de pesos propietario del runtime DAWG: no es directamente compatible con safetensors, GGUF ni con los motores de inferencia habituales.
- El checkpoint es intermedio (paso 28.750) y la evaluación incluye el split de validación usado para la selección, lo que puede introducir un sesgo optimista en la métrica reportada.
- La ruta WebAssembly en CPU requiere cerca de 978 MiB de memoria solo para el modelo, además de la descarga y los workers; se recomienda escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/galatheuslabs/dawg-1.3b-d8
- Demo en navegador: https://galatheus-labs.github.io/dawg/paper/demo/
- Demo WebAssembly (CPU): https://galatheus-labs.github.io/dawg/paper/demo/?cpu
- Tutorial interactivo: https://galatheus-labs.github.io/dawg/paper/tutorial.html
- Código fuente DAWG: https://github.com/galatheus-labs/dawg
- Runtime de navegador: https://github.com/galatheus-labs/dawg/tree/main/paper/demo
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
- Modelo previo DAWG-355M-d4: https://huggingface.co/galatheuslabs/dawg-355m-d4
