# Natarizki/OpenCPM5.1-1B-Coder-GGUF

## Resumen

OpenCPM5.1-1B-Coder-GGUF es la distribucion cuantizada en formato GGUF de OpenCPM5.1-1B-Coder, un modelo de 1,08 mil millones de parametros especializado en generacion de codigo y razonamiento paso a paso, desarrollado por Natarizki a partir del modelo base openbmb/MiniCPM5-1B de OpenBMB. Su objetivo es la ejecucion en dispositivo (moviles y hardware de borde) con requisitos de memoria muy reducidos, cubriendo flujos de comandos de terminal, scripting en bash y generacion de codigo Python verificado con pruebas unitarias.

El modelo se entreno en dos fases: un ajuste supervisado sobre trayectorias de agente de terminal y trazas de razonamiento, seguido de aprendizaje por refuerzo con GRPO cuyas recompensas provienen de la ejecucion real de pruebas unitarias sobre el codigo generado. El repositorio publica cinco variantes de cuantizacion (de Q4_0 a BF16) para adaptarse a distintos presupuestos de RAM. Es relevante ahora porque demuestra un pipeline completo de SFT más RL verificable sobre un modelo de 1B parametros, util para escenarios de inferencia local con ventanas de contexto de 2K a 4K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de openbmb/MiniCPM5-1B (detalles internos no disponibles) |
| Parametros totales | 1,08 mil millones (1.08B, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; se recomienda un uso operativo de 2048-4096 tokens |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0, F16, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B y se ajusta en dos etapas con LoRA de rango 16 y alpha 16, empleando Unsloth y TRL. La primera etapa de ajuste supervisado combina dos conjuntos de datos: allenai/tmax-15k-open-instruct, con trayectorias multiturno de terminal, scripting en bash y agentes de linea de comandos, y aimar00/OpenFrontier-10K, con trazas de razonamiento encadenado delimitadas por etiquetas think y soluciones paso a paso. La segunda etapa aplica RL con Group Relative Policy Optimization sobre el split train_no_aux de OctoReasoner/FinalMix3, usando recompensas basadas en la ejecucion de pruebas unitarias de entrada y salida con Python estandar.

La innovacion principal es la verificacion automatica del codigo durante el RL: el modelo se optimiza contra la ejecucion real de pruebas, no solo contra texto de referencia. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron fases adicionales como DPO.

## Capacidades

- Generacion de codigo Python con razonamiento paso a paso y etiquetas think en la salida.
- Flujos de terminal y scripting: comandos de shell, bash y trayectos de agente de linea de comandos.
- Razonamiento encadenado multiturno para descomposicion de problemas.
- Generacion de codigo orientada a pruebas unitarias, gracias al refuerzo por ejecucion en GRPO.
- Formato de chat ChatML.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Asistencia de codigo local en moviles: con las variantes Q4_0 (665 MB) y Q4_K_M (688 MB) el modelo puede ejecutarse en telefonos ARM con 3-4 GB de RAM para autocompletado y generacion de funciones.
- Automatizacion de tareas de shell: el ajuste sobre tmax-15k-open-instruct permite generar scripts de bash y secuencias de comandos de terminal paso a paso.
- Generacion de codigo verificable en pipelines: el RL con recompensas de pruebas unitarias reduce errores sintacticos y logicos en funciones Python pequenas, adecuado para integrarse en herramientas de CI ligero.
- Tutoria de programacion paso a paso: la salida con etiquetas think expone el razonamiento antes de la solucion, util en interfaces educativas.
- Prototipado de agentes de linea de comandos en entornos sin nube: el modelo cabe en hardware de 6 GB o menos y permite iterar localmente sin dependencias externas.
- Generacion de ejercicios de ciencias de la computacion: los datasets de razonamiento Frontier sirven para producir soluciones didacticas con justificacion.
- Inferencia de bajo nivel en CPUs ARM: llama.cpp soporta el formato GGUF y permite desplegar sobre Raspberry Pi o dispositivos con 4 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Q4_0: ~665 MB de pesos, apto para moviles ARM de gama baja con 3 GB de RAM.
- Q4_K_M (~688 MB): recomendado para dispositivos de 3-4 GB de RAM.
- Q8_0 (~1,15 GB): para PC o dispositivos con 6 GB o mas de RAM.
- F16 y BF16 (~2,17 GB): precision completa, requiere al menos 2,5 GB de memoria libre.
- GPU recomendadas: no se especifican en la informacion; por tamano, una RTX 3060 o superior con 12 GB permitiria holgadamente las variantes F16/BF16.
- Consumer GPU: si, cabe en cualquier GPU con 4 GB o mas de VRAM en la variante Q4_K_M; incluso GPUs integradas modernas pueden servir.
- Opciones de despliegue: llama.cpp (ejemplo de CLI en la model card), Ollama y aplicaciones moviles compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia |
|---|---|---|---|---|
| OpenCPM5.1-1B-Coder-GGUF | ~1,08B | 2K-4K recomendado | Codigo + razonamiento + terminal | Apache-2.0 |
| openbmb/MiniCPM5-1B | ~1B | no disponible | Modelo base general | Apache-2.0 |
| Qwen2.5-Coder-1.5B (referencia) | ~1,5B | 32K (no verificado en esta info) | Codigo | Apache-2.0 |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa; la tabla anterior refleja solo tamano, licencia y fin, con base en la informacion proporcionada y conocimiento general de la categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Ventana de contexto practica reducida (2K-4K recomendado), lo que limita el razonamiento sobre archivos o bases de codigo extensas.
- Tamano de 1B parametros: capacidad limitada para tareas complejas de agentes largos o codigo de gran escala.
- Riesgo de alucinacion en APIs y librerias poco comunes, a pesar del RL con pruebas unitarias.
- No se han publicado benchmarks que permitan evaluar la calidad frente a modelos equivalentes.
- La cuantizacion Q4_0 puede degradar tareas de razonamiento; se recomienda Q4_K_M o superior para produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion, sin restricciones adicionales de la variante GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Natarizki/OpenCPM5.1-1B-Coder-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset allenai/tmax-15k-open-instruct: https://huggingface.co/datasets/allenai/tmax-15k-open-instruct
- Dataset aimar00/OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Dataset OctoReasoner/FinalMix3: https://huggingface.co/datasets/OctoReasoner/FinalMix3
