# GoForceX/Tsuzune-V0-Trials

## Resumen

Tsuzune-V0-Trials es un repositorio de archivo de pesos GGUF para un modelo especializado en la reescritura de novelas web chinas, orientado a eliminar el estilo formulaico generado por IA (denominado "八股" en la model card) y el tono de traduccion automatica. Lo desarrolla el usuario GoForceX y se distribuye bajo licencia MIT. No se trata de un modelo unico, sino de una coleccion de cuatro variantes experimentales derivadas de modelos base distintos (Qwen3.5-4B, MiniCPM5-2B y dos tamanos de Gemma-4), cada una con su propio proceso de ajuste fino.

El objetivo del proyecto es la reescritura de texto narrativo chino manteniendo la trama original pero sustituyendo expresiones cliche y estructuras rigidas por prosa mas natural. Para ello emplea un pipeline de SFT seguido de DPO con una variante denominada RPO-DPO y un mecanismo de control de margen en 35 pasos. Los modelos generan una estructura intermedia con etiquetas thought y plan antes del texto final, lo que permite auditar el contrato de edicion aplicado.

La relevancia actual del repositorio es limitada: se trata de un archivo de pruebas en fase de investigacion (V0), sin descargas ni interacciones registradas, y con un unico idioma soportado (chino). Su interes es principalmente tecnico, como referencia de un pipeline de alineacion DPO aplicado a un dominio muy especifico y con metriques de calidad propias (tasa de copia de cliches, puntuacion `val_dirty`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de los modelos base Qwen3.5, MiniCPM5 y Gemma-4; detalles no disponibles) |
| Parametros totales | 4B (variante Qwen3.5), 2B (variante MiniCPM5), E4B y E2B (variantes Gemma-4) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor recomendado de `-c` en llama.cpp; maximo nativo no disponible) |
| Tipos de cuantizacion | Q8_0 (Qwen3.5 y MiniCPM5), Q5_K_M (Gemma-4 E4B y E2B) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro variantes con procesos de entrenamiento diferenciados. La variante principal, `qwen3.5-4b-v3.1`, parte de `Qwen/Qwen3.5-4B-Base` y aplica una ruta V3.1 descrita como "puramente SFW" con anclaje de estado mediante etiquetas thought y plan en formato IR (representacion intermedia), seguida de un ajuste DPO con control de margen en 35 pasos. La model card indica que esta version corrige problemas de generacion infinita tras frases cortas de 60 caracteres, inyeccion de plantillas think y conflictos de estado en los detalles.

La variante `minicpm5-2b-v3` se basa en `OpenBMB/MiniCPM5-2B-Base` y sigue una ruta en dos etapas: SFT y despues RPO-DPO con fusion LoRA a escala 0.30. Segun el autor, este proceso reduce la tasa de copia literal de cliches del 66 % al 28 % manteniendo la trama, y obtiene la mejor puntuacion media `val_dirty` (0.330) del conjunto. Las dos variantes Gemma-4 (E4B y E2B) corresponden a la ruta V2 y se archivan como mejores versiones de precision en cuantizacion Q5_K_M. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre la arquitectura interna mas alla de los modelos base.

## Capacidades

- Reescritura de texto narrativo en chino con preservacion de la trama original.
- Eliminacion de estilo formulaico de IA y de tono de traduccion automatica ("anti-cliche", "anti-translationese").
- Generacion de una estructura intermedia explicita con etiquetas thought (contrato global de edicion) y plan (esqueleto por segmentos).
- En la variante V3.1, el contrato de edicion se organiza en cuatro campos (nivel, perspectiva, estructura, linea roja) y el plan en tres campos (escena, hechos, metodo de reescritura).
- Soporte de plantilla de chat ChatML, con inyeccion forzada de etiquetas think eliminada.
- Salida filtrable en streaming mediante maquina de estados sobre los delimitadores thought y plan, para mostrar solo el texto reescrito.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento general fuera del dominio de reescritura.

## Casos de uso

- Reescritura de capitulos de novela web: el modelo recibe un fragmento con estilo formulaico y devuelve una version con prosa mas natural, usando el bloque thought como contrato de edicion auditable y el bloque plan para segmentar escenas.
- Pipelina de publicacion editorial automatizada: integrado en un flujo por lotes con llama.cpp, permite procesar manuscritos completos por capitulos manteniendo coherencia de hechos entre segmentos gracias al anclaje de estado de la variante V3.1.
- Control de calidad estilistico en plataformas de ficcion: la metrica `val_dirty` y la tasa de copia de cliches permiten monitorizar la deriva estilistica de los textos generados antes de publicarlos.
- Despliegue en dispositivo final (edge): las variantes de 2B y E2B en Q8_0 y Q5_K_M caben en equipos con recursos limitados y alcanzan entre 78 y 86 tok/s (MiniCPM5-2B) y unos 44 tok/s (Qwen3.5-4B) en pruebas locales con llama.cpp.
- Filtrado en tiempo real en interfaces de escritura: la salida por streaming con filtrado de etiquetas permite mostrar solo el texto limpio al usuario mientras el modelo razona internamente la edicion.
- Investigacion sobre alineacion DPO en dominios creativos: el repositorio sirve como referencia reproducible de un pipeline SFT + RPO-DPO con fusion LoRA a escala 0.30 aplicado a un problema estilistico concreto.
- Adaptacion de traducciones automaticas al chino: el objetivo anti-translationese lo hace util para pulir textos traducidos que suenan poco naturales antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas internas del autor:

| Metrica | Variante | Valor |
|---|---|---|
| Tasa de copia literal de cliches (antes) | minicpm5-2b-v3 | 66 % |
| Tasa de copia literal de cliches (despues) | minicpm5-2b-v3 | 28 % |
| Puntuacion media `val_dirty` | minicpm5-2b-v3 | 0.330 (la mas baja del conjunto) |
| Throughput local (llama.cpp) | qwen3.5-4b-v3.1 | ~44 tok/s |
| Throughput local (llama.cpp) | minicpm5-2b-v3 | ~78-86 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.2 GB para el Q8_0 de 4B, 2.5 GB para el Q8_0 de 2B, 5.4 GB para el Q5_K_M de E4B y 3.4 GB para el Q5_K_M de E2B (tamanos de fichero indicados en la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para las variantes de 2B y E2B; 8 GB o mas para la variante de 4B en Q8_0. Para despliegue de mayor concurrencia, A100 o H100 no son necesarias dado el tamano, pero permitirian servir varias instancias.
- Cabe en GPU consumer: si, en todas las variantes con cuantizacion Q8_0 o Q5_K_M; el modelo de 2B puede ejecutarse incluso en CPU con velocidades aceptables.
- Opciones de despliegue: llama.cpp y llama-server (configuracion recomendada `-ngl 99 -fa on -c 8192`), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI.
- Parametros de muestreo recomendados: temperatura 0.5, top_p 0.9, repeat_penalty 1.05.
- Latencia y throughput: los valores aportados por el autor son de 44 tok/s para el 4B y de 78 a 86 tok/s para el 2B en pruebas locales; no se especifica el hardware empleado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para estos pesos, por lo que la comparacion se limita a caracteristicas estructurales frente a los modelos base de los que derivan.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tsuzune-V0 qwen3.5-4b-v3.1 | 4B | 8192 (recomendado) | MIT | Reescritura de novela china, anti-cliche |
| Tsuzune-V0 minicpm5-2b-v3 | 2B | 8192 (recomendado) | MIT | Reescritura de novela china, anti-cliche |
| Qwen3.5-4B-Base | 4B | no disponible | no disponible | Modelo base generalista |
| MiniCPM5-2B-Base | 2B | no disponible | no disponible | Modelo base generalista |

No se conocen modelos publicos equivalentes especializados en reescritura anti-cliche de novela web china con los que comparar rendimiento de forma directa; los datos de la model card no permiten establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Repositorio en fase de investigacion (V0) con cero descargas y cero interacciones en el momento de la consulta; no hay validacion externa de los resultados.
- Unico idioma soportado: chino. No se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Las metricas de calidad (`val_dirty`, tasa de copia de cliches) son internas del autor y no han sido verificadas de forma independiente.
- Riesgo de alucinacion en la reescritura: al modificar hechos y detalles para eliminar cliches, el modelo puede alterar elementos de la trama; el bloque plan y el anclaje de estado mitigan pero no eliminan este riesgo.
- La variante V3.1 se describe como "puramente SFW", lo que implica una restriccion de contenido que puede limitar su uso en generos con violencia o contenido adulto.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre los derechos de los textos de entrenamiento, que no se detallan.
- El contexto de 8192 tokens es una recomendacion de ejecucion, no necesariamente el maximo nativo; para documentos largos sera necesario segmentar por capitulos.
- El formato de salida con etiquetas thought y plan requiere un filtrado en el frontend; sin el, el texto final incluira los bloques de razonamiento.
- Se desconoce el hardware exacto con el que se midieron las velocidades de 44 y 78-86 tok/s, por lo que no son extrapolables a cualquier equipo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GoForceX/Tsuzune-V0-Trials
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo base MiniCPM5-2B: https://huggingface.co/OpenBMB/MiniCPM5-2B-Base
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales asociados al proyecto.
