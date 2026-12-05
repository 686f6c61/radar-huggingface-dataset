# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly-GGUF es una compilacion en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la automatizacion de interfaces Android. El autor, ExperimentalMachines, lo publica como modelo de desarrollo para reproducir los resultados de sus evaluaciones con llama.cpp; la propia model card lo marca explicitamente como "no recomendado" y remite a la version estable LFM3-VL-2B-MobileAgent.

El modelo parte de una base vision-lenguaje de aproximadamente 1.728 millones de parametros (1,73 mil millones) y resuelve la tarea de control de GUI movil: recibe una captura de pantalla junto con un objetivo en ingles y genera la siguiente accion sobre la interfaz. Se distribuye en dos ficheros GGUF: el modelo de lenguaje cuantizado en Q4_K_M y el proyector visual en Q8_0, este ultimo sin modificar respecto al original de LiquidAI.

Es relevante para quien investiga agentes GUI de bajo coste computacional, ya que demuestra que un modelo de menos de 2.000 millones de parametros puede ejecutarse en hardware modesto con llama.cpp manteniendo un pipeline imagen-texto-accion. Su utilidad practica queda acotada a la investigacion y a la reproduccion de resultados, no a despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LFM3-VL-2B de LiquidAI); pesos en GGUF |
| Parametros totales | 1.728.801.600 (1,73 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio indicada (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y Q8_0 (proyector visual mmproj) |
| Idiomas soportados | Ingles (objetivos en ingles) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje que combina una torre visual con un modelo de lenguaje. Segun la model card, el ajuste fino no modifico la torre visual: el proyector `mmproj-LFM3-VL-2B-Q8_0.gguf` es identico al publicado por LiquidAI, de modo que el entrenamiento se concentro en el modelo de lenguaje para adaptarlo a la tarea de control de Android. La cuantizacion se genero con llama.cpp en el commit `cd959bae9`, mediante `convert_hf_to_gguf.py` a F16 y posterior `llama-quantize Q4_K_M`.

El entrenamiento se baso exclusivamente en demostraciones grabadas: el modelo nunca interactuo con un telefono real durante el entrenamiento. La tarea se plantea con un objetivo en ingles, una captura de pantalla por paso y una memoria limitada a los ultimos 8 pasos de historial de texto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de control sobre interfaces Android a partir de capturas de pantalla y un objetivo en lenguaje natural.
- Comprension de imagen-texto (pipeline image-text-to-text) para interpretar el estado visual de la pantalla.
- Razonamiento de un solo paso: propone la siguiente accion a ejecutar, no planificacion autonoma de largo horizonte.
- Historial de texto limitado a 8 pasos para mantener coherencia entre acciones consecutivas.
- Soporte de modo de razonamiento en el servidor de inferencia (`--reasoning-format deepseek`), con etiquetas think en la salida.
- Capacidad multilingue limitada al ingles para los objetivos.
- No se documentan en la informacion disponible capacidades de tool calling generico, agentes multi-paso fuera del bucle de 8 pasos ni procesamiento de audio.

## Casos de uso

- Reproduccion de evaluaciones: el modelo se publica precisamente para que otros investigadores reproduzcan los resultados del harness del proyecto con llama.cpp, usando los mismos ficheros y la misma configuracion de servidor.
- Investigacion en agentes GUI moviles: sirve como linea base de bajo coste para comparar estrategias de control de Android en entornos de laboratorio con dispositivos emulados.
- Pruebas de robustez visual: al recibir una captura por paso, permite estudiar como afectan cambios de resolucion, temas o idiomas de la interfaz a la precision de la accion predicha.
- Desarrollo de harnesses de evaluacion: el repositorio del proyecto incluye constructores de datos y benchmarks que pueden reutilizarse para validar este y otros modelos de la misma familia.
- Experimentacion con cuantizacion: al ofrecerse en Q4_K_M con proyector Q8_0, permite medir el impacto de la cuantizacion en tareas de percepcion visual y control de interfaz.
- Docencia y prototipado: un modelo de 1,73 mil millones de parametros en GGUF puede ejecutarse en equipos de laboratorio modestos para demostrar pipelines imagen-texto-accion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al fichero de resultados del repositorio del proyecto, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 1,3 GB; el modelo Q4_K_M mas el proyector Q8_0 caben holgadamente en GPUs de consumo con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, con margen amplio gracias a la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con los parametros documentados (`-c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99`). No se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly-GGUF (este) | 1,73 mil millones | 8192 tokens en servicio | GGUF (Q4_K_M + mmproj Q8_0) | LFM Open License v1.0 | Modelo de desarrollo, no recomendado |
| experimentalmachines/LFM3-VL-2B-MobileAgent | No disponible | No disponible | No disponible | LFM Open License v1.0 (heredada) | Version estable recomendada por el autor |
| LiquidAI/LFM3-VL-2B-GGUF | Base LFM3-VL-2B | No disponible | GGUF | LFM Open License v1.0 | Modelo base sin ajuste para Android |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: la model card lo marca como no recomendado y pide usar LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo en produccion: es un modelo de investigacion y no debe operar sin supervision en telefonos con cuentas reales, mensajes o pagos.
- Entrenado solo con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede provocar un comportamiento distinto ante estados de interfaz no vistos.
- Objetivos unicamente en ingles; no se garantiza funcionamiento con instrucciones en castellano u otros idiomas.
- Una sola captura por paso y memoria limitada a 8 pasos de historial de texto, sin memoria visual mas alla del paso actual.
- Riesgo de alucinacion de acciones sobre elementos de interfaz inexistentes o cambiantes.
- Licencia LFM Open License v1.0: conviene revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo base (no cuantizado): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly
- Version estable recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
