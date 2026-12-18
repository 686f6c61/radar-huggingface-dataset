# Navneeth017/Malayalam_gemma3_270m_standard_fullft

## Resumen

Malayalam_gemma3_270m_standard_fullft es un ajuste fino completo (fine-tuning completo, sin adaptadores LoRA) de Gemma-3-270M sobre un corpus de instrucciones centrado en la cultura de Kerala y en malayalam. Lo desarrolla Navneeth017 como parte del estudio *Malayalam Large Language Models through Supervised Fine-Tuning: Effects on Fluency, Style, and Cultural Knowledge* (SPELLL 2026). El modelo parte de la arquitectura Gemma 3 en su variante de texto de 268 millones de parametros y se especializa en generar respuestas en malayalam con registro y pureza de escritura adecuados.

El problema que aborda es la escasez de modelos ligeros que generen malayalam fluido y culturalmente contextualizado: los modelos base multilingues suelen mezclar scripts y producir respuestas con estilo deficiente en lenguas de bajos recursos. La relevancia del trabajo radica en que documenta de forma controlada que el SFT instala estilo, pureza de script y registro en malayalam, pero solo produce ganancias parciales en conocimiento cultural factual. Es, por tanto, un modelo util para generacion estilistica y conversacional en malayalam, no como fuente fiable de datos.

El modelo tiene 268.098.176 parametros, un tokenizador multilingue grande (0,32 tokens por caracter malayalam) y una longitud de secuencia de entrenamiento de 1.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (gemma3_text), transformer decoder-only |
| Parametros totales | 268.098.176 (0,27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 1.536 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion estandar de transformers) |
| Idiomas soportados | malayalam (ml) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de texto (gemma3_text), con 268 millones de parametros y tokenizador multilingue grande. Se ha obtenido mediante fine-tuning completo de todos los pesos, sin adaptadores, sobre el modelo base Gemma-3-270M.

El corpus de entrenamiento contiene 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, distribuidos en diez dominios culturales de Kerala: cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda. La receta de entrenamiento fue: learning rate 1e-5, decaimiento coseno, 3% de warm-up, 2 epocas, batch efectivo de 16, longitud de secuencia de 1.536, perdida completion-only (prompt enmascarado), bf16, AdamW de 8 bits y semilla 42. La misma receta se aplico a los nueve modelos del estudio, lo que permite comparaciones controladas.

## Capacidades

- Generacion de texto en malayalam con estilo, pureza de script y registro mejorados respecto al modelo base.
- Instruccion conversacional mediante plantilla de chat (chat_template.jinja incluida en el repo).
- Generacion de respuestas en dominios culturales de Kerala (cocina, festivales, artes, historia, ayurveda, etc.), aunque con fidelidad factual limitada.
- Razonamiento, codigo, matematicas, vision, tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo malayalam declarado en los metadatos.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de texto estilistico en malayalam: el modelo produce texto con pureza de script y registro adecuados (ΔPurity +0,95, ΔCoherence +0,73 en la bateria de 96 sondas), por lo que es apto para tareas de redaccion asistida, resumenes o reformulacion donde prime la forma sobre la exactitud factual.
- Chat conversacional en malayalam: con la plantilla de chat incluida, puede gestionar turnos de conversacion en un contexto de hasta 1.536 tokens de entrenamiento, util para prototipos de asistentes en malayalam.
- Generacion de contenido cultural divulgativo de bajo riesgo: puede redactar textos introductorios sobre festivales, cocina o artes de Kerala siempre que un humano verifique los datos, ya que el conocimiento cultural es parcial.
- Investigacion academica en lenguas de bajos recursos: sirve como punto de partida reproducible (receta, semilla y corpus documentados) para estudiar el efecto del SFT en fluidez y estilo en malayalam.
- Base para ajustes posteriores: al ser un fine-tuning completo de Gemma-3-270M, puede usarse como inicializacion para nuevos SFT o RLHF en malayalam con requisitos de computo muy bajos.
- Despliegue en entornos con recursos limitados: con 0,27B de parametros y 0,6 GB de repo, cabe en GPU de consumo y en CPU para inferencia por lotes, adecuado para demos o validacion de pipelines de texto en malayalam.
- Evaluacion comparativa de tecnicas de SFT: el modelo forma parte de un conjunto de nueve modelos entrenados con la misma receta, lo que lo hace util como referencia en experimentos de ablacion.

## Benchmarks y rendimiento

Resultados publicados en el articulo (puntuacion humana ciega de contenido 0-3 y usabilidad en 33 sondas especificas de Kerala, base → SFT):

| Metrica | Base → SFT | Δ [IC 95%] | Holm p |
|---|---|---|---|
| Puntuacion de contenido (0-3) | 0,00 → 0,09 | +0,09 [0,00, 0,24] | 0,75 |
| Usabilidad (%) | 0 → 3 | no disponible | no disponible |

Deltas automaticos de estilo (base → SFT) en la bateria de 96 sondas:

| ΔPurity | ΔCoherence | ΔAdherence | ΔBPC |
|---|---|---|---|
| +0,95 | +0,73 | +0,27 | −0,39 |

Hallazgo principal del estudio: el SFT instala de forma fiable estilo, pureza de script y registro en malayalam, pero las ganancias en conocimiento cultural son solo parciales; incluso el mejor modelo del estudio promedia 1,18/3 y la mayoria de salidas no son utilizables como respuestas factuales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB en bf16/fp16 (268M parametros); menos de 0,5 GB con cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors y arquitectura gemma3_text.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malayalam_gemma3_270m_standard_fullft | 0,27B | no disponible (entrenamiento 1.536) | SFT en malayalam, cultura de Kerala | Gemma Terms of Use | Hugging Face (0 descargas, 0 likes) |
| Gemma-3-270M (base) | 0,27B | no disponible | Modelo base multilingue de Google | Gemma Terms of Use | Hugging Face |
| Otros modelos del estudio SPELLL 2026 (8 modelos con la misma receta) | no disponible | no disponible | SFT en malayalam con distintas configuraciones | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo alto de alucinacion factual: el propio autor advierte explicitamente de no usar el modelo como fuente de informacion factual; la puntuacion media de contenido en el estudio es muy baja (0,09/3 en este modelo, 1,18/3 en el mejor).
- Conocimiento cultural parcial: las ganancias en conocimiento cultural de Kerala son limitadas y la mayoria de salidas no son utilizables como respuestas factuales.
- Contexto corto: la secuencia de entrenamiento es de 1.536 tokens; no hay datos sobre la longitud de contexto efectiva en inferencia.
- Cobertura linguistica restringida: solo malayalam declarado; el comportamiento en otros idiomas no esta documentado.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el modelo fue modificado mediante SFT completo, lo que debe tenerse en cuenta en despliegues comerciales.
- Sesgos: no se documentan sesgos especificos, pero el corpus se limita a diez dominios culturales de Kerala, lo que puede introducir sesgos de cobertura.
- Madurez: el modelo tiene 0 descargas y 0 likes en el Hub, sin validacion de la comunidad; creado en 2026-05-31 y actualizado en 2026-12-18.
- Uso en produccion: no recomendado para tareas que requieran exactitud factual sin verificacion humana.

## Enlaces

- Hugging Face: https://huggingface.co/Navneeth017/Malayalam_gemma3_270m_standard_fullft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_47
