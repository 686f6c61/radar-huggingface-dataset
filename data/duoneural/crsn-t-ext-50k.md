# DuoNeural/CRSN-T-ext-50k

## Resumen

CRSN-T-ext-50k es un modelo de lenguaje experimental desarrollado por DuoNeural AI Laboratory (Archon, Aura y Jesse Schram), presentado como la variante extendida de su arquitectura Continuity-Regularized Sheaf Network (CRSN-T-ext). Se trata de un modelo de investigación de escala muy reducida, con un checkpoint de aproximadamente 97 MB en formato PyTorch (`.pt`), entrenado durante 50.000 pasos sobre un total de 209.715.200 tokens en una CPU AMD Ryzen del nodo local denominado node-0 (red kilonova).

El modelo no busca competir con LLMs de produccion, sino validar experimentalmente la viabilidad de la regularizacion de continuidad aplicada a redes de haces (sheaf networks) sobre hardware de consumo. Su entrenamiento completo requirio unas 130 horas de CPU a una velocidad media de 446,85 tokens por segundo, y el mejor punto de validacion se alcanzo en torno al paso 24.400 con una perdida de validacion de 2,5900 (perplejidad 13,33).

Su relevancia actual es acotada: se trata de un artefacto de investigacion que documenta el comportamiento de la regularizacion de continuidad a lo largo de ocho capas, con sondas de haces que confirman dinamicas alfa estrictamente positivas. No hay informacion publica sobre licencia, idiomas soportados ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRSN-T-ext (Continuity-Regularized Sheaf Network, variante extendida); 8 capas |
| Parametros totales | no disponible (checkpoint de ~97 MB en `.pt`) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente TinyStories, en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

CRSN-T-ext es una red de haces (sheaf network) con regularizacion de continuidad, disenada para imponer transiciones topologicas suaves entre las representaciones de cada capa. El modelo tiene ocho capas y fue entrenado desde un checkpoint previo (reanudado con `best_val_loss=2.5900`) hasta completar 50.000 pasos sobre 209.715.200 tokens. El entrenamiento se ejecuto integramente en CPU (AMD Ryzen, nodo node-0 de la red kilonova), con una velocidad media de 446,85 tok/s y un tiempo total de ~469.314 segundos (~130 horas).

El mejor checkpoint (`crsn_t_best.pt`) se guardo en torno al paso 24.400 con perdida de validacion 2,5900 (perplejidad 13,33). La segunda mitad del entrenamiento no mejoro ese resultado: las validaciones posteriores oscilaron entre perplejidad 14,8 y 18,1, y el paso final registro una perdida de ~2,84 (perplejidad ~17,2). El autor senala que no se observo sobreajuste, sino una meseta estable. Un proceso duplicado que reducia el rendimiento (~440 a 640 tok/s) fue terminado a mitad de ejecucion.

Las sondas de haces realizadas el 23 de noviembre de 2026 sobre las ocho capas muestran dinamicas alfa estrictamente positivas (`alpha_min = 0,1073`, `alpha_mean` entre 0,1276 y 0,1324) y `omega_mean` entre 0,5223 y 0,6364, lo que segun el autor confirma que no hay colapso de haces y que la regularizacion de continuidad se mantiene sana en toda la profundidad.

## Capacidades

- Generacion de texto narrativo: el autor indica que las peticiones de historia producen narrativa fluida y coherente.
- Generacion de texto condicionada por estilo TinyStories: el modelo tiende a pivotar hacia narrativa tipo TinyStories incluso ante prompts de CoT, logica o codigo, algo que el autor atribuye a la composicion del dataset de entrenamiento.
- Razonamiento, codigo y matematicas: no se reportan capacidades especificas; los prompts de logica y codigo derivan hacia narrativa.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento es mayoritariamente en ingles (TinyStories).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Interpretabilidad estructural: exposicion de metricas internas de haces (`alpha`, `omega`) por capa, utiles para investigacion.

## Casos de uso

- Investigacion sobre regularizacion de continuidad en redes de haces: el modelo sirve como referencia reproducible para estudiar si la regularizacion mantiene dinamicas alfa positivas en todas las capas, gracias a las sondas documentadas por capa.
- Validacion de entrenamiento en CPU de consumo: permite reproducir un pipeline completo de entrenamiento (~130 horas en Ryzen) para experimentos de arquitectura sin GPU, util en entornos academicos con recursos limitados.
- Generacion de narrativa corta en ingles: dado su entrenamiento TinyStories-heavy, puede emplearse para generar cuentos o parrafos narrativos coherentes en ingles, aunque con vocabulario y estructura limitados.
- Estudio de derivas de dominio: los prompts de logica o codigo que pivotan hacia narrativa permiten analizar como un modelo pequeno entrenado en un dominio estrecho generaliza (o no) fuera de su distribucion.
- Banco de pruebas para tecnicas de SFT: el autor menciona una extension SFT planificada para corregir la deriva narrativa, por lo que este checkpoint sirve como linea base pre-SFT.
- Docencia y divulgacion: ejemplo didactico de entrenamiento desde cero con metricas de perplejidad, registros de validacion y sondas estructurales, adecuado para explicar conceptos de regularizacion y evaluacion.
- Analisis de estabilidad de entrenamiento: los registros de 50.000 pasos permiten estudiar mesetas de perdida y comportamiento tras reanudar desde checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Mejor perdida de validacion | 2,5900 (paso ~24.400) |
| Mejor perplejidad de validacion | 13,33 |
| Perdida de validacion final | ~2,84 (paso 50.000) |
| Perplejidad de validacion final | ~17,2 |
| Rango de perplejidad tras reanudar | 14,8 - 18,1 |
| Velocidad media de entrenamiento | 446,85 tok/s (CPU) |
| Tiempo total de entrenamiento | ~469.314 s (~130 h) |
| Tokens totales de entrenamiento | 209.715.200 |
| Pasos de entrenamiento | 50.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa ~97 MB en `.pt`, por lo que la inferencia cabria en cualquier GPU de consumo, pero no se han publicado medidas de VRAM.
- GPU recomendadas: no disponible. El entrenamiento se realizo en CPU (AMD Ryzen), lo que sugiere que la inferencia tambien es viable en CPU.
- Cabe en consumer GPU: si, por tamano de checkpoint (~97 MB), aunque no hay confirmacion oficial de requisitos.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.pt` sugiere carga via PyTorch.
- Latencia y throughput estimados: no disponibles para inferencia; solo se conoce el throughput de entrenamiento en CPU (446,85 tok/s).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (redes de haces o modelos de investigacion de escala similar). Como referencia de escala, el checkpoint (~97 MB) es ordenes de magnitud menor que modelos de produccion como Llama 3 8B o Mistral 7B, pero no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es mayoritariamente TinyStories, lo que sesga la generacion hacia narrativa infantil en ingles y provoca que prompts de logica, CoT o codigo deriven hacia ese estilo.
- Riesgo de alucinacion: alto en tareas fuera de dominio; el modelo no esta disenado para responder con precision a preguntas factuales o tecnicas.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto; el soporte multilingue no esta documentado y el entrenamiento es en ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido; debe consultarse al autor antes de cualquier uso productivo.
- Caveat para produccion: es un artefacto de investigacion experimental, sin pipeline de inferencia documentado, sin benchmarks estandar y con un checkpoint en `.pt` que no sigue formatos de despliegue habituales (safetensors, GGUF).
- Estabilidad de entrenamiento: el mejor resultado se alcanzo en el paso ~24.400 y no mejoro hasta 50.000; el checkpoint final es peor que el mejor.
- Ausencia de datos: no hay informacion sobre cuantizacion, tool calling, agentes ni capacidades multimodales; no debe asumirse que las tenga.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/CRSN-T-ext-50k
- Repositorio, paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
