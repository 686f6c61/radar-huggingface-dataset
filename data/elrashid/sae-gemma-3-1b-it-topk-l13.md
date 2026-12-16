# elrashid/sae-gemma-3-1b-it-topk-l13

## Resumen

`elrashid/sae-gemma-3-1b-it-topk-l13` es un autoencoder disperso (sparse autoencoder, SAE) de tipo TopK entrenado sobre la capa 13 del modelo `google/gemma-3-1b-it`. Lo publica el usuario `elrashid` en Hugging Face y su propósito no es generar texto, sino descomponer las activaciones internas del modelo base en características interpretables para investigación en interpretabilidad mecanicista y seguridad de IA.

El artefacto se distribuye como pesos PyTorch (repo de 0,2 GB) bajo una licencia de acceso restringido (`research-use-access-agreement`) y con acceso *gated*: es necesario aceptar las condiciones en Hugging Face para descargarlo. Su relevancia radica en que permite auditar representaciones internas de un modelo pequeño y abierto como Gemma 3 1B IT, algo útil para estudiar sesgos, circuitos y comportamientos antes de desplegar modelos mayores de la misma familia.

No se dispone en la información proporcionada de detalles sobre el número de características del diccionario, la tasa de dispersión (k), el número de tokens de entrenamiento ni métricas de reconstrucción o interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de la capa 13 de `google/gemma-3-1b-it` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base auditado) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; el tag `quantization` figura en los metadatos sin detalle) |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 3 1B IT) |
| Licencia | research-use-access-agreement (acceso restringido, *gated*) |
| Formato de pesos | PyTorch (librería `pytorch`) |

## Arquitectura y entrenamiento

El artefacto es un SAE TopK, una variante de autoencoder disperso en la que se retienen explícitamente las k activaciones más grandes por token, lo que produce representaciones dispersas de forma controlada y sin necesidad de una penalización L1. Se entrena sobre las activaciones de la capa 13 del transformer `google/gemma-3-1b-it`, es decir, sobre un modelo decoder-only de la familia Gemma 3 en su variante de 1.000 millones de parámetros ajustada para instrucciones.

El dataset declarado en los metadatos es `monology/pile-uncopyrighted`, habitual en entrenamiento de SAEs por su diversidad de dominios. No se especifican en la información disponible el número de tokens de entrenamiento, el tamaño del diccionario de características, el valor de k, la función de pérdida exacta ni si se aplicó algún tipo de normalización o reescalado de activaciones. Tampoco se documentan métricas de reconstrucción (MSE, varianza explicada) ni evaluaciones de interpretabilidad.

## Capacidades

- Extracción de características interpretables a partir de las activaciones de la capa 13 de Gemma 3 1B IT.
- Análisis de activaciones por token para estudiar qué representaciones internas se activan ante entradas concretas.
- Soporte para experimentos de interpretabilidad mecanicista: detección de circuitos, features asociadas a conceptos y análisis de sesgos.
- Uso como componente en pipelines de auditoría de seguridad de IA (monitorización de activaciones, *steering* o intervención sobre features, según el uso que se haga del SAE).
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales propias.
- Capacidades multilingües: no documentadas; dependen del modelo base sobre el que se entrenó el SAE.

## Casos de uso

- Auditoría de sesgos en Gemma 3 1B IT: analizar qué características de la capa 13 se activan preferentemente ante prompts sobre grupos demográficos concretos, para identificar representaciones potencialmente problemáticas antes de desplegar el modelo en producción.
- Investigación académica en interpretabilidad mecanicista: usar el SAE como banco de pruebas para estudiar cómo se organizan conceptos en un transformer pequeño, comparando hallazgos con SAEs entrenados en otras capas o modelos.
- Monitorización de activaciones en pipelines de seguridad: integrar el SAE como sonda que detecte activaciones anómalas asociadas a contenido dañino o a intentos de *jailbreak* en un sistema basado en Gemma 3 1B IT.
- Desarrollo de técnicas de *steering* o edición de features: identificar direcciones en el espacio de características que controlen comportamientos concretos (tono, estilo, rechazo) y validar intervenciones sobre el modelo base.
- Enseñanza y formación: utilizar el SAE como ejemplo práctico de cómo se descompone un transformer en features interpretables, con un modelo base lo bastante pequeño para ejecutarse en hardware de consumo.
- Comparación entre capas y modelos: servir de referencia para estudios que comparen la estructura de features entre capas (por ejemplo, capa 13 frente a capas intermedias) o entre variantes de Gemma 3.
- Validación de metodologías TopK frente a otras variantes de SAE (ReLU, JumpReLU) sobre el mismo modelo base y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de reconstrucción (MSE, L0, varianza explicada), ni evaluaciones de interpretabilidad automatizada (autointerpretabilidad, detección de features), ni comparaciones con otros SAEs sobre Gemma 3 1B IT.

## Requisitos de hardware

- VRAM estimada para inferencia del SAE: no disponible con precisión; el repositorio ocupa 0,2 GB, por lo que los pesos del SAE caben holgadamente en cualquier GPU consumer. El coste real depende del modelo base Gemma 3 1B IT, que en fp16 requiere aproximadamente 2-3 GB de VRAM y en cuantización de 4 bits alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) es suficiente para ejecutar el modelo base junto con el SAE. Para experimentos por lotes a gran escala se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido del modelo base y del SAE.
- Opciones de despliegue: el SAE se carga con PyTorch; el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI, aunque la extracción de activaciones de la capa 13 requiere acceso a los estados ocultos intermedios, lo que en la práctica implica usar PyTorch/Transformers o un *hook* en el modelo. No se documentan integraciones específicas con SAE Lens u otras librerías.
- Latencia y throughput: no disponibles. Dependen del modelo base y del hardware; el SAE añade un coste de cómputo pequeño (una capa lineal dispersa) respecto al *forward pass* del transformer.

## Comparativa con modelos similares

No se dispone de información sobre otros SAEs comparables en la documentación proporcionada. Como referencia cualitativa, la categoría incluye SAEs públicos entrenados sobre modelos de tamaño similar (por ejemplo, SAEs sobre GPT-2 small o sobre variantes de Gemma 2), pero no se aportan datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elrashid/sae-gemma-3-1b-it-topk-l13` | no disponible | no disponible | no disponible | research-use-access-agreement | Hugging Face, acceso restringido |
| SAEs públicos sobre GPT-2 small | no disponible | no disponible | no disponible | variable | Hugging Face |
| SAEs públicos sobre Gemma 2 | no disponible | no disponible | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Licencia `research-use-access-agreement`: el uso comercial no está permitido sin aceptar y cumplir las condiciones específicas; el acceso está restringido (*gated*) en Hugging Face.
- Es un SAE, no un modelo de lenguaje: no debe evaluarse con benchmarks de generación ni usarse como sustituto del modelo base.
- La información pública es muy escasa: no se documentan hiperparámetros (k, tamaño de diccionario, capa exacta dentro del bloque, normalización), lo que dificulta reproducir el entrenamiento o interpretar los resultados.
- Al estar entrenado sobre una única capa (capa 13), las features capturan solo representaciones de esa profundidad; no se puede asumir que reflejen el comportamiento completo del modelo.
- El dataset de entrenamiento (`monology/pile-uncopyrighted`) condiciona los sesgos de las features aprendidas; no se documenta ningún análisis de sesgo del SAE.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de interpretaciones erróneas de las features si no se validan con experimentos controlados.
- No se han publicado métricas de calidad del SAE (reconstrucción, dispersión efectiva, interpretabilidad), por lo que no hay evidencia pública de que las features sean fiables para auditorías en producción.
- El modelo base Gemma 3 1B IT está sujeto a los términos de uso de Google, que se aplican de forma adicional al uso del SAE.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-gemma-3-1b-it-topk-l13
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
- DOI: 10.57967/hf/9443
