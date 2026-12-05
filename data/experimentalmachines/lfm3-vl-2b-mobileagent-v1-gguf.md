# experimentalmachines/LFM3-VL-2B-MobileAgent-v1-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v1-GGUF es una cuantización en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuación autónoma sobre interfaces de Android. Lo publica el colectivo ExperimentalMachines y su propósito es servir de artefacto reproducible para las evaluaciones del proyecto: es la versión "de teléfono" que se ejecuta con llama.cpp y sobre la que se corrieron los benchmarks publicados. No es un modelo de propósito general, sino un agente visual especializado en interpretar capturas de pantalla y emitir acciones de GUI.

El modelo base es un transformer multimodal de tipo visión-lenguaje con aproximadamente 1.728 millones de parámetros, pensado para ejecutarse en hardware modesto. La cuantización incluida es Q4_K_M para el modelo de lenguaje, mientras que el proyector visual se mantiene en Q8_0 sin modificar respecto al original de LiquidAI, ya que el ajuste fino no alteró la torre de visión. El contexto de servicio configurado en las evaluaciones es de 8192 tokens, con un máximo de 1024 tokens por imagen.

Es relevante ahora porque ejemplifica una tendencia concreta: agentes de GUI pequeños, cuantizados y desplegables en local para automatización de dispositivos móviles. Sin embargo, el propio autor lo marca explícitamente como modelo de desarrollo, conservado solo para reproducibilidad y no recomendado para uso real; la versión recomendada es experimentalmachines/LFM3-VL-2B-MobileAgent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LFM3-VL-2B de LiquidAI); proyector visual independiente |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de servicio de las evaluaciones |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector visual (mmproj) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y mmproj) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia LFM3-VL de LiquidAI, con una torre de visión y un proyector que alimenta al modelo de lenguaje. El ajuste fino realizado por ExperimentalMachines se aplicó únicamente sobre el modelo de lenguaje: la torre de visión y el proyector visual permanecen intactos respecto al LFM3-VL-2B original, motivo por el cual el fichero mmproj se reutiliza tal cual en Q8_0. La cuantización se generó con llama.cpp (commit cd959bae9), mediante convert_hf_to_gguf.py a F16 y posterior llama-quantize a Q4_K_M.

El entrenamiento se basó exclusivamente en demostraciones grabadas de control de Android; el modelo nunca interactuó con un teléfono real durante el entrenamiento. El historial de texto se limita a 8 pasos y cada paso consume una única captura de pantalla. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El prompt y el formato de salida se documentan en la model card del modelo base, no en esta cuantización.

## Capacidades

- Comprensión de capturas de pantalla de Android y emisión de acciones de GUI (toques, texto, navegación) en formato texto.
- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Actuación de agente de un solo paso por captura, con historial de texto de hasta 8 pasos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso autónomo: limitado por el historial de 8 pasos y una captura por paso.
- Capacidades multilingües: solo inglés; los objetivos (goals) deben formularse en inglés.
- Capacidades especiales: agente de GUI móvil; no se documentan modos de thinking, audio ni visión más allá de capturas de pantalla.

## Casos de uso

- Reproducción de benchmarks de agentes móviles: sirve para replicar exactamente las evaluaciones del proyecto ExperimentalMachines con llama.cpp, ya que es el artefacto sobre el que se corrieron los resultados publicados.
- Investigación en agentes de GUI: permite estudiar cómo un modelo de 1,7 mil millones de parámetros interpreta capturas y genera acciones, con un coste de cómputo bajo y en local.
- Prototipado de automatización de pruebas en Android: puede emplearse en entornos de laboratorio para generar secuencias de interacción sobre apps de prueba, siempre con supervisión humana.
- Docencia y experimentación con modelos multimodales cuantizados: su tamaño reducido y formato GGUF facilitan demostraciones de visión-lenguaje en hardware de consumo.
- Desarrollo de harnesses de evaluación: útil como referencia para comparar políticas de agente, prompts y formatos de salida en pipelines de investigación.
- Validación de despliegues llama.cpp con mmproj: sirve para probar configuraciones de servidor (llama-server, -ngl, --image-max-tokens) antes de pasar a modelos recomendados.
- No es adecuado para automatización real de cuentas, mensajes o pagos, según advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los resultados del proyecto en el repositorio de GitHub, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 1,3 GB; con Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector visual, la inferencia cabe holgadamente en GPUs de consumo con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo; también es viable en CPU, dado el tamaño reducido.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs discretas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp mediante llama-server con los dos ficheros GGUF; la configuración de referencia es `-c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v1-GGUF (este) | 1,73 B | 8192 | en | LFM Open License v1.0 | GGUF (Q4_K_M + mmproj Q8_0) | Modelo de desarrollo, no recomendado por el autor |
| experimentalmachines/LFM3-VL-2B-MobileAgent | no disponible | no disponible | en | LFM Open License v1.0 | no disponible | Versión recomendada por el autor en lugar de esta |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | safetensors, GGUF | Modelo base multimodal de LiquidAI, sin ajuste para agentes móviles |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducibilidad y recomienda usar LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de seguridad: es un modelo de investigación; no debe actuar sin supervisión en un teléfono con cuentas, mensajes o pagos reales.
- Solo admite objetivos en inglés y una única captura de pantalla por paso, con memoria limitada a 8 pasos de historial de texto.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un dispositivo real durante el entrenamiento, lo que puede provocar un comportamiento frágil ante estados no vistos.
- Riesgo de alucinación en la interpretación de capturas y en la selección de acciones, no cuantificado en la información disponible.
- Licencia LFM Open License v1.0: conviene revisar sus términos antes de cualquier uso comercial, ya que impone condiciones específicas heredadas de LiquidAI.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v1-GGUF
- Modelo base del ajuste fino: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly
- Versión recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
