# azarath-faisal/rc-optimal-teacher

## Resumen

`rc-optimal-teacher` es un paquete de pesos publicado por el usuario azarath-faisal para la política scriptada `RCScriptedPolicy` de la rama `submit_optimal_plan` del proyecto `FHL-08/reality_check_brain`, un entorno de robótica orientado a tareas de manipulación con brazo UR12e y pinza Robotiq 2F-140. No es un modelo de lenguaje: es un conjunto de artefactos de percepción, planificación y verificación de viabilidad que acompaña a una política de control robótico.

El paquete incluye un estimador de pose de escena basado en ConvNeXt-tiny con FPN que detecta keypoints, destilado a partir de un estimador afinado por el planificador y sometido a aumentación de cámara simulada-a-real (balance de blancos, gradiente de iluminación, viñeteado, desenfoque, ruido de sensor y compresión JPEG) con BatchNorm congelado. También incluye un clasificador real-vs-simulador (`domain.pt`), los activos offline del planificador (modelo cinemático UR12e + Robotiq 2F-140, fixture, kit y constantes de celda) y conjuntos de viabilidad de seguridad aprendidos según VPP-VC (arXiv:2510.03367).

Su relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes, publicado en 2026, cuyo interés principal es servir de referencia reproducible para pipelines de sim-to-real en robótica de manipulación. No está pensado como modelo de propósito general ni como componente de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny + FPN para estimación de keypoints; clasificador de dominio; transformador de viabilidad de autocolisión; SDF de Bernstein por eslabón |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `model.pt` (percepción), `domain.pt` (clasificador), `ur12e_sca_viability.safetensors`, `ur12e_link_sdfs.safetensors` (viabilidad) |

## Arquitectura y entrenamiento

La percepción se resuelve con un backbone ConvNeXt-tiny acoplado a una FPN que estima keypoints de la escena. El estimador se autodestila desde el estimador afinado por el planificador, aplicando aumentación de cámara simulada-a-real (balance de blancos, gradiente de iluminación, viñeteado, desenfoque, ruido de sensor, JPEG) con BatchNorm congelado, de modo que sus salidas en simulador coinciden con las del estimador original mientras gana robustez frente a perturbaciones de cámara real. Un clasificador `domain.pt` distingue imágenes reales de simuladas.

La parte de planificación es offline: contiene el modelo cinemático del UR12e y de la pinza Robotiq 2F-140, más el fixture, el kit y las constantes de celda. La verificación de seguridad usa conjuntos de viabilidad aprendidos según VPP-VC (arXiv:2510.03367): un transformador de viabilidad de autocolisión (`ur12e_sca_viability.safetensors` con su `config.json`) y SDF de Bernstein por eslabón (`ur12e_link_sdfs.safetensors`) para los eslabones del brazo y el soporte de la cámara de muñeca frente a la mesa y el fixture. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Estimación de pose de escena mediante keypoints con un backbone ConvNeXt-tiny + FPN.
- Clasificación real-vs-simulador de imágenes de cámara.
- Planificación offline de trayectorias para UR12e con pinza Robotiq 2F-140 en una celda con fixture y kit.
- Verificación de viabilidad de seguridad: autocolisión del brazo y colisión de eslabones y soporte de cámara contra mesa y fixture mediante SDF de Bernstein.
- Política scriptada (`RCScriptedPolicy`) para la rama `submit_optimal_plan`.
- No soporta tool calling, agentes de lenguaje, razonamiento multi-step textual ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de sim-to-real: el paquete permite reconstruir la percepción y la planificación de la rama `submit_optimal_plan` para comparar resultados con otras políticas del mismo entorno.
- Evaluación de robustez de percepción: el estimador autodestilado con aumentación de cámara sirve para medir la degradación de keypoints ante balance de blancos, viñeteado, desenfoque y ruido de sensor en cámaras reales.
- Detección de brecha sim-real: el clasificador `domain.pt` puede usarse para auditar qué imágenes de un dataset provienen de simulador y cuáles de cámara real antes de entrenar o validar.
- Planificación offline de manipulación: los activos cinemáticos del UR12e y la Robotiq 2F-140 permiten generar y validar trayectorias en una celda con fixture y kit sin acceso al robot físico.
- Guarda de seguridad en control: los conjuntos de viabilidad VPP-VC permiten filtrar comandos que provocarían autocolisión o colisión con mesa o fixture antes de enviarlos al controlador.
- Docencia e investigación en robótica: el paquete es un ejemplo completo de pipeline percepción-planificación-verificación con licencias y procedencia documentadas en `planner/licenses/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que ConvNeXt-tiny y los safetensors de viabilidad caben con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: sí, por el tamaño del repo (0,1 GB), aunque no se detalla el consumo exacto.
- Opciones de despliegue: no disponible; los pesos están en `model.pt` (PyTorch) y `.safetensors`, sin formatos GGUF ni integraciones declaradas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (paquetes de pesos para políticas scriptadas en entornos de manipulación robótica).

## Limitaciones y advertencias

- Licencia `other`: es necesario revisar los términos exactos y las notas de procedencia en `planner/licenses/` antes de cualquier uso comercial.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generación de lenguaje natural.
- Ámbito muy restringido: los activos cinemáticos y de viabilidad están específicamente construidos para UR12e, Robotiq 2F-140, una celda con fixture y kit concretos; no son transferibles a otro hardware sin reentrenamiento.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- El clasificador de dominio y los conjuntos de viabilidad pueden presentar sesgos hacia las condiciones de cámara y de celda usadas en la aumentación y el entrenamiento.
- Riesgo de fallo silencioso en percepción si las condiciones reales se salen de la distribución de aumentación (iluminación extrema, oclusiones no modeladas).
- No se documentan en la información disponible los sesgos, el volumen de datos de entrenamiento ni los protocolos de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/azarath-faisal/rc-optimal-teacher
- Paper de referencia VPP-VC: arXiv:2510.03367
- Repositorio del entorno: `FHL-08/reality_check_brain` (rama `submit_optimal_plan`), sin URL directa en la información disponible.
