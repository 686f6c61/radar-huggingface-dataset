# junmo-k/glide-2b-ane

## Resumen

GLiDE-2B para ANERun es una conversión del modelo de decisión GLiDE-2B de Fastino, empaquetada por junmo-k para ejecutarse de forma nativa sobre la Apple Neural Engine (ANE) mediante el runtime ANERun. A diferencia de un modelo generativo al uso, GLiDE-2B recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve la decisión seleccionada junto con las probabilidades asociadas a cada opción. El paquete es una conversión independiente en FP16 del checkpoint original, publicada como safetensors con grafos compilados para el hardware de Apple.

El modelo subyacente se apoya en componentes de Qwen3.5-2B (licencia Apache 2.0), si bien el checkpoint publicado declara 508.559.360 parámetros en safetensors, muy por debajo de los 2B que sugiere el nombre comercial; esta discrepancia debe tenerse en cuenta al planificar el despliegue. La relevancia actual del paquete radica en que permite ejecutar localmente un modelo de decisión en Macs con Apple Silicon sin depender de la nube, con latencias de decenas o cientos de milisegundos y una fidelidad numérica verificada frente al original en FP32.

El interés técnico está en el proceso de conversión: el autor escala los operandos matriciales por potencias de dos para evitar que la ANE redondee a cero los productos por debajo del rango normal de FP16, y resuelve el bloque recurrente mediante complementos de Schur. El resultado se valida comparando 52 respuestas (44 cortas y 8 largas) contra el checkpoint original, con diferencias máximas de probabilidad del orden de 10⁻³.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente (base Qwen3.5-2B), convertido a grafos para Apple Neural Engine |
| Parámetros totales | 508.559.360 (según safetensors del repo) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (se han probado entradas de hasta 3.105 tokens) |
| Tipos de cuantización | FP16 (paquete fuente); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés y coreano en el conjunto de validación; cobertura completa no disponible |
| Licencia | fastino-community (otros términos), con componentes Qwen3.5-2B bajo Apache 2.0 |
| Formato de pesos | safetensors (grafos fuente compilados por ANERun) |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint fastino/GLiDE-2B, un modelo de decisión construido sobre componentes de Qwen3.5-2B. La arquitectura combina capas transformer con un bloque recurrente que, en la conversión a ANE, se resuelve mediante complementos de Schur para mantener la estabilidad numérica en FP16. El autor no documenta en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al checkpoint original de Fastino, no a esta conversión.

La innovación técnica destacable es el propio pipeline de conversión: los operandos matriciales se reescalan por potencias de dos para compensar el flush-to-zero de la ANE en productos subnormales de FP16, y el instalador de ANERun compila los grafos para el dispositivo, verifica la colocación en la Neural Engine y ejecuta peticiones de prueba comparando con el original en FP32 antes de activar el paquete. La validación reportada cubre 44 entradas cortas (22 en inglés, 22 en coreano, preguntas de elección y sí/no) y 8 entradas de 622 a 3.105 tokens; las 52 respuestas coinciden con el original y las diferencias son idénticas en M4 y M5 Ultra.

## Capacidades

- Toma de decisiones sobre un estado y un conjunto de preguntas con respuestas candidatas, devolviendo la opción seleccionada y su probabilidad.
- Preguntas de elección múltiple y de sí/no.
- Procesamiento de entradas largas: se han validado entradas de hasta 3.105 tokens.
- Multilingüe limitado: validación explícita en inglés y coreano.
- Ejecución local en Apple Silicon con colocación verificada en la Neural Engine.
- No se documentan capacidades de generación libre de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación y enrutamiento local en macOS: usar el modelo para decidir entre categorías candidatas (por ejemplo, intención de una consulta) sin salir del dispositivo, aprovechando la latencia de 155 ms en M4 para entradas cortas.
- Moderación o filtrado con preguntas de sí/no: evaluar si un texto cumple una política mediante preguntas binarias con probabilidad asociada, adecuado por su bajo coste y ejecución en ANE.
- Asistentes de escritorio con privacidad estricta: integrar el modelo en una app macOS que deba funcionar sin conexión, ya que todo el cómputo ocurre en la Neural Engine local.
- Validación de pipelines de decisión en CI: usar el paquete como referencia de fidelidad para comparar salidas frente al checkpoint FP32 original, dado que el instalador ya incorpora pruebas de concordancia.
- Procesamiento de documentos largos: aplicar el modelo a entradas de hasta 3.105 tokens (1,74 s en M4) para decidir sobre fragmentos extensos, como la clasificación de secciones de un informe.
- Prototipado de investigación en modelos de decisión: experimentar con un modelo de decisión local en Macs M4/M5 sin infraestructura GPU, con la advertencia de que la cobertura de chips verificada es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de la conversión y latencia:

| Métrica | Valor |
|---|---|
| Entradas cortas validadas (44) | diferencia máxima de probabilidad 0,0036; mediana 0,00040; p90 0,0017 |
| Entradas largas validadas (8) | diferencia máxima de probabilidad 0,0024; mediana 0,00067; p90 0,0024 |
| Latencia entradas cortas, M4 Mac mini (h16g) | 155 ms (mediana, servidor en caliente) |
| Latencia entradas cortas, M5 Ultra Mac Studio (h17d) | 109 ms (mediana) |
| Latencia entradas largas, M4 | 1,74 s |
| Latencia entradas largas, M5 Ultra | 1,24 s |
| Instalación con fuente en disco, M4 | 346 s |

## Requisitos de hardware

- Hardware objetivo verificado: M4 Mac mini (identificador h16g) y M5 Ultra Mac Studio (h17d), con macOS 27.0.1, Xcode 27 y Metal Toolchain.
- Desde ANERun 0.3.7 se instala en cualquier Mac con Apple Silicon y macOS 27, pero la activación automática solo ocurre tras superar las pruebas de concordancia; en chips no verificados (M4 Pro/Max, M5/Pro/Max, M1 a M3) el runtime muestra un enlace a un informe de chip preconfigurado.
- Descarga del instalador: aproximadamente 3,77 GB; se recomienda espacio adicional en disco para activos derivados y caché nativa.
- No se especifica VRAM ni memoria unificada mínima; el modelo se ejecuta sobre la Neural Engine, no sobre GPU discreta.
- Opciones de despliegue: ANERun (`anerun models install --model glide-2b` y `anerun serve --model glide-2b`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput no documentado más allá de las latencias por petición indicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo:

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| glide-2b-ane (este paquete) | 508.559.360 (safetensors) | no disponible | fastino-community | ANERun en Apple Silicon |
| fastino/GLiDE-2B (original) | no disponible | no disponible | fastino-community | Código del editor, FP32 en CPU |
| Qwen3.5-2B (componente base) | no disponible | no disponible | Apache 2.0 | Múltiple |

## Limitaciones y advertencias

- La discrepancia entre el nombre comercial (2B) y los parámetros reales del safetensors (508,5 M) debe verificarse antes de dimensionar el despliegue.
- La licencia fastino-community exige atribución en uso comercial y un acuerdo separado con Fastino para uso comercial en producción por encima del umbral de ingresos anuales especificado en la licencia.
- La validación de fidelidad se limita a 52 entradas (inglés y coreano); no hay evidencia de cobertura para otros idiomas ni para dominios especializados.
- La activación automática del paquete solo está verificada en M4 base y M5 Ultra; en el resto de chips Apple Silicon el rendimiento y la colocación en ANE no están garantizados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de decisión, el riesgo se manifiesta como selección de opciones incorrectas más que como texto inventado.
- Dependencia de macOS 27, Xcode 27 y la Metal Toolchain; no es portable a Linux ni a GPU NVIDIA.
- No se documentan cuantizaciones alternativas ni opciones de despliegue fuera de ANERun.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/junmo-k/glide-2b-ane)
- [Checkpoint original fastino/GLiDE-2B](https://huggingface.co/fastino/GLiDE-2B)
- [Revisión fijada del original usada en la comparación](https://huggingface.co/fastino/GLiDE-2B/tree/00f122c120cdeed82284106cb77d9bab5a50ad16)
- [Proyecto ANERun](https://github.com/junmo-kim/ANERun)
- [Licencia Qwen3.5-2B](licenses/Qwen3.5-2B-LICENSE)
