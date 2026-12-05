# experimentalmachines/LFM3-VL-2B-MobileAgent-v4-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v4-GGUF es una cuantización GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuación como agente de interfaz gráfica en dispositivos Android. El modelo recibe capturas de pantalla junto con un objetivo en inglés y produce acciones sobre la pantalla del teléfono, lo que lo sitúa en la categoría de gui-agents o mobile-agents. El autor del ajuste y de la cuantización es experimentalmachines, mientras que el modelo base y la licencia proceden de Liquid AI.

El repositorio contiene dos ficheros: un modelo de lenguaje cuantizado en Q4_K_M y un proyector de visión en Q8_0 que se mantiene idéntico al del modelo original de LiquidAI, ya que el ajuste fino no modificó la torre de visión. Con 1.728.801.600 parámetros reales en safetensors (etiquetado comercialmente como 2B), un tamaño de repositorio de 1,3 GB y una ventana de contexto configurada en 8192 tokens en los scripts de evaluación, está pensado para ejecutarse con llama.cpp en hardware modesto.

Su relevancia actual radica en que demuestra un flujo completo de ajuste fino de un modelo visión-lenguaje pequeño para automatización de teléfonos, con artefactos reproducibles (conversión a GGUF documentada byte a byte) y evaluación sobre semillas reservadas de AndroidWorld. No obstante, es un modelo de investigación: el propio autor advierte de que no debe operar sin supervisión sobre cuentas, mensajes o pagos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (torre de visión más modelo de lenguaje), ajuste fino del modelo LiquidAI/LFM3-VL-2B |
| Parametros totales | 1.728.801.600 (safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de servicio documentada |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector de visión (mmproj) |
| Idiomas soportados | inglés (objetivos en inglés) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (F16 convertido con convert_hf_to_gguf.py y cuantizado con llama-quantize) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del visión-lenguaje LFM3-VL-2B de Liquid AI, que combina una torre de visión con un modelo de lenguaje de aproximadamente 1,7 mil millones de parámetros. La cuantización se realizó con llama.cpp en el commit `cd959bae9`, mediante conversión a F16 y posterior cuantización Q4_K_M del modelo de lenguaje, manteniendo el proyector visual original de LiquidAI en Q8_0 porque el ajuste fino no alteró la torre de visión. El procedimiento está documentado como reproducible byte a byte.

El ajuste fino se entrenó exclusivamente con demostraciones grabadas de interacción con teléfonos Android; según la model card, el modelo nunca interactuó con un dispositivo real durante el entrenamiento. La entrada es un objetivo en inglés más una captura de pantalla por paso, con un historial de texto limitado a 8 pasos. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre el uso de RLHF o DPO. La decodificación se configura con formato de razonamiento deepseek y un máximo de 1024 tokens de imagen por paso.

## Capacidades

- Comprensión de capturas de pantalla de Android y generación de acciones de interfaz (toques, deslizamientos, texto) orientadas a completar un objetivo.
- Actuación como agente de GUI de un solo paso por captura, con historial de texto de hasta 8 pasos.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Formato conversacional compatible con endpoints.
- Soporte de razonamiento con formato deepseek en llama.cpp (etiquetas think gestionadas por el servidor).
- No se documentan capacidades de tool calling, function calling, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Investigación en agentes de interfaz móvil: servir como política de referencia para experimentos de automatización de tareas en AndroidWorld, usando las semillas reservadas del benchmark para comparar variantes.
- Evaluación de pipelines de cuantización: al ser un GGUF reproducible byte a byte, permite medir el impacto de Q4_K_M frente al modelo en precisión completa en tareas de percepción de pantalla.
- Prototipado de asistentes de accesibilidad: generar acciones sugeridas sobre capturas para que un operador humano las valide antes de ejecutarlas en el dispositivo.
- Pruebas de regresión de aplicaciones móviles: automatizar recorridos guiados por objetivos en entornos de emulador controlados, con supervisión y sin cuentas reales.
- Docencia y demostraciones de visión-lenguaje: ejecutar el modelo en un portátil con llama.cpp y mostrar cómo un modelo de 2B interpreta interfaces gráficas.
- Generación de datos sintéticos de interacción: usar las acciones propuestas como punto de partida para anotar trayectorias que luego se revisan manualmente.
- Integración en arneses de evaluación propios: el formato GGUF y la configuración de llama-server documentada facilitan desplegarlo en infraestructura ligera para comparativas internas.

## Benchmarks y rendimiento

La model card menciona que el modelo fue evaluado sobre semillas reservadas de AndroidWorld y remite a la documentación de resultados del proyecto, pero no incluye cifras en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB; con Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector visual, la inferencia cabe holgadamente en GPUs de consumo con 6-8 GB de VRAM, e incluso en configuraciones con menos memoria si se limita el contexto.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: llama.cpp mediante llama-server con `--mmproj` para el proyector visual, con `-ngl 99` para descargar todas las capas en GPU. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. La configuración de referencia usa `-np 1` (un solo slot) y `--image-max-tokens 1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| experimentalmachines/LFM3-VL-2B-MobileAgent-v4-GGUF | 1,73 B | 8192 (config. de servicio) | LFM Open License v1.0 | GGUF en Hugging Face | Ajuste específico para agente móvil Android |
| LiquidAI/LFM3-VL-2B | no disponible en la información | no disponible | LFM Open License v1.0 | Pesos y GGUF en Hugging Face | Modelo base generalista de visión-lenguaje |
| LiquidAI/LFM3-VL-2B-GGUF | no disponible en la información | no disponible | LFM Open License v1.0 | GGUF en Hugging Face | Origen del proyector visual Q8_0 reutilizado |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor prohíbe explícitamente dejarlo actuar sin supervisión en un teléfono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en inglés y una captura por paso; no mantiene memoria más allá de un historial de texto de 8 pasos.
- Entrenado únicamente con demostraciones grabadas, nunca con interacción en vivo, lo que puede producir acciones no válidas ante estados de pantalla no vistos.
- Riesgo de alucinación en la interpretación de elementos de la interfaz y en la secuencia de acciones propuesta.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de cualquier uso comercial, ya que no es una licencia de código abierto estándar.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo en precisión completa; no se documenta su impacto cuantificado.
- El proyector visual no fue ajustado, por lo que las capacidades de percepción dependen del modelo base de LiquidAI.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Documentación de resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
