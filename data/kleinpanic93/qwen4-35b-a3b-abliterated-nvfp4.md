# kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es una cuantizacion en NVFP4 (4 bits) del modelo orcarouter/Qwen4-35B-A3B-abliterated, un modelo de arquitectura MoE (mixture of experts) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. Lo publica el usuario kleinpanic93 en Hugging Face y esta pensado para ejecutarse en hardware con soporte de FP4, en particular las estaciones DGX Spark, mediante vLLM y el formato de cuantizacion de NVIDIA ModelOpt.

El modelo original ha sido sometido a un proceso de "abliteration", una tecnica de edicion de pesos que elimina las direcciones de rechazo aprendidas durante el ajuste de alineacion, de modo que el modelo responde sin las negativas tipicas de los modelos alineados. Esto lo hace relevante para investigacion sobre seguridad y alineacion, y para aplicaciones donde se requiere una menor censura en las respuestas, pero implica riesgos importantes de uso en produccion.

La ficha describe la version cuantizada NVFP4, con licencia Apache 2.0 y acceso restringido en Hugging Face. El repositorio ocupa 46,9 GB y la model card declara resultados de benchmarks en GSM8K, IFEval y MMLU-Pro, aunque sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), familia Qwen4 |
| Parametros totales | 35.000 millones (35B, segun el nombre del modelo) |
| Parametros activos | 3.000 millones (3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt), con etiqueta adicional de 8-bit en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion NVFP4 para vLLM) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamano. La variante NVFP4 aplica cuantizacion de 4 bits en punto flotante (NVFP4) mediante las herramientas de ModelOpt de NVIDIA, disenada para aprovechar las unidades de tensor de FP4 en GPUs Blackwell y en plataformas DGX Spark. El modelo tambien declara capacidad image-text-to-text, por lo que la arquitectura base incorpora un componente de vision.

El modelo base, orcarouter/Qwen4-35B-A3B-abliterated, es a su vez una version "abliterated" de un Qwen4-35B-A3B, es decir, con las direcciones de rechazo eliminadas mediante edicion de pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de ajuste. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general, con resultados declarados en MMLU-Pro de 78,0.
- Razonamiento matematico, con un 90,9 de exactitud declarado en GSM8K.
- Seguimiento de instrucciones, con un 78,4 declarado en IFEval en modo estricto.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto), segun el pipeline declarado.
- El modelo base es de tipo MoE, lo que reduce el coste computacional por token.
- Comportamiento "abliterated": responde sin los mecanismos de rechazo habituales de los modelos alineados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido ("thinking"): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo Qwen4 original, lo que resulta util para analizar que comportamientos de rechazo se eliminan y cuales permanecen.
- Evaluacion de cuantizacion NVFP4: sirve para medir la degradacion de calidad que introduce la cuantizacion a 4 bits frente al modelo en precision completa, usando GSM8K, IFEval y MMLU-Pro como referencia.
- Despliegue en DGX Spark: el formato NVFP4 y la integracion con vLLM estan orientados a ejecutar el modelo en estaciones DGX Spark, aprovechando la aceleracion FP4 para inferencia local de un MoE de 35B.
- Generacion de codigo y contenido tecnico sin restricciones de rechazo: para pipelines internos donde se necesita que el modelo no decline peticiones legitimas de programacion o analisis, siempre con revision humana.
- Procesamiento de documentos con imagen y texto: gracias al pipeline image-text-to-text, puede usarse para extraer y resumir informacion de capturas, diagramas o documentos escaneados.
- Razonamiento matematico asistido: con un 90,9 en GSM8K, es adecuado para prototipos de resolucion de problemas aritmeticos y explicacion paso a paso, aunque requiere validacion de resultados.
- Base para fine-tuning: al ser un MoE de 35B con solo 3B activos y licencia Apache 2.0, puede servir como punto de partida para ajustes especificos en dominios concretos con coste de entrenamiento moderado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GSM8K | accuracy | 90,9 | split test, 1.319 ejemplos, cualquier formato |
| IFEval | accuracy | 78,4 | split train, 541 ejemplos, prompt estricto |
| MMLU-Pro | accuracy | 78,0 | split test, subconjunto de 1.400 ejemplos |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,9 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con cuantizacion NVFP4 el modelo esta disenado para caber en plataformas con memoria unificada o GPU de gran capacidad.
- GPU recomendadas: GPUs NVIDIA Blackwell con soporte nativo de FP4, y en particular la plataforma DGX Spark, segun los tags del modelo. No se garantiza el funcionamiento en GPUs sin soporte FP4.
- GPU de consumo: no disponible; no hay informacion sobre si cabe en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: vLLM (libreria declarada), con soporte de cuantizacion NVFP4 via ModelOpt. Otras opciones como llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 | 35B totales / 3B activos | no disponible | GSM8K 90,9; IFEval 78,4; MMLU-Pro 78,0 | Apache 2.0 | Restringido (gated) |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado, danino o ilegal. No es apto para uso en produccion sin filtros y supervision humana.
- Etiquetado como "not-for-all-audiences" y "uncensored", lo que indica contenido potencialmente sensible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion; los benchmarks declarados no estan verificados.
- La cuantizacion NVFP4 a 4 bits puede degradar la calidad respecto al modelo en precision completa; no se aportan datos de la perdida de rendimiento.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento del modelo abliterated puede incumplir politicas de proveedores o normativas segun el contexto de uso.
- Idiomas soportados no disponibles; no se puede garantizar un buen rendimiento fuera del ingles o del chino sin evaluacion previa.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Hardware: requiere GPUs con soporte FP4 (Blackwell / DGX Spark); no hay informacion sobre compatibilidad con GPUs consumer.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
