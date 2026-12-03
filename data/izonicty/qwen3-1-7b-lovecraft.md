# IzonIcty/qwen3-1.7b-lovecraft

## Resumen

qwen3-1.7b-lovecraft es un ajuste fino mediante LoRA (QLoRA) del modelo Qwen3-1.7B de Alibaba, entrenado para continuar texto en el estilo del escritor estadounidense H. P. Lovecraft. Lo desarrolla el usuario IzonIcty y su proposito no es actuar como asistente conversacional, sino como generador de prosa de continuacion con una voz literaria concreta: recibe una frase inicial y prosigue en ese registro. El corpus de entrenamiento lo componen las 105 obras de ficcion de Lovecraft, un total de 712.529 palabras (1,02 millones de tokens), excluyendo cartas, ensayos y poesia.

El modelo base, Qwen3-1.7B, es un transformer denso de 1.720.574.976 parametros con soporte de etiquetas think para razonamiento, aunque el ajuste se realizo sobre prosa plana y no sobre el formato de chat. El adaptador LoRA tiene rango 8 aplicado sobre 16 de las 28 capas, con 4,98 millones de parametros entrenables (0,29 % del total), y se fusiono en bf16 para su publicacion.

Es relevante como ejemplo de ajuste fino de estilo sobre hardware muy modesto (un Apple M1 de 8 GB mediante mlx-lm) y por la documentacion honesta de sus limites: el autor advierte que solo aproximadamente la mitad de las peticiones alcanzan la voz deseada y que el checkpoint con mejor perdida de validacion no era el que mejor generaba texto. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenado contra build de 4 bits; publicado fusionado en bf16; no se detallan otros formatos |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tags adicionales: mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,72 mil millones de parametros. Sobre el se aplico QLoRA con rango 8 sobre 16 de las 28 capas, lo que deja 4,98 millones de parametros entrenables (0,29 % del total). El entrenamiento se ejecuto contra la version cuantizada a 4 bits del modelo base y el adaptador resultante se fusiono en bf16 para la publicacion. Se realizaron 4.600 iteraciones en una sola pasada, con batch 1, secuencias de 1.024 tokens y optimizador Adam a tasa de aprendizaje 1e-4, sobre un Apple M1 de 8 GB usando mlx-lm.

El corpus son las 105 piezas de ficcion de Lovecraft (712.529 palabras, 1,02 millones de tokens), excluyendo cartas, ensayos y poesia para mantener el material puramente narrativo. La perdida de validacion arranco en 4,27, toco fondo en 3,41 hacia la iteracion 2.400 y cerro en 3,60. El autor documenta dos hallazgos tecnicos: primero, que evaluar el adaptador contra la base cuantizada a 4 bits produce prosa competente pero plana, mientras que el artefacto fusionado en bf16 con el mismo adaptador genera texto reconociblemente lovecraftiano, por lo que recomienda evaluar el modelo fusionado y no el adaptador; segundo, que la perdida de validacion y la calidad de las muestras discrepan, y que el checkpoint de la iteracion 2.400, con mejor perdida, genera texto incoherente, mientras que el checkpoint final, peor en la metrica, es el que escribe bien. Una segunda pasada completa al doble de tasa de aprendizaje empeoro el resultado, derivando hacia prosa de epoca generica.

## Capacidades

- Continuacion de texto en prosa con registro y vocabulario propios de H. P. Lovecraft.
- Generacion de texto libre a partir de una frase semilla, en modo de completado crudo (raw completion), no de chat.
- Conserva las capacidades del modelo base Qwen3-1.7B en la medida en que el ajuste no las haya degradado, si bien el autor indica que no hay seguimiento de instrucciones mas alla de lo que aporta la base.
- No dispone de soporte entrenado de tool calling ni de function calling para esta tarea de estilo.
- No esta entrenado para razonamiento multi-paso ni para uso como agente.
- Multilingue limitado: la model card declara unicamente ingles.
- No incluye vision, audio ni otras modalidades.

## Casos de uso

- Generacion de prosa de ambientacion para juegos de rol o narrativa interactiva: el modelo continua una frase inicial en registro lovecraftiano, adecuado para descripciones de escenarios, diarios de personajes o textos de trasfondo en modulos de horror cosmico.
- Prototipado de estilo literario: sirve para explorar como suena un texto en la voz de Lovecraft antes de encargar una redaccion humana, con la advertencia de que se trata de un pastiche y no de escritura original.
- Creacion de contenido para blogs o fanzines de ficcion weird: genera parrafos de continuacion que un editor puede pulir, aprovechando el vocabulario y la sintaxis caracteristicos sin necesidad de redactar desde cero.
- Experimentacion academica sobre ajuste fino de estilo: al estar documentados el corpus, el rango LoRA, las iteraciones y la curva de perdida, resulta util como caso de estudio reproducible de QLoRA sobre hardware de consumo.
- Generacion de textos de relleno para maquetas y pruebas de diseno editorial: permite poblar plantillas de revista o libro con prosa de la longitud y tono deseados durante fases de diseno.
- Base para ajustes derivados: al ser Apache 2.0 y publicarse fusionado en bf16, puede servir como punto de partida para otros estilos literarios o para experimentos de mezcla de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la evolucion de la perdida de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 4,27 |
| Perdida de validacion minima (iteracion ~2.400) | 3,41 |
| Perdida de validacion final | 3,60 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB solo para los pesos (1,72 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- En cuantizacion de 4 bits, el modelo cabe holgadamente en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para bf16; para cuantizacion de 4 bits basta con 6 GB. En el extremo profesional, A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- El autor entreno el adaptador en un Apple M1 de 8 GB mediante mlx-lm, lo que confirma que el flujo completo cabe en hardware de gama de entrada.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), llama.cpp y Ollama mediante conversion a GGUF, vLLM y TGI (el tag text-generation-inference y endpoints_compatible aparecen en el repositorio), y mlx-lm en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-lovecraft | 1,72 B | no disponible | Ajuste de estilo literario (Lovecraft) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible | Modelo base generalista con razonamiento | Apache 2.0 | Hugging Face |
| IzonIcty/qwen3-0.6b-lovecraft | no disponible | no disponible | Mismo ajuste de estilo sobre Qwen3-0.6B | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia: segun el autor, aproximadamente la mitad de las peticiones alcanzan la voz lovecraftiana; el resto derivan hacia prosa de epoca generica o inventan vocabulario inexistente.
- Con 1,72 mil millones de parametros, el modelo domina cadencia, vocabulario y sintaxis, pero no la trama ni la coherencia narrativa de largo alcance.
- Reproduce giros y frases del corpus original, lo que lo convierte en un pastiche y no en un escritor original. El corpus es de dominio publico en Estados Unidos, por lo que no plantea problema de licencia, pero puede generar coincidencias literales con los textos de Lovecraft.
- Una sola pasada de entrenamiento sobre 1 millon de tokens; pasadas adicionales empeoraron el resultado a este tamano de corpus y tasa de aprendizaje.
- El modelo esta pensado para completado crudo de prosa, no para chat; la plantilla de chat se incluye en el repositorio pero el modelo no fue entrenado con ella.
- Idioma limitado al ingles; el uso en castellano no esta soportado por el entrenamiento.
- Riesgo de alucinacion de vocabulario y de incoherencia en generaciones largas, documentado por el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero la calidad e idoneidad para produccion no estan garantizadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzonIcty/qwen3-1.7b-lovecraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo hermano (0.6B): https://huggingface.co/IzonIcty/qwen3-0.6b-lovecraft
