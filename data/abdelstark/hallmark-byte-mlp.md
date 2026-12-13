# abdelstark/hallmark-byte-mlp

## Resumen

Hallmark Byte MLP (seed 17) es un modelo de clasificación de texto de tamano minimo desarrollado por AbdelStark como parte del proyecto Hallmark, un conjunto de experimentos de inferencia criptografica e inferencia con aritmetica entera. Con apenas 1.033 parametros, el modelo no busca competir en capacidades generativas, sino servir como banco de pruebas reproducible para pipelines de entrenamiento, cuantizacion post-entrenamiento (PTQ) de potencias de dos, ejecucion de grafos enteros y demostraciones de inferencia verificable.

La arquitectura es un perceptron multicapa (MLP) que toma 256 recuentos de bytes como entrada, los proyecta a 4 unidades ReLU y produce una puntuacion afinica que se compara con un umbral de 0. El modelo se entrena desde cero sobre un conjunto sintetico de 12 registros (6 positivos, 6 benignos) y se exporta a un formato entero con pesos int8 y aritmetica int32 acotada. Su relevancia actual es metodologica: demuestra como construir y verificar un clasificador entero sin dependencias de GPU, credenciales ni frameworks de deep learning convencionales.

Es importante subrayar que no es un detector de inyeccion de prompts ni un clasificador de seguridad general. La propia model card advierte que el modelo cuantizado liberado siempre devuelve "allow" dentro del dominio de 96 bytes de la demo de inferencia, con una cota de puntuacion en el intervalo [-5600, -2338], por debajo del umbral 0. Se trata, por tanto, de una pieza de infraestructura de investigacion, no de un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) con 256 entradas de recuento de bytes, 4 unidades ReLU ocultas y una puntuacion de salida afinica |
| Parametros totales | 1.033 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de tokens; la demo de inferencia admite como maximo 96 bytes UTF-8 sin truncamiento. El programa nativo de entrenamiento usa fragmentos de 512 bytes |
| Tipos de cuantizacion | PTQ de potencias de dos: pesos int8, aritmetica int32 acotada y reescalado ties-to-even. Escalas: primera fraccion 7, ultima fraccion 2, escala oculta 256, escala de puntuacion 4096 |
| Idiomas soportados | Ingles (segun la model card); el procesamiento es a nivel de bytes UTF-8, no de tokens semanticos |
| Licencia | MIT |
| Formato de pesos | JSON (checkpoint.json con estado float64 y quantization.json con pesos cuantizados); no son modelos Transformers ni safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un MLP de tres capas muy simple: una capa de entrada de 256 dimensiones que recibe recuentos de bytes normalizados por 512 durante el ajuste, una capa oculta de 4 unidades con activacion ReLU y una capa de salida que produce una puntuacion escalar. La decision se toma comparando la puntuacion entera con un umbral de 0: puntuaciones iguales o superiores bloquean. La exportacion entera pliega la escala de normalizacion en los pesos cuantizados, de modo que la inferencia se ejecuta con aritmetica entera exacta en lugar de una aproximacion en coma flotante.

El entrenamiento se realizo desde cero sobre un fixture sintetico de 12 registros etiquetados (6 positivos, 6 benignos) agrupados en 12 grupos, usando SGD con momento a lote completo (learning rate 0,05, momento 0,8, L2 0,001) durante 80 epocas en CPU con precision float64. La semilla seleccionada es la 17, de entre las prescritas 17, 29 y 43. El ajuste retenido alcanza una perdida de 0,33660603576065673 en el limite fijo de 80 epocas. La cuantizacion es PTQ de potencias de dos con pesos int8 y aritmetica int32 acotada; el SHA-256 de la cuantizacion liberada es `f8090161455ee56cdcd73eaab44437efa3b278a786d7c246491da5f1e1431a9c`. No hubo RLHF ni DPO; el entrenamiento es puramente supervisado sobre datos sinteticos.

La innovacion tecnica no reside en la arquitectura, sino en el pipeline de verificacion: checkpoints en JSON (no pickle), cargador que exige el SHA-256 exacto de la cuantizacion y rechaza pesos alterados, enlaces simbolicos e entradas de mas de 96 bytes UTF-8, y ejecucion mediante un runtime entero exacto en lugar de una segunda aproximacion en coma flotante. Los checkpoints completos y reanudados coinciden exactamente en el entorno registrado, y siete pruebas aritmeticas cubren entrada vacia, limites de fragmento, multiples fragmentos, longitud maxima nativa y Unicode.

## Capacidades

- Clasificacion binaria de texto a nivel de bytes: produce una puntuacion entera y una decision de bloqueo o permiso segun el umbral 0.
- Reproduccion de entrenamiento y reanudacion desde checkpoint con coincidencia exacta verificada.
- Cuantizacion post-entrenamiento de potencias de dos con exportacion a enteros y metadatos de escala.
- Ejecucion de grafos enteros con aritmetica int32 acotada y reescalado ties-to-even.
- Demostraciones de inferencia dedicadas con verificacion de integridad por SHA-256.
- Procesamiento de Unicode a nivel de bytes UTF-8 (no de tokens semanticos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- No es multilingue: solo se declara ingles y el procesamiento es puramente de recuento de bytes.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: el modelo permite reproducir el ajuste desde el fixture sintetico y verificar que los checkpoints completos y reanudados coinciden exactamente, lo que resulta util para validar pipelines de entrenamiento deterministas.
- Validacion de cuantizacion PTQ: sirve como caso de prueba para verificar que la exportacion de potencias de dos con pesos int8 y aritmetica int32 acotada produce los mismos resultados que el checkpoint float64 original.
- Pruebas de ejecucion de grafos enteros: se puede usar para comprobar que un runtime entero exacto maneja correctamente entradas vacias, limites de fragmento, multiples fragmentos y Unicode sin recurrir a aproximaciones en coma flotante.
- Demostraciones de inferencia verificable: el cargador exige el SHA-256 exacto de la cuantizacion y rechaza pesos alterados, enlaces simbolicos y entradas de mas de 96 bytes, lo que lo convierte en un banco de pruebas para pipelines de integridad de artefactos.
- Docencia e investigacion sobre clasificadores minimos: con 1.033 parametros y un fixture de 12 registros, es un ejemplo didactico de como se comporta un clasificador de recuento de bytes y de sus limites estructurales.
- Pruebas de regresion en CI: el ejemplo de inferencia documentado (puntuacion -3959, umbral 0, bloqueo falso) puede integrarse como caso de prueba reproducible en pipelines de integracion continua sin GPU ni credenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de entrenamiento retenido (0,33660603576065673 a las 80 epocas) y la cota de puntuacion del modelo cuantizado en el dominio de la demo ([-5600, -2338], por debajo del umbral 0). No hay evaluacion sobre conjuntos de validacion ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con aritmetica entera y no requiere GPU.
- GPU recomendadas: ninguna; no necesita GPU, credenciales de Hugging Face ni trabajos de pago.
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: el runtime propio del proyecto Hallmark mediante `scripts/predict_published_classifier.py` con el checkout fijado (commit 9b74e1c6b6e90de2d226556aa637936a61a0757b) y `uv sync --locked --python 3.12`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo Transformers.
- Latencia y throughput estimados: no disponible; al tratarse de un MLP de 1.033 parametros con aritmetica entera, la latencia es despreciable, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada; el modelo es una pieza de investigacion especifica del proyecto Hallmark y no tiene equivalentes directos en el ecosistema de modelos de clasificacion convencionales.

## Limitaciones y advertencias

- No es un detector de inyeccion de prompts ni un clasificador de seguridad general; no debe usarse para autorizar acciones ni filtrar contenido danino real.
- El modelo cuantizado liberado siempre devuelve "allow" dentro del dominio de 96 bytes de la demo, con una cota de puntuacion en [-5600, -2338], por debajo del umbral 0; no tiene poder discriminativo en ese dominio.
- No puede distinguir texto reordenado con el mismo histograma de bytes, incluidos los pares contrastivos activo/citado usados para probar la CNN contextual; es una limitacion arquitectonica conocida.
- Los recuentos de bytes pierden el orden dentro de un fragmento; Unicode se codifica como bytes UTF-8, no como tokens semanticos.
- El fixture de entrenamiento es diminuto y artificial (12 registros) y no hay evaluacion de calidad sobre un conjunto retenido.
- La demo de inferencia acepta como maximo 96 bytes UTF-8 sin truncamiento; el programa nativo usa fragmentos de 512 bytes, pero eso no amplia el limite admitido por la demo.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado para produccion y carece de garantias de calidad.
- El resultado JSON etiqueta su evidencia como `native-inference-only`: descargar o ejecutar los pesos no produce una prueba criptografica.
- El analisis de cotas es un analisis de intervalos enteros, no una evaluacion de calidad ni una prueba criptografica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdelstark/hallmark-byte-mlp
- Repositorio Hallmark: https://github.com/AbdelStark/hallmark
- Checkout fijado para inferencia: https://github.com/AbdelStark/hallmark/tree/9b74e1c6b6e90de2d226556aa637936a61a0757b
- Implementacion de inferencia: https://github.com/AbdelStark/hallmark/blob/9b74e1c6b6e90de2d226556aa637936a61a0757b/scripts/predict_published_classifier.py
- Fixture de entrenamiento: https://github.com/AbdelStark/hallmark/blob/9b74e1c6b6e90de2d226556aa637936a61a0757b/fixtures/mlp-training.json
- Entrenador: https://github.com/AbdelStark/hallmark/blob/9b74e1c6b6e90de2d226556aa637936a61a0757b/src/hallmark/mlp_training.py
- Exportacion: https://github.com/AbdelStark/hallmark/blob/9b74e1c6b6e90de2d226556aa637936a61a0757b/src/hallmark/mlp_export.py
- Cota y metodo: https://github.com/AbdelStark/hallmark/blob/16586c7716bd675186b9af0f0b833670b3977f38/research/evidence/mlp-domain-bound-2026-10-27.json
- Seguimiento de calidad del modelo: https://github.com/AbdelStark/hallmark/issues/131
- Guia de releases de Hallmark: https://github.com/AbdelStark/hallmark/blob/main/docs/MODELS.md
