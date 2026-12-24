# masaomi346/Qwen4-35B-A3B-Unbound-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ3.5h-mtp es una version cuantizada con precision mixta del modelo Qwen4-35B-A3B, publicada por el usuario masaomi346 en Hugging Face. Se trata de un checkpoint en formato MLX, pensado para ejecucion local en hardware Apple Silicon, generado con la herramienta oQ (oMLX v0.8.9). El repo combina almacenamiento trellis y affine en distintos rangos de bits (de 3 a 8 bits) y pesos en BF16, con un promedio efectivo de 4,178 bits por peso sin la tabla de embeddings N-gram, o 4,474 bits por peso para el checkpoint completo.

El modelo original sigue una arquitectura de mezcla de expertos (Qwen4 MoE), con 35B de parametros logicos en el modelo de lenguaje y activaciones dispersas (el sufijo A3B sugiere unos 3B de parametros activos, aunque no se detalla en la informacion disponible). Incluye ademas una tabla de embeddings N-gram de 20,48B de parametros logicos, un cabezal de vision de 0,447B y un cabezal MTP de 0,859B, lo que eleva el total a 56,823B de parametros logicos. La cuantizacion reduce el almacenamiento real a 29,596 GiB (31,778 GB), lo que permite desplegar un modelo de esta escala en estaciones de trabajo con memoria unificada.

Es relevante ahora porque muestra el estado del arte en cuantizacion mixta de modelos MoE para entornos locales: el uso combinado de trellis (OQ) y affine por grupo permite preservar capas sensibles en mayores precisiones mientras se comprimen agresivamente las menos criticas. El sufijo "mtp" indica inclusion del modulo Multi-Token Prediction para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (qwen4_moe), con cabezal MTP y encoder de vision |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el LM; 20,480B en embeddings N-gram; 0,447B en vision; 0,859B en MTP) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: trellis 3/3.5/4/5/6 bits con escala por fila; affine 3/4/5/6/8 bits con grupos 32, 64 y 128; BF16 e I64 para tensores residuales |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), con almacenamiento trellis y affine |

El reparto de bits mas relevante del checkpoint es: trellis 4 bits con 23,116B de parametros logicos (40,68% del total), embeddings N-gram affine 4 bits con 20,480B (36,04%), trellis 3,5 bits con 5,637B (9,92%) y trellis 3 bits con 4,027B (7,09%). El resto se distribuye entre affine 8 bits, BF16 y cuantizaciones marginales de 5 y 6 bits.

## Arquitectura y entrenamiento

La informacion disponible solo describe el proceso de cuantizacion sobre el modelo base Qwen4-35B-A3B. La arquitectura del checkpoint combina un modelo de lenguaje MoE de 35,038B de parametros logicos, una tabla de embeddings N-gram de 20,480B (cuantizada en affine 4 bits, grupo 32, con 5,00 bits por peso efectivos) y un cabezal MTP de 0,859B, que corresponde a un modulo de Multi-Token Prediction empleado habitualmente para decodificacion especulativa. Tambien se incluye un componente de vision de 0,447B de parametros, lo que indica capacidad multimodal del modelo base.

La cuantizacion se ejecuto con oQ v0.8.9 sobre oMLX, aplicando un esquema mixto por tensor: trellis de 3 a 6 bits con escala por fila para la mayoria de las matrices del LM, y affine por grupo (32, 64 o 128) para embeddings y tensores con requisitos de precision distintos. El almacenamiento final es de 29,596 GiB, de los cuales 16,385 GiB corresponden al LM, 11,921 GiB a los embeddings N-gram, 0,832 GiB a vision y 0,458 GiB al cabezal MTP. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE, con la eficiencia de computo que implica activar solo un subconjunto de expertos por token.
- Procesamiento de imagenes, segun la presencia de un modulo de vision de 0,447B de parametros.
- Decodificacion especulativa mediante el cabezal MTP de 0,859B, que puede acelerar la generacion.
- Razonamiento y generacion de codigo: no confirmado de forma explicita en la informacion disponible, pero esperable en la familia Qwen4.
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Compatibilidad con el runtime MLX de Apple para inferencia local en Apple Silicon.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 29,6 GiB en disco, por lo que puede cargarse en equipos Apple Silicon de 64 GB o superiores (M2 Ultra, M3 Ultra), permitiendo ejecutar un modelo MoE de 35B activos en una estacion de trabajo personal sin GPU dedicada.
- Desarrollo offline de aplicaciones con LLM: util para prototipar asistentes, resumenes o generacion de codigo sin depender de APIs externas, gracias al runtime MLX y al formato safetensors nativo.
- Evaluacion de tecnicas de cuantizacion mixta: investigadores que quieran comparar el impacto de trellis frente a affine en distintas capas pueden usar este checkpoint como referencia y contrastarlo con el modelo base sin cuantizar.
- Generacion acelerada con decodificacion especulativa: el cabezal MTP incluido permite implementar decodificacion especulativa en MLX para reducir la latencia en tareas de generacion larga, como resumenes o redaccion asistida.
- Prototipos multimodales: la presencia de un modulo de vision abre la puerta a demostraciones de descripcion de imagenes o extraccion de informacion visual en entornos locales, siempre que el runtime MLX exponga dicha capacidad.
- Banco de pruebas para pipelines de cuantizacion oQ: el desglose detallado de bits por componente sirve para validar el comportamiento de la herramienta oMLX y calibrar configuraciones antes de aplicar el pipeline a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: los pesos ocupan 29,596 GiB (31,778 GB). En Apple Silicon con memoria unificada, se recomienda un minimo de 48 GB para cargar el modelo y dejar margen a la cache KV; 64 GB o mas es lo recomendable.
- GPUs compatibles: al ser un checkpoint MLX, esta optimizado para Apple Silicon (series M1, M2, M3 y M4, especialmente las variantes Pro, Max y Ultra). No se ha validado en GPUs NVIDIA, AMD o Intel en la informacion disponible.
- Cabe en GPU de consumo: no en tarjetas con menos de 32 GB de VRAM. Con cuantizaciones adicionales podria reducirse, pero no se ofrecen variantes en el repo.
- Opciones de despliegue: el formato MLX safetensors con almacenamiento trellis/affine requiere el runtime MLX de Apple o herramientas compatibles con oQ/oMLX. La compatibilidad con vLLM, llama.cpp u Ollama no esta confirmada.
- Latencia y throughput: no disponibles. El cabezal MTP podria mejorar la velocidad de generacion en decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ3.5h-mtp | 56,823B logicos (35,038B LM + 20,480B N-gram + 0,447B vision + 0,859B MTP) | no disponible | Mixta trellis/affine, media 4,474 bits | no disponible | Checkpoint MLX para Apple Silicon |
| Qwen4-35B-A3B (base) | 35B LM | no disponible | BF16 sin cuantizar | no disponible | Modelo de referencia sin cuantizar |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | 35B LM | no disponible | 4 bits uniformes | no disponible | No presentes en la informacion disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sin licencia declarada: el checkpoint no especifica licencia, por lo que su uso comercial no esta garantizado y requiere consultar la licencia del modelo base Qwen4-35B-A3B.
- Modelo no oficial: publicado por un tercero (masaomi346) a partir de un modelo de la familia Qwen, sin validacion del autor original.
- Sin informacion de contexto: se desconoce la longitud maxima de secuencia del modelo, un dato critico para aplicaciones que requieran ventanas largas.
- Sin benchmarks: no hay resultados publicados que permitan evaluar la perdida de calidad derivada de la cuantizacion mixta.
- Compatibilidad restringida: el formato trellis/affine de oQ puede no cargarse en todos los runtimes MLX ni en herramientas habituales como llama.cpp, vLLM u Ollama.
- Riesgo de alucinacion: inherente a los LLM, agravado por la cuantizacion agresiva en tensores clave; no hay mediciones disponibles.
- Dependencia de Apple Silicon: el despliegue en otros entornos requiere reconvertir los pesos, algo no documentado en la informacion disponible.
- Sesgos y comportamiento multilingue: no documentados en la model card.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/masaomi346/Qwen4-35B-A3B-Unbound-oQ3.5h-mtp
- Repositorio de la herramienta oQ: https://github.com/jundot/omlx
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion disponible.
