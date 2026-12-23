# jeongd123/survival-gemma4-e2b-ko-litertlm

## Resumen

SurvivalMaster Gemma 4 E2B Korean (LiteRT-LM) es un ajuste fino mediante LoRA del modelo base `google/gemma-4-E2B-it` (licencia Apache-2.0), desarrollado por el usuario `jeongd123` para la aplicación SurvivalMaster (`kr.beacon.readiness`). El modelo está especializado en coreano y en preparación ante desastres, y se distribuye en formato `.litertlm` para ejecución en dispositivo (on-device) mediante LiteRT-LM.

El ajuste se realizó con 4.352 muestras de datos comerciales limpios: 2.000 muestras de `CarrotAI/ko-instruction-dataset` (Apache-2.0), 2.000 muestras de `maywell/koVast` (MIT) y 352 muestras de 39 guías de preparación ante desastres y diálogos de seguridad de TENMEET SurvivalMaster. La conversión se hizo con `litert-torch 0.12.0` (`export_hf`, `cpu_gpu`, `dynamic_wi4b32_afp32`, contexto de 4K).

Su relevancia radica en ser un ejemplo de despliegue de un modelo Gemma 4 de tamaño E2B cuantizado y optimizado para dispositivos móviles o embebidos, con soporte bilingüe coreano-inglés y un caso de uso vertical concreto (seguridad y preparación ante desastres). El repositorio ocupa 2,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B; detalles específicos no disponibles) |
| Parámetros totales | No disponible (la nomenclatura E2B sugiere aproximadamente 2.000 millones, pero no se confirma en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | 4K (según la configuración de conversión `dynamic_wi4b32_afp32`, 4K context) |
| Tipos de cuantización | Dinámica `dynamic_wi4b32_afp32` (pesos int4, activaciones fp32) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B orientada a eficiencia y ejecución en dispositivo. No se proporcionan detalles específicos sobre el número de capas, cabezas de atención, mecanismos de atención o si emplea alguna innovación como atención lineal o mezcla de expertos; la información disponible solo indica la arquitectura base y el proceso de ajuste.

El entrenamiento consistió en un ajuste fino con LoRA sobre 4.352 muestras de datos comerciales limpios: 2.000 muestras de instrucciones en coreano de `CarrotAI/ko-instruction-dataset`, 2.000 muestras de `maywell/koVast` y 352 muestras específicas de dominio (39 guías de preparación ante desastres y diálogos de seguridad de TENMEET SurvivalMaster). No se indica si hubo etapas de RLHF, DPO u otros métodos de alineación adicionales. La conversión final se realizó con `litert-torch 0.12.0` usando `export_hf`, `cpu_gpu` y cuantización dinámica `dynamic_wi4b32_afp32` con contexto de 4K.

## Capacidades

- Generación de texto en coreano e inglés, con especialización en instrucciones en coreano.
- Respuestas orientadas a preparación ante desastres y diálogos de seguridad (dominio específico del ajuste).
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, pensada para aplicaciones móviles o embebidas.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües limitadas a coreano e inglés según la model card.

## Casos de uso

- Aplicación móvil de preparación ante desastres: el modelo está ajustado específicamente con 39 guías de preparación y diálogos de seguridad, por lo que puede responder consultas de usuarios sobre protocolos de emergencia en coreano dentro de la app SurvivalMaster (`kr.beacon.readiness`) sin conexión a red.
- Asistente offline en dispositivos sin conectividad: al ejecutarse en formato `.litertlm` con LiteRT-LM, puede desplegarse en móviles o dispositivos embebidos para ofrecer respuestas en coreano cuando no hay acceso a internet, escenario habitual en situaciones de desastre.
- Atención de consultas en coreano en entornos de baja latencia: el ajuste sobre `ko-instruction-dataset` y `koVast` lo hace adecuado para instrucciones y diálogos cotidianos en coreano con respuestas locales.
- Integración en aplicaciones de seguridad ciudadana: puede usarse como componente de diálogo en apps de alerta temprana o protocolos de evacuación, aprovechando el contexto de 4K para mantener conversaciones multi-turno breves.
- Generación de contenido educativo en coreano: las guías de preparación permiten redactar resúmenes o respuestas formativas sobre procedimientos de emergencia.
- Prototipado de asistentes bilingües coreano-inglés en dispositivo: útil para desarrolladores que necesiten un modelo pequeño y cuantizado como base para experimentar con LiteRT-LM en Android o Linux embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo `.litertlm` ocupa aproximadamente 2,64 GB (2.643.181.568 bytes), lo que da una cota inferior del espacio de almacenamiento necesario. La cuantización `dynamic_wi4b32_afp32` (pesos int4, activaciones fp32) sugiere un consumo de memoria moderado, pero no se confirma cifra exacta de VRAM.
- GPU recomendadas: no disponible. El formato LiteRT-LM está orientado a ejecución en CPU/GPU de dispositivos móviles y embebidos (`cpu_gpu` en la conversión), no a GPUs de centro de datos.
- Compatibilidad con GPU de consumo: no se documenta; el formato `.litertlm` no es el habitual para RTX 4090 u otras GPUs de escritorio, por lo que no se puede confirmar compatibilidad directa.
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SurvivalMaster Gemma 4 E2B Korean (LiteRT-LM) | No disponible (base E2B) | 4K | ko, en | Apache-2.0 | `.litertlm` | Hugging Face (0 descargas) |
| google/gemma-4-E2B-it (modelo base) | No disponible (E2B) | No disponible | Multilingüe (según modelo base) | Apache-2.0 | Safetensors (presumible) | Hugging Face |
| Alternativas de ajuste coreano on-device | No disponible | No disponible | ko, en | Variable | Variable | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a señalar el modelo base y la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar ajustado sobre datasets coreanos específicos, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no se evalúa en la model card; en un dominio de seguridad y desastres, las respuestas incorrectas pueden tener consecuencias graves, por lo que se recomienda validación humana en producción.
- Limitaciones de contexto: ventana de 4K tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo coreano e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe respetar la licencia del modelo base (`google/gemma-4-E2B-it`) y de los datasets de entrenamiento (Apache-2.0 y MIT).
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, sin benchmarks publicados ni validación externa; el formato `.litertlm` limita su portabilidad a entornos LiteRT-LM. La integridad del archivo se verifica con SHA-256 `19ecd55e2665b52dbffbce0e0f9e2f86f7893fb11072d03b68bd5ca5133f6e07`.

## Enlaces

- Hugging Face: https://huggingface.co/jeongd123/survival-gemma4-e2b-ko-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset `CarrotAI/ko-instruction-dataset`: no disponible en la información proporcionada
- Dataset `maywell/koVast`: no disponible en la información proporcionada
- LiteRT-LM / `litert-torch`: no disponible en la información proporcionada
