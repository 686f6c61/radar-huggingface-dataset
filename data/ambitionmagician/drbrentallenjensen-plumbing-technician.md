# ambitionmagician/drbrentallenjensen-plumbing-technician

## Resumen

`ambitionmagician/drbrentallenjensen-plumbing-technician` es un modelo especializado en fontanería (plumbing technician), derivado de `HuggingFaceTB/SmolLM3-3B` mediante la fusión de un adaptador de ajuste fino y posterior cuantización a GGUF Q4_K_M. Lo publica el usuario `ambitionmagician` (identificado en la model card como Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research) bajo licencia Apache-2.0.

El modelo resuelve consultas en inglés sobre sistemas de fontanería: suministro y drenaje, sanitarios, válvulas, calentadores de agua, presión, caudal, venteo, sifones, criterios de dimensionado, diagnóstico de averías y seguridad. Está pensado para funcionar completamente offline en hardware de consumo, sin nube ni cuenta, con un tamaño de repositorio de 1,9 GB y 3.075.098.624 parámetros.

Su relevancia ahora es la de un ejemplo de especialización ligera y desplegable en local: demuestra que un modelo base de 3B puede ajustarse y publicarse como GGUF en cuestión de días (creado el 21 de diciembre de 2026), si bien el propio autor advierte que se trata de una demo con datos sintéticos y plantillados, apta como apoyo de estudio y no como instrucción profesional licenciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada, sin especificar en detalle; modelo base SmolLM3-3B) |
| Parametros totales | 3.075.098.624 (~3,07 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf); base en safetensors presuntamente fusionada y cuantizada |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Tamaño del repositorio | 1,9 GB |
| Pipeline | text-generation |
| Descargas / Likes | 176 descargas, 0 likes |
| Creado / actualizado | 2026-12-21 / 2026-12-25 |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de aproximadamente 3.075.098.624 parámetros. Sobre esa base se aplicó un adaptador de ajuste fino especializado en fontanería procedente del propio autor, que quedó fusionado en los pesos del modelo y posteriormente se cuantizó a GGUF Q4_K_M (alrededor de 1,9 GB). No se detalla la arquitectura interna exacta ni innovaciones técnicas del base (atención, profundidad, número de cabezas), por lo que deben consultarse en la documentación de SmolLM3-3B.

El entrenamiento se realizó con ejercicios sintéticos plantillados ("templated synthetic drills"). La model card ofrece un dato verificable: la puntuación F1 de token-set en un examen cerrado de 160 preguntas de fontanería pasó de 0,3363 en el modelo base a 0,9578 en el modelo ajustado, con un delta medio de +0,6215. Sin embargo, el propio autor advierte que 56 de esas 160 preguntas aparecen literalmente en el conjunto de entrenamiento (ciclo de conceptos) y que las plantillas de respuesta también se repiten, de modo que la mejora demuestra aprendizaje de plantillas y de los ejercicios, no dominio real del dominio.

## Capacidades

- Generación de texto conversacional en inglés sobre fontanería: sistemas de suministro y drenaje, sanitarios, válvulas, calentadores de agua, venteo, sifones y conceptos de dimensionado.
- Resolución de problemas numéricos sencillos de presión, caudal, porcentajes y tasas.
- Explicación de conceptos a distintos niveles de detalle y comparación de opciones técnicas.
- Resolución de ejemplos paso a paso ("worked examples") y diagnóstico descriptivo de síntomas.
- Elaboración de preguntas de estudio y generación de baterías de preguntas tipo examen.
- Apoyo para redactar preguntas o descripciones que enviar a un fontanero colegiado.
- Ejecución 100 % offline; no requiere nube, cuenta ni conexión.
- Formato conversacional (compatible con endpoints) y empaquetado en GGUF para runners tipo llama.cpp/Ollama.
- No se documentan capacidades de vision, audio, tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Apoyo de estudio para certificaciones y cursos de fontanería: el modelo puede formular preguntas, explicar conceptos (presión, flujo, venteo, sifones) y resolver problemas tipo, útil para repasar en sesiones cortas offline.
- Diagnóstico aproximado de síntomas en campo: un técnico describe una fuga, una pérdida de presión o un mal drenaje y obtiene una lista razonada de causas posibles, útil en lugares sin cobertura.
- Autoformación y soporte para personal de mantenimiento no especializado: explica en términos sencillos cómo funcionan válvulas, calentadores o sifones, y qué preguntas hacer antes de llamar a un profesional.
- Cálculo didáctico de problemas numéricos: apoyo para resolver ejercicios de presión, caudal y porcentajes con explicación del procedimiento paso a paso.
- Preparación de consultas para un fontanero licenciado: el modelo ayuda a redactar una descripción clara del sistema, los síntomas y las preguntas a plantear.
- Entorno aislado con requisitos de privacidad o sin conectividad: por ejecutarse íntegramente en local con GGUF, puede desplegarse en portátiles, maletines de campo o entornos con air-gap donde no se permite enviar datos a la nube.
- Prototipado de asistentes verticales: sirve como plantilla para crear especialistas por dominio (médico, electricista, pletina, etc.) clonando el flujo adaptador + cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato numérico que el autor presenta es un examen interno propio, no un benchmark público:

| Indicador | Base (SmolLM3-3B) | Ajustado (este modelo) | Delta |
|---|---|---|---|
| F1 medio de token-set en 160 preguntas de fontanería | 0,3363 | 0,9578 | +0,6215 |

El propio autor matiza que 56/160 preguntas aparecen literalmente en el entrenamiento y que las plantillas se repiten, por lo que el resultado mide memorización de plantillas y no competencia real en el dominio.

## Requisitos de hardware

- Huella del repositorio: 1,9 GB (GGUF Q4_K_M). La VRAM/ RAM necesaria es del orden de lo que ocupen los pesos más la ventana de contexto, sin que se publiquen cifras oficiales.
- Al ser una cuantización Q4_K_M de un modelo de ~3 B, el modelo cabe cómodamente en GPUs de consumo: por ejemplo, cualquier tarjeta con 6–8 GB de VRAM como una RTX 3060/4060 es suficiente para ejecución holgada; incluso en slots de 4 GB puede ejecutarse si se reduce la ventana de contexto.
- En entornos profesionales cabría también en A100, H100, L40S, aunque sería desaprovecharlos al ser un modelo de 3B.
- Ops de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-plumbing-technician`) y cualquier runner compatible con llama.cpp (llama-cli, LM Studio, KoboldCpp, etc.). No se ofrece versión para vLLM/TGI fuera de lo que permita leer GGUF con adaptadores.
- Latencia y throughput: no se han publicado cifras.
- El perfil offline y el tamaño contenido lo hacen adecuado para equipos portátiles, no solo servidores.

## Comparativa con modelos similares

No se dispone de una evaluación comparativa directa con especialistas de fontanería; se contrasta con el modelo base y con alternativas genéricas de tamaño similar.

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-plumbing-technician | ~3,07 B | No disponible | Fontanería (inglés) | Apache-2.0 | GGUF en HF + Ollama |
| HuggingFaceTB/SmolLM3-3B | ~3,07 B | No disponible en esta ficha (consultar model card original) | Generalista | Apache-2.0 (según base) | HF |
| Llama 3.2 3B Instruct | ~3,21 B | No disponible en esta ficha | Generalista | Licencia comunitaria Llama | HF / amplio ecosistema |
| Qwen2.5 3B Instruct | ~3,09 B | No disponible en esta ficha | Generalista multilingüe | Apache-2.0 | HF / amplio ecosistema |

La ventaja específica de este modelo frente a los generalistas es el ajuste y la terminología de fontanería en inglés; su desventaja es una ventana de contexto y unas capacidades no documentadas, y un rendimiento real no validado fuera de sus ejercicios plantillados.

## Limitaciones y advertencias

- El propio autor lo declara: "es un modelo pequeño de demo. Puede ser fluido y estar equivocado". No es una fuente fiable para decisiones técnicas o de seguridad.
- No es instrucción de fontanería licenciada: deben seguirse siempre el código adoptado, la autoridad competente (AHJ), las licencias aplicables, las instrucciones del fabricante y las normas de seguridad.
- Riesgo alto de alucinación en detalles técnicos (dimensiones, códigos, presiones, materiales); cualquier dato crítico debe verificarse en fuentes primarias.
- El examen interno mide memorización de plantillas: 56 de 160 preguntas aparecen literalmente en el entrenamiento. La mejora de F1 no demuestra dominio real del dominio.
- Idioma único: inglés. No se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no se deben asumir ventanas largas.
- Uso comercial permitido por la licencia Apache-2.0, pero no hay garantía de idoneidad técnica ni cláusulas de responsabilidad por el uso profesional del contenido de fontanería.
- Reputación y ecosistema mínimos: 176 descargas y 0 likes; sin validación comunitaria externa.
- Modelo de un autor individual; sin mantenimiento garantizado ni proceso público de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-plumbing-technician
- Modelo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-plumbing-technician
- Página del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de referencia de llama.cpp (runners GGUF): no incluido en la información disponible
- Paper técnico del modelo: no disponible
