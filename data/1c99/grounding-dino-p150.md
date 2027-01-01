# 1c99/grounding-dino-p150

## Resumen

`1c99/grounding-dino-p150` es una implementación de portabilidad, no un modelo de pesos nuevos: adapta Grounding DINO tiny (IDEA-Research, revisión `a2bb814d`) para ejecutar la inferencia en una única tarjeta Tenstorrent Blackhole p150a mediante la pila TTNN. Grounding DINO es un detector de objetos de vocabulario abierto: recibe una imagen y un prompt de texto y devuelve cajas delimitadoras con puntuación para los conceptos nombrados por el prompt, sin entrenamiento específico por clase.

El repositorio incluye el código de ejecución, los scripts de verificación numérica y la documentación del gate de validación, pero no distribuye los pesos: el usuario debe descargarlos del repositorio de IDEA-Research y el script comprueba el sha256 de cada fichero. La contribución relevante es la evidencia de paridad numérica frente a la implementación fp32 en CPU sobre hardware Blackhole, con un gate que falla una de 78 filas.

El paquete es de interés para quienes portan modelos de visión-lenguaje a aceleradores Tenstorrent o validan fidelidad numérica de kernels TTNN. El propio autor lo marca como uso de investigación y no oficial, sin afiliación con Tenstorrent ni con IDEA-Research.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de visión-lenguaje: backbone Swin-T, codificador de texto BERT, feature enhancer y decodificador de 6 capas (Grounding DINO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; limitado por el tamaño de la imagen de entrada (validado a 480 x 640) y la longitud del prompt de texto (no especificada) |
| Tipos de cuantizacion | no disponible; la validación compara bfloat16 en la tarjeta frente a fp32 y bfloat16 en CPU |
| Idiomas soportados | no disponibles (el codificador de texto es BERT; prompts en inglés en la práctica) |
| Licencia | Apache-2.0 (código y modelo base) |
| Formato de pesos | pesos no incluidos; se descargan del repositorio IDEA-Research/grounding-dino-tiny y se verifican por sha256 |

## Arquitectura y entrenamiento

El modelo base, Grounding DINO (S. Liu et al., arXiv:2303.05499), combina un tronco visual Swin-Tiny, un codificador de texto BERT, un módulo *feature enhancer* con fusión cruzada entre modalidades y un decodificador tipo DINO de 6 capas que emite cajas y logits de clase condicionados por el texto. El port divide la ejecución: Swin-T, BERT, el feature enhancer y el decodificador corren en la tarjeta Blackhole p150a mediante TTNN; el host asume el preprocesado de imagen y texto, las tablas constantes, la selección de las 900 propuestas superiores y el postprocesado. Procesa una imagen por vez y no expone servidor.

No hay entrenamiento propio en este repositorio: se reutilizan los pesos preentrenados de IDEA-Research. La innovación técnica es la evidencia de fidelidad numérica. El gate compara, sobre tres imágenes de 480 x 640, las entradas y salidas del codificador, la elección de las 900 propuestas, los logits de las seis capas del decodificador, las cajas y las detecciones postprocesadas, usando bfloat16 en CPU como referencia de tolerancia. Resultado: 77 de 78 filas pasan; falla `D3 score_diff` en la imagen P1, con diferencia absoluta media de puntuaciones de 0,00740 frente a un límite de 0,00626 (1,18 veces el límite), mientras que bfloat16 en CPU da 0,00284. El informe está en `evidence/gate-2026-12-31/report.json` (líneas 318 a 325) y en `evidence/gate-2026-12-31/RESULT.md`; la causa del fallo no se conoce. Ningún tensor leído de la tarjeta contenía valores no finitos y la repetición del paso forward devolvió los mismos bytes en las tres imágenes.

## Capacidades

- Detección de objetos de vocabulario abierto (*zero-shot*): devuelve cajas y puntuaciones para conceptos descritos en un prompt de texto, sin fine-tuning por clase.
- Condicionamiento por lenguaje natural: admite descripciones de clase o frases en el prompt, con puntuación por caja.
- Selección de 900 propuestas y postprocesado en host con emparejamiento de cajas.
- Ejecución en una sola tarjeta Tenstorrent Blackhole p150a en bfloat16; una imagen por inferencia.
- Verificación reproducible de paridad numérica frente a fp32 en CPU mediante un gate de 78 filas.
- Sin servidor, sin API, sin *tool calling*, sin capacidades de agente y sin generación de texto.
- Sin capacidades multilingües documentadas ni de visión generativa: solo localización y clasificación de objetos.

## Casos de uso

- Validación de kernels TTNN: usar el gate de 78 filas para comprobar que un cambio en la pila de compilación o en los kernels no degrada la paridad numérica frente a CPU fp32 antes de integrar el cambio.
- Detección abierta en prototipos de investigación: localizar objetos descritos por texto libre en lotes pequeños de imágenes (una por inferencia) para estudiar el modelo en hardware Tenstorrent sin depender de GPU.
- Anotación asistida de conjuntos de datos: generar cajas candidatas con prompts de texto para revisión humana posterior, aprovechando el postprocesado del host.
- Evaluación comparativa de aceleradores: medir el coste de mover la ejecución de un detector visión-lenguaje de CPU a Blackhole p150a manteniendo los mismos pesos y la misma referencia numérica.
- Búsqueda de objetos en archivos de imágenes con descripciones cambiantes: reutilizar el mismo modelo con distintos prompts en lugar de reentrenar un detector cerrado.
- Auditoría de la discrepancia `D3 score_diff`: reproducir el fallo del gate en la imagen P1 y analizar la diferencia de 0,00740 en puntuaciones medias absolutas frente al límite de 0,00626.
- Base para portar otros modelos DINO o Grounding DINO con arquitectura similar a TTNN, copiando la estructura de comparación y el script de restauración de licencias (`tools/judged_copy.py`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de detección (AP, mAP o similares) en la información disponible. La única evidencia numérica son las filas del gate de paridad numérica:

| Elemento | Resultado |
|---|---|
| Filas del gate que pasan | 77 de 78 |
| Fila fallida | `D3 score_diff`, imagen P1 (diferencia media absoluta de puntuaciones de cajas emparejadas) |
| Valor medido en tarjeta | 0,00740 |
| Límite permitido | 0,00626 (1,18 veces el límite) |
| Referencia bfloat16 en CPU | 0,00284 |
| Cobertura del resto de filas | entradas/salidas del codificador, elección de las 900 propuestas, logits de las 6 capas del decodificador, cajas y detecciones postprocesadas |
| Integridad | ningún valor no finito; mismo hash de bytes en forward repetido sobre las 3 imágenes |

## Requisitos de hardware

- Hardware destino: una tarjeta Tenstorrent Blackhole p150a con la pila TTNN; inferencia de una imagen por vez.
- GPU Nvidia: no aplica a este port; el modelo base Grounding DINO tiny se ejecuta en GPU CPU según la implementación de Hugging Face (no documentado aquí).
- VRAM estimada: no disponible para el port; no se especifica la huella en memoria de la tarjeta.
- Ejecución en GPU de consumo: no procede para este repositorio; no se documenta soporte alternativo distinto de CPU fp32 y bfloat16 como referencias del gate.
- Opciones de despliegue: ejecución directa con el codebase del repo; no hay servidor, ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publica caudal ni tiempo por imagen en la información proporcionada.
- Almacenamiento: los pesos no vienen en el repositorio y deben descargarse de IDEA-Research/grounding-dino-tiny.
- Preprocesado en host: requiere CPU con soporte de las dependencias de Hugging Face transformers para imagen y texto.

## Comparativa con modelos similares

| Modelo | Naturaleza | Licencia | Hardware | Estado de evidencia |
|---|---|---|---|---|
| `1c99/grounding-dino-p150` | Port de Grounding DINO tiny a Tenstorrent Blackhole p150a (sin pesos) | Apache-2.0 (código y modelo base) | Blackhole p150a con TTNN; host para pre y postprocesado | Gate de paridad numérica: 77 de 78 filas |
| IDEA-Research/grounding-dino-tiny (rev. `a2bb814d`) | Implementación original del detector de vocabulario abierto | Apache-2.0 | CPU/GPU según transformers | Referencia fp32 usada por el gate |
| OWL-ViT (zero-shot object detection) | Detector de vocabulario abierto basado en CLIP y ViT | No disponible en esta información | GPU/CPU | No comparado en la información |

Las métricas de calidad de detección frente a OWL-ViT u otros detectores abiertos no están disponibles en el material consultado; no se puede establecer comparación de rendimiento de tarea.

## Limitaciones y advertencias

- El gate de validación falla: la fila `D3 score_diff` de la imagen P1 supera el límite (0,00740 frente a 0,00626) y la causa no se ha identificado.
- Los resultados del gate son acuerdo numérico con el modelo original sobre tres imágenes de 480 x 640; no miden calidad de detección en ningún benchmark.
- Repositorio marcado como uso de investigación; la model card indica explícitamente que no es un dispositivo médico y que no debe emplearse en diagnóstico ni tratamiento.
- Proyecto no oficial: sin afiliación ni respaldo de Tenstorrent ni de IDEA-Research.
- Pesos no incluidos: cualquier uso requiere descargarlos del repositorio de IDEA-Research y contar con la verificación sha256 del script.
- Ejecución sin servidor y de una imagen por inferencia: no apto para cargas concurrentes o de alto caudal sin envoltorio adicional.
- Limitación a Blackhole p150a con TTNN: no hay soporte documentado para otras tarjetas, GPU o despliegue estándar.
- Idiomas no declarados en el repositorio; el codificador de texto es BERT, lo que en la práctica restringe los prompts al inglés.
- El código se distribuye sin cabeceras de licencia; la copia "judged" se restaura byte a byte con `tools/judged_copy.py` y comprobación de sha256.
- No se documentan sesgos concretos ni tasas de alucinación del modelo base en la información disponible.
- No se publican requisitos de memoria ni latencias, por lo que no se puede dimensionar el despliegue a partir del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/grounding-dino-p150
- Código y documentación del port: https://github.com/1c99/grounding-dino-p150
- Modelo base: https://huggingface.co/IDEA-Research/grounding-dino-tiny (revisión `a2bb814d`)
- Paper de Grounding DINO: https://arxiv.org/abs/2303.05499
- Informe del gate (líneas 318 a 325): `evidence/gate-2026-12-31/report.json`
- Resumen del gate: `evidence/gate-2026-12-31/RESULT.md`
- Documentación de gates: `docs/GATES.md`
- Licencia del código: `LICENSE`; avisos: `NOTICE`; restauración de cabeceras: `tools/judged_copy.py`
