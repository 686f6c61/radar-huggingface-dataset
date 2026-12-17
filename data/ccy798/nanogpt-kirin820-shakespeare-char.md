# ccy798/nanoGPT-kirin820-shakespeare-char

## Resumen

Shakespeare Char-Level GPT es un modelo de lenguaje de nivel de caracter entrenado desde cero con el framework nanoGPT de Andrej Karpathy sobre el conjunto de datos Tiny Shakespeare. Lo publica el usuario ccy798 en Hugging Face y su proposito es puramente educativo y de investigacion: reproducir el flujo de entrenamiento de un GPT decoder-only minimo sin depender de tokenizadores subword ni de infraestructura de entrenamiento a gran escala.

El modelo tiene 10,65 millones de parametros, una arquitectura transformer decoder-only de 6 capas, 6 cabezas de atencion y dimension de embedding de 384, con un tamano de bloque (longitud de contexto) de 64 caracteres y un vocabulario de 65 simbolos. Genera texto en ingles a nivel de caracter, por lo que su salida reproduce el estilo de las obras de Shakespeare pero con limitaciones evidentes de coherencia y ortografia.

Su relevancia es didactica: sirve como referencia para entender el ciclo completo de entrenamiento (dataset, configuracion, checkpoint) de un modelo generativo pequeno, y como banco de pruebas para experimentos de decodificacion, analisis de atencion o cuantizacion en modelos de juguete. No es un modelo apto para produccion ni para tareas de lenguaje natural reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 6 capas, 6 cabezas, embedding de 384 |
| Parametros totales | 10,65 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres (block_size) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`ckpt.pt`), no compatible de forma nativa con Hugging Face Transformers |
| Vocabulario | 65 tokens (nivel de caracter) |
| Dropout | 0,0 |
| Bias | False |
| Dispositivo de entrenamiento | CPU |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de nanoGPT: un transformer decoder-only con 6 capas (`n_layer=6`), 6 cabezas de atencion (`n_head=6`), dimension de embedding de 384 (`n_embd=384`) y un tamano de bloque de 64 (`block_size=64`). No emplea sesgo en las capas lineales (`bias=False`) ni dropout (`dropout=0.0`). El tokenizador es de nivel de caracter con un vocabulario de 65 simbolos, lo que elimina la necesidad de un tokenizador BPE o SentencePiece y simplifica el pipeline de datos.

El entrenamiento se realizo con el framework nanoGPT sobre el dataset Tiny Shakespeare, un corpus de aproximadamente 1 MB con obras de William Shakespeare, y se ejecuto en CPU. No se documenta el numero de tokens procesados, el numero de pasos de optimizacion, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; en un modelo de estas caracteristicas y con este proposito didactico, no se espera ningun tipo de alineamiento posterior al preentrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal: la implementacion es la referencia estandar de nanoGPT.

## Capacidades

- Generacion de texto en ingles a nivel de caracter, imitando el estilo de Shakespeare.
- Continuacion de prompts de texto corto dentro de la ventana de 64 caracteres.
- Modelo de lenguaje de juguete para experimentos de decodificacion (temperatura, top-k, top-p).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue inexistente: solo ingles y limitado al dominio de Shakespeare.
- No dispone de modo de razonamiento, vision, audio ni otras modalidades.
- No es compatible de forma nativa con la libreria `transformers`; requiere cargar el checkpoint con el codigo de nanoGPT.

## Casos de uso

- Docencia de modelos de lenguaje: usar el modelo para explicar en clase como funciona un transformer decoder-only, el mecanismo de atencion y el bucle de entrenamiento de nanoGPT, ya que el checkpoint y la configuracion son pequenos y reproducibles en CPU.
- Reproduccion de experimentos de nanoGPT: sirve como punto de partida para comparar hiperparametros (capas, cabezas, block_size) y observar su efecto en la perplejidad sobre Tiny Shakespeare.
- Experimentos de decodificacion: analizar como cambia la salida al variar temperatura, top-k o top-p en un modelo de caracteres, donde los efectos son mas visibles que en modelos subword.
- Analisis de atencion y visualizacion: inspeccionar los mapas de atencion de las 6 capas sobre secuencias de 64 caracteres para estudiar patrones locales de dependencia.
- Pruebas de cuantizacion y compresion: convertir el checkpoint a precision reducida o a formatos alternativos para medir el impacto en la calidad de generacion en un modelo de 10,65 M de parametros.
- Generacion creativa de texto estilo Shakespeare: producir fragmentos de dialogo o verso en ingles isabelino como ejercicio artistico o demostracion, asumiendo errores ortograficos y repeticiones frecuentes.
- Benchmark de infraestructura: usar el modelo como carga minima para validar pipelines de inferencia en CPU o GPU antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision de entrenamiento (10,65 M de parametros en float32 ocupan aproximadamente 42 MB); en float16 o int8, menos de 30 MB.
- GPU recomendadas: no requiere GPU; el autor entreno en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer, en iGPU e incluso en Raspberry Pi.
- Opciones de despliegue: el checkpoint `ckpt.pt` se carga con el codigo de nanoGPT; no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, aunque es posible exportar los pesos a GGUF mediante conversiones manuales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la generacion de 64 caracteres en CPU deberia completarse en milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shakespeare Char-Level GPT (nanoGPT) | 10,65 M | 64 caracteres | Caracter | MIT | Hugging Face (ccy798) |
| nanoGPT Shakespeare (Karpathy, referencia) | ~10,6 M | 256 caracteres (config por defecto) | Caracter | MIT | Repositorio GitHub de nanoGPT |
| GPT-2 small | 124 M | 1024 tokens | BPE | MIT | Hugging Face |
| TinyStories-1M | 1 M | 256 tokens | BPE | MIT | Hugging Face |

La comparativa se limita a modelos de proposito didactico o de juguete. Frente al nanoGPT de referencia de Karpathy, este checkpoint usa un `block_size` menor (64 frente a 256) y una configuracion de 6 capas y 384 de embedding. Frente a GPT-2 small, la diferencia de escala es de un orden de magnitud y el tokenizador es completamente distinto (caracter frente a BPE), por lo que no son intercambiables en tareas reales.

## Limitaciones y advertencias

- Es un modelo de nivel de caracter: la salida presenta errores ortograficos, repeticiones y gramatica poco natural de forma frecuente.
- Entrenado exclusivamente sobre Tiny Shakespeare: el dominio y el estilo estan muy restringidos y no generaliza a otros temas ni registros.
- La longitud de contexto es de solo 64 caracteres, lo que impide mantener coherencia en textos largos.
- No es compatible de forma nativa con Hugging Face Transformers; requiere el codigo de nanoGPT para cargar `ckpt.pt`, lo que anade friccion de integracion.
- No se han documentado evaluaciones cuantitativas (perplejidad, benchmarks) que permitan estimar su calidad objetiva.
- Riesgo de alucinacion y de generar texto sin sentido: al ser un modelo de juguete, no debe usarse en produccion ni en aplicaciones donde la correccion del contenido sea relevante.
- La licencia MIT permite uso comercial, pero el dataset Tiny Shakespeare tiene su propia licencia y atribucion, que deben respetarse.
- No hay soporte multilingue ni de herramientas, agentes o modalidades adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccy798/nanoGPT-kirin820-shakespeare-char
- Repositorio nanoGPT de Andrej Karpathy: https://github.com/karpathy/nanoGPT
- Dataset Tiny Shakespeare: https://huggingface.co/datasets/tiny_shakespeare (referenciado en la model card)
