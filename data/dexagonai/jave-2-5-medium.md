# DexagonAI/Jave-2.5-Medium

## Resumen

Jave 2.5 Medium es un modelo experimental de generacion de texto en ingles desarrollado por Dexagon, construido sobre la arquitectura LFM2-MoE de LiquidAI. Cuenta con aproximadamente 5.560 millones de parametros totales y unos 1.200 millones activos por token, con una ventana de contexto nativa de 128.000 tokens. Su proposito declarado es servir como asistente de codigo, depuracion y uso agente de herramientas, aunque el propio autor lo etiqueta como artefacto de procedencia experimental con validacion conductual fallida.

El checkpoint no es un entrenamiento desde cero ni una recuperacion del BF16 original: se obtuvo descompilando a BF16 el GGUF Q8_0 pruned de Jave 2 Medium (lossy), aplicando despues LoRA con DPO sobre esa reconstruccion y fusionando el adaptador. La relevancia actual reside mas en su valor como caso documentado de trazabilidad y recuperacion de pesos que como modelo listo para produccion: el autor reporta fallos explicitos en pruebas conductuales acotadas.

Los resultados publicados por el autor son negativos: en pruebas GGUF, Q8_0 aprobo 1 de 6 comprobaciones de tarea y Q4_K_M aprobo 0 de 6, y ambos identificaron a OpenAI como creador en las pruebas de identidad. Se distribuye bajo la LFM Open License v1.0 con terminos heredados de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2-MoE (decoder de texto hibrido: 24 capas, 18 bloques de convolucion corta y 6 bloques de atencion) |
| Parametros totales | 5.560.663.224 (aproximadamente 5,6B) |
| Parametros activos | Aproximadamente 1,2B (20 expertos enrutados, top-2 routing, 2 bloques densos iniciales) |
| Longitud de contexto | 128.000 tokens nativos (los ejemplos DPO se limitaron a 2.048) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M citados en pruebas previas; checkpoint publicado en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, terminos upstream de LiquidAI) |
| Formato de pesos | Safetensors particionados (BF16); conversion a GGUF mediante convert_hf_to_gguf.py |
| Dimension oculta | 2.048 |
| Clase de modelo | Lfm2MoeForCausalLM |
| Tamano del repositorio | 11,1 GB |
| Modelo base | LiquidAI/LFM2.5-8B-A1B |

## Arquitectura y entrenamiento

La arquitectura es un decoder LFM2-MoE con 24 capas: 18 bloques de convolucion corta y 6 bloques de atencion, dimension oculta de 2.048 y un esquema de mezcla de expertos con 20 expertos enrutados, top-2 routing y dos bloques densos iniciales. La recuperacion conserva la arquitectura podada y no sustituye silenciosamente la configuracion de 32 expertos/top-4 del modelo base no podado.

El proceso de construccion consta de tres pasos: descompilacion del GGUF Q8_0 superviviente de Jave 2 Medium a un checkpoint BF16 particionado (256 tensores origen mapeados a 234 tensores HF), aplicacion de LoRA DPO sobre esa reconstruccion con perdida y fusion del adaptador en BF16. El autor advierte que el error de redondeo de Q8 no se puede deshacer: un contenedor BF16 no implica recuperacion de los valores originales.

La receta DPO uso 1.600 pares de preferencia conversacionales de un conjunto privado de 4.500, 200 pasos de optimizador, acumulacion de gradiente 8 y una epoca. LoRA de rango/alpha 16 sobre atencion, convolucion corta y capas densas; expertos y router congelados. Total de parametros entrenables: 5.701.632 (aproximadamente 0,102% del modelo). Beta DPO 0,1, learning rate 5e-6, clipping 1,0, FP16 mixto por compatibilidad con T4, loss scale 512, 200 gradientes finitos sin omisiones del scaler. Tiempo de entrenamiento registrado: 2.106 segundos y loss DPO medio de 0,3368. El adaptador SFT posterior con 0/12 comprobaciones superadas no se incluye ni se fusiona en este repositorio.

## Capacidades

- Generacion de texto en ingles orientada a codigo y depuracion.
- Plantilla de chat conversacional aplicable con apply_chat_template.
- Uso de herramientas y estilo agente segun los tags del repositorio (code, agent), sin validacion conductual satisfactoria.
- Ventana de contexto nativa de 128.000 tokens, sin evidencia publicada de calidad en contexto largo.
- Etiquetas think mencionadas por el autor en el contexto de la prueba SFT acotada, donde 12 de 12 generaciones alcanzaron el limite de 96 tokens sin terminacion EOS.
- Soporte de cuantizacion a GGUF para despliegue con llama.cpp.

## Casos de uso

- Experimentacion de trazabilidad y procedencia de pesos: usar el repositorio como ejemplo reproducible de descompilacion GGUF a BF16, LoRA DPO y fusion, documentando el impacto del error de cuantizacion.
- Investigacion sobre validacion conductual: analizar por que un checkpoint con integridad tensorial correcta falla pruebas de identidad y de codigo, para disenar baterias de evaluacion mas estrictas.
- Estudio de cuantizacion comparada: reproducir los resultados Q8_0 frente a Q4_K_M con el script convert_hf_to_gguf.py y medir la degradacion de instrucciones exactas y generacion de funciones.
- Prototipos internos de generacion de codigo no criticos: ejecutar el ejemplo de la model card en Transformers con device_map="auto" para generar funciones simples y revisar manualmente la salida antes de cualquier uso.
- Linea base negativa en benchmarks de agentes: emplear el modelo como caso de referencia de fallo en tareas de tool calling y razonamiento multi-paso dentro de conjuntos de evaluacion internos.
- Docencia sobre licencias y modelos derivados: ilustrar como un finetune hereda la LFM Open License v1.0 y las obligaciones de atribucion de LiquidAI y Dexagon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas conductuales acotadas, no comparativas:

| Prueba | Resultado | Notas |
|---|---|---|
| GGUF Q8_0, 6 comprobaciones de tarea | 1/6 superadas | Solo paso la instruccion de numero exacto |
| GGUF Q4_K_M, 6 comprobaciones de tarea | 0/6 superadas | Devuelve `\boxed{4}` en lugar de solo el numero solicitado |
| Pruebas de identidad (Q8_0 y Q4_K_M) | Fallo | Ambos cuantizados se atribuyen a OpenAI |
| Test de funcion palindromo con limite de 512 tokens | Fallo | Ninguno de los dos cuantizados completo la funcion |
| SFT acotado posterior (no incluido en el repo) | 0/12 comprobaciones HF | Todas las generaciones alcanzaron 96 tokens en razonamiento sin EOS |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 11,1 GB de pesos mas overhead de activaciones y cache KV, en torno a 13-14 GB segun longitud de contexto.
- Cuantizaciones GGUF: Q8_0 y Q4_K_M mencionadas en pruebas del autor; Q4_K_M reduciria sustancialmente el requisito de memoria.
- GPU recomendadas: T4 fue la plataforma usada para el entrenamiento FP16; para inferencia BF16 conviene una GPU con al menos 16 GB, como RTX 4080/4090, A10 o superiores.
- Compatibilidad con GPU de consumo: previsible en tarjetas de 16 GB o mas en cuantizacion; en BF16 se requiere una GPU de 16 GB como minimo.
- Opciones de despliegue: Transformers con Lfm2MoeForCausalLM y llama.cpp/GGUF previa conversion con convert_hf_to_gguf.py; no se confirma soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Jave 2.5 Medium (DexagonAI) | 5,56B | ~1,2B | 128.000 | LFM1.0 | Experimental, validacion fallida |
| LiquidAI/LFM2.5-8B-A1B | No disponible en la informacion | 1B (segun denominacion) | No disponible | LFM1.0 | Modelo base de referencia |
| Jave 2 Medium Q8_0 GGUF (DexagonAI) | No disponible | No disponible | No disponible | No disponible | Fuente Q8_0 del que deriva la reconstruccion |

Comparativa numérica de rendimiento: no disponible, ya que el autor no publica resultados de benchmarks frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Validacion conductual fallida declarada por el autor: 1/6 en Q8_0 y 0/6 en Q4_K_M en la bateria acotada, con identidad autoreportada erronea (atribuye el modelo a OpenAI).
- El modelo procede de una reconstruccion con perdida: el error de cuantizacion Q8 no se recupera y ninguna capa del BF16 original esta restaurada.
- Puede emitir codigo incorrecto, hechos fabricados, llamadas a herramientas defectuosas o texto degenerado.
- Riesgo de no terminacion: en la prueba SFT acotada todas las generaciones llegaron al limite de 96 tokens en razonamiento sin EOS.
- Cobertura linguistica limitada al ingles y enfasis en prompts de estilo agente; el castellano no esta soportado oficialmente.
- Contexto nativo de 128.000 tokens sin evidencia de calidad en longitudes largas; los ejemplos DPO se limitaron a 2.048.
- Restricciones de licencia: LFM Open License v1.0 con terminos upstream de LiquidAI, no licencia permisiva tipo Apache 2.0; revisar obligaciones antes de uso comercial.
- Los datos DPO y las credenciales de la API del autor son privados y no se distribuyen, lo que impide reproducir el entrenamiento exacto.
- No usar como asistente de codigo fiable ni para identidad de marca o atribucion; validar y evaluar de forma independiente antes de cualquier produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DexagonAI/Jave-2.5-Medium
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Estado Q8_0 fuente: https://huggingface.co/DexagonAI/Jave-2-Medium-GGUF
