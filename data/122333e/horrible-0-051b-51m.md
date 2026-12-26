# 122333e/horrible-0.051B-51M

## Resumen
`horrible-0.051B-51M` es un modelo de generacion de texto de 51,4 millones de parametros publicado por el usuario 122333e en Hugging Face. Se trata de un modelo base experimental de escala muy reducida (0,051B), entrenado con menos de 2.000 millones de tokens y afinado sobre una mezcla amplia de datasets conversacionales e instruccionales. Su interes no radica en el rendimiento, sino en servir como referencia de los limites de un modelo tan pequeno cuando se expone a datos de alta calidad como FineWeb-Edu, Cosmopedia, SmolTalk o Tulu-3.

El autor lo describe explicitamente como "bad" y lo compara de forma desfavorable con Supra-50M-Base, un modelo de escala similar que obtiene puntuaciones superiores en todos los benchmarks que reporta. El contexto de longitud no esta documentado, los idiomas indicados en las etiquetas se limitan al ingles y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones practicas. El repositorio ocupa 0,6 GB e incluye pesos en formato GGUF y ONNX.

Su relevancia actual es limitada como modelo de produccion, pero es util para estudiar escalado, sobreajuste y el efecto de mezclas SFT en modelos por debajo de 100 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo no detallado en la model card) |
| Parametros totales | 51.475.968 (51M) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existen pesos GGUF y ONNX; el autor menciona fp16 de forma no verificada) |
| Idiomas soportados | Ingles (segun etiqueta `language: en`; "no disponibles" en metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y ONNX (library_name: gguf) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion ni uso de RoPE). Por el numero de parametros y la nomenclatura "0.051B" se trata de un modelo densely transformer de escala muy pequena, pero no hay confirmacion tecnica en la informacion proporcionada. El entrenamiento declara menos de 2.000 millones de tokens y una mezcla de datasets que incluye preentrenamiento educativo (`HuggingFaceFW/fineweb-edu`, `wikimedia/wikipedia`, `HuggingFaceTB/cosmopedia`, `HuggingFaceTB/finemath`), datos de razonamiento y matematicas (`openai/gsm8k`, `meta-math/MetaMathQA`), ciencia y QA (`allenai/sciq`, `mandarjoshi/trivia_qa`, `sentence-transformers/natural-questions`) y una capa extensa de SFT conversacional (`smoltalk`, `ultrachat_200k`, `tulu-3-sft-mixture`, `OpenHermes-2.5`, `FineTome-100k`, `Magpie-Pro-300K-Filtered`, `UltraFeedback binarizado`, entre otros).

No se documentan detalles de RLHF, DPO, decodificacion especulativa ni innovaciones tecnicas adicionales. La model card incluye una captura de un ejemplo de chat "cherry picked", sin transcripcion textual ni metricas de evaluacion asociadas.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Conversacion multi-turno basica (el modelo esta afinado con datos SFT conversacionales y tiene pipeline `text-generation`).
- Razonamiento elemental y respuesta a preguntas cortas (se reportan resultados en SciQ, ARC-Easy, PIQA y HellaSwag).
- Resolucion de problemas matematicos muy basicos, derivada de la inclusion de GSM8K y MetaMathQA en el entrenamiento.
- Comprension linguistica superficial (se reporta BLiMP).
- Tool calling / function calling: no documentado; improbable en este tamano.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable.
- Capacidades multilingues: no soportadas segun las etiquetas (solo ingles).
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles.

## Casos de uso
- Investigacion sobre escalado de modelos: usar 51M como punto de referencia en experimentos de scaling laws por debajo de 100M, comparando directamente frente a Supra-50M-Base y otros modelos ligeros.
- Educacion y ensenanza de pipelines de LLM: desplegar el modelo en Ollama (`ollama.com/122333e/50mmodel`) para demostrar el flujo completo (descarga, cuantizacion, inferencia) sin coste de GPU, ya que cabe en CPU.
- Pruebas de integracion en CI/CD: verificar que un servicio de inferencia (vLLM, llama.cpp, TGI) arranca y responde correctamente con un modelo de 0,6 GB en segundos, sin requisitos de VRAM.
- Prototipado de interfaces conversacionales: validar el formato de prompts, tooling y sistema de chat antes de escalar a un modelo mayor, sustituyendo el modelo por una ruta configurable.
- Generacion de texto auxiliar de baja exigencia: completado breve de plantillas o resumenes en ingles sobre textos ya filtrados, donde la calidad del modelo es suficiente y la latencia importa mas que el rendimiento.
- Evaluacion comparativa de datasets SFT: reentrenar este modelo con variantes de mezclas de datos (por ejemplo, retirando Tulu-3 o Overcooked) para medir el impacto en BLiMP o PiQA con costes de entrenamiento minimos.
- Benchmarking de cuantizacion: comparar fidelidad GGUF frente a ONNX y fp16 con el mismo modelo en tareas como PIQA o BLiMP, empleando solo CPU.

## Benchmarks y rendimiento
Resultados reportados en la model card (el autor aclara que la version evaluada es "fp16 i think", por lo que la precision es dudosa):

| Benchmark | horrible-0.051B-51M | Supra-50M-Base |
|---|---|---|
| BLiMP | 73,2 % | 76,3 % |
| SciQ | 66,7 % | 77,2 % |
| ARC-Easy | 42,4 % | 52,0 % |
| PIQA | 60,8 % | 62,0 % |
| HellaSwag | 27,5 % | 32,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ≈0,1 GB en fp16 para 51,4M de parametros; por debajo de 0,1 GB con cuantizaciones GGUF de 4 bits. Cabe con holgura en 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4090) sirve; en la practica puede ejecutarse en CPU.
- Consumer GPU: si, en practicamente cualquier GPU consumer y en Raspberry Pi o similares.
- Opciones de despliegue: llama.cpp y Ollama (repositorio publicado en ollama.com), vLLM, TGI y ONNX Runtime (hay pesos ONNX en el repo).
- Latencia y throughput: no disponibles. Dado el tamano, se espera que la latencia en CPU sea de decenas de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| horrible-0.051B-51M | 51,4M | no disponible | Apache 2.0 | BLiMP 73,2 / SciQ 66,7 / PIQA 60,8 | Hugging Face (GGUF, ONNX), Ollama |
| Supra-50M-Base | 50M aprox. | no disponible | no disponible | BLiMP 76,3 / SciQ 77,2 / PIQA 62,0 | Hugging Face (SupraLabs) |
| SmolLM-135M | 135M | no disponible | Apache 2.0 | no disponible en la informacion | Hugging Face |

La comparativa muestra que Supra-50M-Base, con un tamano similar, supera a este modelo en todos los benchmarks reportados por el propio autor. SmolLM-135M se incluye como referencia de la categoria (menos de 200M) pero sus cifras no estan en la informacion proporcionada.

## Limitaciones y advertencias
- El autor califica el modelo como "bad" y reporta peor rendimiento que Supra-50M-Base en los cinco benchmarks medidos.
- Modelo de 51M parametros entrenado con menos de 2.000 millones de tokens: capacidad de razonamiento muy limitada, alucinaciones frecuentes y coherencia conversacional fragil, especialmente fuera de turnos cortos.
- Solo soporta ingles segun las etiquetas; no hay evaluacion multilingue publicada.
- Longitud de contexto no documentada: se desconoce el limite efectivo y no se recomienda uso con prompts largos.
- Tags del repositorio (`bad`, `diddy`, `not-for-all-audiences`) indican contenido potencialmente no apto para todos los publicos; conviene revision antes de desplegarlo en entornos de produccion orientados al usuario final.
- Los benchmark reportados proceden de una precision incierta ("fp16 i think") y no se aporta script de evaluacion.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones adicionales documentadas.
- No esta documentado tool calling, salida estructurada ni soporte de agentes; no asumir estas capacidades en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/122333e/horrible-0.051B-51M
- Supra-50M-Base (comparativa): https://huggingface.co/SupraLabs/Supra-50M-Base
- Ollama: https://ollama.com/122333e/50mmodel
