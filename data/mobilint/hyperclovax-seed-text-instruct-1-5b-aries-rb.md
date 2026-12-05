# mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb es una compilacion del modelo HyperCLOVAX-SEED-Text-Instruct-1.5B de Naver, publicada por Mobilint y optimizada para su hardware NPU (unidad de procesamiento neuronal) propietario. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado y cuantizado del modelo base de Naver, empaquetado para ejecutarse dentro del stack de aceleracion de Mobilint. La model card es extremadamente escueta y no documenta el proceso de cuantizacion, los datos de entrenamiento ni las capacidades especificas.

El modelo base pertenece a la familia HyperCLOVAX-SEED de Naver, orientada a generacion de texto conversacional e instrucciones. El repositorio derivado declara la etiqueta `mobilint-llama` y un `custom_code` que sugiere una implementacion adaptada de la arquitectura Llama, aunque la informacion disponible no confirma la arquitectura exacta ni el numero de parametros del modelo original. Los safetensors del repositorio suman 226.492.416 parametros, un valor muy inferior a los 1.500 millones que sugiere el nombre "1.5B", lo que apunta a una cuantizacion agresiva o a un empaquetado parcial de los pesos.

La relevancia de este artefacto es acotada: interesa a quienes despliegan sobre aceleradores de Mobilint y necesitan un modelo conversacional pequeno y ya compilado para ese entorno. Para el resto de desarrolladores, el modelo base de Naver es la referencia adecuada, ya que este repositorio esta pensado para usarse exclusivamente dentro del ecosistema de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `mobilint-llama`; presumiblemente transformer tipo Llama, sin confirmar) |
| Parametros totales | 226.492.416 (segun safetensors del repo derivado); el modelo base se denomina "1.5B" |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se describe como "compiled and optimized" para NPU de Mobilint) |
| Idiomas soportados | no disponible |
| Licencia | hyperclovax-seed (licencia propia de Naver, enlazada en el modelo base) |
| Formato de pesos | safetensors, con `custom_code` (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base HyperCLOVAX-SEED-Text-Instruct-1.5B ni del artefacto derivado. El tag `mobilint-llama` y la dependencia de `transformers` con `custom_code` sugieren una implementacion basada en la familia Llama, pero no se confirma el tipo de atencion, la normalizacion ni el esquema de posiciones. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Respecto al proceso de derivacion, la model card solo indica que el modelo ha sido "compilado y optimizado" para el hardware NPU de Mobilint y empaquetado para su stack de aceleracion. No se especifica el esquema de cuantizacion (por ejemplo, INT8, INT4 o FP16), ni si se aplicaron tecnicas como destilacion, pruning o decodificacion especulativa. La discrepancia entre el nombre "1.5B" y los 226 millones de parametros en safetensors sugiere que los pesos publicados no representan el modelo completo en precision original, pero no hay documentacion que lo aclare.

## Capacidades

- Generacion de texto conversacional: el modelo base esta etiquetado como `text-generation` y `conversational`, orientado a instrucciones.
- Respuesta a instrucciones: el sufijo "Instruct" del modelo base indica ajuste para seguir comandos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion en NPU de Mobilint: unica capacidad documentada del artefacto derivado.

## Casos de uso

- Despliegue en aceleradores Mobilint: el caso principal y documentado; el modelo esta compilado para el stack NPU de Mobilint y se usaria dentro de ese entorno para inferencia de texto.
- Asistentes conversacionales embebidos: al ser un modelo pequeno y compilado para hardware dedicado, encaja en dispositivos con NPU de Mobilint que necesiten un asistente de texto local.
- Clasificacion y resumen de texto en el borde: un modelo de este tamano puede ejecutar tareas de resumen o extraccion sobre hardware de baja potencia, aunque no hay datos de rendimiento que lo confirmen.
- Prototipado de pipelines de texto con transformers: el repo es cargable con la libreria transformers y `custom_code`, lo que permite integrarlo en scripts de evaluacion existentes.
- Filtrado y moderacion de contenido: modelos pequenos de instrucciones se usan a menudo para clasificar texto; la idoneidad concreta de este artefacto no esta documentada.
- Evaluacion comparativa de cuantizacion: util para medir la perdida de calidad del modelo base frente a la version compilada, si se dispone de ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 11,9 GB, pero ese tamano incluye el empaquetado para NPU y no equivale a la memoria de inferencia.
- GPU recomendadas: no disponibles; el artefacto esta destinado a NPU de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; el modelo esta empaquetado para el stack de Mobilint y podria no ejecutarse fuera de el.
- Opciones de despliegue: stack de aceleracion de Mobilint; la carga via `transformers` con `custom_code` es la unica ruta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb (este) | 226.492.416 en safetensors (base "1.5B") | no disponible | hyperclovax-seed | Hugging Face, orientado a NPU Mobilint |
| naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B | no disponible | no disponible | hyperclovax-seed | Hugging Face, modelo base original |
| Otros modelos pequenos de instrucciones (p. ej. Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct) | ~1.500 M / ~1.200 M | 32k / 128k (segun version) | Apache 2.0 / Llama Community | Hugging Face, amplia compatibilidad con GPU y CPU |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificados del modelo base; los valores de la tercera fila son orientativos de la categoria y no provienen de la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base.
- El artefacto esta disenado para el hardware NPU de Mobilint; su uso fuera de ese entorno no esta garantizado y podria fallar al cargar.
- La discrepancia entre el nombre "1.5B" y los 226 millones de parametros en safetensors no esta explicada; conviene verificar el modelo antes de usarlo en produccion.
- La licencia hyperclovax-seed es una licencia propia de Naver con posibles restricciones de uso comercial; debe revisarse antes de desplegar en produccion.
- No hay informacion sobre el esquema de cuantizacion aplicado, por lo que no se puede estimar la perdida de calidad respecto al modelo base.
- El repositorio no tiene likes ni documentacion adicional, lo que reduce la trazabilidad y el soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rb
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B
- Licencia del modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
