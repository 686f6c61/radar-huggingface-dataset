# FuryLogic-Labs/Refraction-1.7B-1bit

## Resumen

Refraction-1.7B-1bit es un modelo de lenguaje de 1,7 mil millones de parámetros derivado de LiquidAI/LFM3-1.7B y publicado por FuryLogic-Labs como vista previa de investigación. Su particularidad es que no se trata de una cuantización posterior a la inferencia, sino de un modelo entrenado íntegramente en 1 bit: cada peso se almacena como un signo (±1) más una escala fp16 compartida por grupos de 64 valores, lo que da 1,25 bits por peso y reduce el fichero de pesos de 3,3 GiB en fp16 a 718 MiB.

El modelo emplea la arquitectura LFM3 de Liquid AI (transformer con proyecciones de convolución corta) y se distribuye con código personalizado de carga y generación. El autor lo etiqueta explícitamente como experimental e inestable: el modelo no produce inglés coherente y emite fragmentos con forma de palabra en lugar de frases, con una entropía cruzada fuera de corpus de 8,01 frente a 4,18 del modelo base en fp16.

Su relevancia es metodológica más que práctica: demuestra que es posible entrenar de extremo a extremo todos los 1,466 B de signos con un optimizador de estado en 1 bit (MuonClip sin Adam) dentro de una única GPU de 8 GB, con un pico de VRAM de 2,1 a 2,6 GiB. Se publica para inspeccionar el método y sus modos de fallo, no para desplegarlo ante usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer con proyecciones de convolución corta), base LiquidAI/LFM3-1.7B |
| Parametros totales | 1.700 millones (1,466 B en forma de 1 bit; el resto en fp16: embeddings, norms y conv) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit (signo + escala fp16 por grupo de 64, 1,25 bpw); controles de 4 y 8 bits usados solo en evaluación |
| Idiomas soportados | en, code (declarados; en la práctica no genera lenguaje utilizable) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (718 MiB) y GGUF (718 MiB, contenedor autodescriptivo, bit a bit idéntico) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y comprime 153 matrices (todas las proyecciones de atención, FFN y convolución corta) a un signo por peso. Cada matriz se aplana y se corta en grupos de 64; por grupo se guarda una escala fp16 α ajustada por mínimos cuadrados (que converge a mean|W| en un código binario) y un signo por peso, de modo que W ≈ q·α con q ∈ {−1,+1}. El error relativo de pesos medido sobre las 153 matrices es 0,6147, frente a un suelo teórico de 0,60296 para α·sign(w) sobre una gaussiana: el codificador queda a un 1,9 % del óptimo posible con un signo por peso.

El entrenamiento a 1 bit es la aportación técnica. La escala α es lineal en el forward, por lo que su gradiente ∂L/∂α = Σ(dL/dW·q) es exacto y solo la ruta del signo necesita estimador, aplicado matriz a matriz. Una función de autograd personalizada decodifica, multiplica y libera en el forward, y calcula dx = dy·Ŵ y dα_g analíticamente en el backward, con lo que las matrices decodificadas son locales y no nodos del grafo; el pico de memoria bajó de un OOM a 7578 MiB hasta 2212 MiB. El optimizador es MuonClip con estado de 1 bit (momentum como buffer de signos, sin Adam en ningún punto): paso polar de Muon para matrices, SGD-momentum para parámetros 1-D, feedback de error amortiguado con ganancia 0,5 y flips de signo estocásticos con probabilidad 0,01 para evitar memorizar el corpus en 20 pasos. Las activaciones también se cuantizan a 1 bit mediante rotación de Hadamard y escala por mínimos cuadrados en forma cerrada.

El entrenamiento usó 800 pasos sobre 4000 secuencias de 64 tokens procedentes de 8 corpus (256 K tokens en total), con todos los 1,466 B de signos entrenables y 2,1–2,6 GiB de VRAM. La entropía cruzada fuera de corpus cae de forma monótona (10,22 → 9,44 → 8,43 → 8,01), lo que indica aprendizaje y no memorización; una ejecución anterior de 800 pasos sobre 8 secuencias colapsó a CE de corpus 0,28 y produjo basura de bytes.

## Capacidades

- Generación de texto: formalmente soportada por la interfaz (`generate()` en `refraction.py`), pero el modelo no produce lenguaje utilizable; emite fragmentos con forma de palabra.
- Razonamiento, matemáticas y código: no operativos en la práctica; el ejemplo de salida del autor para una función `quicksort` es ruido.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo declara en y code, pero no genera inglés coherente.
- Capacidades especiales: ninguna. El interés está en el método de cuantización y entrenamiento a 1 bit, no en las capacidades del modelo.
- Carga en dos formatos: safetensors y GGUF, con salida bit a bit idéntica (max|diff| = 0).
- Implementación de referencia del optimizador en numpy puro (`muonclip_1bit_ref.py`), con autotests que verifican cada una de las cuatro correcciones.

## Casos de uso

- Investigación sobre entrenamiento de precisión extrema: el modelo sirve como banco de pruebas reproducible para estudiar si un transformer puede aprender con todos sus pesos en 1 bit y estado de optimizador en 1 bit, partiendo de un presupuesto de 256 K tokens y una sola GPU de 8 GB.
- Validación de optimizadores de 1 bit: `muonclip_1bit_ref.py` permite verificar en numpy, sin dependencias del proyecto, el paso polar de Muon, el feedback de error amortiguado y los flips estocásticos de signo antes de portarlos a otros modelos.
- Estudio de la curva de compresión: los controles publicados (8 bits con CE 4,1743, 4 bits con 4,5662, 1 bit sin entrenar con 10,1846) permiten reproducir el análisis de cuánto degrada cada nivel de cuantización sobre LFM3-1.7B.
- Análisis de modos de fallo de la cuantización a 1 bit: la brecha de 3,8 nats frente a fp16 y las salidas documentadas sirven para caracterizar qué se pierde al pasar a un signo por peso y cuántos tokens hacen falta para recuperarlo.
- Docencia y divulgación sobre cuantización: el contenedor GGUF autodescriptivo y el `config.json` con bloque `quantization` permiten inspeccionar el formato de 1 bit sin herramientas propietarias.
- Pruebas de infraestructura de carga: los dos formatos (safetensors y GGUF) con contenido idéntico son útiles para validar cargadores y pipelines de conversión antes de aplicarlos a modelos en producción.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ningún escenario orientado a usuarios finales.

## Benchmarks y rendimiento

El autor publica entropía cruzada (CE) fuera de corpus en lugar de benchmarks estándar:

| Etapa | CE |
|---|---|
| Base fp16 (LFM3-1.7B) | 4,1763 |
| Pesos de 8 bits (control) | 4,1743 |
| Pesos de 4 bits (control) | 4,5662 |
| Pesos de 1 bit, sin entrenar | 10,1846 |
| Pesos de 1 bit, 800 pasos, 4000 secuencias | 8,0132 |
| Pesos de 1 bit, CE de corpus tras la ejecución | 3,8862 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: el fichero de pesos ocupa 718 MiB en safetensors y 718 MiB en GGUF, frente a 3,3 GiB del base en fp16; el pico medido durante el entrenamiento es de 2,1–2,6 GiB para el modelo completo de 1,7 B.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para entrenamiento (el pipeline se entrenó de extremo a extremo en una sola GPU de 8 GB); para inferencia basta con el espacio de los pesos más las activaciones.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: carga mediante `refraction.py` (safetensors o GGUF) con transformers como librería declarada; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI más allá de la disponibilidad del fichero GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Refraction-1.7B-1bit | 1,7 B (1,466 B en 1 bit) | no disponible | CE fuera de corpus 8,01; no genera lenguaje utilizable | apache-2.0 | Hugging Face, safetensors y GGUF |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | CE fuera de corpus 4,18 | no disponible | Hugging Face |
| BitNet (referencia del autor) | no disponible | no disponible | requiere del orden de 10¹² tokens para reaprender lenguaje | no disponible | no disponible |

El propio autor señala que un signo por peso no puede preservar un modelo preentrenado: 8 bits es sin pérdida, 4 bits cuesta +0,39 de CE y 1 bit cuesta +5,8, por lo que los modelos de 1 bit deben reaprender el lenguaje, algo que BitNet hace con unos 10¹² tokens frente a los 256 K usados aquí.

## Limitaciones y advertencias

- El modelo es inestable y no habla inglés: emite fragmentos con forma de palabra, no frases. No debe ponerse delante de usuarios.
- Brecha de 3,8 nats de CE frente al base fp16; el autor la atribuye a datos insuficientes (256 K tokens), no a un defecto del método.
- Riesgo de alucinación y de salida degenerada muy alto: la salida codiciosa documentada incluye texto sin sentido y tokens de control.
- Sesgos conocidos: no documentados; el modelo no genera texto evaluable.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible y el modelo declara en y code sin cumplir ninguno de los dos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado experimental e inestable del modelo lo desaconseja en producción.
- El modelo base es LiquidAI/LFM3-1.7B; cualquier restricción adicional de ese modelo debe comprobarse por separado.
- Requiere código personalizado (`trust_remote_code`): el cargador `refraction.py` y el bloque `quantization` de `config.json` no son estándar de transformers.
- El recuento de parámetros de la plataforma no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Publicado el 16 de diciembre de 2026 y actualizado el 17 de diciembre de 2026; 435 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FuryLogic-Labs/Refraction-1.7B-1bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Implementación de referencia del optimizador 1-bit MuonClip (en el repo): `muonclip_1bit_ref.py`
- Cargador y generador (en el repo): `refraction.py`
- Ficheros de pesos (en el repo): `model.safetensors`, `refraction-b1.gguf`, `config.json`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
