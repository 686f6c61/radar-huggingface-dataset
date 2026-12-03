# deerfieldgreen/shika-9.5M

## Resumen

shika-9.5M es un modelo de lenguaje de 9,5 millones de parametros desarrollado por deerfieldgreen y publicado en Hugging Face bajo licencia CC BY-SA 4.0. Se trata de un modelo a nivel de caracter (character-level) entrenado desde cero con la herramienta MiniLLM Lab, cuyo objetivo declarado es educativo: servir como caso de estudio reproducible de entrenamiento de un transformer tipo Llama en hardware de consumo. No esta pensado para uso en produccion, sino para experimentacion y aprendizaje.

La arquitectura sigue el diseno de Llama (RMSNorm pre-norm, RoPE, SwiGLU, grouped-query attention con embeddings atados) y es compatible con la clase estandar `LlamaForCausalLM` de transformers sin necesidad de `trust_remote_code`. Cuenta con 6 capas, dimension oculta de 384, 6 cabezas de consulta y 2 de clave-valor, y un contexto maximo de 256 caracteres. El vocabulario es de 158 caracteres, sin tokens BOS ni EOS.

Su relevancia es fundamentalmente didactica: demuestra que es posible entrenar un modelo funcional desde cero en un Apple M3 Pro (MPS) con un corpus de aproximadamente 102 MB y obtener una perdida de validacion de 0,901 nats/caracter (perplejidad 2,46). No compite con modelos de gran escala; su interes reside en la transparencia del proceso y en la simplicidad de su pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm pre-norm, RoPE, SwiGLU, GQA) |
| Parametros totales | 9.508.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en precision original) |
| Idiomas soportados | ingles principalmente (corpus de entrenamiento en ingles); no se declaran idiomas oficiales |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 6 capas, hidden size de 384, 6 cabezas de atencion de consulta y 2 de clave-valor (grouped-query attention), feed-forward SwiGLU con 1024 unidades ocultas, normalizacion RMSNorm en configuracion pre-norm y embeddings de posicion rotatorios (RoPE) con theta 10000. Los embeddings de entrada y salida estan atados y el vocabulario es de 158 caracteres, un token por caracter, sin BOS/EOS.

El entrenamiento se realizo sobre un corpus mixto en ingles de aproximadamente 102 MB que combina Tiny Shakespeare, WikiText-2, un subconjunto de TinyStories, una porcion de Simple English Wikipedia, codigo Python de codeparrot-clean-valid y documentacion de proyecto. Se eliminaron los caracteres que aparecian menos de 100 veces. El proceso consistio en 10.000 pasos con 32 secuencias de 256 caracteres por paso (unos 82 millones de caracteres, aproximadamente una epoca), usando AdamW con learning rate 0,001, 500 pasos de warmup, decaimiento coseno, weight decay 0,1, clipping de gradiente 1,0 y dropout 0,1. Todo el entrenamiento se ejecuto en un Apple M3 Pro mediante MPS. No se menciona RLHF, DPO ni ninguna fase de alineacion.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, con fluidez a nivel de palabra y frase.
- Modelo base sin instrucciones: no sigue ordenes ni responde a formatos conversacionales.
- Capacidad limitada de continuacion de texto tras un prompt corto (maximo 256 caracteres en total entre prompt y generacion).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (ni vision ni audio).
- No dispone de modo de razonamiento explicito (thinking mode).
- Multilingue: no; el corpus es fundamentalmente ingles y el vocabulario de caracteres esta sesgado a ese idioma.

## Casos de uso

- Docencia y talleres de formacion: sirve para ilustrar paso a paso como se entrena un transformer desde cero, ya que el pipeline es reproducible en un portatil con Apple Silicon y el modelo cabe en cualquier equipo.
- Experimentacion con tokenizacion a nivel de caracter: permite comparar el comportamiento de un vocabulario de 158 caracteres frente a tokenizadores BPE en tareas controladas de laboratorio.
- Pruebas de infraestructura de inferencia: al ser un modelo de 9,5M de parametros y 0,1 GB, es util para validar pipelines de transformers, text-generation-inference o endpoints compatibles antes de desplegar modelos mayores.
- Generacion de texto creativo muy corto: continuaciones de frases o microrelatos de menos de 256 caracteres, utiles como demo de generacion estocastica con temperatura y top-k.
- Estudio de perdida y perplejidad: sirve como referencia para comparar curvas de entrenamiento en corpus pequenos (Tiny Shakespeare, WikiText-2) en experimentos academicos.
- Base para fine-tuning educativo: al ser un modelo base pequeno y con licencia permisiva (CC BY-SA 4.0), se puede adaptar a dominios muy concretos en ejercicios de clase sin necesidad de GPU dedicada.
- Prueba de conceptos de decodificacion: permite experimentar con estrategias de muestreo (temperatura, top-k, top-p) en un entorno de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida de validacion de 0,901 nats/caracter (perplejidad 2,46) sobre el corpus de validacion del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (el repo pesa 0,1 GB); en la practica cabe en CPU.
- GPU recomendadas: cualquier GPU consumer moderna; el autor lo entreno en un Apple M3 Pro con MPS, por lo que tambien funciona en CPU y en GPUs integradas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portatiles sin GPU dedicada.
- Opciones de despliegue: transformers (clase `LlamaForCausalLM`), text-generation-inference y endpoints compatibles; no se menciona soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos en la informacion proporcionada. Como referencia cualitativa, modelos educativos de escala similar (por ejemplo, variantes de TinyStories o TinyLLM) comparten el mismo nicho, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shika-9.5M | 9,5M | 256 caracteres | CC BY-SA 4.0 | Hugging Face |
| Alternativas educativas de escala similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeno: el texto es fluido a nivel de palabra y frase, pero pierde coherencia a lo largo de un parrafo.
- Tokenizacion a nivel de caracter: un token por caracter, sin BOS ni EOS, lo que complica el control de secuencia y limita la calidad frente a tokenizadores BPE.
- Contexto maximo de 256 caracteres: nunca fue entrenado con secuencias mas largas; superar ese limite produce degradacion severa.
- Modelo base sin instruction tuning ni safety tuning: no sigue instrucciones y puede generar contenido inapropiado sin filtros.
- Sesgos: al entrenarse sobre un corpus mixto en ingles (Shakespeare, WikiText-2, Wikipedia simple, codigo Python), hereda los sesgos y el estilo de esas fuentes; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: alto en cualquier tarea que requiera hechos verificables, dado el tamano y la naturaleza del corpus.
- Limitacion idiomatica: el vocabulario de 158 caracteres y el corpus en ingles hacen que el rendimiento en castellano u otros idiomas sea practicamente nulo.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor; conviene revisar las implicaciones para productos propietarios.
- No apto para produccion: el propio autor lo declara como modelo educativo y sin garantias de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deerfieldgreen/shika-9.5M
- Repositorio de MiniLLM Lab: https://github.com/deerfieldgreen/didactic-succotash-theoria
