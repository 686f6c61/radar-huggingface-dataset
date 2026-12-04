# marcosremar2/raon-1-nano-1bit-ptbr

## Resumen

Raon-1-nano 1bit PT-BR es una versión cuantizada a 1 bit y ternario del modelo KRAFTON/Raon-1-nano, publicada por el usuario marcosremar2. No se trata de una cuantización post-entrenamiento convencional, sino de un proceso de cuantización con entrenamiento (QAT) mediante destilación de conocimiento: el modelo original en BF16 actúa como profesor congelado y la copia cuantizada aprende a reproducir sus distribuciones de probabilidad sobre los 259 840 tokens del vocabulario. El objetivo declarado es un caso de uso muy concreto: personajes no jugables (NPC) en portugués de Brasil que mantengan la memoria de la conversación, se mantengan en el papel y escriban en un portugués correcto.

El modelo parte de la familia Raon-1-nano y hereda su arquitectura, que la model card no detalla más allá de mencionar componentes como normas, mHC, convoluciones cortas, puertas y decaimiento RDA, lo que sugiere una arquitectura híbrida con elementos recurrentes o de atención lineal, no un transformer denso estándar. El repositorio ocupa 5,0 GB, aunque las versiones cuantizadas incluidas (ternaria y 1 bit) son mucho más pequeñas en parámetros efectivos: de los aproximadamente 3,1 B de parámetros, unos 1,6 B corresponden al embedding y a la tabla PLE, y solo unos 43 M permanecen en BF16.

La relevancia actual del modelo es doble. Por un lado, demuestra una técnica de compresión extrema (1 bit y ternario) aplicada a un modelo de tamaño medio con resultados medibles en una tarea concreta, con métricas de KL frente al profesor y evaluaciones cualitativas del NPC. Por otro, es un ejemplo transparente de investigación abierta: el autor documenta las rondas de entrenamiento, los fallos (una ronda descartada por divergencia, otra por empeorar la nota del NPC) y los compromisos entre calidad general y calidad en el dominio. La licencia Apache 2.0 facilita su reutilización, aunque el propio autor insiste en que es material de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; derivada de KRAFTON/Raon-1-nano (componentes citados: normas, mHC, convoluciones cortas, puertas, decaimiento RDA) |
| Parametros totales | Aproximadamente 3,1 B (de los cuales unos 1,6 B en embedding y tabla PLE) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el entrenamiento usa secuencias de 2 048 tokens |
| Tipos de cuantizacion | 1 bit ({-1, +1}) y ternario ({-1, 0, +1}); escalas FP16 por grupo de 128 pesos; unos 43 M parametros en BF16 |
| Idiomas soportados | Portugues (Brasil) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio incluye carpetas tern-r5/, bin-r5b/ y codigo de cuantizacion en code/) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura base de Raon-1-nano, pero sí el esquema de cuantización. Cada capa lineal cuantizada conserva un peso latente en punto flotante y una escala FP16 por grupo de 128 pesos. En la pasada hacia delante, la entrada se rota mediante una transformación de signos aleatorios multiplicada por Hadamard por bloques de 512 (256 en la tabla PLE), y el peso efectivo se obtiene como escala multiplicada por el redondeo de latente/escala a {-1, +1} o {-1, 0, +1}. El gradiente atraviesa el redondeo mediante un estimador directo (STE) y también entrena las escalas. Este formato se describe como el del "Bonsai 2 de PrismML". Además del cuerpo lineal, se cuantizan el embedding ligado a la salida y la tabla PLE; las filas del embedding de tokens con menos de 1 000 ocurrencias en los datos de entrenamiento se congelan en su redondeo inicial para evitar divergencias (en r4, 219 000 de las 259 840 filas, en su mayoría coreano y tokens poco frecuentes).

El entrenamiento es una destilación por KL entre el profesor (Raon-1-nano en BF16, congelado) y el alumno cuantizado, en tres etapas encadenadas. La etapa r2 destila sobre datos generales en inglés y portugués (smoltalk, Tucano-SFT, FineWeb-2 pt, FineWeb-Edu) durante 4 000 pasos de 32 768 tokens (131 M tokens), con LR 5e-5. La etapa r3j sustituye el 40 % de las secuencias por diálogos del juego (partes 000-079 de parle-dialogos-ptbr, 3 197 secuencias y 6,5 M tokens), con LR 4e-5, y reduce a la mitad la KL en los diálogos del juego sin degradar apenas la KL general. La etapa r4 es una destilación on-policy: el alumno genera respuestas a 64 prompts de NPC por paso (system prompt del personaje y conversación truncada, extraídos de 92 983 prompts) y el profesor puntúa esas generaciones. La ronda r5 continúa el entrenamiento con pt-br-roleplay y preguntas de memoria, y r5b añade preguntas de identidad al modelo de 1 bit. En todas las etapas se usa AdamW de 8 bits (β = 0,9/0,95, sin weight decay), calentamiento lineal y decaimiento coseno hasta el 10 % del LR, recorte de gradiente a norma 1, secuencias de 2 048 tokens, checkpointing de activación por capa y una sola H100 por versión.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés, orientada a diálogos de rol con personajes.
- Interpretación de personaje (roleplay) con un system prompt de NPC, manteniéndose en el papel.
- Memoria de conversación a corto plazo: la variante ternaria r5 alcanza 0,92 de memoria en diálogos de 10 turnos, frente a 0,68 de r4.
- Escritura en portugués con menos errores: 89,5 % de intervenciones sin error de portugués en ternario r5, frente a 86,9 % del Raon BF16.
- Respuesta a preguntas de identidad: la variante bin-r5b no confirma ser una IA en ninguna conversación evaluada, corrigiendo el fallo de bin-r5.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte multilingüe más allá de portugués e inglés.

## Casos de uso

- NPC en videojuegos con diálogo libre: el modelo está entrenado específicamente con diálogos de un juego y un system prompt de personaje, y mantiene el rol y la memoria de la conversación durante al menos 10 turnos, lo que permite conversaciones ramificadas sin guion fijo.
- Prototipado de personajes conversacionales en portugués de Brasil: al ser un modelo pequeño y cuantizado, se puede desplegar en local para iterar sobre guiones, personalidades y prompts sin coste de API.
- Evaluación de técnicas de cuantización extrema: sirve como caso de estudio reproducible de QAT por destilación a 1 bit y ternario, con código de entrenamiento y cuantización incluido en el repositorio.
- Investigación sobre memoria conversacional: los datos de evaluación de memoria a 10 turnos permiten comparar variantes y estudiar cómo la compresión afecta a la retención de contexto.
- Generación de diálogo con restricciones de recursos: las variantes de 1 bit reducen drásticamente el peso de los parámetros lineales, lo que facilita ejecutar el modelo en hardware modesto para demos interactivas.
- Filtrado y corrección de portugués en dominios de rol: la métrica de "intervenciones sin error de portugués" permite usar el modelo como generador de referencia para comparar otros modelos en la misma tarea.
- Base para ajuste fino posterior en dominios concretos: al estar disponible con licencia Apache 2.0 y con el profesor BF16 accesible, se puede reentrenar la versión cuantizada con nuevos datos de diálogo siguiendo la receta documentada.

## Benchmarks y rendimiento

Los datos publicados son métricas internas del autor, no benchmarks estándar. Se presentan tal cual, sin extrapolación.

| Version | Modo | Tokens de entrenamiento | KL / top-1 vs BF16 (validacion general) | KL en dialogos del juego | Nota npc-p2 | Memoria 10 turnos | Portugues sin error |
|---|---|---|---|---|---|---|---|
| Raon BF16 (profesor) | BF16 | - | referencia | - | 4,09 | 0,68 (referencia r4) | 86,9 % |
| tern-r4 | Ternario | 22 M | 0,3911 / 75,0 % | 0,2009 | no disponible | 0,68 | no disponible |
| bin-r4 | 1 bit | 19 M | 0,7156 / 68,1 % | 0,2643 | no disponible | 0,39 | no disponible |
| tern-r5 | Ternario | 33 M | 0,4196 / 74,1 % | 0,2125 | 4,14 | 0,92 | 89,5 % |
| bin-r5 | 1 bit | 21 M | 0,7216 / 67,9 % | 0,2663 | no disponible | no disponible | no disponible |
| bin-r5b | 1 bit | 13 M | 0,7233 / 67,9 % | 0,2648 | 4,00 | 0,93 | no disponible |

Datos adicionales citados en la model card: la etapa r2 alcanzó 3,75 en npc-p2 en ternario y 2,95 en 1 bit (frente a 4,09 del BF16); la KL en el juego cayó de 0,73 a 0,26 en 1 bit y de 0,49 a 0,19 en ternario al introducir los diálogos del juego. Una ronda de ajuste del profesor sobre pt-br-roleplay elevó el portugués del profesor al 96,6 % sin error, pero bajó la nota del NPC a 3,86 y fue descartada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 5,0 GB, pero las variantes cuantizadas reducen el peso de los parámetros lineales a 1 bit o ternario; el embedding y la PLE (1,6 B de parámetros) también están cuantizados, y solo unos 43 M parámetros permanecen en BF16.
- VRAM estimada: no disponible con precisión; el tamaño del repo (5,0 GB) sugiere que la inferencia de una variante cuantizada cabe holgadamente en GPUs de consumo con 8-16 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una H100 por versión.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo, pero no confirmado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio incluye código propio de cuantización y entrenamiento (qat.py, raon_quant.py, prep_*.py, train.sbatch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marcosremar2/raon-1-nano-1bit-ptbr | ~3,1 B (1,6 B en embedding/PLE) | no disponible | 1 bit y ternario con QAT | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-nano (modelo base) | ~3,1 B | no disponible | BF16 | no disponible en la informacion | Hugging Face |
| marcosremar2/raon-1-nano-1bit-ternario (origen de r4) | ~3,1 B | no disponible | 1 bit y ternario | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros autores en la información proporcionada; la comparación se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- El propio autor califica el modelo como investigación, no producto: no debe usarse como base de un sistema en producción sin validación adicional.
- La cuantización a 1 bit degrada la fidelidad respecto al profesor: la KL general es de 0,72 y el top-1 de 67,9 % en las variantes de 1 bit, frente a 0,42 y 74,1 % en ternario.
- La variante bin-r5 mostraba un fallo de identidad: respondía "Sim, …" a "¿eres una IA?" en más de la mitad de las conversaciones; solo bin-r5b lo corrige, y esa corrección se entrenó con solo 13 M tokens.
- El entrenamiento está muy sesgado al dominio del juego (diálogos de parle-dialogos-ptbr) y a portugués de Brasil; el rendimiento fuera de ese dominio no está medido.
- El vocabulario incluye tokens de coreano y otros idiomas cuyas filas de embedding quedaron congeladas en el redondeo inicial, lo que limita la calidad en esos idiomas.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de robustez frente a prompts adversariales.
- Sesgos conocidos: no documentados; al entrenarse con diálogos de rol y datos web, puede reproducir estereotipos presentes en esos corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KRAFTON/Raon-1-nano tiene su propia licencia, que no se detalla en la información disponible y conviene verificar antes de un uso comercial.
- El proceso de entrenamiento requirió una H100 por versión y varias rondas; reproducirlo tiene un coste de cómputo no trivial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosremar2/raon-1-nano-1bit-ptbr
- Repositorio de origen (r4): https://huggingface.co/marcosremar2/raon-1-nano-1bit-ternario
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Dataset de roleplay en portugués: https://huggingface.co/datasets/marcosremar2/pt-br-roleplay
- Dataset de diálogos del juego: https://huggingface.co/datasets/marcosremar2/parle-dialogos-ptbr
