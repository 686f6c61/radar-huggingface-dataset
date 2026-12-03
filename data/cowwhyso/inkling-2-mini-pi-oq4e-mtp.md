# cowWhySo/Inkling-2-Mini-pi-oQ4e-mtp

## Resumen

Inkling-2-Mini-pi-oQ4e-mtp es un checkpoint cuantizado en formato MLX del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines, al que se le ha fusionado directamente un adaptador LoRA del agente de programación Pi. Lo publica el usuario cowWhySo y está pensado para ejecutarse en Apple Silicon mediante la librería MLX y el servidor oMLX, sin necesidad de cargar un adaptador en tiempo de ejecución.

Se trata de un modelo de aproximadamente 26 400 millones de parámetros almacenado en cuantización afín de 4 bits (etiquetada oQ4e), con pesos en safetensors y un tamaño de repositorio de 16,9 GB. Incorpora además metadatos de bucle (inkling2_loop) y un borrador DSpark para decodificación especulativa multi-token (MTP), lo que sugiere una arquitectura orientada a acelerar la generación mediante predicción de tokens adicionales.

La relevancia de esta ficha es acotada: no es un modelo de propósito general publicado por su creador original, sino una variante de conveniencia para un caso de uso muy concreto (agente de código Pi sobre macOS). La propia model card advierte de que no se han ejecutado pruebas de generación, aceptación especulativa, tool calling ni benchmarks de código sobre este checkpoint fusionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de Inkling-2-Mini; metadatos inkling2_loop y borrador DSpark para MTP) |
| Parámetros totales | 26 388 646 400 (≈26,4 B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Afín de 4 bits (oQ4e); pesos de atención en 8 bits afín según la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de mlx-community/Inkling-2-Mini-oQ4e-mtp, una cuantización MLX del modelo original thinkingmachines/Inkling-2-Mini. Sobre esa base se ha fusionado el adaptador LoRA de harness-hub/Inkling-2-Mini-pi-adapted-preview, entrenado con el agente de programación Pi, esfuerzo de razonamiento `none` y la API OpenAI Chat Completions. La fusión se aplica directamente sobre las filas de atención ya cuantizadas, preservando byte a byte el resto de componentes: cuantización de expertos, visión, metadatos de bucle y borrador DSpark.

La model card indica que el adaptador se entrenó con el adaptador Pi y que la fusión directa en pesos cuantizados introduce redondeo adicional, ya que no se repitió la calibración original. El borrador DSpark no se ha reentrenado, por lo que la tasa de aceptación de la decodificación especulativa puede diferir de la del modelo base. La transferencia entre bases se marca explícitamente como falsa (Cross-base transfer: False).

## Capacidades

- Generación de texto y razonamiento heredados de Inkling-2-Mini (no verificados en este checkpoint).
- Capacidades de código y uso como agente de programación mediante el adaptador Pi fusionado.
- Soporte de tool calling / function calling según la API OpenAI Chat Completions, aunque no se ha validado en este checkpoint.
- Decodificación especulativa multi-token (MTP) mediante el borrador DSpark conservado.
- Componente de visión preservado del modelo base (no validado en esta variante).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: el adaptador se entrenó con esfuerzo `none`; se recomienda desactivar el razonamiento al configurar Pi.

## Casos de uso

- Agente de código local en macOS: ejecutar Pi configurado con `openai-completions` y razonamiento desactivado contra un servidor oMLX que sirva este checkpoint, aprovechando la fusión del adaptador sin capa adicional.
- Asistencia de programación en el editor: integración vía API compatible con OpenAI Chat Completions para autocompletado y refactorización en un entorno Apple Silicon.
- Prototipado de pipelines de agentes multi-paso: el borrador DSpark permite probar decodificación especulativa en local antes de escalar a infraestructura mayor.
- Desarrollo sin conexión: al ser un checkpoint autónomo de 16,9 GB, puede desplegarse en un Mac con suficiente memoria unificada para trabajar sin dependencias de red.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto del redondeo adicional de la fusión LoRA frente al modelo base en 4 bits.
- Experimentación con adaptadores fusionados: sirve como referencia de cómo integrar un LoRA de dominio (código) en pesos cuantizados sin runtime de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han ejecutado pruebas de generación, aceptación especulativa, tool calling ni benchmarks de código sobre este checkpoint fusionado, y que los resultados del modelo upstream no son transferibles automáticamente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,9 GB; se recomienda al menos 20-24 GB de memoria unificada para inferencia con margen para el contexto.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA/CUDA.
- Cabe en Mac con 32 GB de memoria unificada o superior; en equipos de 16 GB el margen es muy ajustado.
- Despliegue: servidor oMLX (versión con soporte de Inkling 2, al menos 0.8.1). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-oQ4e-mtp (este) | ≈26,4 B | No disponible | Apache-2.0 | safetensors MLX | LoRA Pi fusionado, MTP, solo Apple Silicon |
| mlx-community/Inkling-2-Mini-oQ4e-mtp | No disponible | No disponible | Apache-2.0 | safetensors MLX | Base sin adaptador Pi |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Apache-2.0 | No disponible | Modelo original upstream |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | No disponible | No disponible | No disponible | No disponible | Adaptador Pi en formato de adaptador |

## Limitaciones y advertencias

- No se han ejecutado pruebas de generación, aceptación especulativa, tool calling ni benchmarks de código; solo pasaron comprobaciones estructurales y numéricas en CPU.
- La fusión directa del LoRA en pesos cuantizados introduce redondeo adicional al no repetirse la calibración original.
- El borrador DSpark no se ha reentrenado, por lo que la tasa de aceptación de la decodificación especulativa puede diferir.
- Los resultados de benchmarks del modelo upstream no son transferibles a este checkpoint.
- El adaptador se entrenó con esfuerzo de razonamiento `none`; usarlo con razonamiento activado puede degradar el comportamiento esperado.
- Requiere oMLX ≥ 0.8.1 con soporte de Inkling 2 y configuración de Pi con `openai-completions` y razonamiento desactivado.
- Solo compatible con MLX/Apple Silicon; no hay soporte documentado para CUDA.
- Idiomas soportados no documentados; riesgo de alucinación y sesgos inherentes al modelo base no evaluados en esta variante.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda validar localmente antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/Inkling-2-Mini-pi-oQ4e-mtp
- Cuantización de origen: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp/tree/3eea042751cd296b7266628a8342c1749242e1fe
- Adaptador Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview/tree/7788a5325f3223440e2812a02ecc7759f77f344a
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- oMLX: https://github.com/jundot/omlx
- Agente Pi: https://github.com/earendil-works/pi
