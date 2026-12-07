# mobilint/kanana-1.5-2.1b-instruct-2505-regulus-rb-usb

## Resumen

Este repositorio contiene una versión compilada y optimizada de `kakaocorp/kanana-1.5-2.1b-instruct-2505` para su despliegue sobre la pila de aceleración NPU de Mobilint. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de Kakao Corp. han sido procesados para ejecutarse de forma eficiente en el hardware de Mobilint, con el identificador "regulus-rb-usb" que hace referencia a la plataforma de destino. La licencia se mantiene en Apache 2.0, heredada del modelo base.

El modelo subyacente, Kanana 1.5 2.1B Instruct, es un transformer decoder-only de aproximadamente 2.100 millones de parámetros, orientado a generación de texto conversacional y ajustado por instrucciones. Soporta coreano e inglés, lo que lo sitúa como una opción relevante para aplicaciones bilingües coreano-inglés en entornos de borde o con aceleradores dedicados.

La relevancia de esta ficha radica en que documenta un caso de empaquetado para hardware específico: quien quiera usar el modelo en GPU convencionales debería acudir al repositorio original de Kakao Corp., mientras que este artefacto está pensado para el stack NPU de Mobilint. El número de descargas (62) y la ausencia de likes reflejan un uso nicho, ligado al ecosistema del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kanana 1.5 2.1B Instruct), empaquetado para NPU Mobilint |
| Parametros totales | 2.298.401.128 (dato real de safetensors); el nombre comercial indica 2.1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye como artefacto compilado para NPU; no se detallan formatos alternativos) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código propio (`custom_code`, arquitectura `mobilint-llama`) |
| Tamano del repositorio | 4.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | kakaocorp/kanana-1.5-2.1b-instruct-2505 |
| Relacion con el base | quantized (cuantizado) |
| Fecha de creacion | 2026-09-10 |
| Ultima actualizacion | 2026-10-10 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Kanana 1.5 de Kakao Corp., ajustado por instrucciones. La model card del repositorio de Mobilint no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO) empleadas en el modelo original; esa información corresponde al repositorio de Kakao Corp. y no está incluida en la información proporcionada.

La aportación específica de este repositorio es la compilación y optimización para la NPU de Mobilint. El tag `base_model_relation: quantized` indica que los pesos han sido cuantizados para el hardware de destino, y el uso de `custom_code` con la arquitectura `mobilint-llama` implica que la carga del modelo requiere código propio del fabricante, no una configuración estándar de transformers. No se detallan en la información disponible ni el esquema de cuantización, ni el proceso de compilación, ni posibles innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en coreano e inglés, heredada del ajuste por instrucciones del modelo base Kanana 1.5.
- Seguimiento de instrucciones multi-turno, orientado a asistentes y diálogo.
- Capacidad de razonamiento y respuesta a preguntas dentro de los límites del modelo base de 2.1B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es únicamente text-generation.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Ejecución en hardware NPU de Mobilint como capacidad diferencial frente al modelo base.

## Casos de uso

- Asistentes conversacionales bilingües coreano-inglés en dispositivos de borde: el modelo, al estar compilado para NPU de Mobilint, permite desplegar un chatbot de 2.1B parámetros en equipos con acelerador dedicado y bajo consumo energético, sin depender de una GPU de centro de datos.
- Atención al cliente en coreano: un modelo ajustado por instrucciones y con soporte nativo de coreano puede gestionar consultas frecuentes y conversaciones multi-turno en ese idioma, con la ventaja de ejecutarse en hardware local del fabricante.
- Procesamiento de texto en entornos con requisitos de privacidad: al ejecutarse en NPU local, los datos de los usuarios no necesitan salir del dispositivo, lo que encaja en escenarios de documentación sensible.
- Prototipado de aplicaciones sobre el stack Mobilint: este repositorio sirve como referencia para validar pipelines de inferencia en la NPU antes de escalar a modelos mayores del mismo fabricante.
- Generación de resúmenes y reescritura de textos en coreano e inglés: tareas de procesamiento de lenguaje natural de longitud moderada que se benefician de la latencia de un acelerador dedicado.
- Integración en productos embebidos del ecosistema Mobilint: el empaquetado específico facilita incorporar generación de texto en dispositivos que ya usan la pila de aceleración del fabricante, reduciendo el trabajo de adaptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; el artefacto está destinado a la NPU de Mobilint y no se documentan requisitos de memoria en la información proporcionada.
- GPU recomendadas: no aplica para este repositorio; para ejecución en GPU debe usarse el modelo base `kakaocorp/kanana-1.5-2.1b-instruct-2505`.
- Compatibilidad con GPU de consumo: no disponible; el empaquetado con `custom_code` y arquitectura `mobilint-llama` está orientado al hardware del fabricante.
- Opciones de despliegue: pila de aceleración de Mobilint; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-regulus-rb-usb | 2.298.401.128 | no disponible | ko, en | Apache 2.0 | Hugging Face, orientado a NPU Mobilint |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | 2.1B (nominal) | no disponible | ko, en | Apache 2.0 | Hugging Face, uso general en GPU/CPU |
| Modelos comparables de ~2B en la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el propio modelo base: este repositorio añade la compilación para NPU y la cuantización, pero restringe el entorno de ejecución. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de tamaño similar.

## Limitaciones y advertencias

- El repositorio está diseñado para la pila de aceleración de Mobilint; fuera de ese entorno puede no cargar o no funcionar correctamente debido al `custom_code` y a la arquitectura `mobilint-llama`.
- La cuantización aplicada para el hardware de destino puede degradar la calidad de las respuestas respecto al modelo base en precisión completa; no se documenta el impacto.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado principalmente en coreano e inglés, su cobertura de otros idiomas es limitada.
- Riesgo de alucinación: inherente a los modelos de 2.1B ajustados por instrucciones; no se aportan evaluaciones de fiabilidad.
- Limitaciones de contexto: la longitud de contexto del modelo empaquetado no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del stack de Mobilint para despliegues en producción.
- El escaso número de descargas y la ausencia de documentación técnica detallada aconsejan validar el artefacto en el hardware objetivo antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-regulus-rb-usb
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Sitio web de Mobilint: https://mobilint.com
