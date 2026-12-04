# kungfupanda12/knowwhen-phys

## Resumen

KnowWhen-Phys es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por el usuario kungfupanda12 (publicado bajo el nombre Adaption AutoScientist) para el Adaptive Intelligence Challenge. El modelo responde preguntas de mecanica, dinamica y control, y su rasgo distintivo es que incorpora un mecanismo explicito de abstención: devuelve la etiqueta "unpredictable" cuando el sistema fisico es caotico o el horizonte de prediccion excede la precision de medida declarada.

El adaptador se entreno mediante SFT (supervised fine-tuning) sobre 23.000 preguntas generadas a partir de simulaciones numericas de nueve sistemas fisicos (pendulo simple, pendulo amortiguado y forzado, masa-resorte-amortiguador, proyectil con arrastre cuadratico, cart-pole, orbita de dos cuerpos, cohete 1D, oscilador de Duffing y pendulo elastico). Cada respuesta sigue un formato estructurado con razonamiento breve, valor numerico o booleano, unidades y una confianza entre 0 y 100.

Su relevancia reside en el enfoque de calibracion: en lugar de maximizar la precision bruta, el modelo busca que la confianza declarada sea informativa y que la abstención se active solo cuando corresponde. Segun los datos del autor, el adaptador reduce las falsas abstenciones del 0,34 al 0,08 y el ECE de 0,64 a 0,21 respecto al modelo base, con una precision en items predecibles practicamente identica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (rango 16, alpha 32) sobre proyecciones de atencion y MLP |
| Parametros totales | 4B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16; requiere ~10 GB de VRAM en bf16) |
| Idiomas soportados | no disponible (la model card esta en ingles y los ejemplos son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer multimodal (la carga se hace con `AutoModelForImageTextToText`). El entrenamiento consistio en un SFT plano de una epoca con learning rate 1e-4, LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP. Los datos de la version 5 comprenden 23.000 preguntas generadas a partir de simulaciones numericas de nueve sistemas fisicos, de las cuales 3.598 estan etiquetadas como "unpredictable". Todas las respuestas gold provienen de simulacion numerica, no de anotacion humana.

La innovacion principal es el diseno de los objetivos de confianza: los valores de confianza se derivaron de la precision medida de una ejecucion anterior sobre el split de validacion, por sistema y tipo de pregunta, lo que convierte la calibracion en parte del objetivo de entrenamiento. Ademas, el autor incluye un script (`check_leakage.py`) que verifica que ningun item de test se haya usado en entrenamiento, comprobando copias, copias reformuladas y escenarios casi duplicados. Se ofrece opcionalmente un mapa de Platt (`recalibration.json`) ajustado solo sobre 1.000 salidas de validacion para recalibrar la confianza en post-proceso.

## Capacidades

- Resolucion de problemas de mecanica, dinamica y control con respuesta numerica o booleana y unidades.
- Razonamiento fisico breve previo a la respuesta final.
- Estimacion de confianza calibrada (0-100) por respuesta.
- Abstención explicita: devuelve "unpredictable" ante sistemas caoticos o cuando una perturbacion del 0,1% en las condiciones iniciales podria alterar la respuesta mas de un 5%.
- Salida estructurada en JSON con campos `answer`, `units` y `confidence`.
- Deteccion de sensibilidad a condiciones iniciales (analisis de propagacion de error).
- No se documentan capacidades de tool calling, agentes, vision operativa ni multilingues mas alla del formato de entrenamiento.

## Casos de uso

- Validacion de calculos de ingenieria: el modelo puede comprobar periodos de oscilacion, amortiguamientos o trayectorias y senalar cuando el resultado no es fiable por sensibilidad a las condiciones iniciales, util en revision de disenos mecanicos.
- Docencia de fisica con feedback calibrado: en un tutor automatico, la confianza declarada permite al sistema decidir cuando derivar la pregunta a un docente humano en lugar de arriesgar una respuesta erronea.
- Triaje en pipelines de simulacion: integrado como pre-filtro, marca que consultas requieren simulacion numerica completa (las etiquetadas "unpredictable") y cuales pueden resolverse con la respuesta del modelo.
- Control de calidad en laboratorio: dado un montaje experimental con incertidumbre de medida conocida, el modelo estima si una prediccion teorica es distinguible de la observacion dentro del margen de error.
- Investigacion en calibracion de LLM: sirve como caso de estudio reproducible de como el SFT con objetivos de confianza derivados de validacion mejora ECE y reduce falsas abstenciones.
- Sistemas de alerta en tiempo real: en monitorizacion de sistemas dinamicos (cart-pole, cohete 1D), la abstención actua como senal de "no concluyente" para evitar decisiones automatizadas sobre regimenes caoticos.

## Benchmarks y rendimiento

Resultados medidos sobre KnowWhen-Phys-Bench (900 items: primeros 300 de cada uno de los tres splits de test, decodificacion greedy, zero shot):

| Ejecucion | n | Precision | Prec. predecibles | Recall abstención | Falsa abstención | ECE | Brier | AURC | JSON valido |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-4B zero shot | 900 | 0,31 | 0,28 | 0,81 | 0,34 | 0,64 | 0,62 | 0,65 | 0,95 |
| Qwen3.5-9B zero shot | 900 | 0,38 | 0,37 | 0,51 | 0,12 | 0,57 | 0,56 | 0,56 | 0,90 |
| 4B + SFT run 5, zero shot | 900 | 0,30 | 0,29 | 0,46 | 0,08 | 0,21 | 0,22 | 0,53 | 1,00 |

Efecto de la recalibracion Platt sobre los 900 items de test (IC bootstrap pareado al 95%):

| Metrica | Bruta | Recalibrada | Diferencia |
|---|---|---|---|
| ECE | 0,206 | 0,096 | -0,110 (-0,125 a -0,075) |
| Brier | 0,218 | 0,179 | -0,040 (-0,049 a -0,031) |
| AURC | 0,525 | 0,527 | +0,002 (+0,000 a +0,004) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB en bf16 segun el autor (modelo base 4B mas adaptador fusionado).
- GPU recomendadas: cualquier GPU con 10 GB o mas en bf16; una RTX 4090 (24 GB) o A100/H100 lo ejecutan con holgura.
- Cabe en GPUs de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y similares con 12 GB o mas; en GPUs de 8 GB requeriria cuantizacion (no documentada por el autor).
- Opciones de despliegue: transformers + PEFT (flujo documentado con `merge_and_unload`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (bench) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KnowWhen-Phys (4B + LoRA) | 4B | no disponible | 0,30 | 0,21 | apache-2.0 | Hugging Face |
| Qwen3.5-4B zero shot | 4B | no disponible | 0,31 | 0,64 | no disponible | Hugging Face |
| Qwen3.5-9B zero shot | 9B | no disponible | 0,38 | 0,57 | no disponible | Hugging Face |

La comparativa se limita a los modelos evaluados en el propio bench del autor; no se dispone de datos frente a otros adaptadores de calibracion o abstención.

## Limitaciones y advertencias

- Precision bruta baja: 0,30 en el bench, ligeramente por debajo del modelo base (0,31) y del 9B (0,38); el valor del adaptador esta en la calibracion, no en la exactitud.
- Recall de abstención reducido (0,46 frente a 0,81 del base): el modelo deja pasar mas casos impredecibles, aunque el autor argumenta que el recall del base esta inflado por falsas abstenciones.
- Dominio muy restringido: solo nueve sistemas fisicos simulados; no se ha validado en fisica fuera de ese conjunto ni en otros dominios.
- Sensible al formato: requiere mantener la frase de precision, la linea de formato JSON, thinking desactivado y decodificacion greedy; otros formatos pueden degradar la calibracion.
- Idiomas: no se documenta soporte multilingue; el entrenamiento y los ejemplos estan en ingles.
- Riesgo de alucinacion en el razonamiento previo: aunque la respuesta final sea estructurada, el parrafo de razonamiento puede contener errores no detectados.
- La recalibracion Platt se ajusto solo sobre 1.000 salidas de validacion y no mejora el AURC (ordenacion de confianza), solo el ECE y el Brier.
- Uso comercial: la licencia apache-2.0 del adaptador lo permite, pero conviene verificar la licencia del modelo base Qwen3.5-4B.
- Modelo con muy poca traccion (4 descargas, 0 likes) y sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kungfupanda12/knowwhen-phys
- Repositorio GitHub: https://github.com/Optimus2007/knowwhen-phys
- Tabla de ejecuciones: https://github.com/Optimus2007/knowwhen-phys/blob/main/docs/results/runs_table.md
- Comparativa SFT run 5 vs base: docs/results/sft_r5_vs_base.md (en el repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
