# Great-Paul/maths-tutor

## Resumen

Maths Tutor es un ajuste fino mediante LoRA de Qwen/Qwen3-0.6B, publicado por el usuario Great-Paul en Hugging Face y distribuido como archivo GGUF cuantizado a 4 bits para llama.cpp. Su proposito es concreto: leer problemas de palabras y preguntas de interes simple dirigidas a alumnos de Primaria 4 a SS1 (secundaria superior) en Nigeria y devolver una ecuacion en formato JSON.

El modelo hereda la arquitectura y el tamano del Qwen3-0.6B original, con 596.049.920 parametros de pesos completos segun los metadatos del Hub, y se publica bajo licencia Apache 2.0. El repositorio ocupa 0,4 GB, lo que refleja la cuantizacion de 4 bits. Es un modelo conversacional, etiquetado como compatible con endpoints, y su idioma declarado es unicamente el ingles.

Su relevancia es limitada pero clara: demuestra un caso de uso educativo muy acotado con un modelo pequeno desplegable en hardware modesto. El propio autor advierte que el modelo puede cometer errores y recomienda resolver la ecuacion generada en codigo y verificar el resultado, lo que lo posiciona como un componente de un pipeline mas amplio y no como un solucionador autonomo fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B; detalles de capas y atencion no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4 bits (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ha ajustado con LoRA, segun indica la model card. No se especifican en la informacion disponible el rango del adaptador, la tasa de aprendizaje, el numero de pasos, el tamano del dataset de ajuste ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se detalla la composicion de los datos de entrenamiento mas alla del dominio declarado: problemas de palabras e interes simple para niveles de Primaria 4 a SS1 en Nigeria.

La innovacion tecnica destacable no esta en la arquitectura sino en el formato de salida: el modelo escribe una ecuacion en JSON, lo que facilita su integracion en un pipeline donde un interprete de codigo resuelve y valida la expresion. El artefacto distribuido es un GGUF de 4 bits pensado para llama.cpp, lo que reduce el peso en disco a 0,4 GB y permite ejecucion en CPU o GPU de gama baja.

## Capacidades

- Generacion de texto conversacional en ingles.
- Lectura de problemas de palabras (word problems) de matematicas escolares.
- Resolucion de preguntas de interes simple.
- Generacion de ecuaciones en formato JSON como salida estructurada.
- Ajuste al curriculo de niveles Primaria 4 a SS1 en Nigeria.
- Modelo base Qwen3-0.6B, que puede aportar capacidades conversacionales generales; no se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Tutoria de matematicas en primaria y secundaria: el modelo recibe un enunciado en ingles y devuelve una ecuacion JSON que un sistema posterior resuelve y presenta al alumno, reduciendo el riesgo de errores aritmeticos del propio modelo.
- Generacion de ejercicios de interes simple: un generador de contenido educativo puede usar el modelo para producir plantillas de problemas y sus ecuaciones asociadas, que luego se validan en codigo.
- Integracion en plataformas de aprendizaje adaptativo: al devolver JSON estructurado, la salida se puede parsear directamente y alimentar un motor de evaluacion o un corrector automatico.
- Prototipado de asistentes educativos en hardware modesto: al ser un GGUF de 4 bits de 0,4 GB, se puede desplegar en portatiles o Raspberry Pi con llama.cpp para demos y pruebas de concepto.
- Pipeline de verificacion de ecuaciones: el modelo actua como extractor de la expresion matematica a partir del texto natural, y un interprete Python o SymPy la resuelve, tal como recomienda el propio autor.
- Investigacion sobre ajuste fino con LoRA en modelos de menos de 1.000 millones de parametros: sirve como referencia reproducible de un caso de dominio muy especifico con Qwen3-0.6B.
- Clasificacion y extraccion de datos en enunciados escolares: el formato JSON permite extraer variables (capital, tasa, tiempo) de problemas de interes simple para su uso en bases de datos educativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF de 4 bits ocupa aproximadamente 0,4 GB en disco; la VRAM necesaria en GPU sera del orden de 1 GB o menos, incluyendo overhead de contexto (estimacion basada en el tamano del archivo, no en mediciones publicadas).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints segun las etiquetas del Hub. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Maths Tutor (Great-Paul) | 596 M | No disponible | GGUF 4 bits | Apache 2.0 | Ajuste LoRA de Qwen3-0.6B para problemas de matematicas escolares en ingles |
| Qwen/Qwen3-0.6B | 596 M | No disponible en esta ficha | Safetensors y GGUF | Apache 2.0 | Modelo base generalista; no especializado en tutoria matematica |
| Qwen/Qwen3-1.7B | No disponible en esta ficha | No disponible en esta ficha | Safetensors y GGUF | Apache 2.0 | Version mayor de la misma familia; mas capacidad pero mayor huella |

La comparativa con otros tutores matematicos especializados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede cometer errores; recomienda resolver la ecuacion en codigo y verificar el resultado antes de confiar en ella.
- Riesgo de alucinacion en la generacion de ecuaciones y en la interpretacion de enunciados, especialmente fuera del dominio de interes simple y problemas de palabras escolares.
- Solo soporta ingles; no hay soporte multilingue declarado.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- El ajuste se orienta a un curriculo especifico (Primaria 4 a SS1 en Nigeria), por lo que su rendimiento fuera de ese ambito es incierto.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, a pesar de que el modelo base Qwen3 las pueda tener; el ajuste LoRA podria haberlas degradado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia publica de validacion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con la advertencia de verificacion por parte del autor.
- El archivo `answers.json` del repositorio contiene respuestas pregeneradas para una presentacion, no un conjunto de evaluacion validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Great-Paul/maths-tutor
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
