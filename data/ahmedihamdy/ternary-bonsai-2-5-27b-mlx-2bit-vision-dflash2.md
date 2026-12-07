# ahmedihamdy/Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2

## Resumen

Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2 es una distribución empaquetada de un modelo multimodal de 27 000 millones de parámetros cuantizado a 2 bits en formato ternario (pesos restringidos a los valores -1, 0 y +1), publicada por el usuario ahmedihamdy sobre el trabajo de Prism ML. El modelo base es Ternary Bonsai 2.5 27B, un derivado de Qwen 3.8 27B reentrenado para operar con pesos ternarios, al que se le ha incorporado la torre de visión y se le ha integrado el modelo borrador DFlash2 de z-lab para decodificación especulativa. El resultado es un paquete único de 9,5 GB que cabe en unos 8 GB de RAM y está pensado para ejecutarse de forma local y privada en Macs con Apple Silicon.

La relevancia de esta ficha radica en que demuestra una ruta práctica para llevar un modelo de 27B con visión, razonamiento, tool calling y una ventana de contexto de 262 144 tokens a hardware de consumo (un Mac de 16 GB), algo impensable con pesos en FP16. La cuantización ternaria extrema reduce el peso del modelo a aproximadamente un octavo del original, y la decodificación especulativa con DFlash2 recupera parte del throughput perdido, reportándose unas 34 tok/s en la aplicación Astronomical con 7,9 GB de RAM activa.

El modelo está orientado a agentes de código locales, asistentes conversacionales multimodales y flujos de privacidad estricta, con licencia Apache 2.0 y soporte exclusivo del idioma inglés según los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (64 capas) derivado de Qwen 3.8 27B, con torre de visión y decodificación especulativa DFlash2 (borrador de 5 capas) |
| Parametros totales | 27 359 638 768 (27,36 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | Ternaria 2 bits (valores -1, 0, +1); formato MLX 2bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 capas basado en Qwen 3.8 27B, reentrenado por Prism ML bajo un esquema de pesos ternarios (Ternary Bonsai 2.5). Cada peso se restringe a tres valores (-1, 0, +1), lo que reduce drásticamente la huella de memoria a costa de una pérdida de precisión que el reentrenamiento intenta compensar. Sobre esta base, ahmedihamdy ha añadido la torre de visión (el pipeline es image-text-to-text) y ha integrado el modelo borrador DFlash2 de z-lab, un drafter de 5 capas que genera árboles de tokens candidatos en paralelo; el modelo de 27B verifica cada árbol en un solo paso y acepta las predicciones correctas, acelerando la decodificación sin alterar la distribución final del modelo objetivo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo "razona antes de responder" y soporta tool calling, lo que sugiere un ajuste orientado a instrucciones y agentes, pero no se documentan los procedimientos concretos. La innovación técnica destacable es la combinación de cuantización ternaria con decodificación especulativa empaquetada en un único repositorio, junto con el etiquetado "prism_hadamard_qwen35" que apunta al uso de transformadas de Hadamard para estabilizar la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento previo a la respuesta.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y análisis de capturas o diagramas.
- Generación y edición de código, incluyendo tareas de agentes de programación (se mencionan integraciones con Claude, Codex, OpenCode, Copilot y Pi).
- Tool calling y function calling, con API local compatible con los esquemas de OpenAI y Anthropic en `http://127.0.0.1:6732/`.
- Razonamiento agéntico multi-paso para flujos de trabajo autónomos.
- Ventana de contexto de 262 144 tokens para conversaciones y documentos extensos.
- Decodificación especulativa integrada (DFlash2) para acelerar la inferencia en Apple Silicon.
- Capacidades multilingües limitadas al inglés según los metadatos del repositorio.

## Casos de uso

- Agentes de código locales: el modelo puede ejecutarse como backend de herramientas tipo Claude Code o Codex mediante `astronomical launch`, manteniendo el código fuente en la máquina y aprovechando el contexto de 262 144 tokens para razonar sobre repositorios completos.
- Asistente de atención al cliente privado: con 262 144 tokens de contexto puede mantener conversaciones multi-turno largas y consultar documentación extensa sin salir del dispositivo, lo que encaja en sectores con requisitos de confidencialidad.
- Análisis de documentos e imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas, facturas o interfaces y responder preguntas sobre ellas en local.
- Revisión de código en CI/CD: integrado vía API local compatible con OpenAI, puede conectarse a pipelines que necesiten un modelo de revisión o generación de parches sin depender de servicios en la nube.
- Prototipado de agentes multimodales: investigadores pueden experimentar con decodificación especulativa y cuantización ternaria en un Mac de 16 GB, un entorno de coste muy inferior al de GPUs dedicadas.
- Asistencia educativa o de investigación con privacidad: estudiantes e investigadores pueden hacer preguntas sobre material sensible (datos médicos, jurídicos o personales) sin enviar nada a terceros.
- Automatización de tareas de escritorio: al integrarse con la CLI `astronomical`, puede invocarse desde scripts para generar texto, resumir imágenes o responder consultas puntuales en un flujo de trabajo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de ejecución en la aplicación Astronomical: 34 tok/s con 7,9 GB de RAM activa al ejecutar las 64 capas más el borrador DFlash2, y un consumo de disco de aproximadamente 9,5 GB. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de comparación con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: unos 7,9 GB de RAM activa para el modelo completo más el drafter con una conversación de 5 000 tokens; aproximadamente 9,2 GB de memoria de modelo para velocidad plena.
- Espacio en disco: unos 9,5 GB para el repositorio completo.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; la model card indica que cabe cómodamente en un Mac de 16 GB. No se documenta soporte para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en Macs de consumo con 16 GB; no se indica compatibilidad con RTX 4090 u otras GPU discretas.
- Opciones de despliegue: aplicación Astronomical (macOS 14 o superior, firmada y notarizada por Apple), CLI `astronomical`, y servidor local compatible con las APIs de OpenAI y Anthropic en `http://127.0.0.1:6732/`. El formato es MLX, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: 34 tok/s reportados en Astronomical Observatory con 7,9 GB de RAM activa. No se dispone de datos de latencia por petición ni de throughput en otros entornos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2 | 27,36 B (denso) | 262 144 | Ternaria 2 bits (MLX) | Apache 2.0 | Hugging Face, Astronomical |
| Ternary-Bonsai-2.5-27B-mlx-2bit (base) | 27 B (denso) | No disponible en la información | Ternaria 2 bits (MLX) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-DFlash2 (borrador) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con alternativas de la misma categoría. La comparación se limita a parámetros, contexto, licencia y disponibilidad según los datos del repositorio y de los modelos base citados.

## Limitaciones y advertencias

- La cuantización ternaria a 2 bits introduce una pérdida de precisión frente al modelo original en FP16 o BF16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la compresión extrema de pesos; conviene validar las salidas en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el borrador tienen sus propias condiciones que deben verificarse por separado.
- El despliegue está atado al ecosistema MLX y a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- La decodificación especulativa solo se activa cuando el modelo y el borrador caben en memoria; en configuraciones ajustadas puede desactivarse y reducir el throughput.
- El repositorio tiene pocas descargas (1006) y likes (2), por lo que la validación comunitaria es escasa.
- No se documentan sesgos conocidos, datos de entrenamiento ni procesos de alineación, lo que dificulta evaluar riesgos específicos.

## Enlaces

- [Hugging Face: ahmedihamdy/Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2](https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2)
- [Modelo base: prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit)
- [Borrador: z-lab/Qwen3.8-27B-DFlash2](https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2)
- [Astronomical (aplicación)](https://getastronomical.com/)
- [Astronomical en GitHub](https://github.com/aosama/astronomical)
- [Última release de macOS](https://github.com/aosama/astronomical/releases/latest)
- [Documentación de la API local](https://getastronomical.com/local-api.html)
- [Discord de la comunidad](https://discord.gg/E8a5qmhRhr)
