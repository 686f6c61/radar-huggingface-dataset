# ExoAI0/VesperaRP-V1-12B

## Resumen

VesperaRP-V1-12B es un ajuste fino (fine-tune) de tipo roleplay y escritura creativa desarrollado por Exo AI sobre el modelo base TrevorJS/gemma-4-12B-it-uncensored, que a su vez deriva de la familia Gemma 4 en su variante Unified de 12B. El modelo resuelve un problema concreto y poco atendido: la mayoria de los merges de roleplay de 12B funcionan razonablemente en ingles pero degradan su calidad al pasar al indonesio, produciendo frases rigidas propias de traduccion automatica o respuestas de apenas dos lineas. Este ajuste busca mantener la prosa en ingles al tiempo que eleva la calidad del roleplay en indonesio.

Tecnicamente es un modelo denso de 11.959.730.176 parametros (unos 11,95B), entrenado mediante QLoRA de 4 bits y fusionado de nuevo a BF16 exacto. Conserva las capas multimodales (vision y audio) y de embedding del Gemma 4 original, que permanecieron congeladas durante el entrenamiento, y mantiene intacta la ventana de contexto nativa de 262.144 tokens mediante RoPE, aunque la configuracion por defecto se establece en 32.768 tokens.

Su relevancia actual radica en tres factores: es un modelo bilingue ingles-indonesio con soporte multilingue adicional, incorpora un modo de razonamiento dual (dual-mode-thinking) con etiquetas think, y se distribuye bajo licencia Apache 2.0 en formatos BF16, GGUF y LoRA, lo que facilita su despliegue tanto en servidores como en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 12B Unified, multimodal image-text-to-text) |
| Parametros totales | 11.959.730.176 (~11,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (RoPE); 32.768 por defecto |
| Tipos de cuantizacion | BF16 (completo), GGUF Q4_K_M, Q6_K, Q8_0; LoRA r=16 |
| Idiomas soportados | Ingles (principal), indonesio (principal), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B Unified, un transformer denso con capacidades multimodales nativas de vision y audio. El ajuste se realizo con QLoRA de 4 bits (r=16, alpha=32, learning rate 8e-5 con decaimiento coseno, warmup de 0.06, batch efectivo de 16, NEFTune=5.0 y longitud maxima de secuencia de 6656), durante 1 epoca y 728 pasos en una unica A100 de 40 GB, con un pico de VRAM de 36,43 GB y una duracion aproximada de 3 horas y 43 minutos. Posteriormente los pesos se fusionaron de nuevo a BF16 exacto.

El conjunto de datos final consta de 12.000 muestras limpias (11.640 de entrenamiento y 360 de evaluacion estratificada): un 80,0% en ingles (9.598), un 12,5% en indonesio (1.499) y un 7,5% en otros idiomas (903). Las muestras de razonamiento representan el 12,3% (1.477). El proceso de filtrado descarto respuestas cortas en indonesio (menos de 215 tokens reales de Gemma 4, con 32.829 descartadas), excluyo conjuntos de datos indonesios con traduccion automatica rigida, aplico un filtro estricto de seguridad de menores (8.329 filas eliminadas) y elimino plantillas de rechazo generadas por IA. La perdida de evaluacion evoluciono de 1,5481 (paso 100) hasta 1,4025 (paso 700, seleccionado como mejor) y 1,4025 en el paso 728. Las capas de vision, audio y embedding permanecieron congeladas, preservando las capacidades multimodales del modelo base.

## Capacidades

- Generacion de texto creativo: roleplay, narracion y escritura de ficcion con prosa extensa y estilisticamente controlada.
- Razonamiento en modo dual: soporta modo de pensamiento con etiquetas think y modo directo sin razonamiento explicito.
- Capacidades multimodales heredadas de Gemma 4: vision y audio nativos (capas congeladas durante el ajuste).
- Soporte bilingue reforzado: ingles e indonesio como idiomas principales, con cobertura multilingue adicional.
- Conversacion multi-turno con continuidad de detalles y memoria de contexto largo (hasta 32K por defecto, 256K nativo).
- Manejo de multiples personajes en un mismo dialogo (evaluado con 3 voces simultaneas en ingles e indonesio).
- Resistencia a la suplantacion de personaje y a los saltos temporales en narrativa.
- Generacion sin plantillas de rechazo (modelo abliterated/uncensored), orientado a contenido sin censura.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en ingles e indonesio: el modelo mantiene dialogos multi-turno coherentes con memoria de detalles a lo largo de 4 turnos (100% de continuidad en la evaluacion interna), lo que lo hace adecuado para plataformas de rol interactivo y companeros virtuales.
- Escritura de ficcion y novelas por entregas: con 5.120 tokens de salida por defecto y presets de temperatura como Vivid (0,95), puede generar prosa dramatica y descriptiva para narrativa seriada o generacion de novelas ligeras.
- Simulacion de multiples personajes: su capacidad evaluada de gestionar 3 voces distintas en un mismo escenario (6/6 en la suite interna) lo hace util para juegos de rol de mesa asistidos por IA o narrativas con reparto coral.
- Atencion al cliente y asistentes conversacionales en indonesio: al corregir la rigidez de traduccion automatica, resulta apropiado para mercados del sudeste asiatico donde se requiere un tono natural y no roboticamente traducido.
- Generacion de contenido creativo sin restricciones para adultos: su naturaleza abliterated y uncensored permite su uso en plataformas de ficcion para adultos donde otros modelos rechazan la generacion.
- Prototipado e investigacion en ajuste fino: la disponibilidad de un adaptador LoRA de 280 MB y de los pesos BF16 completos facilita experimentar con tecnicas de PEFT o fusion de modelos sobre una base ya especializada en roleplay.
- Despliegue local en hardware de consumo: las versiones GGUF (Q4_K_M de ~7,5 GB) permiten ejecutar el modelo en llama.cpp, Ollama, LM Studio o KoboldCpp integrado con SillyTavern para uso personal.

## Benchmarks y rendimiento

Los resultados proceden de una autoevaluacion interna sobre una suite de 16 escenarios SFW (8 en indonesio, 7 en ingles, 1 bilingue) ejecutada en BF16 con sdpa en una A100 de 40 GB (pico de 38,71 GB). No se han ejecutado leaderboards publicos como EQ-Bench o UGI.

| Metrica | VesperaRP-V1-12B (BF16) |
|---|---|
| Recuperacion de memoria (4K-16K) | 16/16 (100%) |
| Recuperacion de memoria (32K) | OOM en A100 40GB BF16 (no probado) |
| Continuidad de detalles en 4 turnos (EN + ID) | 8/8 (100%) |
| Multi-personaje (3 voces, EN + ID) | 6/6 (100%) |
| Conocimiento general y logica rapida | 6/6 (100%) |
| Impactos de cliches (lista EN + ID) | 0 impactos |
| Diversidad lexica (distinct-2 / distinct-3) | 0,9956 / 1,0000 |
| Anti-suplantacion / anti-salto temporal | 100% / 100% |
| Tokens especiales filtrados | 0% |

Prueba de recuperacion de aguja en contexto largo (needle-in-RP):

| Longitud de contexto | Posicion | Resultado |
|---|---:|---:|
| 4.093 tokens (ID) | 20% | 4/4 |
| 8.113 tokens (EN) | 30% | 4/4 |
| 12.123 tokens (ID, lost-in-middle) | 45% | 4/4 |
| 16.071 tokens (EN) | 35% | 4/4 |
| 31.000 tokens (bilingue) | 18% | OOM en A100 40GB BF16 |

Evaluacion con LLM como juez (escala 1-10, 9 escenarios de RP, continuidad y multi-personaje): puntuacion global de 8,7/10 (ingles 9,15/10, indonesio 8,28/10). El rendimiento medido fue de aproximadamente 23,7-29,5 tokens/s en 4 bits sobre A100 y de unos 10,4 tokens/s durante la suite BF16 (con offload parcial a CPU).

## Requisitos de hardware

- VRAM para BF16 completo: aproximadamente 24 GB de pesos, con picos de 36-38 GB durante inferencia en contexto largo (OOM en A100 de 40 GB a 32K en BF16).
- VRAM para GGUF Q4_K_M: alrededor de 7,5 GB, apto para GPU de consumo con 8-12 GB.
- VRAM para GGUF Q6_K y Q8_0: aproximadamente 10-13 GB, requiere GPU de 12-16 GB.
- GPU recomendadas: A100 40GB o H100 para BF16 y contextos largos; RTX 4090 (24 GB) para BF16 ajustado o GGUF de alta calidad; RTX 3090, RTX 4070 Ti o superiores para cuantizaciones Q4/Q6.
- Cabe en GPU de consumo: si, en formato GGUF Q4_K_M desde GPU de 8 GB; en BF16 requiere al menos 24 GB.
- Opciones de despliegue: vLLM y Transformers para BF16; llama.cpp, Ollama, LM Studio y KoboldCpp para GGUF; PEFT para el adaptador LoRA.
- Latencia y throughput: aproximadamente 23,7-29,5 tokens/s en 4 bits sobre A100; el rendimiento en GPU de consumo no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VesperaRP-V1-12B | ~11,95B denso | 262K nativo / 32K por defecto | Apache 2.0 | Roleplay bilingue EN-ID, multimodal, uncensored | BF16, GGUF, LoRA |
| TrevorJS/gemma-4-12B-it-uncensored (base) | ~12B denso | 262K nativo | Apache 2.0 | Gemma 4 uncensored sin especializacion en RP | BF16 |
| Gemma 4 12B Unified (original) | ~12B denso | 262K nativo | Gemma license | Modelo general multimodal | BF16, GGUF oficiales |
| Merges de RP de 12B en ingles | ~12B denso | Variable | Variable | Roleplay en ingles | Variable |

La comparativa con alternativas especificas de roleplay bilingue ingles-indonesio no esta disponible en la informacion proporcionada. Frente al modelo base, VesperaRP anade la especializacion en roleplay y la mejora del indonesio; frente a Gemma 4 original, incorpora el desbloqueo de contenido y el ajuste creativo, a costa de perder la licencia original de Gemma en favor de Apache 2.0 declarada por el autor.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en contextos largos o en conocimiento general fuera de su distribucion de entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el conjunto de datos esta fuertemente sesgado hacia ingles (80%) e indonesio (12,5%), lo que puede degradar el rendimiento en otros idiomas.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, la evaluacion interna no pudo superar los 32K en BF16 sobre A100 de 40 GB por falta de memoria, por lo que el comportamiento real mas alla de 16K no esta verificado.
- Restricciones de licencia: se declara Apache 2.0, pero al derivar de Gemma 4 conviene verificar la compatibilidad con los terminos originales de Gemma antes de un uso comercial.
- Contenido sin censura: el modelo es abliterated y uncensored, por lo que puede generar contenido adulto, violento o sensible; requiere moderacion y control de acceso en despliegues publicos.
- Filtro de seguridad de menores aplicado en entrenamiento (8.329 filas eliminadas), pero no se garantiza un comportamiento seguro en produccion sin capas adicionales de moderacion.
- El modelo esta especializado en roleplay y escritura creativa; su rendimiento en tareas de codigo, matematicas o razonamiento tecnico no se ha evaluado y probablemente sea inferior al de modelos generalistas.
- No se han ejecutado benchmarks publicos estandar (EQ-Bench, UGI), por lo que las cifras presentadas son autoevaluaciones internas no comparables directamente con otros modelos.

## Enlaces

- Modelo BF16 en Hugging Face: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Version GGUF: https://huggingface.co/ExoAI0/VesperaRP-V1-12B-GGUF
- Adaptador LoRA: https://huggingface.co/ExoAI0/VesperaRP-V1-12B-LoRA
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Paper, blog o demo oficial: no disponible en la informacion proporcionada.
