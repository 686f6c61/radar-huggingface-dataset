# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-GGUF es una build en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT, un fine-tune de LiquidAI/LFM3-VL-2B orientado a la automatizacion de interfaces moviles Android a partir de capturas de pantalla. El modelo parte de la familia LFM3-VL de Liquid AI (arquitectura vision-language de aproximadamente 1.730 millones de parametros) y se ha ajustado de forma supervisada (SFT) sobre demostraciones grabadas de interaccion con telefonos, de modo que aprende a mapear un objetivo en lenguaje natural y una screenshot a la siguiente accion sobre la GUI.

Esta version concreta es una compilacion para llama.cpp: incluye el modelo de lenguaje cuantizado en Q4_K_M y el proyector de vision en Q8_0, sin modificar la torre visual respecto al modelo base de LiquidAI. El autor la mantiene publicada para reproducibilidad de sus evaluaciones y la marca explicitamente como modelo de desarrollo, no recomendado para uso general; la version "Main" del proyecto es la que debe usarse en produccion.

Su relevancia radica en el nicho: agentes GUI moviles que corren en local con requisitos de memoria modestos (repo de 1,3 GB), pensados para investigacion reproducible mas que para despliegue comercial. El contexto de servicio documentado es de 8192 tokens con un maximo de 1024 tokens por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia LFM3-VL de Liquid AI); torre visual sin modificar respecto al base |
| Parametros totales | 1.728.801.600 (dato safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio documentada |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector de vision (mmproj) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B; etiquetada como "other" en HF) |
| Formato de pesos | GGUF (LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-Q4_K_M.gguf y mmproj-LFM3-VL-2B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo es un fine-tune supervisado (SFT) del base experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT, que a su vez deriva de LiquidAI/LFM3-VL-2B. La arquitectura combina un modelo de lenguaje de aproximadamente 1.730 millones de parametros con un proyector visual que procesa capturas de pantalla; en esta build GGUF el proyector se conserva en Q8_0 y es identico al del modelo base de LiquidAI, ya que el ajuste fino no toco la torre de vision. El entrenamiento se realizo exclusivamente sobre demostraciones grabadas de interacciones con telefonos Android; el modelo nunca interactuo con un dispositivo real durante el entrenamiento.

La build GGUF se genero con llama.cpp (commit cd959bae9) mediante convert_hf_to_gguf.py a F16 y posterior cuantizacion con llama-quantize a Q4_K_M. El autor indica que el mismo procedimiento reproduce byte a byte el GGUF de la version Main. El prompt y el formato de salida se documentan en la model card del modelo base sin cuantizar. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de acciones de agente GUI a partir de una captura de pantalla y un objetivo en lenguaje natural (image-text-to-text).
- Razonamiento de un solo paso: una screenshot por paso, sin memoria mas alla del historial de texto de 8 pasos.
- Interpretacion de capturas de pantalla de Android (tags: android, mobile-agent, screenshot).
- Formato de razonamiento compatible con llama-server mediante `--reasoning-format deepseek` (etiquetas think).
- Conversacional (tag conversational) y compatible con endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Vision mas alla de screenshots, audio o thinking mode extendido: no disponible.

## Casos de uso

- Investigacion reproducible de agentes GUI: el modelo se publica precisamente para que otros equipos reproduzcan las evaluaciones del autor con los mismos ficheros GGUF y la misma invocacion de llama-server.
- Prototipado de automatizacion de tareas Android en laboratorio: dado un objetivo en ingles y una captura, el modelo propone la siguiente accion sobre la interfaz, util para construir y depurar pipelines de agentes antes de pasar a un modelo de produccion.
- Generacion de datasets sinteticos de interaccion movil: usar las predicciones del modelo sobre capturas reales como punto de partida para anotacion y filtrado posterior.
- Evaluacion comparativa de modelos de agente movil: sirve como baseline de 2B parametros frente a modelos mayores, con la ventaja de caber en un repo de 1,3 GB.
- Despliegue en entornos con recursos limitados: al ser Q4_K_M con proyector Q8_0, permite ejecutar inferencia local en hardware modesto para pruebas de concepto.
- Analisis de pantallas y extraccion de elementos de UI: el modelo puede describir o localizar controles en una captura, aprovechable en herramientas de accesibilidad o testing de interfaces.
- No adecuado para operar cuentas reales, mensajes o pagos de forma desatendida, segun advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del repositorio del proyecto (docs/results.md) para las cifras, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo de lenguaje Q4_K_M de ~1,7B parametros ocupa del orden de 1 GB; el proyector visual Q8_0 anade unos cientos de MB; el repo completo pesa 1,3 GB. Con contexto de 8192 tokens la huella total estimada se situa en torno a 2-3 GB, aunque no se dispone de cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojarlo.
- Cabe en GPU consumer: si, por el tamano del repo y la cuantizacion Q4_K_M, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: llama.cpp mediante llama-server con `--mmproj` para el proyector visual, `-c 8192`, `--image-max-tokens 1024`, `--reasoning-format deepseek`, `-np 1` y `-ngl 99`. Otras opciones (vLLM, Ollama, TGI) no estan documentadas para esta build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-GGUF | ~1,73B | 8192 tokens (servicio documentado) | Agente GUI movil, GGUF Q4_K_M | LFM Open License v1.0 | Hugging Face (222 descargas) |
| experimentalmachines/LFM3-VL-2B-MobileAgent (Main) | ~1,73B (misma base) | no disponible | Agente GUI movil, version recomendada | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B | ~1,73B | no disponible | Vision-language generalista | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B-GGUF | ~1,73B | no disponible | Vision-language generalista en GGUF | LFM Open License v1.0 | Hugging Face |

Los tres modelos comparten la misma base de Liquid AI; las diferencias estan en el ajuste fino para agente movil y en el formato de pesos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo mantiene solo para reproducibilidad y recomienda no usarlo; la version Main es la indicada para uso real.
- Modelo de investigacion: no debe operar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en ingles y una unica screenshot por paso.
- Sin memoria mas alla del historial de texto de 8 pasos.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede provocar fallos ante estados de UI no vistos.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la eleccion de acciones, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Licencia LFM Open License v1.0: conviene revisar las restricciones de uso comercial antes de integrarlo en un producto.
- La cuantizacion Q4_K_M puede degradar ligeramente la precision respecto al modelo sin cuantizar; el autor no publica comparativa de calidad entre ambos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-GGUF
- Modelo base sin cuantizar: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT
- Version Main recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
