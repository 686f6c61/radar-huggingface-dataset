# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-WaitRelabel-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-WaitRelabel-GGUF es una compilación en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-WaitRelabel, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuación como agente sobre interfaces gráficas de teléfonos Android. El modelo parte de la familia LFM3-VL de Liquid AI, de aproximadamente 1.728 millones de parámetros, y ha sido especializado mediante aprendizaje a partir de demostraciones grabadas para interpretar capturas de pantalla y emitir acciones sobre la interfaz.

El autor, experimentalmachines, mantiene este artefacto exclusivamente por reproducibilidad: la model card lo marca explícitamente como modelo de desarrollo y recomienda emplear la versión estable LFM3-VL-2B-MobileAgent en su lugar. La compilación GGUF incluye el modelo de lenguaje cuantizado en Q4_K_M y el proyector de visión en Q8_0, sin modificar la torre visual respecto al modelo base de LiquidAI.

Su relevancia radica en que documenta un caso concreto de agente móvil multimodal de pequeño tamaño ejecutable con llama.cpp, con un protocolo de servicio reproducible (`llama-server`) y un historial de texto limitado a 8 pasos. El contexto de servicio indicado es de 8192 tokens y el modelo solo acepta objetivos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje LFM3-VL-2B con proyector de visión) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (configuración de servicio indicada) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector de visión (mmproj) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0, heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LiquidAI/LFM3-VL-2B, un modelo image-text-to-text de aproximadamente 1.728 millones de parámetros que combina un modelo de lenguaje con una torre de visión y un proyector multimodal. En esta compilación GGUF, el proyector de visión (`mmproj-LFM3-VL-2B-Q8_0.gguf`) se mantiene sin cambios respecto a LiquidAI/LFM3-VL-2B-GGUF, ya que según la model card el ajuste fino no modificó la torre visual. El modelo de lenguaje se convirtió a F16 y posteriormente se cuantizó a Q4_K_M con llama.cpp (commit `cd959bae9`).

El entrenamiento del ajuste fino se realizó exclusivamente sobre demostraciones grabadas de interacción con teléfonos; el modelo nunca interactuó con un dispositivo real durante el entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El nombre del modelo ("WaitRelabel") sugiere un reetiquetado de acciones de espera en las demostraciones, pero no se aporta documentación técnica adicional al respecto en la información disponible.

## Capacidades

- Interpretación de capturas de pantalla de teléfonos Android y emisión de acciones sobre la interfaz gráfica (gui-agent, mobile-agent).
- Generación de texto conversacional en inglés con entrada de imagen (pipeline image-text-to-text).
- Razonamiento de un solo paso por captura: una imagen por paso, sin memoria más allá del historial de texto de 8 pasos.
- Servicio mediante `llama-server` con soporte de formato de razonamiento (`--reasoning-format deepseek`) y límite de tokens de imagen (`--image-max-tokens 1024`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, audio ni modo thinking más allá del formato de razonamiento configurable en el servidor.

## Casos de uso

- Reproducción de evaluaciones de agentes móviles: el artefacto existe para que los resultados publicados en el repositorio del proyecto puedan replicarse con los mismos pesos y la misma configuración de `llama-server`, lo que lo hace adecuado para validación experimental.
- Investigación en agentes GUI sobre Android: permite estudiar cómo un modelo de 1.7B parámetros traduce capturas de pantalla en acciones, con un coste computacional bajo y sobre hardware modesto.
- Desarrollo de pipelines de imitación a partir de demostraciones: sirve como referencia para comparar estrategias de reetiquetado de acciones de espera frente a la versión estable del modelo.
- Pruebas de integración con llama.cpp: útil para verificar el flujo de conversión HF a GGUF, cuantización Q4_K_M y carga conjunta de proyector de visión en entornos de CI.
- Evaluación comparativa de cuantizaciones: al disponer de pesos Q4_K_M y proyector Q8_0, permite medir el impacto de la cuantización en tareas de percepción de pantalla.
- Docencia y prototipado de agentes multimodales pequeños: con 1.3 GB de repositorio, es viable en portátiles y entornos con GPU de gama media para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (`docs/results.md`) para consultar los resultados, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1.3 GB; con Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector, la huella de pesos ronda 1-1.5 GB, a la que se suma la caché KV para 8192 tokens.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs consumer con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp mediante `llama-server` (configuración documentada: `-c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99`). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-WaitRelabel-GGUF | 1.728.801.600 | 8192 tokens (servicio) | lfm1.0 | GGUF en Hugging Face | Modelo de desarrollo, no recomendado para uso general |
| LFM3-VL-2B-MobileAgent (versión estable) | no disponible en la información | no disponible | lfm1.0 (heredada) | Hugging Face | Versión recomendada por el autor |
| LiquidAI/LFM3-VL-2B | no disponible en la información | no disponible | lfm1.0 | Hugging Face (incluye GGUF) | Modelo base sin especialización en agentes móviles |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: la model card indica explícitamente que no se recomienda su uso y que debe emplearse LFM3-VL-2B-MobileAgent.
- Modelo de investigación: no debe dejarse actuar sin supervisión en un teléfono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en inglés.
- Una única captura de pantalla por paso y sin memoria más allá del historial de texto de 8 pasos.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un teléfono en vivo durante el entrenamiento, lo que puede provocar un comportamiento frágil ante estados de interfaz no vistos.
- Riesgo de alucinación en la interpretación de pantallas y en la selección de acciones, no cuantificado en la información disponible.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de cualquier uso comercial.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-WaitRelabel-GGUF
- Modelo base del ajuste fino: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-WaitRelabel
- Versión estable recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI (GGUF): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
