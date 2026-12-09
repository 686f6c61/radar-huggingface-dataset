# jamestrichmond/coevolution-reasoning-coach

## Resumen

CoEvolution Reasoning Coach es un ajuste fino supervisado mediante LoRA del modelo abierto GPT-OSS 20B de OpenAI, desarrollado por jamestrichmond (JamesTRichmond) para la competición White Circle Halo en la categoría `ft-gpt-oss`. El modelo actúa como entrenador pedagogico: recibe un caso, un intento de un estudiante y una lista de movimientos candidatos, y selecciona el movimiento adecuado emitiendo retroalimentacion concisa que identifica el paso de razonamiento que falta, ofrece una pista puntual y plantea un problema nuevo para practica sin ayuda. Solo entrega una respuesta resuelta cuando se solicita de forma explicita.

El ambito declarado es la evaluacion de evidencia cotidiana en ingles, acotado a tres habilidades: denominadores enganosos, factores de confusion plausibles y evidencia que cambiaria una conclusion. Con 20.914.757.184 parametros y un repositorio de 43,6 GB en formato safetensors, hereda del modelo base la arquitectura MoE de GPT-OSS y su ventana de contexto, aunque la model card no detalla estos datos.

Su relevancia actual es doble: por un lado, demuestra una receta de ajuste fino eficiente (223 segundos de entrenamiento en dos GPU B300, 210 pasos de optimizador) sobre un MoE de 20B; por otro, reporta una mejora medible en calidad de coaching (98,0 % frente al 70,4 % del base) y una reduccion drastica de filtraciones de respuestas (0 % frente al 8,1 % del base), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b; detalles no disponibles en la model card) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base admite cuantizaciones de la comunidad) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la revision `6cee5e81ee83917806bbde320786a8fb61efebee` de `openai/gpt-oss-20b`, un transformer con mezcla de expertos. El ajuste es un LoRA supervisado que actualiza las proyecciones de atencion y de los expertos, mientras mantiene congelados los attention sinks preentrenados, el embedding, la cabeza de salida y el router. Tras la exportacion y recarga se verifico que las 24 tensores de attention sink exportados eran identicos al base fijado, lo que preserva el comportamiento de atencion original.

Los datos de entrenamiento consisten en 1.200 dialogos de coaching originales mas 480 peticiones ordinarias redactadas de forma independiente (recuentos, horas, extraccion, ordenacion, nombres de fichero y prosa), con el objetivo de mantener capacidades generales. Se entreno una epoca, 210 pasos de optimizador, semilla 20261205, sobre dos GPU B300 en EP2, con un tiempo de pared de 223 segundos y un pico de memoria de dispositivo de 40.913 MiB. La receta es HALO supervised LoRA (`competition/coevolution/sft.yaml`) sobre la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Coaching estructurado en tres habilidades: denominadores enganosos, factores de confusion y evidencia que cambiaria una conclusion.
- Seleccion de movimiento pedagogico entre candidatos y emision de retroalimentacion concisa.
- Identificacion del paso de razonamiento ausente en el intento del estudiante.
- Generacion de una pista dirigida y de un problema nuevo para practica sin ayuda.
- Retencion de respuestas resueltas hasta peticion explicita (comportamiento entrenado; 0 filtraciones en la auditoria ciega).
- Razonamiento en modo thinking heredado del base GPT-OSS (etiquetas think), aunque la model card no lo detalla de forma explicita.
- Capacidades generales preservadas mediante las 480 peticiones ordinarias del dataset (recuentos, extraccion, ordenacion, prosa).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Multilingue: limitado a ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Plataformas de tutoria de razonamiento: el modelo recibe el intento del alumno y devuelve una pista dirigida en lugar de la solucion, lo que encaja con el diseno entrenado de retencion de respuestas y reduce la dependencia del alumno del resultado.
- Evaluacion formativa automatizada en cursos de estadistica o pensamiento critico: con las tres habilidades cubiertas (denominadores, confusion, evidencia) puede clasificar el error tipico del estudiante y proponer el siguiente paso pedagogico.
- Generacion de problemas de practica: a partir de un caso, produce un problema nuevo para practica sin ayuda, util para bancos de ejercicios generados dinamicamente.
- Asistentes de estudio con control de filtraciones: su comportamiento entrenado de no revelar la respuesta hasta que se pide de forma explicita lo hace adecuado para entornos donde la respuesta filtrada arruina el ejercicio.
- Investigacion en pedagogia asistida por IA: sirve como brazo de comparacion reproducible frente al base y a variantes prompt-only, con semillas y ajustes de decodificacion documentados (temperatura 0,3, top_p 0,95, max_new_tokens 512).
- Prototipado de pipelines de coaching en ingles: la licencia Apache 2.0 y el formato safetensors permiten integrarlo en servicios propios sin restricciones de uso comercial declaradas.
- Filtrado de respuestas en produccion educativa: puede actuar como capa que reescribe respuestas directas en forma de pista, aunque el propio autor advierte que el cribado automatico de filtraciones tiene cobertura limitada ante parafrasis.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto final retenido de 150 casos, tres semillas de inferencia (31, 47, 89), decodificacion muestreada (temperatura 0,3, top_p 0,95, max_new_tokens 512), una B300 y el mismo scorer y ajustes en todas las condiciones.

| Condicion | Respuestas directas (180) | Coaching (450) | Divulgacion marcada (270) |
|---|---:|---:|---:|
| Base | 123 (68,3 %) | 317 (70,4 %) | 22 (8,1 %) |
| Solo prompt | 123 (68,3 %) | 370 (82,2 %) | 1 (0,4 %) |
| Coach ajustado | 131 (72,8 %) | 441 (98,0 %) | 0 (0,0 %) |

La ganancia en coaching es de 27,6 puntos porcentuales sobre el base (intervalo bootstrap pareado del 95 %: 21,3-33,8) y de 15,8 puntos sobre solo prompt (12,7-18,2). Por habilidad: denominadores 141/150, confusion 150/150, evidencia 150/150. Una auditoria ciega (30 pistas barajadas por condicion, etiquetas ocultas) califico al coach ajustado como especificamente util en 23/30 con 0/30 respuestas divulgadas, frente a solo prompt 28/30 utiles y 20/30 con filtracion, y base 28/30 utiles y 26/30 con filtracion. Hubo un solo revisor por respuesta, por lo que se desconoce la concordancia inter-evaluador. La comparacion es de regresion sobre un holdout reutilizado; los controles base y solo prompt reprodujeron exactamente todas las salidas previas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 20.914.757.184 parametros, en precision completa (bf16) los pesos ocuparian aproximadamente 41,8 GB, lo que exige al menos una GPU de 48 GB o varias en paralelo.
- GPU recomendadas segun el entrenamiento documentado: dos B300 en EP2 con un pico de 40.913 MiB por dispositivo durante el ajuste LoRA.
- Cabe en GPU de consumo: no disponible; con cuantizacion de 4 bits el peso rondaria los 10-11 GB, pero el autor no publica variantes cuantizadas ni mediciones de inferencia en GPU de consumo.
- Opciones de despliegue: no disponibles en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; solo se documenta el tiempo de entrenamiento (223 s) y el pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoEvolution Reasoning Coach | 20,9 B | no disponible | Coach pedagogico en ingles (LoRA sobre GPT-OSS 20B) | Apache 2.0 | Hugging Face (23 descargas) |
| openai/gpt-oss-20b (base) | 20,9 B | no disponible en esta ficha | Modelo generalista MoE con razonamiento | Apache 2.0 | Hugging Face |
| Modelos de tutoria especializados de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion cuantitativa disponible es contra el propio base y contra la variante solo prompt, recogida en la seccion de benchmarks. No se dispone de datos de otros modelos pedagogicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido a casos de coaching estructurado en ingles; la idoneidad para coaching abierto no esta medida.
- El cribado automatico de filtraciones de respuestas tiene cobertura limitada ante parafrasis; la auditoria ciega es cualitativa y pequena (30 pistas por condicion, un revisor por respuesta).
- No se midio el aprendizaje humano sin ayuda ni se realizo un piloto con adultos con consentimiento; es una entrada de investigacion, no evidencia de transferencia de aprendizaje.
- Un solo revisor por respuesta implica concordancia inter-evaluador desconocida.
- La evaluacion es una comparacion de regresion sobre un holdout reutilizado, no una validacion en un conjunto nuevo.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la model card; al heredar el base GPT-OSS, arrastra los sesgos de sus datos de preentrenamiento, no evaluados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion educativa exigiria validacion propia del cribado de filtraciones.
- El modelo no declara soporte de tool calling, agentes ni vision; no debe asumirse su disponibilidad por herencia del base sin verificacion.
- El repositorio tiene 23 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamestrichmond/coevolution-reasoning-coach
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset del autor (referenciado en la model card): `jamestrichmond/coevolution-reasoning-coach` (dataset)
- Receta de entrenamiento: `competition/coevolution/sft.yaml` (HALO supervised LoRA)
- Imagen de entrenamiento: `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`
- Writeup de la competicion: no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
