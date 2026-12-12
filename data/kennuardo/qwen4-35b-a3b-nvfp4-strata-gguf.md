# kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-Strata-GGUF es una conversión no oficial del checkpoint NVFP4 de Qwen4-35B-A3B (publicado por RadixArk a partir del modelo base de Qwen) a formato GGUF para el motor de inferencia Strata. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.037.668.480 parámetros totales y, según el nombre, aproximadamente 3.000 millones de parámetros activos por token. Lo publica el usuario kennuardo, que se declara expresamente aficionado y no afiliado a Strata, Qwen, RadixArk ni NVIDIA, y presenta el artefacto como un «marcador de posición» a la espera de una build oficial con mediciones de calidad reales.

La relevancia del repositorio es operativa: Strata 0.2.27/0.2.28 solo distribuye Qwen4-35B-A3B como builds propietarias `.strata` o como GGUF de Unsloth, y carece de una ruta NVFP4 para este modelo. Esta conversión reempaqueta los expertos enrutados en NVFP4 sin pérdida (mismos códigos FP4 y escalas, reorganizados en el bloque `block_nvfp4` de ggml), recuantiza atención, GDN, expertos compartidos, embedding y salida a Q8_0, y mantiene routers, hyper-connection e indexer en BF16. Incluye además la tabla PLE de n-gramas, el proyector de visión, la capa de borrador MTP y los configuradores de ejecución.

El paquete completo ocupa unos 35 GB de descarga y requiere compilar el motor Strata manualmente con la geometría `q4_lite`, generar un pack de unos 19 GB adicionales en disco y preparar el runtime MTP. No hay resultados de benchmarks publicados ni mediciones de divergencia frente al modelo BF16 en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura ggml `qwen4exp`, 40 bloques) |
| Parámetros totales | 35.037.668.480 |
| Parámetros activos | aproximadamente 3.000 millones (según la denominación A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados, grupos de 16), Q8_0 (atención, GDN, expertos compartidos, embedding, salida, MTP), BF16 (routers, hyper-connection, indexer, proyector de visión), IQ4_NL (tabla PLE), FP8 (tabla PLE del checkpoint original, no usada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-NVFP4-Strata.gguf` de 21,5 GB, MTP de 0,96 GB, PLE de 11,5 GB, mmproj de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 bloques con expertos enrutados y compartidos, proyecciones de router, mecanismo de hyper-connection, un indexador y una tabla PLE de n-gramas que Strata carga como fichero separado. El checkpoint de RadixArk es una conversión NVIDIA ModelOpt en la que los expertos enrutados van en NVFP4 agrupado de 16 en 16, el resto en BF16 y la tabla PLE en FP8. Esta conversión preserva exactamente los códigos y escalas FP4 de RadixArk (repack sin pérdida) y recuantiza el resto a Q8_0; no se ha reentrenado ni ajustado nada.

La innovación técnica destacable es la capa de predicción multi-token (MTP): un borrador de 31 tensores BF16 empaquetados en Q8_0 que propone tokens y el modelo los verifica uno a uno, de modo que las respuestas no cambian. Con la actualización de pesos MTP del 7 de diciembre de 2026, el autor reporta en una RTX 5070 Ti un aumento de decodificación de 212-216 a unos 221 tok/s (+2,5 % a +4,5 %) y una caída de la tasa de borradores aceptados del 76 % al 71 %. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el repositorio).
- Razonamiento y matemáticas: no confirmado explícitamente en la información disponible.
- Generación de código: no confirmado explícitamente en la información disponible.
- Visión: incluye torre de imagen (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,9 GB) convertida desde la torre BF16 del checkpoint de RadixArk, con un lector de imágenes externo que debe configurarse.
- Decodificación especulativa mediante capa MTP con verificación token a token.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el repositorio no declara idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el configurador `configs/one-card-16gb.json` está pensado para una RTX 5070 Ti de 16 GB, de modo que un desarrollador puede ejecutar un MoE de 35B en una sola tarjeta doméstica gracias a la cuantización NVFP4 de los expertos y a la carga selectiva de expertos del motor Strata.
- Evaluación de motores de inferencia alternativos: sirve para comparar el rendimiento de Strata frente a llama.cpp, vLLM u Ollama sobre el mismo modelo base, ya que el repositorio incluye manifiesto de conversión, checksums y configuraciones reproducibles.
- Prototipado de asistentes conversacionales con contexto largo: el modelo base es conversacional y el motor admite la tabla PLE de n-gramas, lo que permite probar diálogos multi-turno antes de invertir en infraestructura oficial.
- Experimentación con decodificación especulativa: la capa MTP incluida permite medir el impacto de la verificación de borradores en latencia y tasa de aceptación sobre hardware concreto, con datos de referencia del autor (221 tok/s en RTX 5070 Ti).
- Procesamiento de documentos con imágenes: el proyector de visión BF16 posibilita tareas de descripción de imágenes o extracción de información visual dentro de un pipeline Strata, configurando el lector de imágenes correspondiente.
- Investigación académica sobre cuantización FP4: al ser un repack sin pérdida de los pesos NVFP4 de RadixArk, es un artefacto útil para estudiar el comportamiento de NVFP4 en expertos enrutados frente a Q8_0 o BF16.
- Despliegue de referencia en entornos sin build oficial: cuando no existe una build `.strata` ni un GGUF NVFP4 validado por `tools/qwen4_intake.py`, este paquete ofrece una vía funcional documentada paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta mediciones de velocidad de decodificación en su propia máquina:

| Métrica | Valor reportado |
|---|---|
| Decodificación con MTP antiguo (RTX 5070 Ti) | 212-216 tok/s |
| Decodificación con MTP 1207 (RTX 5070 Ti) | aproximadamente 221 tok/s |
| Tasa de borradores aceptados (MTP antiguo) | aproximadamente 76 % |
| Tasa de borradores aceptados (MTP 1207) | aproximadamente 71 % |
| Divergencia frente al modelo BF16 | no medida |

## Requisitos de hardware

- Descarga completa: unos 35 GB (modelo 21,5 GB, PLE 11,5 GB, MTP 0,96 GB, mmproj 0,9 GB, tokenizer 9 MB).
- Espacio en disco adicional: unos 19 GB para el pack generado con `iq_pack.py` en el paso 2.
- VRAM: el configurador incluido `configs/one-card-16gb.json` apunta a una RTX 5070 Ti de 16 GB sin reparto entre tarjetas; no se detalla el consumo exacto de VRAM en la información disponible.
- GPU recomendadas: RTX 5070 Ti (16 GB) validada por el autor; arquitectura CUDA `120` (serie RTX 50) en las instrucciones de compilación. Para A100, H100 u otras tarjetas habría que recompilar con la arquitectura correspondiente; no hay datos de rendimiento en esas GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 5070 Ti de 16 GB según la configuración del autor.
- Despliegue: exclusivamente mediante el motor Strata (0.2.27/0.2.28), compilado desde fuente con `-DSTRATA_GEOMETRY=q4_lite`, `-DSTRATA_ENABLE_CUDA=ON` y `-DSTRATA_NATIVE_EXPERTS=ON`. No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: aproximadamente 221 tok/s de decodificación en RTX 5070 Ti con la capa MTP 1207; no hay datos de prefill ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Strata-GGUF (este) | 35,04 B totales, ~3 B activos | no disponible | GGUF para Strata | Apache 2.0 | Hugging Face, build no oficial |
| Qwen/Qwen4-35B-A3B | 35,04 B totales, ~3 B activos | no disponible | safetensors (BF16) | no disponible en la información | Hugging Face, oficial |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35,04 B totales, ~3 B activos | no disponible | ModelOpt NVFP4 | no disponible en la información | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | 35,04 B totales, ~3 B activos | no disponible | `.strata` (Compact / Balanced / Ultra) | no disponible en la información | Hugging Face, build del equipo Strata |

No se dispone de datos de rendimiento comparativo entre estas variantes; la única diferencia documentada es de formato, motor y política de cuantización.

## Limitaciones y advertencias

- Build no oficial y no afiliada: el propio autor la describe como marcador de posición de aficionados; no hay medición de divergencia respecto al modelo BF16, por lo que la fidelidad de las respuestas no está cuantificada.
- Proceso de instalación manual y frágil: requiere compilar Strata desde fuente con una geometría concreta, generar un pack de 19 GB, preparar el runtime MTP y editar plantillas de configuración con rutas propias.
- Compatibilidad limitada: solo funciona con Strata 0.2.27/0.2.28; no se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Idiomas no declarados: la model card no especifica cobertura lingüística, por lo que el comportamiento multilingüe es desconocido.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Riesgo de alucinación: inherente al modelo base; no hay evaluaciones publicadas que lo acoten.
- Sesgos: no documentados en la información disponible.
- Visión dependiente de un lector externo: el proyector `mmproj` necesita configurar `<VISION_READER>`; sin él, las capacidades de imagen no están operativas.
- Tabla PLE tomada de otra build: se reutiliza sin cambios la tabla IQ4_NL de strata-engine/Qwen4-35B-A3B-Strata, no la tabla FP8 de RadixArk, lo que introduce una dependencia cruzada entre publicadores.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión de terceros conviene verificar las condiciones del modelo base y de los pesos NVFP4 de RadixArk antes de desplegar en producción.
- Mantenimiento incierto: el autor advierte de que la build debe sustituirse cuando aparezca una versión oficial con mediciones de calidad reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Build de referencia del equipo Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
