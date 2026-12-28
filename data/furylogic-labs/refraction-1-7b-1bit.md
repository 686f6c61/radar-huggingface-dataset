# FuryLogic-Labs/Refraction-1.7B-1bit

## Resumen

Refraction 1.7B-1bit es una vista previa de investigación publicada por FuryLogic-Labs que explora el entrenamiento completo de un modelo de lenguaje con todos sus pesos en estado de 1 bit. Parte de la base LiquidAI/LFM2-1.2B, identificada en la model card como LFM3-1.7B, y comprime 153 matrices (atención, FFN y proyecciones de convolución corta) a un único signo por peso, con una escala fp16 compartida por cada grupo de 64 pesos, lo que da 1,25 bits por peso (1,00 de signo más 0,25 de escala). El resultado son 1,466 mil millones de pesos binarios entrenables y un fichero de pesos de 718 MiB frente a los 3,3 GiB de la versión fp16.

La relevancia de este artefacto no es su calidad lingüística, sino la metodología: demuestra un bucle de entrenamiento a 1 bit completo, incluido el estado del optimizador, que cabe en 2,1–2,6 GiB de VRAM de una única GPU de 8 GB. El autor advierte de forma explícita de que el modelo es inestable y no produce inglés coherente: emite fragmentos con forma de palabra. La perplejidad (cross-entropy) fuera de corpus medida es de 8,01 frente a 4,18 del modelo base en fp16.

Se publica bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y está orientado a inspeccionar el método y sus modos de fallo, no a su uso en producción ni delante de usuarios finales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 de Liquid AI (transformer con proyecciones de convolución corta), pesos binarios por signo con escala fp16 por grupo de 64 |
| Parámetros totales | 1,7 B (etiqueta del modelo); 1,466 B en forma de 1 bit |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 1 bit binario (signo + escala fp16, 1,25 bpw); controles en el paper: 8 bits, 4 bits y ternario de 1,58 bits |
| Idiomas soportados | Inglés y código (según metadatos); el autor advierte de que todavía no habla inglés de forma coherente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (718 MiB) y GGUF (718 MiB, bit a bit idéntico, diferencia máxima 0) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura LFM3 de Liquid AI (etiquetas `lfm3` y `liquid-ai`), con 153 matrices cuantizadas que cubren atención, FFN y proyecciones de convolución corta. La codificación post-entrenamiento divide cada matriz en grupos de 64 pesos y almacena una escala fp16 α por grupo junto a un signo por peso, según la fórmula W[n,k] ≈ q[n,k] · α[g] con q ∈ {−1,+1}. La escala se ajusta por mínimos cuadrados (que converge a mean|W| para un código binario) en lugar de por max|W|, que en matrices reales de transformer conserva solo el 18,5 % de pesos no nulos. El error relativo medido sobre las 153 matrices es 0,6147 frente a un suelo teórico de 0,60296 para α·sign(w) sobre una gaussiana, es decir, el codificador queda a un 1,9 % del óptimo posible con un signo por peso.

El entrenamiento es a 1 bit de extremo a extremo, con los 1,466 B de signos entrenables y estado del optimizador de 1 bit por parámetro (momentum con signo), sin Adam ni AdamW. El autor describe cinco elementos técnicos: gradientes exactos para la escala, ya que la propagación hacia delante es lineal en α y ∂L/∂α = Σ(dL/dW · q), con estimador de gradiente solo en la rama del signo; una función de autograd personalizada que decodifica y libera las matrices fuera del grafo, reduciendo el pico de memoria de un OOM a 7578 MiB hasta 2212 MiB; un optimizador MuonClip con momentum binario, paso polar para matrices y paso SGD-momentum para parámetros 1-D, con realimentación de error de 1 bit amortiguada (ganancia 0,5); flips estocásticos de signo con probabilidad 0,01 para evitar memorizar el corpus en 20 pasos; y activaciones de 1 bit mediante rotación de Hadamard con escala por mínimos cuadrados en forma cerrada. La implementación de referencia del optimizador, solo con numpy, está en `muonclip_1bit_ref.py`.

El entrenamiento se realizó sobre 4000 secuencias de 64 tokens procedentes de 8 corpus, con un pico de VRAM de 2,1–2,6 GiB. La cross-entropy fuera de corpus cayó de forma monótona: 10,22 en el paso 0, 9,44, 8,43 y 8,01 a los 800 pasos, mientras que la cross-entropy sobre el corpus quedó en 3,886. El autor subraya que la brecha de 3,8 nats frente a fp16 se debe a los datos y no a un defecto del método: un signo por peso no puede preservar un modelo preentrenado, de modo que los modelos de 1 bit deben reaprender el lenguaje; BitNet lo hace con unos 10¹² tokens y esta ejecución usó 256 K.

## Capacidades

- Generación de texto en inglés: nominalmente soportada por la arquitectura, pero en la práctica el modelo emite fragmentos con forma de palabra, no frases. El autor incluye salidas greedy literales que muestran cadenas incoherentes.
- Código: la etiqueta de idioma incluye `code` y el modelo base cubre código, pero no hay evidencia de que esta versión lo produzca de forma utilizable; las salidas de ejemplo muestran restos de texto tipo `def quicksort(arr):` seguidos de basura.
- Razonamiento, matemáticas, visión, audio: no disponibles; no hay documentación que las respalde.
- Tool calling y function calling: no disponibles.
- Agentes y razonamiento multi-paso: no disponibles.
- Multilingüismo: solo inglés y código según metadatos; sin cobertura verificada de otros idiomas.
- Capacidad especial: es un experimento de entrenamiento con pesos y estado del optimizador en 1 bit, empaquetado en safetensors y GGUF bit a bit idénticos. No se documentan modos de razonamiento ni etiquetas think.

## Casos de uso

- Investigación sobre entrenamiento de 1 bit: reproduce el bucle completo de entrenamiento con pesos, gradientes y estado del optimizador a 1 bit en una sola GPU de 8 GB, e incluye la implementación de referencia en numpy para auditar cada corrección del optimizador.
- Estudio de las curvas de pérdida en regímenes de datos reducidos: el autor documenta una ejecución de 800 pasos sobre 8 secuencias que colapsó a cross-entropy de corpus 0,28 y produjo basura en bytes, frente a la subida monótona de la pérdida fuera de corpus en la ejecución válida; sirve como ejemplo reproducible de memorización frente a aprendizaje.
- Generación y prueba de formatos cuantizados: el GGUF resultante es bit a bit idéntico al safetensors (diferencia máxima 0), lo que permite validar herramientas de empaquetado binario y conversión de formatos sin gasto de cómputo.
- Comparación de codificadores binarios: permite verificar el error relativo del codificador por mínimos cuadrados frente al suelo teórico de 0,60296, y contrastar con los controles de 8,4 y 1,58 bits del mismo estudio.
- Validación de código personalizado en transformers: el modelo requiere `trust_remote_code` y sus funciones de autograd son un banco de pruebas para medir el pico de memoria de capas decodificadas en tiempo de ejecución.
- Docencia sobre cuantización: ilustra con números concretos por qué la cuantización de 1 bit destruye un modelo preentrenado (brecha de 3,8 nats frente a fp16) mientras que 8 bits es casi sin pérdida (4,1743 frente a 4,1763).

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino cross-entropy sobre 512 tokens de prosa fuera del corpus de entrenamiento. Se reproducen tal cual los publica el autor.

| Etapa | Cross-entropy | Fuente |
|---|---|---|
| Base fp16 (LFM3-1.7B) | 4,1763 | C.13 |
| Pesos de 8 bits (control) | 4,1743 | C.13 |
| Pesos de 4 bits (control) | 4,5662 | C.13 |
| Ternario de 1,58 bits (formato retirado) | 12,4044 | C.13 |
| Este artefacto, binario, paso 0 | 10,22 | C.15 |
| Este artefacto, binario, 800 pasos | 8,0132 | C.15 |
| Cross-entropy de corpus tras la ejecución | 3,8862 | C.15 |

El autor explica que en el paper existen dos líneas base de 1 bit con resultados distintos: 10,18 corresponde a una conversión ternaria de un checkpoint concreto inicializado con max|W|, y 12,4044 a la escalera C.13, que aplica un único cuantizador de forma uniforme a todas las matrices. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Peso del artefacto: 718 MiB en safetensors y 718 MiB en GGUF, por debajo de los 3,3 GiB del fp16. El tamaño del repositorio es de 1,5 GB.
- VRAM de entrenamiento medida: 2,1–2,6 GiB de pico para todo el modelo de 1,7 B, tras reducir un OOM a 7578 MiB hasta 2212 MiB con la función de autograd personalizada.
- VRAM de inferencia: no disponible de forma explícita en la información proporcionada. Dado el tamaño de los pesos (718 MiB) y que las embeddings, normas y convoluciones permanecen en fp16, cualquier GPU de consumo con 4 GB o más debería poder cargarlo, siempre que exista compatibilidad con el código personalizado.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento cabe en una única GPU de 8 GB y no nombra modelos concretos.
- Cabe en GPU de consumo: sí, según el dato de VRAM de entrenamiento de 2,1–2,6 GiB; no se especifican modelos concretos.
- Opciones de despliegue: transformers con `trust_remote_code` (la model card indica etiqueta `custom_code` y `endpoints_compatible`), y GGUF mediante herramientas compatibles con este formato; vLLM, llama.cpp, Ollama y TGI no aparecen documentados en la información disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CE fuera de corpus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Refraction-1.7B-1bit | 1,7 B (1,466 B en 1 bit) | No disponible | 8,0132 | Apache 2.0 | 718 MiB, safetensors y GGUF |
| LiquidAI/LFM2-1.2B (base) | 1,2 B | No disponible | No disponible | No disponible | No disponible |
| LFM3-1.7B fp16 (referencia en el estudio) | 1,7 B | No disponible | 4,1763 | No disponible | 3,3 GiB en fp16 |
| BitNet (referencia bibliográfica) | No disponible | No disponible | No disponible | No disponible | Reentrenamiento con ~10¹² tokens |

La comparación directa solo es posible frente a las variantes de cuantización del mismo estudio (8 bits: 4,1743; 4 bits: 4,5662; ternario 1,58 bits: 12,4044), todas ellas sobre la misma base LFM3-1.7B.

## Limitaciones y advertencias

- Estado inestable y sin inglés utilizable: el propio autor avisa de que el modelo no habla inglés, emite fragmentos con forma de palabra y no debe ponerse delante de usuarios.
- Brecha de calidad de 3,8 nats frente al base fp16 (8,01 frente a 4,18), achacada a que un signo por peso no conserva el modelo preentrenado y a que solo se usaron 256 K tokens de entrenamiento frente a ~10¹² en BitNet.
- Riesgo de memorización con datos escasos: con 8 secuencias y 800 pasos la ejecución colapsó a cross-entropy de corpus de 0,28 con salida corrupta.
- Riesgo de alucinación: el modelo no produce texto coherente, por lo que cualquier salida debe considerarse ruido de alta perplejidad y no información fiable.
- Sesgos: no disponibles; no hay evaluación de sesgos.
- Limitaciones de idioma y contexto: solo inglés y código según metadatos, sin cobertura de otros idiomas y sin longitud de contexto documentada.
- Requisito de código personalizado: se debe ejecutar con `trust_remote_code`, lo que implica auditar `refraction.py` antes de cargarlo en entornos de confianza limitada.
- Compatibilidad: no hay información sobre soporte en motores de inferencia habituales; no se documenta funcionamiento con vLLM, llama.cpp, Ollama ni TGI.
- Licencia: Apache 2.0 permite uso comercial, pero el estado experimental e inestable desaconseja cualquier despliegue en producción.
- Parámetros: el conteo de parámetros del repositorio no está verificado según la información de Hugging Face; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FuryLogic-Labs/Refraction-1.7B-1bit
- Modelo base declarado: LiquidAI/LFM2-1.2B (referenciado en los metadatos del repositorio)
- Implementación de referencia del optimizador: muonclip_1bit_ref.py (incluida en el repositorio del modelo)
- Ficheros de pesos: model.safetensors y refraction-b1.gguf (incluidos en el repositorio del modelo)
- Paper citado por el autor (referencias C.13 y C.15): no disponible como enlace en la información proporcionada
