# ikimyaii/HGRN-340M-semi-structured-EHWS-30pct

## Resumen

HGRN-340M-semi-structured-EHWS-30pct es una variante podada del modelo base m-a-p/340M-20B-HGRN-pure-baseline, un transformer de tipo HGRN (Hierarchically Gated Recurrent Network) con 341.148.672 parametros. Lo publica el usuario ikimyaii en Hugging Face y aplica una poda semi-estructurada del 30% sobre todas las capas lineales internas de los bloques, manteniendo embeddings y lm_head densos. El objetivo es reducir el coste computacional de la inferencia preservando la calidad del modelo original.

El metodo combina una fase local tipo ALPS que poda cada capa minimizando el error de reconstruccion sobre las activaciones de calibracion, y una fase global basada en ADMM con perdida de entropia cruzada y destilacion de conocimiento. El resultado es un modelo con una esparsidad medida de 0,2999 y un numero identico de pesos no nulos por fila en las 168 capas podadas, lo que garantiza un equilibrio de trabajo perfecto por fila para kernels optimizados.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de compresion reproducible y de bajo coste (2,23 horas en una A100 40GB); por otro, advierte de que se trata de un artefacto de investigacion con cero descargas, sin licencia declarada y sin model card de uso general, por lo que no es apto para produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network), transformer con capas recurrentes jerarquicas |
| Parametros totales | 341.148.672 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 30% semi-estructurada (0,2999 medida), 168 capas podadas |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline |
| Tamano del repo | 1,4 GB |
| Dependencia de codigo | flash-linear-attention (import fla) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HGRN del baseline, una red recurrente con compuertas jerarquicas que sustituye parte de la atencion por recurrencia lineal, lo que reduce el coste de contexto largo. Sobre esa base se aplica una poda en dos fases. La fase 1 es local y de estilo ALPS: cada capa se poda directamente al 30% minimizando el error de reconstruccion de la salida de la capa frente a las activaciones reales, usando matrices de Hessiano calculadas con secuencias de calibracion de C4. La fase 2 es global y usa ADMM sobre la perdida de entropia cruzada mas destilacion de conocimiento, con un paso Z basado en Diag(H), 128 rondas de 32 pasos, learning rate 0,0006, lambda constante de 0,01, beta2 de Adam de 0,95 y semilla 0.

Los datos de calibracion y ajuste son las 32.768 secuencias de entrenamiento de C4 de 2.048 tokens que usa el codigo oficial de ELSA, tokenizadas con el tokenizer del modelo base (fla-hub_hgrn-1.3B-100B) y vistas una sola vez cada una. La esparsidad es semi-estructurada: cada fila de cada capa lineal podada conserva exactamente el mismo numero de pesos (el 70% superior), lo que permite kernels con carga equilibrada. El proceso completo, incluida la evaluacion, tardo 2,23 horas en una unica A100 de 40 GB. No se documenta el numero total de tokens de preentrenamiento del baseline ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el mismo dominio que el modelo base.
- Razonamiento de sentido comun y comprension lectora basica, segun los resultados zero-shot reportados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el modelo base no declara idiomas.
- No dispone de modo thinking, vision ni audio.
- La unica capacidad diferencial es la eficiencia: inferencia con kernels de esparsidad semi-estructurada y equilibrio por fila.

## Casos de uso

- Investigacion en compresion de modelos: servir como punto de comparacion reproducible frente al baseline denso para estudiar el impacto de la poda semi-estructurada en tareas de lenguaje.
- Evaluacion de kernels de esparsidad: al tener todas las filas con el mismo numero de no nulos, es un banco de pruebas ideal para validar kernels sparse de GPU y medir aceleracion real frente al modelo denso.
- Prototipado de bajo coste en entornos academicos: un modelo de 341M parametros que cabe en una GPU de consumo permite experimentar con tecnicas de pruning sin infraestructura dedicada.
- Destilacion y ajuste fino posterior: el checkpoint podado puede usarse como inicializacion para recuperar calidad mediante fine-tuning sobre dominios concretos.
- Estudio de degradacion por tarea: comparar las diferencias de accuracy entre tareas (por ejemplo, boolq mejora y arc_easy empeora) para analizar que capacidades son mas sensibles a la poda.
- Reproducibilidad de pipelines ADMM: el `results.json` y la configuracion documentada permiten replicar el experimento y extenderlo a otros ratios de esparsidad.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (WikiText-2 y C4, fp16, una sola ejecucion):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Dense (baseline) | 21,96 | 21,94 |
| Este modelo | 23,67 | 22,38 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Dense | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,2560 |
| arc_easy | 0,6153 | 0,5964 |
| boolq | 0,6028 | 0,6202 |
| hellaswag | 0,3423 | 0,3390 |
| openbookqa | 0,2380 | 0,2380 |
| rte | 0,5126 | 0,5162 |
| winogrande | 0,5059 | 0,5170 |
| Media | 0,4400 | 0,4404 |

La media zero-shot se mantiene practicamente identica (0,4404 frente a 0,4400), aunque la perplejidad sube entre 0,44 y 1,71 puntos segun el conjunto. Los resultados provienen de una unica ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,4 GB, por lo que en fp16 requiere aproximadamente 1,5-2 GB de VRAM contando overhead; en cuantizacion de 8 bits o 4 bits (si se generan pesos compatibles) bajaría a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100 40GB fue la usada para el proceso de poda, no necesaria para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained` con `flash-linear-attention` instalado; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la esparsidad semi-estructurada requeriria kernels especificos.
- Latencia y throughput estimados: no disponibles; la ventaja teorica de la esparsidad semi-estructurada solo se materializa con kernels sparse compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HGRN-340M-semi-structured-EHWS-30pct | 341M | no disponible | no disponible | Hugging Face, 0 descargas | Poda 30% semi-estructurada |
| m-a-p/340M-20B-HGRN-pure-baseline | 341M | no disponible | no disponible | Hugging Face | Baseline denso del que deriva |
| Modelos densos de ~340M (p. ej. variantes pequenas de la familia HGRN) | ~340M | variable | variable | Hugging Face | No se dispone de datos comparativos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por la comunidad.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor o consultar el modelo base antes de cualquier uso en produccion.
- Idiomas no declarados: no hay garantia de comportamiento multilingue ni de calidad fuera del ingles de C4 y WikiText-2.
- Perplejidad degradada: la poda sube la perplejidad en WikiText-2 (de 21,96 a 23,67) y en C4 (de 21,94 a 22,38), lo que indica perdida de fluidez y coherencia.
- Rendimiento desigual por tarea: arc_easy cae de 0,6153 a 0,5964 y arc_challenge de 0,2628 a 0,2560, mientras que boolq y winogrande mejoran ligeramente; la media oculta esta varianza.
- Evaluacion de una sola ejecucion: sin intervalos de confianza ni repeticiones, los resultados pueden no ser estables.
- Dependencia de `flash-linear-attention`: sin esa libreria el modelo no carga correctamente.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo pequeno y podado, la tasa de alucinacion puede ser alta en tareas abiertas.
- La ventaja de eficiencia solo se aprovecha con kernels sparse; en frameworks estandar los pesos podados pueden ejecutarse como densos y perder el beneficio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-semi-structured-EHWS-30pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Libreria flash-linear-attention (requerida): no disponible enlace directo en la informacion proporcionada
- Codigo oficial de ELSA (referenciado para datos y protocolo de evaluacion): no disponible enlace directo en la informacion proporcionada
- `results.json` del run: incluido en el repositorio del modelo
