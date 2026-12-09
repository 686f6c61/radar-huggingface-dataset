# CastIronMind/Lissa-1.5B-Full-Pretrain-Uncensored-Qwen4Max-Thinking-Claude-Roleplay-NSFW

## Resumen

Lissa 1.5B Instruct es un modelo de lenguaje de 1,45 mil millones de parametros entrenado desde cero por CastIronMind, un unico desarrollador que documento el proceso completo con un presupuesto de aproximadamente 555 dolares sobre una RTX 5090 alquilada. No es un fine-tune de un modelo existente: los pesos parten de un preentrenamiento propio sobre unos 30.000 millones de tokens de texto de fandom, seguido de un ajuste supervisado con 59.182 ejemplos orientados a dialogo, roleplay y adherencia a system prompts. El checkpoint publicado es la cima de una escalera de tres modelos (32M, 103M y 1,45B) entrenados con el mismo hardware y la misma receta.

La relevancia del modelo es fundamentalmente metodologica. El autor publica el desglose de costes, la receta de tres fases con una extension de profundidad de 16 a 24 capas y, de forma poco habitual, los resultados negativos, incluidos los benchmarks en los que pierde frente a Pythia-1.4B. El modelo esta pensado como artefacto de investigacion y, en segundo termino, como herramienta de escritura creativa en ingles y ruso, con soporte de modo thinking y modo rapido seleccionables desde el prompt.

Arquitectonicamente combina atencion lineal KDA (Kimi Delta Attention) con atencion grouped-query en un esquema hibrido, lo que exige las librerias `fla` y Triton para ejecutarse. Esa dependencia implica que no existen pesos GGUF ni build de Ollama: el despliegue requiere transformers con el stack de atencion lineal instalado. La licencia es Apache 2.0 y el modelo no incorpora alineamiento, RLHF ni filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal KDA y grouped-query attention (GQA) |
| Parametros totales | 1.446.740.016 (1,45B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (sin GGUF; cuantizacion estandar de transformers no documentada) |
| Idiomas soportados | Ingles (~70% del corpus), ruso (~20%); cobertura ligera de frances, aleman, japones y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,45B parametros con una arquitectura de atencion hibrida: capas con KDA (Kimi Delta Attention), una variante de atencion lineal, combinadas con capas de grouped-query attention. El entrenamiento se estructuro en tres fases e incluyo una extension de profundidad de 16 a 24 capas, un enfoque de crecimiento progresivo del modelo durante el preentrenamiento. El preentrenamiento consumio aproximadamente 30.000 millones de tokens de texto de fandom, con un corpus mayoritariamente en ingles (~70%) y ruso (~20%), y coberturas menores de frances, aleman, japones y chino.

Tras el preentrenamiento, el ajuste supervisado utilizo 59.182 ejemplos centrados en dialogo multi-turno, roleplay y adherencia a system prompts. No hubo RLHF, DPO ni ninguna fase de alineamiento o filtrado de seguridad, lo que explica la ausencia total de rechazos. El modelo soporta dos modos de inferencia, thinking y no-thinking, seleccionables desde el propio prompt, y emplea etiquetas think para delimitar el bloque de razonamiento. La dependencia de `fla` y Triton para las capas de atencion lineal es la razon tecnica de que no existan builds GGUF ni integraciones en Ollama.

## Capacidades

- Generacion de texto creativo y narrativo en ingles y ruso, con enfasis en ficcion y escritura de fandom.
- Roleplay multi-turno: las conversaciones supervisadas cubren de 3 a 7 turnos y el autor documenta una sesion de diez turnos; el modelo mantiene el personaje en 30 de 30 prompts de prueba sin filtrar su propia identidad.
- Modo thinking para prompts que requieren razonamiento y modo no-thinking para dialogo rapido y conciso, ambos activados desde el prompt.
- Adherencia a formato: terminacion limpia en la etiqueta `<im_end>` en 91 de 100 muestras de comportamiento, 94 de 100 con el bloque de razonamiento pre-rellenado y 30 de 30 en prompts de roleplay con pasaporte de personaje.
- Seguimiento de system prompts en escenarios de rol y narrativa.
- Cobertura multilingue limitada a ingles y ruso como idiomas principales, con capacidad residual en frances, aleman, japones y chino.
- Ausencia total de rechazos: el modelo reproduce el registro de su corpus, incluido contenido adulto explicito.
- No dispone de tool calling, function calling, vision, audio ni capacidades de agente documentadas.

## Casos de uso

- Roleplay multi-turno con personajes consistentes: el modelo mantiene el personaje a lo largo de conversaciones de hasta diez turnos y termina limpiamente en la etiqueta de fin en la gran mayoria de muestras, lo que lo hace util para prototipos de compania conversacional y simulacion de personajes.
- Escritura de fanfiction y narrativa serializada: con 16.384 tokens de contexto puede mantener arcos narrativos largos con continuidad de personajes y estilo, en ingles o ruso.
- Generacion de dialogos para guiones y videojuegos: el modo no-thinking produce respuestas rapidas y concisas adecuadas para arboles de dialogo, mientras que el modo thinking sirve para tramas que requieren coherencia interna.
- Investigacion sobre preentrenamiento de bajo presupuesto: el modelo y su escalera de 32M/103M/1,45B permiten estudiar el efecto del tamano y de la extension de profundidad en un entorno reproducible de un solo investigador.
- Estudio de arquitecturas de atencion hibrida: la combinacion KDA mas GQA con `fla` y Triton sirve como banco de pruebas para evaluar atencion lineal frente a atencion cuadratica clasica en modelos pequenos.
- Generacion de contenido creativo sin restricciones para investigacion de seguridad y alineamiento: al carecer de RLHF, es util como linea base de comportamiento no alineado en estudios comparativos.
- Experimentos de terminacion de formato y adherencia a prompts: los datos de terminacion en `<im_end>` permiten evaluar tecnicas de control de formato en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona explicitamente que el modelo pierde frente a Pythia-1.4B en algunos benchmarks, pero no se incluyen las cifras concretas. Los unicos datos de rendimiento disponibles son de inferencia: 17,8 tokens/s a batch 1 y 272,6 tokens/s a batch 16 en una RTX 5090, con un pico de 4,57 GB de VRAM para un prompt de 16.384 tokens.

## Requisitos de hardware

- VRAM: 4,57 GB de pico en inferencia con un prompt de 16.384 tokens en precision nativa, segun el autor.
- GPU recomendadas: RTX 5090 (hardware de referencia del autor); cualquier GPU consumer con al menos 6-8 GB de VRAM deberia acomodar el modelo en precision nativa, si bien no se documentan pruebas en otras tarjetas.
- Cabe en GPU consumer: si, con margen amplio dado el pico de 4,57 GB.
- Opciones de despliegue: transformers con las librerias `fla` y Triton instaladas. No hay soporte de llama.cpp, GGUF, Ollama ni vLLM documentado; el modelo no funciona "en un clic".
- Rendimiento: 17,8 tokens/s a batch 1 y 272,6 tokens/s a batch 16 en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lissa 1.5B Instruct | 1,45B | 16.384 | Apache 2.0 | safetensors, requiere `fla` y Triton | Entrenado desde cero, sin alineamiento, orientado a roleplay |
| Pythia-1.4B | 1,4B | 2.048 (tipico) | Apache 2.0 | transformers, GGUF disponible | Referencia academica; el autor indica que Lissa pierde frente a el en algunos benchmarks |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | transformers, GGUF, Ollama, vLLM | Modelo generalista con alineamiento y soporte amplio de herramientas |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | transformers, GGUF, Ollama | Modelo pequeno generalista con tool calling |

## Limitaciones y advertencias

- Ausencia total de alineamiento, RLHF y filtrado: el modelo no rechaza ninguna peticion y reproduce contenido adulto extremadamente explicito. No debe desplegarse en entornos de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion y de respuestas incorrectas: el autor recomienda explicitamente no usarlo para preguntas factuales, matematicas, codigo ni asistencia general, y advierte contra su uso donde el coste de un error sea alto.
- Sesgos derivados del corpus: el entrenamiento se basa en texto de fandom, lo que sesga el registro, el vocabulario y los temas hacia ese dominio.
- Limitacion idiomatica: solo ingles y ruso estan cubiertos de forma sustancial; el resto de idiomas tiene cobertura ligera y calidad no garantizada.
- Contexto limitado a 16.384 tokens, inferior al de modelos generalistas contemporaneos de tamano similar.
- Despliegue no trivial: la dependencia de `fla` y Triton impide el uso de GGUF, Ollama y otras rutas de inferencia estandar, lo que restringe la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser explicito o danino y la responsabilidad recae en el usuario.
- Modelo de investigacion con 60 descargas y 1 like en el momento de la ficha: sin comunidad consolidada, sin soporte y sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/CastIronMind/Lissa-1.5B-Full-Pretrain-Uncensored-Qwen4Max-Thinking-Claude-Roleplay-NSFW
- Modelo base: https://huggingface.co/CastIronMind/Lissa-1.5B-Base
- Licencia: https://huggingface.co/CastIronMind/Lissa-1.5B-Full-Pretrain-Uncensored-Qwen4Max-Thinking-Claude-Roleplay-NSFW/blob/main/LICENSE
