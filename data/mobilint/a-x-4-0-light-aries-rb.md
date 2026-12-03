# mobilint/A.X-4.0-Light-aries-rb

## Resumen

A.X-4.0-Light-aries-rb es una compilación del modelo A.X-4.0-Light de SK Telecom, publicada por Mobilint y optimizada para ejecutarse sobre la pila de aceleración NPU de este fabricante. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base (relación declarada: quantized) empaquetada para su despliegue dentro del entorno de hardware de Mobilint, con pesos en safetensors y código personalizado (`mobilint-qwen2`) cargado vía `trust_remote_code`.

El modelo es de propósito general para generación de texto conversacional, con soporte declarado de inglés y coreano, y una licencia Apache 2.0 heredada del modelo base. Su relevancia es acotada: resulta útil para quienes ya operan infraestructura NPU de Mobilint y necesitan una variante lista para producción del A.X-4.0-Light, pero no es una opción práctica para inferencia estándar en GPU sin ese stack propietario.

Con 367.001.600 parámetros según los safetensors publicados, se sitúa en la categoría de modelos pequeños, adecuado para despliegues con requisitos moderados de cómputo y memoria. El repositorio ocupa 5,0 GB, coherente con pesos cuantizados más los artefactos de compilación del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen2 (tag `mobilint-qwen2`); transformer decoder-only, compilada para NPU de Mobilint |
| Parametros totales | 367.001.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos cuantizados (relación `quantized` respecto al base); esquema exacto no disponible |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código personalizado (`custom_code`, `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen2, según el identificador de arquitectura `mobilint-qwen2` que figura en los metadatos del repositorio. Se trata, por tanto, de un transformer decoder-only con atención causal estándar. El modelo no ha sido entrenado por Mobilint: es una compilación y cuantización del A.X-4.0-Light de SK Telecom, empaquetada para la pila de aceleración NPU del fabricante. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La innovación técnica relevante no está en el entrenamiento sino en el despliegue: el modelo se distribuye compilado y optimizado para hardware NPU de Mobilint, lo que implica que la carga del modelo requiere el código personalizado incluido en el repositorio y, presumiblemente, el runtime de Mobilint. No se han publicado detalles sobre el esquema de cuantización aplicado (bits, granularidad, calibración) más allá de la etiqueta `quantized`.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base A.X-4.0-Light.
- Soporte de inglés y coreano como idiomas declarados.
- Carga mediante `transformers` con `trust_remote_code=True` y el código personalizado `mobilint-qwen2`.
- Ejecución optimizada sobre hardware NPU de Mobilint.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue en appliances con NPU de Mobilint: el caso de uso principal y prácticamente exclusivo, ya que el modelo está compilado para esa pila de aceleración y se integra en entornos de borde o servidores con ese hardware.
- Asistentes conversacionales en coreano e inglés: el modelo cubre ambos idiomas y puede gestionar diálogos multi-turno en aplicaciones de atención al usuario dentro de infraestructura Mobilint.
- Procesamiento de texto en el borde (edge): con 367 millones de parámetros, encaja en dispositivos con recursos limitados donde una NPU dedicada ofrece mejor eficiencia energética que una GPU.
- Generación de resúmenes y respuestas extractivas: tareas de NLP estándar que no requieren contexto extremadamente largo ni capacidades multimodales.
- Clasificación y etiquetado de texto por lotes: su tamaño reducido permite alto throughput en inferencia por lotes sobre NPU.
- Prototipado de pipelines de generación de texto en entornos de evaluación de hardware: útil para comparar el rendimiento del stack Mobilint frente a alternativas en GPU antes de comprometerse con un despliegue mayor.
- Filtrado y moderación de contenido en coreano: tareas de clasificación conversacional donde el soporte nativo del idioma es determinante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que los pesos están cuantizados con un esquema no documentado. Como referencia, un modelo de 367 millones de parámetros en FP16 ocuparía aproximadamente 0,73 GB, y en cuantización de 8 bits alrededor de 0,37 GB; el repositorio de 5,0 GB incluye artefactos adicionales de compilación.
- GPU recomendadas: no aplica en su forma actual; el modelo está empaquetado para NPU de Mobilint, no para ejecución estándar en GPU.
- Compatibilidad con GPU de consumo: no confirmada. La carga requeriría el código personalizado y, previsiblemente, el runtime de Mobilint; no se garantiza funcionamiento en RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: pila de aceleración de Mobilint. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A.X-4.0-Light-aries-rb (Mobilint) | 367 M | No disponible | en, ko | Apache 2.0 | Hugging Face, requiere NPU Mobilint |
| skt/A.X-4.0-Light (base) | No disponible en esta ficha | No disponible | en, ko | Apache 2.0 | Hugging Face, ejecución estándar |
| Qwen2 de tamaño equivalente | ~0,5 B (variantes de la familia) | No disponible en esta ficha | Multilingüe | Apache 2.0 en variantes abiertas | Hugging Face, amplio ecosistema |

La comparación directa con alternativas de la misma categoría es limitada porque el valor diferencial de esta compilación es el soporte de hardware, no el rendimiento del modelo en sí. Para inferencia en GPU, el modelo base `skt/A.X-4.0-Light` es la referencia natural.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo está compilado para la NPU de Mobilint y no se garantiza su funcionamiento fuera de ese entorno, lo que limita gravemente su portabilidad.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Sesgos: no documentados por el autor; al ser una derivación del modelo base, hereda los sesgos de este, que tampoco se detallan.
- Alucinación: riesgo presente como en cualquier modelo generativo de este tamaño; no se han publicado evaluaciones de fidelidad.
- Idiomas: solo inglés y coreano declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero se remite a la licencia del modelo base (`skt/A.X-4.0-Light`); conviene verificar los términos exactos de esa licencia antes de un despliegue comercial.
- Madurez: el repositorio tiene pocas descargas (371) y ningún "like", lo que sugiere una adopción muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-aries-rb
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Licencia del modelo base: https://huggingface.co/skt/A.X-4.0-Light/blob/main/LICENSE
- Sitio web de Mobilint: https://mobilint.com
