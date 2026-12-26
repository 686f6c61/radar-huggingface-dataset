# mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF es una coleccion de cuantizaciones GGUF (con metodo imatrix) del modelo abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial, publicada por mradermacher. El modelo base es un MoE de la familia Qwen4 afinado por Abacus.AI con un enfoque especifico: corregir la confusion de idiomas en conversaciones multilingues (etiquetas language-confusion y multilingual-fix) y anadir capacidades de vision. La nomenclatura 35B-A3B indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

El modelo resuelve un problema concreto y frecuente en modelos MoE multilingues: la mezcla involuntaria de idiomas en respuestas largas o conversaciones multi-turno. Los tags del repositorio indican soporte para cinco idiomas (ingles, aleman, japones, polaco y ruso) y una variante "Dial" orientada a dialogo. La relevancia actual radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo gracias a los 3B parametros activos, con cuantizaciones desde 20,1 GB (IQ1_S) hasta 40,8 GB (Q5_K_S).

El repositorio lo forman exclusivamente los ficheros GGUF y el fichero imatrix; los pesos originales en safetensors residen en el repositorio del modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con modulo de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | ~3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S; versiones estaticas en repositorio aparte |
| Idiomas soportados | en, de, ja, pl, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix/i1); pesos originales en safetensors en el modelo base |

Tamano del repositorio: 687,6 GB. Descargas: 4.026. Likes: 0.

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia Qwen4 con 35B parametros totales y ~3B activos. Los tags indican que es un modelo con vision (mmproj), por lo que el modelo base incorpora un codificador visual; en este repositorio los ficheros mmproj, si existen, se distribuyen en el repositorio de cuantizaciones estaticas. El ajuste realizado por Abacus.AI se orienta a corregir la confusion de idiomas en dialogo multilingue, presumiblemente mediante datos de conversacion multilingue, aunque la composicion exacta del dataset de entrenamiento, el numero de tokens y el uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

Las cuantizaciones de este repositorio emplean el metodo imatrix de mradermacher (sufijo i1), que calcula una matriz de importancia a partir de datos de calibracion: el fichero imatrix.gguf de 0,5 GB se incluye para quien quiera generar sus propias cuantizaciones. Segun las notas del autor, IQ3_S supera a Q3_K*, e IQ4_XS/IQ4_NL son preferibles a cuantizaciones de tamano similar sin formato IQ.

## Capacidades

- Generacion de texto conversacional en ingles, aleman, japones, polaco y ruso.
- Mitigacion de confusion de idiomas entre turnos (objetivo declarado del ajuste).
- Capacidades de vision segun los tags del modelo base (requiere fichero mmproj del repositorio estatico).
- Conversacion multi-turno (tag conversational).
- Compatible con endpoints (endpoints_compatible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento explicito: no disponible.
- Generacion de codigo y matematicas: no documentado en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue en Europa del Este y Japon: el modelo esta afinado especificamente para evitar mezclas de idiomas en respuestas largas, lo que lo hace adecuado para soporte en ruso, polaco, aleman, ingles y japones desde una unica instancia.
- Despliegue en servidores con GPU de una sola tarjeta: al tener ~3B parametros activos, la cuantizacion i1-Q4_K_M (36,7 GB) permite inferencia con latencia propia de un modelo mucho menor en una A6000/RTX 6000 Ada (48 GB) o en dos RTX 4090.
- Ejecucion local en estaciones de trabajo con GGUF: con i1-Q2_K o IQ3_M (25-28 GB) cabe en una RTX 4090 de 24 GB ajustando capas en CPU, o en Mac con 32-64 GB de memoria unificada via llama.cpp/Ollama.
- Chat de vision para documentacion tecnica: los modelos Qwen4 con vision permiten integrar imagenes (capturas, diagramas) mediante el mmproj del repositorio estatico en pipelines de soporte interno.
- Ajuste fino posterior sobre GGUF: el fichero imatrix incluido permite regenerar cuantizaciones con calibracion propia para dominios especificos (por ejemplo, terminos legales en polaco o japones).
- Prototipado de agentes conversacionales en investigacion: el tamano activo reducido hace viable experimentar con varios checkpoints en una misma maquina, comparando confusion de idiomas con cuantizaciones Q4_K_M frente a Q5_K_S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (segue el tamano del GGUF mas overhead de contexto KV): 20-22 GB para IQ1/IQ2, 25-31 GB para Q2_K/IQ3, 32-37 GB para IQ4_XS/Q4_K_M, 41 GB para Q5_K_S.
- Para el uso recomendado (i1-Q4_K_M, 36,7 GB), GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada 48 GB, L40S; en dos RTX 4090 de 24 GB es viable con tensor parallelism (vLLM no soporta GGUF de forma estandar, requeriria conversiones).
- Consumer GPU: cabe en una sola RTX 4090 (24 GB) solo con cuantizaciones Q2/IQ2 o IQ3_XXS, con calidad degradada; es mejor opcion en Mac con 32 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (formato GGUF); TGI y vLLM requieren pesos safetensors del modelo base; los ficheros mmproj estan en el repositorio estatico para uso multimodal.
- Latencia y throughput: no disponibles. La arquitectura MoE (3B activos) apunta a throughput alto por token generado, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Multilingual-Dial (i1-GGUF) | ~35B totales / ~3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF; base en abacusai |
| Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF (estatico) | ~35B / ~3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF estatico + mmproj en HF |
| Qwen4 base (familia) | variedad de tamanos | no disponible en la informacion | no disponible | no disponible | no disponible |
| Otros MoE ~35B (no identificados en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay mas modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones IQ1/Q2/IQ3 tienen calidad notablemente inferior; el propio autor las etiqueta como "for the desperate" (IQ1) o "very low quality" (Q2_K_S). Para produccion, i1-Q4_K_M o superior.
- El modelo base no publica benchmarks ni evaluaciones de alucinacion en la informacion disponible; debe validarse en el dominio de uso antes de produccion.
- La confusion de idiomas se mitiga pero no se garantiza eliminada; los cinco idiomas soportados (en, de, ja, pl, ru) no incluyen el espanol, por lo que el rendimiento en castellano es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Abacus.AI por si anaden restricciones adicionales no reflejadas en los metadatos.
- El repositorio ocupa 687,6 GB; la descarga selectiva de un unico fichero es obligatoria.
- Las capacidades de vision requieren descargar el mmproj del repositorio estatico, no del i1-GGUF.
- No hay informacion sobre tool calling, modo thinking ni longitud de contexto; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF
- Repositorio GGUF estatico (incluye mmproj): https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial
- Pagina de vista general del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF
