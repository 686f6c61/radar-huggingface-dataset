# alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-sft-GGUF

## Resumen

LFM3-VL-2B-AndroidAgent-v4.3-sft-GGUF es una cuantizacion GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT, un fine-tune del modelo vision-lenguaje LiquidAI/LFM3-VL-2B orientado a la automatizacion de interfaces moviles Android. El modelo recibe una captura de pantalla y un objetivo en lenguaje natural, y produce la siguiente accion sobre la GUI (toques, deslizamientos, texto). Lo publica el usuario alpharomercoma como build de llama.cpp destinado a reproducir las evaluaciones del proyecto ExperimentalMachines.

Se trata de un modelo de desarrollo, conservado explicitamente para permitir la reproduccion de resultados y no recomendado para uso general; el autor remite a la version principal LFM3-VL-2B-MobileAgent. El modelo base tiene 1.728.801.600 parametros (aproximadamente 1,7 mil millones) y hereda la licencia LFM Open License v1.0 de LiquidAI.

La relevancia actual radica en el creciente interes por agentes GUI ligeros que quepan en movil o en hardware de consumo. Este build GGUF Q4_K_M permite ejecutar el modelo con llama.cpp en 8K de contexto, con un proyector visual separado, lo que facilita la experimentacion sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LFM3-VL-2B de LiquidAI); proyector visual separado |
| Parametros totales | 1.728.801.600 (aprox. 1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de servicio indicada; `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje); Q8_0 (proyector visual `mmproj`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | GGUF (dos ficheros: LM Q4_K_M y `mmproj` Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B, un modelo vision-lenguaje de LiquidAI que combina un codificador visual con un modelo de lenguaje de la familia LFM3. El fine-tune de ExperimentalMachines se aplico sobre el modelo de lenguaje mediante SFT (ContinuedSFT), sin tocar la torre de vision: el proyector `mmproj` es identico al de LiquidAI/LFM3-VL-2B-GGUF. El entrenamiento se realizo exclusivamente sobre demostraciones grabadas de interaccion con telefonos Android; el modelo nunca interactuo con un dispositivo real durante el entrenamiento.

La cuantizacion se genero con llama.cpp (commit `cd959bae9`) siguiendo el flujo `convert_hf_to_gguf.py` a F16 y posterior `llama-quantize Q4_K_M`. El historial de contexto del agente se limita a 8 pasos de texto y una captura por paso, con objetivos en ingles. La decodificacion admite formato de razonamiento tipo deepseek (`--reasoning-format deepseek`), lo que sugiere presencia de etiquetas think en el formato de salida, aunque la model card no detalla su estructura interna.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones GUI (toques, deslizamientos, entrada de texto).
- Agente GUI de un solo paso: recibe objetivo en ingles y una captura, devuelve la siguiente accion.
- Razonamiento multi-paso acotado a un historial de 8 pasos de texto.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`).
- Formato conversacional (`conversational`) compatible con endpoints.
- No se documentan capacidades de tool calling, function calling generico, audio ni vision fuera del dominio de capturas de pantalla.

## Casos de uso

- Reproduccion de experimentos: el build GGUF existe precisamente para replicar las evaluaciones del proyecto con llama.cpp, usando los mismos ficheros y parametros de servicio (`-c 8192`, `--image-max-tokens 1024`, `-ngl 99`).
- Investigacion en agentes GUI moviles: permite estudiar politicas de accion sobre Android en un entorno controlado y con hardware modesto, gracias a su tamano de 1,7 B y cuantizacion Q4_K_M.
- Benchmarking de agentes moviles: integrable en arneses de evaluacion del repositorio `experimentalmachines/lfm3-mobile-agent`, que incluye benchmark harnesses y resultados con su fuente.
- Prototipado de automatizacion de tareas en telefono: en entornos de laboratorio y con cuentas de prueba, para validar flujos de navegacion antes de pasar a un modelo recomendado.
- Docencia y demostraciones: su reducido tamano y formato GGUF facilitan ejecutarlo en portatiles para ilustrar pipelines vision-lenguaje con llama.cpp.
- Comparacion de tecnicas de SFT sobre modelos base pequenos: sirve como referencia de fine-tune continuado sobre LFM3-VL-2B frente al modelo original de LiquidAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del proyecto (`docs/results.md`) para las cifras, pero no incluye numeros concretos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,3 GB; con Q4_K_M del LM y Q8_0 del proyector visual, el peso en memoria ronda 1,5 GB, mas overhead de contexto (8K tokens) y buffers de vision.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva; el autor usa `-ngl 99` (todas las capas en GPU). A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en iGPUs y CPU por su tamano.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), y por extension cualquier frontend compatible con GGUF y vision (Ollama, LM Studio) si soporta el proyector `mmproj`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-AndroidAgent-v4.3-sft-GGUF (este) | 1,7 B | 8.192 | Si (capturas Android) | LFM Open License v1.0 | GGUF en HF |
| experimentalmachines/LFM3-VL-2B-MobileAgent | no disponible | no disponible | Si | LFM Open License v1.0 | HF (version recomendada) |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | Si | LFM Open License v1.0 | HF (modelo base) |
| LiquidAI/LFM3-VL-2B-GGUF | no disponible | no disponible | Si | LFM Open License v1.0 | GGUF en HF (origen del `mmproj`) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor indica explicitamente que no se recomienda su uso y remite a LFM3-VL-2B-MobileAgent.
- Modelo de investigacion: no debe dejarse actuar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo admite objetivos en ingles; no hay soporte multilingue documentado.
- Una unica captura por paso y memoria limitada a un historial de 8 pasos de texto.
- Entrenado solo con demostraciones grabadas; no ha interactuado con telefonos reales durante el entrenamiento, lo que puede provocar un desajuste con la distribucion real de pantallas y estados.
- Riesgo de alucinacion de acciones o elementos de interfaz no presentes en la captura; no se documentan mitigaciones.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar.
- No se documentan sesgos especificos, pero al ser un modelo entrenado en ingles y sobre un subconjunto de apps Android, su cobertura de idiomas y aplicaciones es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-sft-GGUF
- Modelo base (fine-tune): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT
- Version recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
