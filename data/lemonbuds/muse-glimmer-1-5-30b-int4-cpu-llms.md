# Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs

## Resumen

Muse Glimmer 1.5 30B INT4 CPU-LLMs es un repositorio de Lemonbuds que no contiene pesos, sino un motor de inferencia en C++ (CPU-LLMs) para ejecutar en CPU los pesos INT4 de Muse Glimmer 1.5 30B, un modelo de 30.000 millones de parámetros desarrollado por Meta. El problema que aborda es la ejecución de un modelo de este tamaño sin GPU: el motor lee los pesos ya cuantizados a 4 bits a través de instrucciones SIMD del procesador (AMX o AVX-512, también AVX2 y Apple Silicon) y utiliza decodificación especulativa con el drafter de Meta para amortizar el coste de acceso a memoria.

La relevancia actual reside en que consigue 13,2 tokens/s con un único usuario sobre 4 núcleos virtuales de un Xeon con AMX y 16 GB de RAM, frente a 1,57 tokens/s de llama.cpp en la misma máquina, y mantiene 10,2 tokens/s tras 127.377 tokens de contexto. La arquitectura subyacente del modelo es un transformer de 30B con ventana de 131.072 tokens, licencia Apache 2.0 y soporte únicamente de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida de la model card del modelo original y del uso de un drafter para decodificacion especulativa; no detallada en el repositorio) |
| Parametros totales | 30.000 millones (Muse Glimmer 1.5 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (conversacion abierta por el motor) |
| Tipos de cuantizacion | INT4 (pesos oficiales de Meta); cuantizacion adicional de las capas feed-forward a 3 bits en el fichero de 12,9 GB usado en la comparativa de llama.cpp |
| Idiomas soportados | Ingles (segun la model card del repositorio) |
| Licencia | Apache 2.0 (motor) y Apache 2.0 con politica de uso de Meta (modelo) |
| Formato de pesos | Pesos originales de Meta en INT4, descargados y reordenados por el motor (17 GB); no se publican pesos propios en este repositorio |

## Arquitectura y entrenamiento

El repositorio no publica detalles del entrenamiento del modelo base. Lo que describe es el motor: un ejecutable C++ que lee 13,6 GB de pesos por pasada, por lo que su diseño busca acercar el tiempo de una pasada al tiempo mínimo que exige la memoria. Para ello emplea, por un lado, kernels vectorizados para AMX, AVX-512, AVX2 y procesadores Apple, con validación de dichos kernels durante la compilación; y por otro, decodificación especulativa con el drafter de Meta, que propone un árbol de conjeturas que el modelo verifica, obteniendo aproximadamente cinco tokens por pasada. El motor también puede muestrear en lugar de elegir siempre la palabra más probable.

La cuantización no se modifica: se usan los pesos INT4 oficiales de Meta sin redondear adicionalmente. La calidad reportada frente al original en 16 bits es de una divergencia KL (×1.000) de 67,8 en texto y 40,5 en las respuestas del modelo; en 60 conversaciones públicas la divergencia es de 71,0 frente a 94,8 del modelo Lemon Drop 30B 3-bit de los mismos autores. En pruebas propias con prompts cortos, 17 de 19 tareas verificables programáticamente fueron correctas (las otras dos agotaron el límite de 768 tokens); tras 127.377 tokens de contexto, 18 de las mismas 19 y 26 de 26 preguntas sobre el documento fueron correctas.

## Capacidades

- Generación de texto en inglés con decodificación codiciosa o por muestreo.
- Contexto largo: conversación de hasta 131.072 tokens con el motor proporcionado.
- Decodificación especulativa para aumentar el rendimiento en CPU mediante el drafter de Meta.
- Ejecución multihilo y en lote: 32 peticiones simultáneas con prompts cortos alcanzan 52,4 tokens/s agregados.
- Tareas verificables de razonamiento y código (según los benchmarks publicados por un tercero para los pesos INT4).
- Soporte de tool calling, agentes o multimodalidad: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card indica únicamente inglés.

## Casos de uso

- Inferencia en servidores sin GPU: el motor permite servir Muse Glimmer 1.5 30B en un Xeon con 4 núcleos y AMX a 13,2 tokens/s por usuario, lo que evita depender de aceleradores dedicados en entornos donde solo hay CPU.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto y 10,2 tokens/s tras rellenar 127.377 tokens, es adecuado para resumir, extraer o responder preguntas sobre expedientes extensos sin salir de la máquina.
- Despliegue en estaciones de trabajo con 16 GB de RAM: el requisito de memoria encaja con equipos de oficina, a costa de que el contexto largo y los pesos no quepan juntos y tarde 1,2 GB de disco por pasada; con 24 GB dejan de producirse esos accesos.
- Generación de código asistida en entornos de desarrollo sin GPU: los benchmarks reportados para los pesos INT4 (HumanEval+ 92,7%, LiveCodeBench v6 66,9%) hacen viable el autocompletado y la generación de funciones en portátiles con CPU Apple o x86.
- Aplicaciones de búsqueda y respuesta sobre corpus internos: el motor se compila y descarga el modelo con dos comandos, lo que simplifica el despliegue en entornos aislados con 17 GB de disco libre.
- Inferencia en Apple Silicon: en un M1 Max de 32 GB se obtuvieron unos 14 tokens/s en código y 6-8 en prosa, lo que permite herramientas de escritorio para generación de texto y análisis de documentos sin recurrir a la nube.
- Servicio por lotes de baja concurrencia: con 32 peticiones simultáneas a 52,4 tokens/s sobre una sola máquina CPU, puede cubrir tareas asíncronas como clasificación, redacción o extracción estructurada de información.

## Benchmarks y rendimiento

Rendimiento del motor (Xeon, 4 núcleos virtuales con AMX, 16 GB de RAM):

| Prueba | Este motor | llama.cpp en la misma máquina |
|---|---:|---:|
| 40 tareas variadas, siempre la palabra más probable, incluyendo prompts | 13,2 tokens/s | 1,57 con fichero de 12,9 GB; 0,08 con el fichero oficial (no cabe en memoria) |
| Las mismas 40 tareas, con muestreo | 10,7 tokens/s | no disponible |
| 40 tareas tras 127.377 tokens de contexto | 10,2 tokens/s | no disponible |
| 32 peticiones simultáneas, prompts cortos | 52,4 tokens/s | no disponible |

Calidad de los pesos INT4 (datos publicados por un tercero, con razonamiento bajo):

| Benchmark | Resultado |
|---|---:|
| HumanEval+ | 92,7% |
| AIME 2026 | 80,0% |
| LiveCodeBench v6 | 66,9% |

Advertencias sobre las cifras: la comparativa con llama.cpp se realizó con `llama-bench` sobre 16 tokens y sin drafter, por lo que no es una prueba directamente equivalente; las pruebas se hicieron en una máquina compartida que puede estar hasta un tercio más lenta durante el día. En un M1 Max de 32 GB se reportan aproximadamente 14 tokens/s en código y 6-8 en prosa, que bajan a 1-3 cuando macOS comprime o mueve memoria.

## Requisitos de hardware

- RAM: 24 GB recomendados para cargar pesos y contexto largo juntos; con 16 GB el contexto largo obliga a leer 1,2 GB de disco en cada pasada.
- Disco: 17 GB para el modelo descargado más el código del motor.
- CPU: Xeon con AMX (13,2 tokens/s en la prueba de referencia); funcional con AVX-512 y AVX2, aunque no se han publicado tiempos para procesadores de escritorio.
- Apple Silicon: soportado; tiempos medidos en un M1 Max de 32 GB (unos 14 tokens/s en código y 6-8 en prosa).
- GPU: no se usa GPU; no hay requisitos de VRAM porque el motor es exclusivamente de CPU.
- Sistema operativo: Linux o macOS con procesador Apple; requiere compilador de C++.
- Despliegue: motor propio de Lemonbuds en C++ (clon del repositorio CPU-LLMs y ejecución de `setup.py`); no se indican soportes para vLLM, Ollama, TGI ni llama.cpp en este repositorio.
- Latencia y rendimiento: 13,2 tokens/s por usuario con decodificación codiciosa; 52,4 tokens/s agregados con 32 peticiones concurrentes; aproximadamente 5 tokens por pasada gracias a la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en CPU | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Muse Glimmer 1.5 30B INT4 + motor CPU-LLMs | 30B | 131.072 tokens | 13,2 tokens/s (Xeon AMX, 4 núcleos, 16 GB) | Apache 2.0 + política de uso de Meta | Pesos en Meta; motor en GitHub de Lemonbuds |
| Muse Glimmer 1.5 30B INT4 + llama.cpp | 30B | no disponible | 1,57 tokens/s con fichero de 12,9 GB; 0,08 con el oficial | Apache 2.0 + política de uso de Meta | llama.cpp (no incluido en este repositorio) |
| Lemon Drop 30B 3-bit | 30B | no disponible | no disponible | no disponible | Pesos publicados por Lemonbuds en Hugging Face |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: el motor descarga los pesos INT4 de Meta y no debe tratarse como un modelo independiente.
- El motor no está hecho ni aprobado por Meta; Muse y Meta son marcas registradas de Meta.
- La licencia del modelo incluye la política de uso de Meta además de Apache 2.0, lo que condiciona el uso comercial.
- Solo se declara soporte de inglés; no hay datos sobre calidad en otros idiomas.
- La calidad del modelo es la de la cuantización INT4 de Meta: la divergencia KL frente al original de 16 bits es de 67,8 (×1.000) en texto y 40,5 en respuestas.
- Con 16 GB de RAM y el contexto largo, se leen 1,2 GB de disco por cada pasada, con la consiguiente penalización de latencia.
- En máquinas compartidas el rendimiento puede caer hasta un tercio durante el día.
- No se han medido tiempos en procesadores de escritorio; los datos de rendimiento provienen de Xeon con AMX y de un M1 Max.
- El repositorio no documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse su existencia.
- Las cifras de HumanEval+, AIME y LiveCodeBench proceden de un tercero y no de una evaluación propia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso del modelo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Documentación del motor Glimmer: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Logs de ejecuciones: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Resultados y condiciones: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Detalles de Apple: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/processors/apple.md
- Tablas de comparativas: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Modelo alternativo de los mismos autores: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Página de tercero con benchmarks INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
