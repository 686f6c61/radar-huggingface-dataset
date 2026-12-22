# MundoMotor/motor-export-ia-taller

## Resumen
El modelo `MundoMotor/motor-export-ia-taller` es un ajuste fino (LoRA fusionado y cuantizado a Q4_K_M) de Qwen2.5-0.5B-Instruct, desarrollado por MundoMotor, orientado a una tarea muy concreta: convertir dictados de recepción de un taller mecánico en un objeto JSON estructurado con los campos `marca`, `modelo`, `cliente`, `km`, `averias`, `trabajos` y `recambios`.

Su relevancia radica en su carácter especializado y ligero: con 0,5B parámetros de base y un formato GGUF pensado para llama.cpp, está diseñado para ejecutarse en el propio teléfono, sin conexión, dentro de la aplicación Motor Export. La versión 2 del modelo reentrena el ajuste incorporando frases habituales de revisiones («revisión de los 60.000», etc.), manteniendo la versión 1 en el repositorio.

El autor indica que el entrenamiento se realizó únicamente con ejemplos inventados y que el modelo no contiene datos de clientes. La aplicación verifica cada dato extraído contra el dictado original antes de proponerlo al usuario, una salvaguarda importante dado el tamaño reducido del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | No disponible (el recuento no está verificado; no se debe inferir el tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre esa base se aplicó un ajuste fino con LoRA, posteriormente fusionado en los pesos y cuantizado a Q4_K_M para su distribución en formato GGUF compatible con llama.cpp.

Según la model card, el conjunto de entrenamiento está compuesto exclusivamente por ejemplos inventados de dictados de recepción de taller, sin datos reales de clientes. La versión 2 incorpora además frases típicas de revisiones periódicas («revisión de los 60.000», etc.). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste y cuantización.

## Capacidades
- Generación de texto conversacional en español, heredada de Qwen2.5-0.5B-Instruct.
- Extracción estructurada de información: convierte dictados de recepción de taller en JSON con los campos `marca`, `modelo`, `cliente`, `km`, `averias`, `trabajos` y `recambios`.
- Reconocimiento de frases habituales de recepción y de revisiones periódicas (versión 2).
- Ejecución local sin conexión en dispositivos móviles mediante llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Recepción de vehículos en taller: el operario dicta marca, modelo, kilómetros y averías, y el modelo devuelve un JSON listo para volcar en la orden de reparación, gracias a su ajuste específico sobre el vocabulario del sector.
- Aplicación móvil offline: al estar cuantizado a Q4_K_M y basado en un modelo de 0,5B, puede ejecutarse en el propio teléfono sin conexión dentro de Motor Export, evitando enviar datos del cliente a la nube.
- Registro de revisiones periódicas: la versión 2 reconoce expresiones como «revisión de los 60.000» y las mapea a trabajos y recambios asociados.
- Digitalización de partes manuscritos o dictados de voz: el modelo actúa como capa de extracción estructurada entre la transcripción de voz y el sistema de gestión del taller.
- Prototipado de asistentes de dominio muy acotado: sirve como ejemplo de ajuste fino de un modelo pequeño para una tarea de extracción JSON con esquema fijo.
- Integración en pipelines de gestión de taller: el JSON generado puede alimentar bases de datos o sistemas de facturación, con la verificación adicional que aplica la propia app antes de proponer los datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB en disco en formato GGUF Q4_K_M.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en teléfono mediante llama.cpp, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del repositorio y el formato GGUF, aunque no se publican requisitos oficiales.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y endpoints compatibles; no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MundoMotor/motor-export-ia-taller | No disponible (base 0,5B) | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |
| Otros ajustes de extracción JSON sobre modelos pequeños | No disponible | No disponible | No disponible | Variable | No disponible |

La comparación directa con Qwen2.5-0.5B-Instruct es la más pertinente: el modelo de MundoMotor es un ajuste especializado del mismo, con la diferencia de que está cuantizado a Q4_K_M en GGUF y orientado a una tarea concreta de extracción JSON en español. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al entrenarse solo con ejemplos inventados, el modelo puede no cubrir la variabilidad real de dictados de taller.
- Riesgo de alucinación: elevado por el tamaño reducido del modelo base (0,5B); por ello la aplicación verifica cada dato contra el dictado original antes de proponerlo.
- Limitaciones de contexto o idioma: solo se declara soporte de español; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribución a Alibaba Cloud por el modelo base.
- Caveats para producción: el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él; no se documentan benchmarks ni requisitos oficiales de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/MundoMotor/motor-export-ia-taller
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
