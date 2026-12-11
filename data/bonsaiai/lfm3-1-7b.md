# bonsaiai/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Liquid AI, orientado a generación de texto y diseñado para ejecutarse en entornos con recursos limitados. Este repositorio concreto, publicado por bonsaiai, no contiene el modelo original en formato transformers ni GGUF, sino una conversión cuantizada a 6 bits empaquetada en tablas específicas para su ejecución sobre unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm. El modelo base es LiquidAI/LFM3-1.7B (commit `1da06bec6a819da10b54c67e5c90972b46d81871`).

La relevancia de esta ficha radica en que bonsaiai ofrece una vía poco habitual para desplegar un modelo de lenguaje pequeño directamente sobre el acelerador neuronal del dispositivo, sin necesidad de GPU dedicada ni de conversión previa por parte del usuario. Los paquetes cubren AMD Ryzen AI (XDNA1 y XDNA2), Apple Neural Engine (vía Core AI) y Qualcomm Hexagon (qnn-v73 y qnn-v81), con requisitos de memoria en ejecución de entre 1,7 GB y 2,2 GB y descargas de entre 2,28 GB y 3,13 GB según la plataforma.

El modelo está pensado para tareas de agente ligero, como se menciona en la model card ("small and fast enough to run behind an agent such as OpenCode"). La licencia es lfm-open-1.0, que restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares estadounidenses. No se dispone de información sobre idiomas soportados ni sobre la arquitectura interna del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; esta conversión usa tablas de 6 bits para NPU) |
| Parámetros totales | 1.700 millones (1.7B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los nombres de export Core AI incluyen `c262144`, que sugiere 262.144 tokens de contexto en algunas variantes, sin confirmación oficial) |
| Tipos de cuantización | 6 bits (tablas LUT6); algunas variantes Core AI usan LUT8 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 M USD de ingresos anuales del grupo) |
| Formato de pesos | tablas safetensors propietarias de bonsaiai, exportaciones IRON (AMD), Core AI (Apple) y paquetes QNN (Qualcomm); no compatible con transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la documentación proporcionada; la model card remite explícitamente a la ficha del modelo original para conocer "qué hace y con qué calidad". Lo que sí documenta este repositorio es el proceso de conversión: los pesos originales se transforman en tablas cuantizadas a 6 bits (LUT6, con variantes LUT8 para algunos artefactos Core AI) y se empaquetan en formatos propietarios específicos por acelerador.

Las exportaciones incluyen artefactos diferenciados por plataforma: IRON para AMD XDNA1 y XDNA2, Core AI para Apple Neural Engine (con carpetas por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d) y paquetes QNN precompilados para Hexagon v73 y v81. Los paquetes QNN incluyen contextos ya compilados por el driver del HTP, de modo que el dispositivo no necesita compilar nada en tiempo de ejecución. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que esos detalles corresponden al modelo base y no se incluyen aquí.

## Capacidades

- Generación de texto en modo conversacional, según la orientación de la model card hacia su uso detrás de un agente como OpenCode.
- Ejecución sobre NPU sin GPU dedicada, con requisitos de memoria en ejecución de 1,7 GB (Apple) a 2,2 GB (AMD y Qualcomm).
- Soporte de tool calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con el ecosistema bonsaiai: el modelo se descarga y ejecuta mediante `bonsaiai-chat -m LFM3-1.7B`, que selecciona automáticamente los artefactos correspondientes a la NPU de la máquina.

## Casos de uso

- Asistente de código en el portátil: el modelo puede ejecutarse detrás de OpenCode sobre la NPU del equipo, liberando la GPU para otras tareas y manteniendo la inferencia en local sin enviar código a servicios externos.
- Agente ligero en dispositivos Windows on Arm: los paquetes QNN para Snapdragon X (v73) y Snapdragon X2 (v81) permiten desplegar un agente conversacional en portátiles Arm sin GPU discreta, con 2,2 GB de memoria en ejecución.
- Automatización en Macs con Apple Silicon: la exportación Core AI, con carpetas precompiladas por chip (M1 a M5), permite usar el Neural Engine para tareas de generación de texto en local con 1,7 GB de memoria.
- Prototipado en equipos AMD Ryzen AI: las exportaciones IRON para XDNA1 (Phoenix, Hawk Point) y XDNA2 (Strix Point y posteriores) permiten validar flujos de agente en hardware de consumo AMD con Linux.
- Procesamiento de texto en el borde (edge computing): al no requerir GPU y caber en 8 GB de máquina, el modelo sirve para tareas de resumen, clasificación o generación de respuestas en entornos con restricciones de memoria.
- Evaluación de despliegue en NPU: el repositorio es útil para ingenieros que quieran medir latencia y viabilidad de un modelo de 1,7B sobre aceleradores neuronales antes de comprometerse con una arquitectura de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 2,2 GB en AMD XDNA1/XDNA2 y Qualcomm Hexagon; 1,7 GB en Apple Neural Engine.
- Memoria mínima de máquina: 8 GB en todas las plataformas indicadas.
- Descarga según plataforma: 2,28 GB en AMD (XDNA1 y XDNA2); 3,13 GB en Apple y Qualcomm.
- GPUs: no aplica; el modelo está diseñado para ejecutarse sobre NPU, no sobre GPU.
- ¿Cabe en GPU de consumo? No es el objetivo del repositorio; la ejecución es sobre NPU.
- Plataformas soportadas:
  - AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores): Linux comprobado; Windows vía XRT no comprobado.
  - AMD Ryzen AI NPU XDNA1 (Phoenix, Hawk Point): Linux y Windows no comprobados (compilado en una máquina XDNA2).
  - Apple Neural Engine con Core AI: macOS 27 y posteriores.
  - Qualcomm Hexagon NPU: Windows on Arm (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2).
- Despliegue: exclusivamente mediante la librería bonsaiai (https://github.com/shibukawa/bonsaiai); no compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato de despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/LFM3-1.7B | 1,7B | no disponible | Tablas NPU (bonsaiai) | lfm-open-1.0 (límite 10 M USD) | Hugging Face, 540 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Transformers y otros formatos del autor | lfm-open-1.0 | Hugging Face |
| Alternativas de 1-2B para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene un modelo estándar: los archivos solo funcionan con la librería bonsaiai y no son compatibles con transformers, llama.cpp ni ONNX; el `config.json` es una lista de contenidos de bonsaiai, no una configuración de transformers.
- La licencia lfm-open-1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares (grupo completo); superar ese umbral requiere otra licencia.
- El soporte de plataformas es desigual: XDNA2 en Linux está comprobado, pero XDNA1 y el soporte Windows vía XRT no se han verificado; la exportación XDNA1 no se ha ejecutado todavía en hardware de ese tipo.
- En Macs sin carpeta precompilada para su chip, Core AI compila la primera vez, lo que añade latencia inicial.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni de contexto del modelo base en esta documentación; deben consultarse en la ficha de LiquidAI/LFM3-1.7B.
- El tamaño del repositorio (26,1 GB) incluye artefactos para todas las plataformas; la descarga real por máquina es menor (2,28-3,13 GB), pero conviene seleccionar la carpeta adecuada con `--include`.
- Fechas de creación y actualización del repositorio (diciembre de 2026) posteriores a la fecha actual de referencia: verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
