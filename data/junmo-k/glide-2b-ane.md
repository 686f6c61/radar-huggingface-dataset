# junmo-k/glide-2b-ane

## Resumen

GLiDE-2B para ANERun es una conversión independiente del modelo de decisión GLiDE-2B de Fastino, empaquetada en formato CoreAI para ejecutarse localmente sobre la Apple Neural Engine mediante la herramienta ANERun. El modelo no es un generador de texto al uso: recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve la decisión seleccionada junto con las probabilidades asociadas a cada opción. Esta conversión la mantiene el usuario junmo-k y se distribuye como paquete FP16 de código fuente que ANERun compila para el dispositivo destino.

El interés de esta ficha radica en que ilustra un patrón poco habitual: llevar un modelo de decisión de 2B a la NPU de Apple Silicon con fidelidad numérica verificada frente al checkpoint original en FP32. El paquete declara 508.559.360 parámetros reales en safetensors (el nombre comercial "2B" no coincide con el recuento efectivo) y un tamaño de repositorio de 6,5 GB. La arquitectura base es Qwen3.5-2B, según las etiquetas del repositorio y la licencia heredada.

La relevancia actual es doble: por un lado, demuestra que es viable ejecutar modelos de decisión en la Neural Engine con latencias de decenas o cientos de milisegundos; por otro, expone las restricciones del ecosistema, ya que solo se soportan dos arquitecturas concretas (M4 base y M5 Ultra) y el proceso de instalación requiere compilar grafos en el dispositivo. La licencia Fastino Community impone atribución en uso comercial y un acuerdo aparte para organizaciones por encima de un umbral de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-2B (modelo de decisión); empaquetado CoreAI para Apple Neural Engine |
| Parametros totales | 508.559.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el conjunto de prueba incluye entradas de hasta 3.105 tokens) |
| Tipos de cuantizacion | FP16 (paquete de origen); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible oficialmente; el conjunto de evaluación incluye inglés y coreano |
| Licencia | fastino-community (otros términos); componentes Qwen3.5-2B bajo Apache 2.0 |
| Formato de pesos | safetensors (formato CoreAI, con grafos fuente compilados por ANERun) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo original: no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se detalla es la arquitectura de la conversión: el paquete parte de un checkpoint FP16 y se ejecuta sobre la Neural Engine con operaciones adaptadas a las limitaciones del hardware. En concreto, la conversión escala los operandos matriciales por potencias de dos porque la Neural Engine trunca a cero los productos por debajo del rango normal de FP16, y resuelve el bloque recurrente mediante complementos de Schur. Estas decisiones técnicas buscan preservar la fidelidad numérica del original.

La innovación destacable no está en el modelo sino en el pipeline de despliegue: ANERun compila los grafos fuente para el dispositivo, verifica la colocación de operaciones en la ANE y prepara los activos derivados. La instalación descarga aproximadamente 3,5 GB y, con la fuente ya en disco, tardó 346 segundos en un M4. El modelo se distribuye como paquete de código fuente, no como pesos listos para inferencia genérica, lo que condiciona por completo su portabilidad.

## Capacidades

- Toma de decisiones sobre preguntas de opción múltiple y de sí/no: recibe un estado y preguntas con respuestas candidatas y devuelve la opción elegida.
- Salida de probabilidades por candidato, lo que permite umbrales de confianza y análisis de incertidumbre.
- Procesamiento de entradas largas: el conjunto de evaluación incluye entradas de 622 a 3.105 tokens.
- Soporte multilingüe limitado a lo observado en pruebas (inglés y coreano); no hay lista oficial de idiomas.
- Ejecución local en dispositivo sin llamadas a servicios externos.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación y enrutamiento de consultas: dado un estado del sistema y un conjunto de intenciones candidatas, el modelo devuelve la intención más probable con su probabilidad, útil para triaje previo a un LLM generativo.
- Respuestas sí/no con confianza calibrada: en flujos de validación (por ejemplo, verificar si una entrada cumple una política) se puede fijar un umbral de probabilidad y derivar los casos dudosos a revisión humana.
- Decisión local en aplicaciones de escritorio para macOS: al ejecutarse en la Neural Engine, permite incorporar un clasificador de decisión en apps nativas sin depender de red ni de GPU discreta.
- Evaluación de alternativas en asistentes de configuración: seleccionar entre opciones de configuración candidatas a partir del estado del usuario y devolver la probabilidad de cada una.
- Filtrado previo en pipelines de datos: descartar o etiquetar registros con preguntas de opción múltiple antes de pasarlos a modelos mayores, reduciendo coste computacional.
- Investigación sobre despliegue en NPU: servir como referencia reproducible para medir fidelidad numérica y latencia de un modelo de decisión convertido a CoreAI frente al checkpoint FP32 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a las evaluaciones del checkpoint original de Fastino.

Sí se documenta una comparación de fidelidad de la conversión frente al original en FP32 ejecutado en CPU, sobre 44 entradas cortas (22 en inglés, 22 en coreano; preguntas de opción múltiple y sí/no) y 8 entradas largas de 622 a 3.105 tokens. Las 52 respuestas coincidieron con el original en ambos equipos.

| Entradas | Mediana (diferencia absoluta máx. de probabilidad) | Percentil 90 | Máxima |
|---|---:|---:|---:|
| 44 cortas | 0,00040 | 0,0017 | 0,0036 |
| 8 largas | 0,00067 | 0,0024 | 0,0024 |

Latencia de un servidor en caliente:

| Entradas | M4 Mac mini (h16g) | M5 Ultra Mac Studio (h17d) |
|---|---:|---:|
| Cortas (mediana) | 155 ms | 109 ms |
| Largas | 1,74 s | 1,24 s |

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con Neural Engine de las arquitecturas `h16g` (M4 base) o `h17d` (M5 Ultra). No se soportan M4 Pro, M4 Max, M5, M5 Pro, M5 Max ni M1 a M3.
- Sistema: macOS 27.0.1 con Xcode 27 y Metal Toolchain, según las pruebas del autor.
- Espacio en disco: descarga de aproximadamente 3,5 GB más espacio adicional para activos derivados y caché nativa; el repositorio ocupa 6,5 GB.
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en la Neural Engine con memoria unificada del SoC. No se especifica el consumo de memoria.
- Despliegue: exclusivamente mediante ANERun 0.3.6 o superior (`anerun models install --model glide-2b` y `anerun serve --model glide-2b`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 155 ms de mediana para entradas cortas en M4 y 109 ms en M5 Ultra; 1,74 s y 1,24 s respectivamente para entradas largas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| junmo-k/glide-2b-ane | 508.559.360 | no disponible | Apple Neural Engine (M4 base, M5 Ultra) | fastino-community | Disponible en Hugging Face |
| fastino/GLiDE-2B (original) | no disponible (denominado 2B) | no disponible | CPU/GPU genérica vía código del publicador | fastino-community | Disponible en Hugging Face |
| Modelos de decisión tipo clasificador basados en Qwen3.5-2B | ~2B (nominal) | no disponible | GPU genérica | Apache 2.0 (componente base) | Depende del proveedor |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada: no se han encontrado otros paquetes de decisión convertidos a CoreAI/ANE con datos públicos de rendimiento.

## Limitaciones y advertencias

- Compatibilidad de hardware extremadamente restringida: solo M4 base y M5 Ultra; el resto de chips Apple Silicon quedan fuera, incluidos M4 Pro y M4 Max.
- No es un modelo generativo: no produce texto libre, sino decisiones y probabilidades sobre candidatos predefinidos. No debe evaluarse como un LLM conversacional.
- Idiomas no declarados oficialmente; la evidencia empírica se limita a inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de decisión errónea con probabilidades sobreconfiadas; conviene calibrar umbrales con datos propios.
- Sesgos: no se documenta ninguna evaluación de sesgos del modelo original ni de la conversión.
- Licencia Fastino Community: exige atribución en uso comercial y un acuerdo separado con Fastino para uso comercial en producción por entidades por encima del umbral de facturación anual indicado en la licencia. Los componentes Qwen3.5-2B conservan Apache 2.0.
- Dependencia de la cadena de herramientas: requiere ANERun 0.3.6 o superior, Xcode 27 y Metal Toolchain; los grafos se compilan en el dispositivo, lo que complica la reproducibilidad entre versiones.
- La fidelidad numérica medida (diferencias de hasta 0,0036 en probabilidad) es pequeña pero no nula; en decisiones cercanas al umbral puede cambiar el resultado.
- El autor de la conversión es un tercero (junmo-k), no Fastino; la responsabilidad sobre el paquete recae en el conversor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/junmo-k/glide-2b-ane
- Modelo base original: https://huggingface.co/fastino/GLiDE-2B
- Checkpoint original fijado: https://huggingface.co/fastino/GLiDE-2B/tree/00f122c120cdeed82284106cb77d9bab5a50ad16
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia Qwen3.5-2B: licenses/Qwen3.5-2B-LICENSE (dentro del repositorio)
- Aviso de conversión: NOTICE (dentro del repositorio)
- Licencia completa: LICENSE (dentro del repositorio)
