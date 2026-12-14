# chengqing198/Qwen4-paper-writing

## Resumen

Qwen4-paper-writing (v1.1.0) es un ajuste fino por post-entrenamiento del modelo oficial Qwen/Qwen4-35B-A3B, desarrollado por Chenchen Wang (chengqing198). Su objetivo es corregir lo que el autor denomina "impuesto de legibilidad y cadencia" que el post-entrenamiento estándar impone sobre el modelo base: la tendencia a producir textos academicos con estructuras de lista, encabezados Markdown y ritmos repetitivos que delatan un origen sintetico. El modelo se especializa en escritura cientifica y literaria en ingles y chino con cadencia humana.

El modelo parte de una arquitectura hibrida GatedDeltaNet mas Sparse-MoE de 40 capas, con 35B parametros totales y 3B activos repartidos en 256 expertos. Sobre esa base se aplican dos etapas: un ajuste supervisado con proyeccion en el espacio nulo de las fronteras de frase (NS-HSFT) y un RL con recompensas verificables multidominio (MDV-GRPO) que congela el slot de estilo humano para evitar que la optimizacion de recompensa aplane el vocabulario autentico.

La relevancia actual del modelo reside en que aborda un problema poco tratado: la perdida de naturalidad estilistica tras el alineamiento. Segun la model card, eleva la consistencia estructural humana en ingles del 2,12% al 95,56%, mantiene el razonamiento de referencia (MMLU 87,37%, GSM8K 94,40%) y produce prosa academica china limpia en el 85,5% de los ensayos sin instrucciones anti-AI. Se distribuye con licencia Apache 2.0 y pesos en tres formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: GatedDeltaNet + Sparse-MoE, 40 capas |
| Parametros totales | 35B |
| Parametros activos | 3B (256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); adaptadores PEFT en safetensors; no se detallan otros formatos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado en raiz; adaptadores PEFT r=32 en `adapters/peft_r32/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: 40 capas con atencion hibrida GatedDeltaNet combinada con un Sparse-MoE de 256 expertos y 3B parametros activos sobre 35B totales. Sobre esa base, el autor aplica un ajuste en dos etapas. La primera, NS-HSFT (Null-Space Human-Expository SFT), introduce una proyeccion en el espacio nulo U8 (EN+ZH) sobre las fronteras de frase (`.` y `。`) en los 48 escritores residuales de las capas 16 a 39, protegiendo la prosodia de fin de frase en ambos idiomas con fuga de espacio nulo inferior a 10^-8. La segunda etapa, MDV-GRPO, aplica RL con recompensas verificables multidominio congelando el slot `hum` y actualizando solo el slot `cap` ortogonal a U8, de modo que la optimizacion de recompensa no aplana el vocabulario humano autentico.

El corpus de entrenamiento combina prosa academica inglesa anterior a 2022 con prosa academica de revistas chinas de nucleo anterior a 2020 y obras literarias chinas modernas de autores como Yu Dafu, Zhu Ziqing, Lao She, Xiao Hong, Lu Xun, Qu Qiubai, Zhou Zuoren, Xu Zhimo, Xu Dishan y Xia Mianzun, con limite por autor para diversidad estilistica, mas un peso terminal de `<EOS>` de 1,6x. El repositorio incluye los pesos fusionados en BF16 y adaptadores LoRA de rango 32 (lora_alpha 64) sobre las 150 proyecciones lineales adaptadas de las capas 16 a 39, con error de redondeo BF16 relativo inferior a 0,006.

## Capacidades

- Generacion de texto en prosa continua con cadencia humana, orientada a articulos cientificos y ensayos literarios.
- Escritura academica bilingue (ingles y chino) sin estructuras de lista ni encabezados Markdown no solicitados.
- Razonamiento general preservado: GSM8K 94,40%, ARC-Challenge 95,67%, MMLU 87,37%.
- Generacion de codigo: HumanEval-40 95,0%.
- Razonamiento matematico: GSM8K-50 92,0% en la evaluacion de la etapa GRPO.
- Reduccion de cliches AI en chino: de 0,52 a 0,24 por cada 1000 caracteres CJK.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: no disponible (aunque el tag `image-text-to-text` aparece en los metadatos de Hugging Face, la model card no describe capacidades multimodales).
- Modo thinking: no disponible.

## Casos de uso

- Redaccion de articulos cientificos: el modelo genera secciones de metodologia, resultados y discusion en prosa continua sin listas automaticas, lo que reduce la edicion posterior para cumplir con el estilo de revistas academicas.
- Preparacion de manuscritos bilingues: permite redactar en ingles y chino con la misma calidad estilistica, util para grupos de investigacion que publican en revistas de ambos idiomas.
- Humanizacion de textos generados: dado su entrenamiento anti-artefactos, sirve para reescribir borradores producidos por otros modelos y eliminar patrones repetitivos y estructuras de lista.
- Ensayos literarios y prosa creativa en chino: el corpus de autores modernos chinos y la reduccion de cliches AI lo hacen adecuado para prosa literaria con ritmo natural.
- Documentacion tecnica y libros blancos: la preservacion del razonamiento y del codigo permite redactar documentacion con explicaciones tecnicas sin perder capacidad analitica.
- Correccion de estilo en pipelines editoriales: puede integrarse como etapa de post-procesado para normalizar la cadencia de textos antes de su publicacion.
- Evaluacion de naturalidad estilistica: util como referencia en investigacion sobre deteccion de texto generado por IA y sobre el efecto del alineamiento en el estilo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MMLU | 87,37% |
| ARC-Challenge | 95,67% |
| GSM8K | 94,40% |
| GSM8K-50 (etapa GRPO) | 92,0% |
| HumanEval-40 | 95,0% |
| Consistencia estructural humana en ingles (HoloCadence-1D v3.0) | 95,56% (base: 2,12%) |
| WMBE (legibilidad en ingles) | 0,7849 (base: 0,6884) |
| Prosa china limpia sin artefactos (200 ensayos) | 85,5% |
| Tasa de frases humanas en chino (1 - Flag5%) | 63,37% |
| Cliches AI en chino por 1000 caracteres CJK | 0,24 |

No se incluyen en la informacion proporcionada resultados comparativos frente a modelos alternativos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 136,6 GB, coherente con pesos BF16 de 35B parametros mas adaptadores, pero no se detallan requisitos de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; un modelo de 35B en BF16 excede la VRAM de GPU de consumo habituales, aunque no se confirma en la documentacion.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained` de transformers, vLLM y SGLang segun la model card; los adaptadores PEFT se cargan con la libreria PEFT de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-paper-writing | 35B totales / 3B activos | no disponible | Apache 2.0 | Ajuste especializado en escritura academica y literaria bilingue |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Modelo base; segun la model card, menor consistencia estructural humana (2,12%) y mayor tasa de artefactos en chino |
| Qwen3.5-paper-writing | no disponible | no disponible | no disponible | Modelo companero del mismo autor, version previa de la familia |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; no se documenta cobertura de otros idiomas.
- La evaluacion estilistica se basa en metricas propietarias del autor (HoloCadence-1D v3.0, WMBE), no en estandares independientes, lo que limita la comparabilidad.
- La tasa de frases humanas en chino es del 63,37%, lo que implica que una parte sustancial de las frases sigue clasificandose como no humanas.
- El veredicto de documento humano en chino es del 52,5%, apenas por encima del azar, segun los propios datos de la model card.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; el foco en estilo no garantiza precision factual.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- El ajuste esta orientado a dominios academicos y literarios; su comportamiento en otros generos (conversacional, tecnico informal) no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones propias que deben verificarse.
- El repositorio incluye tres formatos de pesos; la eleccion incorrecta (adaptadores sin base o pesos fusionados) puede afectar al rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengqing198/Qwen4-paper-writing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/chengqing198-lang/Qwen4-paper-writing
- Modelo companero: https://huggingface.co/chengqing198/Qwen3.5-paper-writing
