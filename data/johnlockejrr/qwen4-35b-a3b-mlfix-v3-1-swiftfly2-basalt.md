# johnlockejrr/Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt

## Resumen
Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt es un empaquetado de un solo archivo del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y 3B activos) preparado por el usuario johnlockejrr para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (sm_120). El modelo parte del checkpoint oficial de Alibaba tras la actualizacion de pesos MTP del 7 de diciembre de 2026, e incorpora dos adaptadores fusionados: el Multilingual Fix v3.1 sobre la cabeza de salida y el LoRA de tronco denso de Swiftfly 2.0.

El objetivo del empaquetado es triple: corregir las fugas de caracteres chinos simplificados y las mezclas de alfabetos en mas de 60 idiomas, mejorar el razonamiento mediante el LoRA de Swiftfly y ofrecer decodificacion especulativa integrada con dos drafters (MTP propio y DFlash 2). Todo ello en un unico archivo autocontenido que incluye pesos, tokenizador, protocolo de chat, torre de vision y drafters.

Es relevante porque demuestra un flujo de despliegue local completo sobre hardware consumer de gama alta (una sola tarjeta Blackwell de 16 o 32 GB) con contexto de hasta 1.048.576 tokens, soporte de imagen y video, y API compatible con OpenAI y Anthropic a traves de Basalt 0.7.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida, torre de vision y decodificacion especulativa (MTP y DFlash 2) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); por defecto 8.192 |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8, tabla n-gram IQ4_NL, drafter Q8_0/BF16 |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; el fix multilingue cubre 60+) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico propietario del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, que combina atencion completa con capas de atencion lineal y una torre de vision para entrada image-text-to-text. Incluye pesos MTP (multi-token prediction) oficiales de Alibaba actualizados el 7 de diciembre de 2026, que actuan como drafter de decodificacion especulativa.

El empaquetado se construye en cuatro pasos documentados: (1) partir del BF16 oficial con la actualizacion MTP; (2) fusionar el LoRA Multilingual Fix v3.1 (rango 37, alpha 37, solo sobre `lm_head.weight`) mediante `merge_lora_lmhead.py`; (3) fusionar el LoRA de tronco denso de Swiftfly 2.0 (rango 16, alpha 32, 310 modulos en proyecciones de atencion, atencion lineal y expertos compartidos, sin tocar `lm_head`); y (4) convertir con la receta Qwen4 de Basalt a NVFP4 para expertos, int8 para densas y cabeza, FP8 para hyper-connections y cuantizar el drafter DFlash 2. No se aplica RLHF ni DPO adicional en este empaquetado; las mejoras provienen de los adaptadores fusionados. La innovacion destacable es la decodificacion especulativa con verificacion: la salida greedy es bit a bit identica con o sin drafting.

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`), como en Qwen4 original.
- Comprension de imagen y video: hasta 16.384 tokens fusionados por imagen y 12.288 tokens de video por defecto (ampliable a 262.144 con `--video-max-tokens`).
- Razonamiento multi-paso y modo thinking mediante etiquetas think del protocolo `qwen4`.
- Soporte multilingue ampliado: 18 idiomas declarados y correccion de fugas de hanzi, mezclas de alfabetos y slips de ingles en mas de 60 idiomas gracias al Multilingual Fix v3.1.
- Mejora especifica en ruso, ucraniano, bulgaro, kazajo y griego (supresion reforzada de palabras en ingles y eliminacion de caracteres arcaicos eslavonicos eclesiasticos).
- Bloqueo de glifos rotos (U+FFFD) en la deteccion cirilica.
- Decodificacion especulativa con dos drafters seleccionables (DFlash 2 por defecto en una tarjeta; MTP en modos multi-tarjeta).
- Servidor con API compatible con OpenAI y Anthropic a traves de Basalt, con hasta 64 peticiones concurrentes.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso
- Asistente multilingue de atencion al cliente: el fix v3.1 reduce fugas de caracteres chinos y mezclas de escritura en respuestas en ruso, arabe, tailandes o griego, lo que lo hace adecuado para bandejas de soporte con usuarios de mas de 60 idiomas sobre una ventana de contexto de hasta 1M tokens.
- Analisis de documentos largos con imagenes: la combinacion de contexto de 1.048.576 tokens y hasta 16.384 tokens por imagen permite procesar informes escaneados, contratos o articulos cientificos con figuras en una sola pasada.
- Transcripcion y descripcion de video: con 12.288 tokens de video por defecto (ampliable a 262.144), sirve para resumir grabaciones, generar subtitulos descriptivos o indexar contenido audiovisual localmente sin enviar datos a la nube.
- Razonamiento con esfuerzo configurable en produccion: los niveles `low` a `xhigh` permiten ajustar coste y latencia por peticion, util en pipelines donde unas tareas requieren respuestas rapidas y otras analisis profundo.
- Despliegue en estaciones de trabajo con una sola GPU Blackwell: Basalt mantiene todos los expertos en una tarjeta de 32 GB o deja los que no caben en RAM del sistema en tarjetas de 16 GB, lo que habilita asistentes privados en entornos con requisitos de soberania de datos.
- Servicio interno compatible con OpenAI/Anthropic: al exponer ambas APIs, se puede sustituir un proveedor cloud por este modelo sin reescribir clientes existentes, con hasta 64 peticiones concurrentes.
- Investigacion sobre cuantizacion y decodificacion especulativa: el archivo incluye drafters MTP y DFlash 2 con verificacion bit a bit, lo que facilita experimentos reproducibles sobre aceleracion de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona "paired runs" del autor del adaptador Multilingual Fix, pero el texto proporcionado se corta antes de mostrar las cifras.

## Requisitos de hardware
- VRAM estimada: 32 GB para cargar todos los expertos en una sola tarjeta Blackwell; 16 GB manteniendo en RAM del sistema los expertos que no caben.
- GPU recomendadas: tarjetas NVIDIA Blackwell (sm_120), tanto de 32 GB como de 16 GB. No se documenta compatibilidad con arquitecturas anteriores (Ampere, Hopper) ni con GPUs consumer no Blackwell.
- Cabe en GPU consumer Blackwell de 16 GB con volcado parcial de expertos a RAM; el rendimiento en ese modo no se especifica.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0 o superior (formato `.basalt`); no hay versiones GGUF para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa (DFlash 2 con bloques de 8 tokens, 7 nuevos por pasada, desde capas 19, 23, 27, 31 y 35) esta pensada para acelerar la generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | `.basalt`, solo Basalt en Blackwell | Incluye fix multilingue y drafters fusionados |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible en la informacion | Apache 2.0 (segun el empaquetado) | safetensors BF16 | Sin fix multilingue ni LoRA de Swiftfly |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | safetensors + LoRA | Modelo base directo de este empaquetado |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | no disponible | Origen del drafter DFlash 2 |

## Limitaciones y advertencias
- Dependencia total del motor Basalt: el formato `.basalt` no es portable a vLLM, llama.cpp, Ollama ni TGI, y requiere Basalt 0.7.0 o superior.
- Restriccion de hardware: solo GPUs NVIDIA Blackwell (sm_120); no hay soporte documentado para otras arquitecturas.
- El Multilingual Fix es un LoRA entrenado sin entrenamiento supervisado adicional (training-free) sobre la cabeza de salida; su efecto se limita a suprimir fugas de hanzi y mezclas de escritura, no corrige el conocimiento linguistico subyacente.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad ni de sesgos.
- El contexto maximo de 1.048.576 tokens depende de `--max-context` y del uso de `--kv int8`; el valor por defecto es 8.192, por lo que en produccion hay que configurarlo explicitamente.
- El rendimiento con expertos en RAM (tarjetas de 16 GB) no esta cuantificado; puede degradar latencia de forma significativa.
- La model card esta truncada en la informacion proporcionada, por lo que no se pueden verificar los resultados de las "paired runs" ni otros detalles de validacion.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los modelos base y adaptadores fusionados antes de un uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt
- Modelo base del empaquetado: https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Modelo oficial Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Drafter DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo del Multilingual Fix: https://lost.plus/qwen4-lora?lang=en
