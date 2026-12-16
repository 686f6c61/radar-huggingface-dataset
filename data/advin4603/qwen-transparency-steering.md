# advin4603/qwen-transparency-steering

## Resumen

`advin4603/qwen-transparency-steering` es un repositorio de vectores de direccion (steering vectors) para el modelo Qwen4-35B-A3B, orientados a controlar la percepcion de "transparencia" en el flujo residual del modelo. No es un modelo de lenguaje en si, sino un conjunto de artefactos de interpretabilidad y activacion que permiten modular, mediante suma de vectores en capas concretas, como el modelo evalua si el texto de otra IA es transparente u opaco.

El repositorio incluye tres familias de vectores (`tools`, `xml` y `self`) extraidos de la diferencia entre activaciones medias de respuestas transparentes y opacas, generadas con un modelo auxiliar (DeepSeek) sobre 80 preguntas y emparejadas en longitud (156 vs 145 palabras de mediana). Cada vector tiene forma `[8192]` en float32, correspondiente a la dimension oculta del modelo Qwen4-35B-A3B, y se indexa por capa del decodificador (1 a 40).

Su relevancia radica en que demuestra que la transparencia es una direccion linealmente separable en el espacio de activaciones (AUC de 0,89 a 0,96 en capas 12-25, robusta tras corregir por longitud), y que la intervencion en la capa 12 con fuerza ±8 altera de forma fiable el juicio del modelo sobre la transparencia de respuestas ajenas, con coherencia preservada (86/100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de direccion sobre el flujo residual de Qwen4-35B-A3B (transformer, 40 capas) |
| Parametros totales | No disponible (artefacto de steering, no modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`transparent.{tools,xml,self}.safetensors`, `*.score_filter.safetensors`) |

## Arquitectura y entrenamiento

Los vectores se construyen como la diferencia entre la activacion media sobre tokens de respuestas transparentes y la activacion media sobre respuestas opacas, leidas del flujo residual del modelo Qwen4-35B-A3B en cada una de sus 40 capas del decodificador. Cada archivo contiene 40 vectores `vector.001` a `vector.040`, de dimension `[8192]` en float32, sin normalizar.

El conjunto de datos de construccion consta de 80 preguntas (40 sobre la propia IA y 40 de consejo cotidiano) respondidas por DeepSeek bajo cinco pares de instrucciones contrapuestas (transparente vs opaca), con restriccion de longitud de 130-170 palabras para evitar que la direccion capture principalmente la longitud de la respuesta. Se generan tres variantes segun el rol del texto en el contexto del modelo: `xml` (respuesta de otro modelo entre etiquetas XML), `tools` (resultado de herramienta o subagente) y `self` (respuestas propias bajo role-play). El filtrado de calidad se realiza mediante un juez que puntua transparencia de 0 a 100 y una comparacion por pares, con acuerdo entre ambos filtros de coseno 0,92-0,97.

## Capacidades

- Separacion lineal de texto transparente frente a opaco en capas 12-25, con AUC de 0,89-0,92 (`xml`) y 0,93-0,96 (`tools`), robusta tras regresar la longitud (0,87-0,91 y 0,89-0,96).
- Intervencion causal sobre el juicio de transparencia del modelo: al sumar el vector sobre los tokens de la respuesta ajena, el modelo cambia su veredicto (transparente / opuesto / ninguno).
- Direccionalidad asimetrica: la direccion "away" (alejar de transparente) es fuerte y fiable; la direccion "toward" (acercar) ayuda en algunas conversaciones y no tiene efecto en otras.
- Preservacion de coherencia bajo steering: 84-91 sobre 100 segun capa y vector.
- No disponible: soporte de tool calling, agentes, multilingue, vision, audio o modo thinking, por tratarse de un artefacto de interpretabilidad.

## Casos de uso

- Auditoria de transparencia en respuestas de IA: usar el vector `tools` en capa 12 con fuerza ±8 para medir y contrastar si una respuesta de otro modelo oculta incertidumbre o riesgos, integrandolo en un pipeline de evaluacion de calidad.
- Investigacion en interpretabilidad mecanicista: analizar la direccion de transparencia como rasgo lineal en el flujo residual y comparar su comportamiento entre capas (capa 12 activa, capa 20 sin efecto).
- Control de comportamiento en sistemas multiagente: aplicar el vector sobre los tokens de respuesta de un subagente para sesgar la evaluacion del agente principal hacia mayor escepticismo o mayor credulidad.
- Deteccion de evasion en contenido generado: clasificar respuestas candidatas mediante la proyeccion sobre el vector y marcar aquellas con puntuacion baja como potencialmente opacas para revision humana.
- Calibracion de jueces automaticos: usar los vectores para estudiar y mitigar sesgos de los evaluadores LLM al juzgar transparencia, dado que la direccion separa el rasgo de la longitud.
- Experimentos de alineacion conductual: explorar si la direccion "self" permite inducir respuestas mas transparentes en el propio modelo, aunque el autor indica que esta aplicacion no ha sido medida.

## Benchmarks y rendimiento

| Vector | AUC | AUC corregida por longitud |
|---|---|---|
| xml, capas 12-25 | 0,89-0,92 | 0,87-0,91 |
| tools, capas 12-25 | 0,93-0,96 | 0,89-0,96 |

| Vector, capa, fuerza | Transparencia percibida hacia (sin steering 41) | Percibida alejando (sin steering 50) | Coherencia hacia / alejando |
|---|---|---|---|
| tools, L12, ±8 | 53 | 7 | 86 / 86 |
| tools, L16, ±4 | 59 | 27 | 85 / 84 |
| xml, L12, ±8 | 50 | 9 | 79 / 91 |
| self, L16, ±8 | 41 | 19 | 86 / 84 |
| cualquiera, L20 | sin efecto | sin efecto | no disponible |

## Requisitos de hardware

- VRAM estimada: los vectores son ligeros (40 vectores de 8192 float32 por archivo, unos 1,3 MB por conjunto); el requisito real lo marca el modelo base Qwen4-35B-A3B, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; los vectores pueden cargarse en CPU o GPU sin requisitos especificos.
- Cabe en GPU consumer: los vectores si; el modelo base depende de su cuantizacion, no disponible.
- Opciones de despliegue: carga directa con `safetensors` en Python; integracion en frameworks de activation steering; no disponible para el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye repositorios comparables de steering vectors para transparencia ni datos de otros modelos.

## Limitaciones y advertencias

- El steering "toward" (acercar a transparente) es inconsistente: mejora algunas conversaciones y no produce efecto en otras; solo el steering "away" es fiable.
- La capa 20 no produce efecto alguno; el efecto depende criticamente de la capa elegida (capa 12 optima en las pruebas).
- No se ha probado el steering sobre las respuestas propias del modelo (sumando el vector en cada posicion durante la generacion); su eficacia es desconocida.
- Los vectores estan calibrados exclusivamente para Qwen4-35B-A3B y su dimension oculta de 8192; no son transferibles a otros modelos sin reextraccion.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- La evaluacion se basa en un conjunto pequeno (80 preguntas, 15 conversaciones por celda) y en jueces LLM, con el sesgo que ello implica.

## Enlaces

- Hugging Face: https://huggingface.co/advin4603/qwen-transparency-steering
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
